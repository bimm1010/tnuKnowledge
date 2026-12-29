---
tags: [eTNU, 06 - Cơ sở dữ liệu [11514]]
---

# BÃ i 6. NGÃN NGá»® TRUY Váº¤N  CÆ  Sá» Dá»® LIá»U SQL

NGÔN NGỮ TRUY VẤN
CƠ SỞ DỮ LIỆU SQL
1
BÀI 6
Cơ sở dữ liệu

-- 1 of 48 --

1. Ngôn ngữ SQL là gì?
2. Thao tác tìm kiếm trong cơ sở dữ liệu được viết như thế nào?
3. Câu lệnh SQL nào dùng để cập nhật hay xóa dữ liệu trong CSDL?
• Hệ Cơ sở dữ liệu bao gồm cơ sở dữ liệu và hệ quản trị cơ sở dữ liệu. Hiện
nay, các hệ quản trị cơ sở dữ liệu quan hệ được thương mại hóa đều cung
cấp giao diện cho ngôn ngữ bậc cao thuộc kiểu khai báo. Do đó người dùng
chỉ cần đặc tả những gì cần còn hệ thống sẽ làm việc và trả về kết quả theo
yêu cầu đó.
• Để hệ quản trị CSDL hiểu, ta cần phải đặc tả yêu cầu theo cấu trúc cú pháp
được quy định sẵn. Hiện nay SQL đang được xem là ngôn ngữ chuẩn của
các hệ cơ sở dữ liệu quan hệ. Do đó các đặc tả yêu cầu của người dùng
cũng phải được viết theo cấu trúc cú pháp quy định của ngôn ngữ SQL.

TÌNH HUỐNG DẪN NHẬP
Cơ sở dữ liệu
2

-- 2 of 48 --

Giới thiệu một số điểm riêng biệt của SQL dùng trong hệ quản trị
cơ sở dữ liệu SQL Server 2005.
MỤC TIÊU
Cơ sở dữ liệu 3
Trình bày cú pháp, ý nghĩa và ứng dụng của câu truy vấn SQL
trong vấn tin cơ sở dữ liệu.

-- 3 of 48 --

Giới thiệu ngôn ngữ truy vấn dữ liệu SQL;
Câu truy vấn đơn;
Câu truy vấn bội;
Câu truy vấn con;
Câu truy vấn đầy đủ;
Các thao tác thay đổi nội dung cơ sở dữ liệu;
2
1
4
3
5
6
7 T-Sql trong Microsoft SQL Server 2005.
NỘI DUNG
Cơ sở dữ liệu 4

-- 4 of 48 --

Cơ sở dữ liệu 5
1. GIỚI THIỆU NGÔN NGỮ TRUY VẤN SQL

-- 5 of 48 --

• SQL được xem là ngôn ngữ chuẩn của các hệ cơ sở dữ liệu quan hệ.
• Phiên bản gốc của SQL được gọi là SEQUEL (structured english query
language) được thiết kế và cài đặt năm 1970 ở IBM và đến 1978-1979 được
cải tiến và đổi tên thành SQL (structured query language).
• Phiên bản hiện hành của SQL theo chuẩn ANSI/ISO là chuẩn SQL-92.
• Ngôn ngữ SQL gồm nhiều phần: cho phép định nghĩa dữ liệu (DDL), cho phép
cập nhật và tìm kiếm dữ liệu (DML), cung cấp các khả năng khác như: Định
nghĩa khung nhìn (view), kiểm soát tính toàn vẹn dữ liệu, cấp phát quyền truy
cập, điều khiển các giao tác, thao tác dữ liệu nhúng.
• Phép toán cơ bản trong SQL là phép ánh xạ được mô tả về cú pháp như một
khối SELECT-FROM-WHERE.
1. GIỚI THIỆU NGÔN NGỮ TRUY VẤN SQL
Cơ sở dữ liệu 6

-- 6 of 48 --

