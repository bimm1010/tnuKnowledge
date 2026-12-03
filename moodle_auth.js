/**
 * Quản lý & Tự động gia hạn wstoken cho Moodle eTNU (tnu.aum.edu.vn)
 * Đọc cấu hình bảo mật từ file .env (nằm trong .gitignore, không đẩy lên Git)
 */
const fs = require('fs');
const path = require('path');
const https = require('https');

const baseDir = __dirname;
const envPath = path.join(baseDir, '.env');

let cachedToken = '';
let lastVerifiedAt = 0;
const VERIFY_TTL_MS = 30 * 60 * 1000; // Kiểm tra lại sau mỗi 30 phút

function readEnvMap() {
  const map = {};
  if (fs.existsSync(envPath)) {
    const lines = fs.readFileSync(envPath, 'utf8').split(/\r?\n/);
    for (const line of lines) {
      const trimmed = line.trim();
      if (!trimmed || trimmed.startsWith('#')) continue;
      const idx = trimmed.indexOf('=');
      if (idx > 0) {
        map[trimmed.slice(0, idx).trim()] = trimmed.slice(idx + 1).trim();
      }
    }
  }
  return map;
}

function saveEnvKey(key, value) {
  let content = fs.existsSync(envPath) ? fs.readFileSync(envPath, 'utf8') : '';
  const regex = new RegExp(`^${key}=.*$`, 'm');
  if (regex.test(content)) {
    content = content.replace(regex, `${key}=${value}`);
  } else {
    if (content && !content.endsWith('\n')) content += '\n';
    content += `${key}=${value}\n`;
  }
  fs.writeFileSync(envPath, content, { encoding: 'utf8', mode: 0o600 });
}

function httpsPostForm(url, paramsObj) {
  const body = new URLSearchParams(paramsObj).toString();
  return new Promise((resolve, reject) => {
    const req = https.request(url, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/x-www-form-urlencoded',
        'Content-Length': Buffer.byteLength(body)
      },
      timeout: 15000
    }, (res) => {
      let data = '';
      res.on('data', chunk => data += chunk);
      res.on('end', () => {
        try {
          resolve(JSON.parse(data));
        } catch (e) {
          reject(new Error(`Invalid JSON from Moodle: ${data.slice(0, 120)}`));
        }
      });
    });
    req.on('error', reject);
    req.on('timeout', () => { req.destroy(new Error('Request timeout')); });
    req.write(body);
    req.end();
  });
}

async function verifyToken(token) {
  if (!token) return { valid: false, reason: 'empty_token' };
  try {
    const res = await httpsPostForm('https://tnu.aum.edu.vn/webservice/rest/server.php?moodlewsrestformat=json', {
      wstoken: token,
      wsfunction: 'core_webservice_get_site_info'
    });
    if (res && res.userid) {
      return { valid: true, userid: String(res.userid), username: res.username, fullname: res.fullname };
    }
    return { valid: false, reason: res ? (res.errorcode || res.exception || 'unknown') : 'null_response', message: res && res.message };
  } catch (err) {
    return { valid: false, reason: 'network_error', message: err.message };
  }
}

async function loginForNewToken(username, password) {
  if (!username || !password) {
    return { ok: false, error: 'missing_credentials', message: 'Chưa cấu hình TNU_USERNAME / TNU_PASSWORD trong .env' };
  }
  try {
    const res = await httpsPostForm('https://tnu.aum.edu.vn/login/token.php', {
      username,
      password,
      service: 'moodle_mobile_app'
    });
    if (res && res.token) {
      saveEnvKey('TNU_WSTOKEN', res.token);
      cachedToken = res.token;
      lastVerifiedAt = Date.now();
      return { ok: true, wstoken: res.token };
    }
    return { ok: false, error: res ? (res.errorcode || 'login_failed') : 'empty', message: res && res.error };
  } catch (err) {
    return { ok: false, error: 'network_error', message: err.message };
  }
}

async function getValidMoodleAuth(forceRefresh = false) {
  const env = readEnvMap();
  const userid = process.env.TNU_USERID || env.TNU_USERID || '25451';
  let token = cachedToken || process.env.TNU_WSTOKEN || env.TNU_WSTOKEN || '0dbcb4e17f9b914e0118f6d5ef55ae54';

  if (!forceRefresh && cachedToken && (Date.now() - lastVerifiedAt < VERIFY_TTL_MS)) {
    return { valid: true, wstoken: cachedToken, userid };
  }

  if (!forceRefresh && token) {
    const check = await verifyToken(token);
    if (check.valid) {
      cachedToken = token;
      lastVerifiedAt = Date.now();
      if (check.userid) saveEnvKey('TNU_USERID', check.userid);
      return { valid: true, wstoken: token, userid: check.userid || userid, username: check.username, fullname: check.fullname };
    }
    // Nếu lỗi mạng tạm thời, không xóa token cũ
    if (check.reason === 'network_error') {
      return { valid: false, wstoken: token, userid, error: check.reason, message: check.message };
    }
  }

  // Token hết hạn hoặc yêu cầu làm mới -> thử tự động đăng nhập lấy token mới
  const username = process.env.TNU_USERNAME || env.TNU_USERNAME || '';
  const password = process.env.TNU_PASSWORD || env.TNU_PASSWORD || '';
  const refreshed = await loginForNewToken(username, password);
  if (refreshed.ok) {
    const check2 = await verifyToken(refreshed.wstoken);
    const finalUid = (check2 && check2.userid) ? check2.userid : userid;
    if (check2 && check2.userid) saveEnvKey('TNU_USERID', finalUid);
    return { valid: true, wstoken: refreshed.wstoken, userid: finalUid, refreshed: true };
  }

  return {
    valid: false,
    wstoken: token,
    userid,
    error: refreshed.error || 'invalidtoken',
    message: refreshed.message || 'Token hết hạn và chưa có thông tin đăng nhập hợp lệ để tự gia hạn'
  };
}

module.exports = { getValidMoodleAuth, verifyToken, loginForNewToken, saveEnvKey, readEnvMap };
