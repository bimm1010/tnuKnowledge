---
tags: [eTNU, 06 - Cơ sở dữ liệu [11514]]
---

# BÃ i 8. AN TOÃN Dá»® LIá»U

AN TOÀN DỮ LIỆU
Cơ sở dữ liệu 1
BÀI 8

-- 1 of 31 --

1. Làm thế nào để người sử dụng được phép truy cập tới toàn bộ CSDL?
2. Làm thế nào để người sử dụng chỉ được đọc thuộc tính E#DEPT ,ENAME,
ADDRESS nhưng chỉ được sửa đổi giá trị ENAME và ADDRESS?
3. Làm thế nào để người sử dụng không được xóa dữ liệu trong quan hệ DEPT?
Nếu tất cả những người sử dụng CSDL đều có quyền truy nhập vào và thực
hiện sửa đổi, xóa các dữ liệu có trong CSDL thì dẫn đến dữ liệu có thể bị sai.
Do đó xuất hiện nhu cầu phải có công cụ để ngăn chặn việc đọc hay xóa dữ
liệu trong CSDL một cách bất hợp pháp từ người sử dụng.
E#DEPT EName Address D# Sal Year Evaluation
D# DName Mgr Allocation
Giả sử CSDL của một xí nghiệp sản xuất lương thực miền Bắc có CSDL như
sau:
EMP

Cơ sở dữ liệu 2
TÌNH HUỐNG DẪN NHẬP

-- 2 of 31 --

Cung cấp các kiến thức cơ bản về khung nhìn, ý nghĩa và cách xây dựng;
Cung cấp các kiến thức cơ bản về đặc quyền của người sử dụng như
ý nghĩa, các thao tác cơ bản thực hiện trên đó.
MỤC TIÊU
Cơ sở dữ liệu 3

-- 3 of 31 --

Khung nhìn là gì?	2
1 Giới thiệu an toàn dữ liệu;
Cơ sở dữ liệu 4
NỘI DUNG
Ủy quyền cho người dùng (user authorization).	3

-- 4 of 31 --

Cơ sở dữ liệu 5
1. GIỚI THIỆU

-- 5 of 31 --

• Thuât ngữ “an toàn” để nói đến sự bảo vệ dữ liệu trong cơ sở dữ liệu chống
lại sự truy nhập, sửa đổi hay phá hủy bất hợp pháp.
• Người sử dụng có thể được cấp một số quyền như sau:
➢ Quyền truy nhập:
▪ Quyền đọc dữ liệu;
▪ Quyền cập nhật dữ liệu;
▪ Quyền bổ sung dữ liệu;
▪ Quyền xóa dữ liệu.
➢ Quyền sửa đổi sơ đồ CSDL:
▪ Quyền tạo thêm quan hệ mới;
▪ Quyền thay đổi: thêm bớt thuộc tính;
▪ Quyền loại bỏ quan hệ.
Cơ sở dữ liệu 6
1. GIỚI THIỆU

-- 6 of 31 --

Cơ sở dữ liệu 7
2. KHUNG NHÌN

-- 7 of 31 --

• 2.1. Khái niệm;
• 2.2. Khai báo khung nhìn;
• 2.3. Truy vấn qua khung nhìn;
• 2.4. Đổi tên các thuộc tính;
• 2.5. Loại bỏ khung nhìn;
• 2.6. Khung nhìn khả cập nhật (updatable views).
Cơ sở dữ liệu 8
2. KHUNG NHÌN

-- 8 of 31 --

• Khung nhìn (VIEW): Là quan hệ ảo dựa trên tập kết quả của câu lệnh
SELECT;
• Một khung nhìn bao gồm các dòng các cột giống như TABLE thực sự;
• Đôi khi chúng ta có thể thay đổi khung VIEW và trình bày dữ liệu như thể dữ
liệu đều nằm trong cùng 1 bảng.
Cơ sở dữ liệu 9
2.1. KHÁI NIỆM

-- 9 of 31 --