SELECT[DISTINCT]<danh sách tên cột>|*|<biểu thức số học>
FROM<danh sách tên bảng>|<danh sách các view>
[WHERE <biểu thức điều kiện]
[GROUP BY<danh sách tên cột
[HAVING<biểu thức điều kiện>]]
[ORDER BY <danh sách tên cột]|<biểu thức>[ASC|DESC]
[UNION|INTERSECT|MINUS<câu truy vấn>]
Movie (title, year, length, inColor, studioName, producerC#)
StarsIn (movieTitle, movieYear, starName)
MovieStar (name, address, gender, birthdate)
MovieExec (name, address, cert#, netWorth)
Studio (name, address, presC#)
1. GIỚI THIỆU NGÔN NGỮ TRUY VẤN SQL
Cơ sở dữ liệu 7

-- 7 of 48 --

Cơ sở dữ liệu 8
2 CÂU TRUY VẤN ĐƠN

-- 8 of 48 --

2.1. Phép chiếu;
2.2. Phép chọn;
2.3. So sánh chuỗi và đối sánh mẫu;
2.4. Null và ý nghĩa của các thao tác;
2.5. Phép sắp xếp.
2 CÂU TRUY VẤN ĐƠN
Cơ sở dữ liệu 9

-- 9 of 48 --

• Nguyên tắc thực thi:
➢ Kiểm tra điều kiện cho từng bộ;
➢ Kết quả trả về là các bộ thỏa mãn điều kiện.
• Đưa ra tất cả danh sách các phim sản xuất bởi hãng “Disney” vào năm 1990:
select * from Movie
where studioName = ‘Disney’ and year = 1990;
Titlea Year Legth InColor StudioName ProducerC#
Pretty Woman 1990 119 True Disney true
2.1. PHÉP CHIẾU
Cơ sở dữ liệu 10

-- 10 of 48 --

• Đưa ra “titles” và “lengths” của các phim sản xuất bởi hãng “Disney” vào năm
1990.
Select title, length from Movie
where studioName=‘Disney’and year=1990;
• Đổi tên thuộc tính dùng mệnh đề AS:
Select title as name,length as duration from Movie
where studioName=‘Disney’and year=1990;
• Thêm một thuộc tính mới trong kết quả:
select title,length × 0.016667 AS length,‘hrs.’AS inHours
from Movie
where studioName=‘Disney’AND year=1990;
Title Length
Pretty Woman 119
Name Duration
Pretty Woman 119
Title Length inHours
Pretty Woman 1.98334 Hrs.
2.1. PHÉP CHIẾU
Cơ sở dữ liệu 11

-- 11 of 48 --

• Phép chọn sử dụng mệnh đề WHERE:
➢ Toán tử so sánh: =, <>, <, >, <= and >=;
➢ Phép tính số học: +, *,…;
➢ Toán tử logic: and, or, not;
• Đưa ra danh sách “titles” của các movie được làm sau 1970 và ở dạng phim
đen trắng:
select title from Movie
where year > 1970 and Not inColor
• Đưa ra danh sách “titles” của các movie được làm bởi “MGM” nhưng sau
năm 1970 hoặc ít hơn 90 phút:
select title
from Movie
where(year>1970 or length<90)and studioName=‘MGM’
2.2. PHÉP CHỌN
Cơ sở dữ liệu 12

-- 12 of 48 --

• Hai xâu được gọi là bằng nhau nếu chúng có chuỗi ký tự giống hệt nhau.
• Khi so sánh 2 xâu, áp dụng thứ tự từ điển:
➢ „fodder‟ < „foo‟;
➢ „bar‟ < „bargain‟.
• Mẫu đối sánh xâu:
➢ s LIKE p: s là xâu, p là xâu mẫu;
➢ %: Thay thế cho một xâu con;
➢ Gạch dưới (_): Thay thế cho một ký tự.
• Ví dụ 1: giả sử ta nhớ tên film là “Star …..”
➢ select title from Movie where title like ‘Star%’.
➢ select title from Movie where title like ‘%’’s%’: tìm các movie có title có ‘s.
➢ select title from Movie where title like‘x%%x%’escape‘x’: tìm các movie có
title bắt đầu và kết thúc là x.
2.3. SO SÁNH CHUỖI VÀ ĐỐI SÁNH MẪU
Cơ sở dữ liệu 13

-- 13 of 48 --

• Hai quy tắc:
➢ Khi thực hiện các phép toán số học trên giá trị Null với các các giá trị
khác (kể cả giá trị Null) như: Phép cộng (+), phép nhân(x) thì kết quả là
Null;
➢ Khi thực hiện các phép toán so sánh giá trị Null với các giá trị khác (kể
cả giá trị Null) thì kết quả là Unknown.
• Ví dụ: Cho x giá trị Null thì:
➢ Kết quả phép tính x+3 là Null;
➢ Kết quả phép tính x=3 là Unknown.
• Chú ý: Ta không được sử dụng chính xác giá trị Null:
➢ Null+3 là phép tính không được chấp nhận;
➢ Null=3 là phép tính không được chấp nhận.
2.4. NULL VÀ Ý NGHĨA CỦA CÁC THAO TÁC
Cơ sở dữ liệu 14

-- 14 of 48 --

• Khi có giá trị NULL, phép toán tập hợp sẽ có thêm giá trị thứ 3 là UNKNOWN;
• True:1, False:0, Unknown:1/2;
• X and Y=min(X,Y);
• X or Y =max(X,Y);
• Not X=1-X.
X Y X AND y X OR y NOT x
TRUE TRUE TRUE TRUE FALSE
TRUE UNKNOWN UNKNOWN TRUE FALSE
TRUE FALSE FALSE TRUE FALSE
UNKNOWN TRUE UNKNOWN TRUE UNKNOWN
UNKNOWN UNKNOWN UNKNOWN UNKNOWN UNKNOWN
UNKNOWN FALSE FALSE UNKNOWN UNKNOWN
FALSE TRUE FALSE TRUE TRUE
FALSE UNKNOWN FALSE UNKNOWN TRUE
FALSE FALSE FALSE FALSE TRUE
2.4. NULL VÀ Ý NGHĨA CỦA CÁC THAO TÁC
Cơ sở dữ liệu 15

-- 15 of 48 --

• Sử dụng ORDER BY <danh sách thuộc tính>
• Đưa ra danh sách movie theo độ dài (Phim ngắn nhất trước), trong các phim có
độ dài bằng nhau thì xếp theo thứ tự abc của title:
select * from Movie
where studioName = ‘Disney’ and year = 1990 order by length,
title asc
• ASC: Xếp theo thứ tự tăng dần (mặc định);
• DESC: Thứ tự giảm dần.
2.5. PHÉP SẮP XẾP
Cơ sở dữ liệu 16

-- 16 of 48 --

Cơ sở dữ liệu 17
3. CÂU TRUY VẤN BỘI

-- 17 of 48 --

Cơ sở dữ liệu 18
3. CÂU TRUY VẤN BỘI
• 3.1. Tích và kết nối;
• 3.2. Các phép tập hợp;
• 3.3. Biến bộ (tuple variable).

-- 18 of 48 --

• Đưa ra danh sách names của các producer của “Star Wars”:
select name
from Movie, MovieExec
where title = ‘Star Wars’ and producerC# = cert#;
• Đưa ra danh sách “movie star name” và “movie executive name” có cùng
address:
select MovieStar.name, MovieExec.name from
MovieStar, MovieExec
where MovieStar.address = MovieExec.address// tránh nhập nhằng
MovieStar.name MovieExec.name
Jane Fonda Ted Tuner
3.1. TÍCH VÀ KẾT NỐI
Cơ sở dữ liệu 19

-- 19 of 48 --

• Phép hợp: Danh sách tất cả các “titles” và “years” của các “movies” xuất hiện
trong cả quan hệ Movie và quan hệ StarsIn:
(select title, year from Movie) union
(select movieTitile as title, movieYear as year from StarsIn)
• Phép giao: Danh sách tất cả các “names” và “addresses” của các “female
movie stars” cũng là “movie executives” có “networth” lớn hơn $10 000 000.
(select name, address from MovieStar where gender = ‘F’)
Intersect
(select name, address from MovieExec where netWorth > 10000000)
• Phép trừ: Danh sách tất cả các “names” và “addresses” của các “female
movie stars” nhưng không là “movie executives”:
(select name, address from MovieStar) except
(select name, address from MovieExec)
3.2. CÁC PHÉP TẬP HỢP
Cơ sở dữ liệu 20

-- 20 of 48 --

Phép đổi tên cho bảng
Đưa ra danh sách 2 “star name” có cùng địa chỉ:
select Star1.name, Star2.name
from MovieStar AS Star1, MovieStar AS Star2
where Star1.address = Star2.address AND Star1.name < Star2.name
Star1.name Star2.name
Alec Baldwin Kim Basinger
Kim Basinger Alec Baldwin
3.3. BIẾN BỘ (TUPLE-VARIABLE)
Cơ sở dữ liệu 21

-- 21 of 48 --

Cơ sở dữ liệu 22
4. CÂU TRUY VẤN CON

-- 22 of 48 --

4.1. Câu truy vấn con trong mệnh đề Where;
4.2. Câu truy vấn con trong mệnh đề From.
4. CÂU TRUY VẤN CON
Cơ sở dữ liệu 23

-- 23 of 48 --

Sử dụng mệnh đề WHERE
Đưa ra danh sách “producer name” của “star wars”:
select name
from Movie, MovieExec
where title = ‘Star Wars’ AND producerC# = cert#;
Hoặc:
select name from MovieExec
where cert# = (select producerC# from Movie
where title = ‘Star Wars’); // must produce scalar values
4.1. CÂU TRUY VẤN CON TRONG MỆNH ĐỀ WHERE
Cơ sở dữ liệu 24

-- 24 of 48 --

Các điều kiện liên quan đến quan hệ:
• EXISTS R: Là đúng nếu R không rỗng;
• S IN R: Là đúng nếu s bằng 1 trong các giá trị trong R;
• S > ALL R: Là đúng nếu s lớn hơn tất cả các giá trị trong R;
• S <> ALL R: Là bằng với S NOT IN R;
• S>ANY R: Là đúng nếu s lớn hơn ít nhất 1 trong các giá trị trong R;
• EXISTS, IN, ALL, ANY đều có thể kết hợp với NOT.
4.1. CÂU TRUY VẤN CON TRONG MỆNH ĐỀ WHERE
Cơ sở dữ liệu 25

-- 25 of 48 --

Câu truy vấn con trong mệnh đề From
Ví dụ:
Select Title, Year, ProducerC#
from Movie, (Select Networth from MovieExec) where
MovieExec.cert#=producerC#
4.2. CÂU TRUY VẤN CON TRONG MỆNH ĐỀ FROM
Cơ sở dữ liệu 26

-- 26 of 48 --

Cơ sở dữ liệu 27
5. CÂU TRUY VẤN ĐẦY ĐỦ

-- 27 of 48 --

• 5.1. Loại bỏ sự trùng lặp;
• 5.2. Sự trùng lặp trong các phép tập hợp;
• 5.3.Các phép tổng hợp;
• 5.4. Phép gộp nhóm;
• 5.5. Phép nối tự nhiên và nối ngoài.
5. CÂU TRUY VẤN ĐẦY ĐỦ
Cơ sở dữ liệu 28

-- 28 of 48 --

• Sử dụng từ khóa DISTINCT để loại trừ;
• Đưa ra danh sách “producer names” của “Harrison Ford‟s movies”
không sử dụng câu truy vấn con:
select distinct name
from MovieExec, Movie, StarsIn where cert#
= producerC# AND title = movieTitle AND
year = movieYear AND
starName = ‘Harrison Ford’
5.1. LOẠI BỎ SỰ TRÙNG LẶP
Cơ sở dữ liệu 29

-- 29 of 48 --

• Sử dụng từ khóa ALL:
UNION ALL INTERSECT ALL
EXCEPT ALL
• Đưa ra danh sách “titles” và “years” của các movies (kể cả trùng lặp) xuất hiện
trong cả quan hệ Movie và quan hệ StarIN:
(select title, year from Movie) union all (select
movieTitile as title, movieYear as year from StarsIn)
5.2. SỰ TRÙNG LẶP TRONG CÁC PHÉP TẬP HỢP
Cơ sở dữ liệu 30

-- 30 of 48 --

• Toán tử tổng hợp trong SQL
➢ SUM: Tính tổng;
➢ AVG: Tính trung bình;
➢ MIN: Giá trị nhỏ nhất;
➢ MAX: Giá trị lớn nhất;
➢ COUNT: Đếm.
• Tìm giá trị trung bình của “net worth” của tất cả các “movie executive”
select AVG(netWorth) from MovieExec
• Tính số “producer name”:
select count (name) from MovieExec
5.3. CÁC PHÉP TỔNG HỢP
Cơ sở dữ liệu 31

-- 31 of 48 --

• Sử dụng mệnh đề GROUP BY
➢ Hàm tổng hợp được áp dụng cho từng nhóm một cách độc lập;
➢ Thuộc tính được gộp nhóm nên xuất hiện trong mệnh đề SELECT.
• Tính tổng chiều dài của tất cả các movies của mỗi studio:
select studioName, sum(length)
from Movie
group by studioName;
• Đưa ra danh sách “producer name” và tổng độ dài mà họ đã làm:
select name, sum(length)
from MovieExec, Movie
where producerC# = cert#
group by name
5.4. PHÉP GỘP NHÓM
Cơ sở dữ liệu 32

-- 32 of 48 --

• Sử dụng mệnh đề HAVING: Để đưa ra nhóm thỏa mãn một điều kiện nào đó.
• Đưa ra danh sách “producer name” mà có bộ phim trước 1930 và đưa ra tổng
độ dài các phim đó:
select name, sum(length)
from MovieExec, Movie
where producerC# = cert#
group by name
having min(year) < 1930
• Quy tắc thực thi:
➢ Mệnh đề WHERE được thực hiện trước với bộ trong Select;
➢ Mệnh đề HAVING được áp dụng cho các hàm nhóm lựa chọn.
5.4. PHÉP GỘP NHÓM
Cơ sở dữ liệu 33

-- 33 of 48 --

• Các loại kết nối:
➢ CROSS JOIN: Tích Descartes
Movie cross join StarsIn
➢ JOIN ON: Kết nối có điều kiện:
Movie join StarsIn on title = MovieTitle and year = movieYear
➢ NATURAL JOIN: Kết nối tự nhiên:
MovieStar natural join MovieExec
• Mệnh đề JOIN có thể xuất hiện trong FROM:
select title, year, length, inColor, studioName, producerC#, starName from
Movie join StarsIn on title = movieTitle and year = movieYear
5.5. PHÉP NỐI TỰ NHIÊN VÀ NỐI NGOÀI
Cơ sở dữ liệu 34

-- 34 of 48 --

Các phép kết nối ngoài:
• natural full outer join: Kết nối tự nhiên ngoài đầy đủ;
• natural left outer join: Kết nối tự nhiên ngoài trái;
MovieStar natural left outer join MovieExec
• natural right outer join: kết nối tự nhiên ngoài phải
MovieStar natural right outer join MovieExec
• full outer join: Kết nối ngoài đầy đủ:
Movie full outer join StarsIn on title = movieTitle and year = movieYear
• left outer join: Kết nối ngoài trái:
Movie left outer join StarsIn on title = movieTitle and year = movieYear
• right outer join: Kết nối ngoài phải:
Movie right outer join StarsIn on title = movieTitle and year = movieYear
5.5. PHÉP NỐI TỰ NHIÊN VÀ NỐI NGOÀI
Cơ sở dữ liệu 35

-- 35 of 48 --

MovieStar natural full outer join MovieExec
Name Address Gender Birthdate Cert# NetWorth
Mary Tyler Moore Maple St. „F‟ 9/9/99 12345 $100...
Tom Hanks Cheny Ln. „M‟ 8/8/88 NULL NULL
George Lucas Oak Rd. NULL NULL 23456 $200...
5.5. PHÉP NỐI TỰ NHIÊN VÀ NỐI NGOÀI
Cơ sở dữ liệu 36

-- 36 of 48 --

Cơ sở dữ liệu 37
6. CÁC THAO TÁC THAY ĐỔI NỘI DUNG
CƠ SỞ DỮ LIỆU

-- 37 of 48 --

• 6.1. Phép chèn;
• 6.2. Phép xóa;
• 6.3. Phép cập nhật.
6. CÁC THAO TÁC THAY ĐỔI NỘI DUNG
CƠ SỞ DỮ LIỆU
Cơ sở dữ liệu 38

-- 38 of 48 --

• Cấu trúc:
INSERT INTO R(A1,…,An) VALUES (V1,…,Vn)
• Thuộc tính không được đưa vào sẽ có giá trị mặc định (ví dụ NULL)
• Thêm Sydney Greenstreet vào danh sách các stars của The Maltes Falcon
insert into StarsIn (movieTitle, movieYear, starName)
values (‘The Maltese Falcon’, 1942, ‘Sydney Greenstreet’)
6.1. PHÉP CHÈN
Cơ sở dữ liệu 39

-- 39 of 48 --

• Cấu trúc:
DELETE FROM R WHERE <condition>
• Xóa từ bảng “Studio”, bộ Sydney Greenstreet là star trong “The Maltese
Falcon”:
delete from StarsIn
where movieTitle = ‘The Maltese Falcon’ and movieYear = 1942
and starName = ‘Sydney Greenstreet’
6.2. PHÉP XÓA
Cơ sở dữ liệu 40

-- 40 of 48 --

• Cấu trúc:
UPDATE R SET <new-value assignments>
WHERE <condition>;
• Thay đổi quan hệ MovieExec bằng cách thêm xâu “Pres.” vào trước mỗi movie
executive làm chủ của studio.
update MovieExec
set name = ‘Pres. ’ || name
where cert# in (select presC# from Studio);
6.3. PHÉP CẬP NHẬT
Cơ sở dữ liệu 41

-- 41 of 48 --

Cơ sở dữ liệu 42
7. T-SQL TRONG MICROSOFT SQL SERVER 2005

-- 42 of 48 --

• Transact-SQL là ngôn ngữ SQL mở rộng dựa trên SQL chuẩn của ISO
(International Organization for Standardization) và ANSI (American National
Standards Institute) được sử dụng trong SQL Server khác với P-SQL
(Procedural-SQL) dùng trong Oracle.
• 3 nhóm:
➢ Phát biểu T-SQL dạng định nghĩa dữ liệu;
➢ Phát biểu T-SQL điều khiển dữ liệu;
➢ Phát biểu T-SQL cơ bản dạng xử lý dữ liệu.
7. T-SQL TRONG MICROSOFT SQL SERVER 2005
Cơ sở dữ liệu 43

-- 43 of 48 --

Phát biểu T-SQL dạng định nghĩa dữ liệu: Ðây là những lệnh dùng để
quản lý các thuộc tính của một database như định nghĩa các hàng hoặc cột
của một table, hay vị trí data file của một database…thường có dạng:
Create object_Name
Alter object_Name
Drop object_Name
Trong đó object_Name có thể là một table, view, stored procedure, indexes.
7. T-SQL TRONG MICROSOFT SQL SERVER 2005
Cơ sở dữ liệu 44

-- 44 of 48 --

Ví dụ:
CREATE TABLE Importers(
CompanyID int NOT NULL,
CompanyName varchar(40) NOT NULL,
Contact varchar(40) NOT NULL )
ALTER TABLE Importers ADD ContactTitle varchar(20)
NULL DROP TABLE Importers
7. T-SQL TRONG MICROSOFT SQL SERVER 2005
Cơ sở dữ liệu 45

-- 45 of 48 --

• Data Control Language (DCL): Ðây là những lệnh quản lý các quyền truy cập
lên từng object (table, view, stored procedure…).
Grant Revoke Deny
7. T-SQL TRONG MICROSOFT SQL SERVER 2005
Cơ sở dữ liệu 46
• Ví dụ:
Lệnh sau sẽ cho phép user trong Public Role được quyền Select đối với
table Customer trong database Northwind
GRANT SELECT
ON Customers TO PUBLIC

-- 46 of 48 --

• Data Manipulation Language (DML): Ðây là những lệnh phổ biến dùng để xử lý data
như Select, Update, Insert, Delete
SELECT CustomerID, CompanyName, ContactName
FROM Customers
WHERE (CustomerID = 'alfki' OR CustomerID = 'anatr')
ORDER BY ContactName
INSERT INTO Territories VALUES (98101, 'Seattle', 2)
UPDATE Territories
SET TerritoryDescription = 'Downtown Seattle'
WHERE TerritoryID = 98101
Delete USE Northwind
DELETE FROM Territories WHERE TerritoryID = 98101
• Chú ý: Trong lệnh Delete bạn có thể có chữ From hay không đều được.
7. T-SQL TRONG MICROSOFT SQL SERVER 2005
Cơ sở dữ liệu 47

-- 47 of 48 --

• Giới thiệu về SQL;
• Câu truy vấn đơn;
• Câu truy vấn bội;
• Câu truy vấn con;
• Câu truy vấn đầy đủ;
• Các thao tác thay đổi nội dung CSDL;
• T-SQL trong Microsoft SQL Server 2005.
TÓM LƯỢC CUỐI BÀI
Cơ sở dữ liệu 48

-- 48 of 48 --
