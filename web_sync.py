#!/usr/bin/env python3
import http.cookiejar
import json
import os
import re
import subprocess
import sys
import urllib.parse
import urllib.request
from html import unescape
from pathlib import Path

BASE_DIR = Path("/opt/etnu-knowledge")
ENV_PATH = BASE_DIR / ".env"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
ALLOWED_EXTS = {".pdf", ".docx", ".doc", ".pptx", ".ppt", ".txt"}


def read_env() -> dict:
    env = {}
    if ENV_PATH.exists():
        for line in ENV_PATH.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            env[k.strip()] = v.strip()
    return env


def save_env_key(key: str, val: str):
    lines = ENV_PATH.read_text(encoding="utf-8").splitlines() if ENV_PATH.exists() else []
    out = []
    found = False
    for line in lines:
        if line.strip().startswith(f"{key}="):
            out.append(f"{key}={val}")
            found = True
        else:
            out.append(line)
    if not found:
        out.append(f"{key}={val}")
    ENV_PATH.write_text("\n".join(out) + "\n", encoding="utf-8")
    os.chmod(ENV_PATH, 0o600)


def make_opener(session_id: str):
    cj = http.cookiejar.CookieJar()
    c = http.cookiejar.Cookie(
        version=0, name="MoodleSession", value=session_id,
        port=None, port_specified=False,
        domain="tnu.aum.edu.vn", domain_specified=False, domain_initial_dot=False,
        path="/", path_specified=True, secure=True, expires=None,
        discard=True, comment=None, comment_url=None, rest={}, rfc2109=False
    )
    cj.set_cookie(c)
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))
    opener.addheaders = [("User-Agent", UA)]
    return opener


def fetch_text(opener, url: str) -> tuple[str, str]:
    with opener.open(url, timeout=20) as resp:
        return resp.geturl(), resp.read().decode("utf-8", errors="ignore")


def clean_filename(name: str) -> str:
    name = urllib.parse.unquote(name)
    name = re.sub(r'[\\/:*?"<>|\r\n]+', "_", name).strip()
    return name


def find_or_make_course_dir(course_title: str) -> Path:
    # Try to match existing folder by course code e.g. A050900
    m = re.search(r"\b([A-Z]\d{6})\b", course_title)
    code = m.group(1) if m else ""
    if code:
        for p in BASE_DIR.iterdir():
            if p.is_dir() and p.name.startswith(f"{code}_"):
                return p
    # Fallback: sanitize course title
    safe = re.sub(r"[^a-zA-Z0-9_\w]+", "_", course_title, flags=re.UNICODE).strip("_")
    safe = safe[:80] or "Course_Unknown"
    return BASE_DIR / safe


def download_if_file(opener, url: str, docs_dir: Path, downloaded: list, skipped: list):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with opener.open(req, timeout=30) as resp:
            ctype = resp.headers.get("Content-Type", "").lower()
            cd = resp.headers.get("Content-Disposition", "")
            final_url = resp.geturl()

            if "text/html" in ctype:
                html = resp.read().decode("utf-8", errors="ignore")
                # Look for pluginfile.php inside resource view page
                pfiles = re.findall(r'https://tnu\.aum\.edu\.vn/pluginfile\.php/[^\s"\'<>]+', html)
                for pf in dict.fromkeys(pfiles):
                    download_if_file(opener, unescape(pf), docs_dir, downloaded, skipped)
                return

            # Extract filename from Content-Disposition or URL
            fname = ""
            m_star = re.search(r"filename\*=UTF-8''([^;\r\n]+)", cd, re.I)
            m_plain = re.search(r'filename="?([^";\r\n]+)"?', cd, re.I)
            if m_star:
                fname = m_star.group(1)
            elif m_plain:
                fname = m_plain.group(1)
            else:
                fname = urllib.parse.urlparse(final_url).path.split("/")[-1]

            fname = clean_filename(fname)
            ext = Path(fname).suffix.lower()
            if ext not in ALLOWED_EXTS:
                return

            docs_dir.mkdir(parents=True, exist_ok=True)
            dest = docs_dir / fname
            if dest.exists() and dest.stat().st_size > 1000:
                skipped.append(str(dest.relative_to(BASE_DIR)))
                return

            data = resp.read()
            if len(data) > 500:
                dest.write_bytes(data)
                downloaded.append(str(dest.relative_to(BASE_DIR)))
    except Exception:
        pass


def main():
    env = read_env()
    session_id = sys.argv[1].strip() if len(sys.argv) > 1 else env.get("TNU_MOODLE_SESSION", "")
    if not session_id:
        print(json.dumps({"ok": False, "error": "missing_session", "message": "Chưa có MoodleSession"}))
        sys.exit(1)

    save_env_key("TNU_MOODLE_SESSION", session_id)
    opener = make_opener(session_id)

    final_url, my_html = fetch_text(opener, "https://tnu.aum.edu.vn/my/")
    if "logins/index.php" in final_url or "login/index.php" in final_url or "logout.php" not in my_html:
        print(json.dumps({"ok": False, "error": "session_expired", "message": "MoodleSession đã hết hạn hoặc không hợp lệ"}))
        sys.exit(1)

    course_urls = sorted(set(re.findall(r"https://tnu\.aum\.edu\.vn/course/view\.php\?id=\d+", my_html)))
    downloaded = []
    skipped = []
    courses_info = []

    for curl in course_urls:
        _, c_html = fetch_text(opener, curl)
        m_t = re.search(r"<h1[^>]*>(.*?)</h1>", c_html, re.S)
        title = re.sub(r"<[^>]+>", "", unescape(m_t.group(1))).strip() if m_t else curl
        course_dir = find_or_make_course_dir(title)
        docs_dir = course_dir / "tailieu"
        courses_info.append({"title": title, "dir": course_dir.name})

        # Collect resource links, folder links, and direct pluginfile links
        res_links = set(re.findall(r'https://tnu\.aum\.edu\.vn/mod/resource/view\.php\?id=\d+', c_html))
        folder_links = set(re.findall(r'https://tnu\.aum\.edu\.vn/mod/folder/view\.php\?id=\d+', c_html))
        pf_links = set(re.findall(r'https://tnu\.aum\.edu\.vn/pluginfile\.php/[^\s"\'<>]+', c_html))

        for fl in folder_links:
            try:
                _, f_html = fetch_text(opener, fl)
                pf_links.update(re.findall(r'https://tnu\.aum\.edu\.vn/pluginfile\.php/[^\s"\'<>]+', f_html))
            except Exception:
                pass

        for u in list(res_links) + list(pf_links):
            download_if_file(opener, unescape(u), docs_dir, downloaded, skipped)

    if downloaded:
        try:
            subprocess.run(["node", str(BASE_DIR / "build_smart_index.js")], cwd=str(BASE_DIR), check=False, capture_output=True)
        except Exception:
            pass
        try:
            urllib.request.urlopen("http://127.0.0.1:8889/reload", timeout=5).read()
        except Exception:
            pass

    print(json.dumps({
        "ok": True,
        "courses_count": len(course_urls),
        "courses": courses_info,
        "downloaded_count": len(downloaded),
        "downloaded": downloaded,
        "existing_count": len(skipped),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