• Dạng tổng quát:
CREATE VIEW view_name
AS
SELECT column_name(s)
FROM table_name
WHERE condition
• Ví dụ: Tạo VIEW với “title” và “year” và được làm bởi “Paramount” studio
Movie (title, year, length, inColor, studioName, producerC#)
CREATE VIEW ParamountMovie AS
SELECT title,year
FROM Movie
WHERE studioName = ‘Paramount’;
Cơ sở dữ liệu 10
2.2. KHAI BÁO KHUNG NHÌN

-- 10 of 31 --

1 view có thể được sử dụng trong một câu truy vấn hoặc một view khác. Bằng
cách sử dụng các phép toán đại số, ta có thể đưa ra chính xác dữ liệu chúng ta
muốn đưa ra cho người sử dụng
SELECT title
FROM ParamountMovie
WHERE year = ‘1979’;
Có cùng kết quả với
SELECT title
FROM Movie
WHERE studioName = ‘Paramount’ AND year = ‘1979’;
Cơ sở dữ liệu 11
2.3. TRUY VẤN QUA KHUNG NHÌN
View
Table

-- 11 of 31 --

Truy vấn với cả TABLE và VIEW
SELECT DISTINCT starName
FROM ParamountMovie, StarsIn
WHERE title = movieTitle AND year = movieYear;
Cơ sở dữ liệu 12
2.3. TRUY VẤN QUA KHUNG NHÌN
VÍ DỤ 1

-- 12 of 31 --

• Cho 2 bảng
Movie (title, year, length, inColor, studioName, producerC#) MovieExec (name,
address, cert#, netWorth)
• Tạo view
CREATE VIEW MovieProd AS SELECT title,
name FROM Movie, MovieExec
WHERE producerC# = cert#;
• Truy vấn với View
SELECT name
FROM MovieProd
WHERE title = ‘Gone With the Wind’;
• Có cùng kết quả với
SELECT name
FROM Movie, MovieExec
WHERE producerC# = cert# AND title = ‘The War Of the World’;
Cơ sở dữ liệu 13
2.3. TRUY VẤN QUA KHUNG NHÌN
VÍ DỤ 2

-- 13 of 31 --

Đổi tên thuộc tính:
CREATE VIEW MovieProd (movieTitle, prodName) AS SELECT
title, name
FROM Movie, MovieExec
WHERE producerC# = cert#;
Cơ sở dữ liệu 14
2.4. ĐỔI TÊN CÁC THUỘC TÍNH

-- 14 of 31 --

• Xóa khung nhìn: DROP VIEW ParamountMovie
• Xóa khung nhìn không ảnh hưởng đến các bộ nằm trong TABLE.
Cơ sở dữ liệu 15
2.5. LOẠI BỎ KHUNG NHÌN

-- 15 of 31 --

• Khi thay đổi VIEW, chúng ta thay đổi TABLE thông qua VIEW: VIEW khả cập
nhật.
• Quy tắc đối với VIEW khả cập nhật:
➢ Chọn các thuộc tính từ cùng một quan hệ R (có thể là 1 View khả cập nhật);
➢ Mệnh đề WHERE không có quan hệ R trong câu truy vấn con;
➢ Danh sách các thuộc tính trong mệnh đề SELECT cho phép thêm bộ mới
giống như với TABLE, các thuộc tính trống sẽ có giá trị NULL hoặc giá trị
mặc định.
Cơ sở dữ liệu 16
2.6. KHUNG NHÌN KHẢ CẬP NHẬT
(UPDATABLE VIEWS)

-- 16 of 31 --

• Thay đổi VIEW (INSERT)
INSERT INTO ParamountMovie VALUES (‘Star Trek’, 1979);//sai
• Ta cần thêm giá trị của trường studioName vì nếu không thì nó sẽ nhận giá trị
NULL
CREATE VIEW ParamountMovie AS SELECT
studioName, title, year FROM Movie
WHERE studioName = ‘Paramount’;
• Sau đó:
INSERT INTO ParamountMovie VALUES (‘Paramount’, ‘Star Trek’, 1979);
Title year length inColor studioName producer# ‘Star Trek’ 1979
0 NULL ‘Paramount’
Cơ sở dữ liệu 17
A. KHUNG NHÌN KHẢ CẬP NHẬT THÊM MỚI

-- 17 of 31 --

• Thay đổi VIEW (DELETE);
• Giả sử ta cần xóa tất cả các movie với từ “Trek” có trong tiêu đề từ VIEW khả
cập nhật ParamountMovie.
DELETE FROM ParamountMovie WHERE title LIKE
‘%Trek%’;
• Lệnh trên tương đương với lệnh dưới:
DELETE FROM Movie
WHERE title LIKE ‘%Trek%’ AND studioName = ‘Paramount’;
Cơ sở dữ liệu 18
B. KHUNG NHÌN KHẢ CẬP NHẬT XÓA

-- 18 of 31 --

• Thay đổi VIEW (UPDATE):
UPDATE ParamountMovie
SET year = 1979
WHERE title = ‘Star Trek the Movie’;
• Lệnh trên sẽ được thực hiện:
UPDATE Movie SET year = 1979
WHERE title = ‘Star Trek the Movie’AND studioName =‘Paramount’;
Cơ sở dữ liệu 19
C. KHUNG NHÌN KHẢ CẬP NHẬT THAY ĐỔI

-- 19 of 31 --

Cơ sở dữ liệu 20
3. ỦY QUYỀN CHO NGƯỜI DÙNG
(USER AUTHORIZATION)

-- 20 of 31 --

• 3.1. Quyền sử dụng (privileges);
• 3.2. Tạo và cấp quyền;
• 3.3. Thu hồi quyền;
• 3.4. Quá trình kiểm tra quyền.
Cơ sở dữ liệu 21
3. ỦY QUYỀN CHO NGƯỜI DÙNG
(USER AUTHORIZATION)

-- 21 of 31 --

• Các đối tượng được bảo vệ: Table (bảng), column (cột), view (khung nhìn), domain
(miền), character set (tập ký tự), collation, translation
• 6 loại quyền: SELECT, INSERT, DELETE, UPDATE, REFERENCES, USAGE.
➢REFERENCES là quyền tham chiếu đến quan hệ trong ràng buộc toàn vẹn.
➢USAGE: (quyền trên miền, một số loại thành phần) là quyền sử dụng thành phần
trong các khai báo:
domain, character, collation, translation.
➢INSERT, UPDATE and REFERENCES: Các quyền này đặt cho một thuộc tính.
Ví dụ: Insert into Studio(name)
select distinct studioName
from Movie
where studioName not in (select name from Studio);
• Quyền INSERT thực hiện trên cả bảng “Studio” và thuộc tính “Name” (Studio(name))
• Quyền SELECT thực hiện trên bảng Movie và Studio.
Cơ sở dữ liệu 22
3.1. QUYỀN SỬ DỤNG (PRIVILEGES)

-- 22 of 31 --

• Mọi thành phần trong SQL như lược đồ, module đều có sở hữu;
• Có 3 loại quyền sở hữu được thiết lập trong SQL:
➢ Khi lược đồ được tạo;
➢ Khi một phiên làm việc khởi đầu bởi lệnh CONNECT:
connect to Startfleet-sql-server AS conn1 user kirk
➢ Khi một module được tạo: authorization picard
• Trong SQL sử dụng lệnh GRANT cho một user cấp quyền cho user khác:
GRANT <privilege list> ON <database element> TO <user list> [WITH GRANT OPTION];
• <privilege list>(danh sách các thao tác): read, select, write, insert, update, delete, create,
run;
• <Database element>(đối tượng CSDL): Tên bảng, tên khung nhìn hay tên chương trình
ứng dụng nào đó;
• <user list>(danh sách người sử dụng): Tên 1 người sử dụng, một nhóm hay một danh
sách; ta có thể sử dụng từ khóa public, world cho mọi người sử dụng;
• <WITH GRAND OPTION>: Đảm bảo cho phép người sử dụng trong <user list> có thể
tiếp tục lan truyền các quyền vừa rồi cho những người sử dụng khác.
Cơ sở dữ liệu
23
3.2. TẠO VÀ CẤP QUYỀN

-- 23 of 31 --

Kirk
SELECT
on Movie
*
3.2. TẠO VÀ CẤP QUYỀN
Cơ sở dữ liệu 24
Janeway
SELECT
on Movie
**
Janeway
INSERT
on Movie
**
Janeway
SELECT
on Studio
**
Janeway
INSERT
on Studio
**
Kirk
SELECT
on Studio
*
Kirk
INSERT
on Studio
* Sisko
INSERT
(name)
on Studio*
Biểu đồ cấp quyền “*”: Lựa chọn quyền
“**”: Quyền sở hữu thành phầncơ sở dữ liệu
Sisko
SELECT
on Movie
Sisko
SELECT
on Studio
Sisko
INSERT
on Studio
Picard
INSERT
on Studio
*
Picard
SELECT
on Studio
*
Picard
SELECT
on Movie
*

-- 24 of 31 --

Ví dụ:
• Trong 2 bảng trong CSDL:
➢ Movie (title, year, length, inColor, studioName, producerC#);
➢ Studio (name, address, presC#).
• User “Janeway” is the owner:
➢ grant select, insert on Studio to kirk, picard with grant option;
➢ grant select on Movie to kirk, picard with grant option.
• “picard” grants to user “sisko”:
➢ grant select, insert on Studio to sisko;
➢ grant select on Movie to sisko.
• “kirk” grants to “sisko”:
➢ grant select, insert(name) on Studio to sisko;
➢ grant select on Movie to sisko.
Cơ sở dữ liệu 25
3.2. TẠO VÀ CẤP QUYỀN

-- 25 of 31 --

• Hủy bỏ quyền;
REVOKE <privilege list> ON <database element> FROM <user list>
[CASCADE | RESTRICT]
CASCADE, RESTRICT: Lệnh hủy không được thực thi nếu luật ràng buộc
trong thành phần trước thể hiện kết quả trong việc hủy bất kỳ quyền nào bởi
vì quyền bị hủy đã được chuyển sang người khác.
• Hủy OPTION trong quyền:
REVOKE GRANT OPTION FOR instead of REVOKE
➢ Quyền vẫn còn;
➢ Lựa chọn để cấp quyền cho người khác bị hủy bỏ.
Cơ sở dữ liệu 26
3.3. THU HỒI QUYỀN

-- 26 of 31 --

Ví dụ: 2 lệnh thu hồi quyền
• Revoke select, insert on Studio from picard cascade;
• Revoke select on Movie from picard cascade
Cơ sở dữ liệu
27
3.3. THU HỒI QUYỀN
Kirk
SELECT
on Movie
*
Janeway
SELECT
on Movie
**
Janeway
INSERT
on Movie
**
Janeway
SELECT
on Studio
**
Janeway
INSERT
on Studio
**
Kirk
SELECT
on Studio
*
Kirk
INSERT
on Studio
* Sisko
INSERT
(name)
on Studio*
Sisko
SELECT
on Movie
Sisko
SELECT
on Studio
Sisko
INSERT
on Studio

-- 27 of 31 --

Sau bước (2)
V
INSERT(A)
on R
Sau bước (3)
Bước Thực hiện bởi Thao tác
1 U Grant insert on R to V
2 U Grant insert (A) on R to V
3 U Revoke insert on R from V restrict
Cơ sở dữ liệu 28
3.3. THU HỒI QUYỀN
V
INSERT(A)
on R
U INSERT
on R
**
V INSERT
on R
U INSERT
on R
**

-- 28 of 31 --

U
p
**
V
p
*
W
p
U
p
**
V
p
Sau bước (2) Sau bước (3)
Bước Thực hiện bởi Thao tác
1 U grant p to V with grant option
2 V Grant p to W
3 U Revoke grant option for p from V
cascade
Cơ sở dữ liệu 29
3.3. THU HỒI QUYỀN

-- 29 of 31 --

• Bất kỳ thao tác SQL nào cũng gồm có 2 phần:
➢ Những thành phần nào trong CSDL sẽ bị thao tác trên tác động;
➢ Đối tượng gây ra tác động trên.
• Các quyền sẵn có đối với các đối tượng nhận được từ ID ủy quyền xác định
được gọi là ID ủy quyền hiện tại là:
➢ Là ID ủy quyền module nếu module đã có ID ủy quyền;
➢ Là ID ủy quyền phiên nếu không.
• Thao tác SQL được thực thi nếu ID ủy quyền hiện tại sở hữu tất các quyền để
có thể thực thi thao tác trên.
Cơ sở dữ liệu 30
3.4. QUÁ TRÌNH KIỂM TRA QUYỀN

-- 30 of 31 --

• Giới thiệu về an toàn dữ liệu;
• Khung nhìn trong SQL:
➢ Khai báo khung nhìn;
➢ Truy vấn qua khung nhìn;
➢ Khung nhìn khả cập nhật.
• Ủy quyền cho người dùng:
➢ Quyền sử dụng;
➢ Tạo, cấp và thu hồi quyền;
➢ Quá trình kiểm tra quyền.
Cơ sở dữ liệu 31
TÓM LƯỢC CUỐI BÀI

-- 31 of 31 --
