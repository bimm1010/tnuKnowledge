---
tags: [eTNU, 06 - Cơ sở dữ liệu [11514]]
---

# BÃ i 2. MÃ HÃNH Dá»® LIá»U QUAN Há» 

MÔ HÌNH DỮ LIỆU QUAN HỆ
Cơ sở dữ liệu 1
BÀI 2

-- 1 of 34 --

Real
world
Từ những năm 1980, các hệ CSDL dựa trên mô hình quan hệ được sử dụng
rộng rãi bởi tính đơn giản và các cơ sở toán học của nó.
Ngày nay, mô hình dữ liệu quan hệ là một trong những mô hình dữ liệu được
dùng phổ biến nhất trong các hệ quản trị cơ sở dữ liệu hiện nay.
1.Vậy mô hình cơ sở dữ liệu quan hệ là gì?
2.Mô hình dữ liệu quan hệ đươc thể hiện trong hệ quản trị dữ liệu SQL
như thế nào?
3.Có những thao tác gì trên mô hình dữ liệu quan hệ?

Cơ sở dữ liệu 2
Conceptual Model (ER) Logical Model
Data model
Independent of DBMS DBMS Independent
TÌNH HUỐNG DẪN NHẬP

-- 2 of 34 --

Mô tả các khái niệm cơ bản và các thành phần của mô hình dữ liệu quan hệ;
Giới thiệu lược đồ quan hệ với SQL;
Cung cấp các thao tác cơ bản trong đại số quan hệ.
Cơ sở dữ liệu 3
MỤC TIÊU

-- 3 of 34 --

Các khái niệm cơ bản trong mô hình dữ liệu quan hệ.
Định nghĩa lược đồ quan hệ với SQL.
Đại số quan hệ.
2
1
3
Cơ sở dữ liệu 4
NỘI DUNG

-- 4 of 34 --

Cơ sở dữ liệu 5
1. CÁC KHÁI NIỆM CƠ BẢN

-- 5 of 34 --

• 1.1. Tích Đề - các.
• 1.2. Quan hệ và lược đồ quan hệ.
• 1.3. Khóa của một quan hệ.
• 1.4. Biểu diễn quan hệ.
Cơ sở dữ liệu 6
1. CÁC KHÁI NIỆM CƠ BẢN

-- 6 of 34 --

Miền (Domain): Là một tập các giá trị. Ví dụ:
➢Tập các số nguyên là một miền;
➢Tập các xâu kí tự tạo thành tên người trong tiếng Anh có độ dài không
quá 30 ký tự là một miền.
• Tích Đề-Các: Gọi D1, D2,…., Dn là các miền. Tích Đề-Các của n miền này
ký hiệu là D1 x D2 x….x Dn là tập tất cả n-bộ (n-tuples) (v1, v2,…, vn) sao cho
vi thuộc Di với i=1,…,n
Ví dụ: n=2, D1={0,1}, D2={a,b,c}. Khi đó D1 x D2={(0,a), (0,b), (0,c), (1,a),
(1,b), (1,c)}.
Cơ sở dữ liệu 7
1.1. TÍCH ĐỀ-CÁC

-- 7 of 34 --

Quan hệ: Một quan hệ trên một tập các thuộc tính là một tập con của tích
Descartes của một hay nhiều miền. Cho một quan hệ r xác định trên tập thuộc
tính Ω={A1, A2,….,An}. Khi đó r là tập con tích Descartes Dom(A1) x ….x
Dom(An) trong đó Dom(Ai) là miền của thuộc tính A.
• Lược đồ quan hệ: Một lược đồ quan hệ R là một cặp có thứ tự
R=<Ω,F>trong đó Ω là tập hữu hạn các thuộc tính của quan hệ, F là tập các
điều kiện giữa các thuộc tính (F còn gọi là tập các ràng buộc toàn vẹn). Một
ràng buộc trên tập các thuộc tính là một tính chất trên tập tất cả các quan hệ
xác định trên tập thuộc tính này:
➢Một lược đồ quan hệ được sử dụng để mô tả về cấu trúc và các ràng
buộc toàn vẹn của một quan hệ;
➢Với một lược đồ quan hệ R, theo thời gian, nhiều quan hệ có cấu trúc và
ràng buộc toàn vẹn được mô tả bởi lược đồ này. Mỗi quan hệ như vậy
được gọi là một thể hiện của lược đồ R.
Cơ sở dữ liệu 8
1.2. QUAN HỆ VÀ LƯỢC ĐỒ QUAN HỆ

-- 8 of 34 --

* Siêu khóa: Của một lược đồ quan hệ R là một tập hợp gồm một hay nhiều
thuộc tính của lược đồ R có tính chất xác định duy nhất một bộ trong mỗi thể
hiện của R.
• Khóa: Của một lược đồ quan hệ là một siêu khóa của lược đồ này sao cho
mọi tập con thực sự của nó không là siêu khóa.
• Một lược đồ quan hệ có thể có nhiều hơn một khóa, khi đó mỗi khóa được
gọi là một khóa dự tuyển.
Cơ sở dữ liệu 9
• Thông thường có một khóa dự tuyển được chỉ định làm khóa chính. Ví dụ:
Quan hệ Sinhvien(Masv, Hoten, Makhoa, Ngaysinh, Diachi).
Tập chỉ một thuộc tính {Masv} là khóa vì không thể có hai sinh viên khác
nhau có cùng mã số sinh viên.
1.3. KHÓA CỦA MỘT QUAN HỆ

-- 9 of 34 --

Khóa ngoài: Của một lược đồ quan hệ là một tập hợp gồm một hay nhiều
thuộc tính là khóa của một lược đồ quan hệ khác.
Ví dụ:
• Sinhvien(MaSV, TenSV, QueQuan, Tuoi, MaLop);
• Lop(MaLop, TenLop, Gvchunhiem);
• Khóa ngoài: MaLop vì MaLop là khóa của lược đồ quan hệ Lop.
Cơ sở dữ liệu 10
3. KHÓA MỘT QUAN HỆ

-- 10 of 34 --

1
• Trong lý thuyết mô hình dữ liệu quan hệ:
➢ Một quan hệ chỉ một bảng;
➢ Thuộc tính để chỉ tên của mỗi cột;
➢ Miền để chỉ kiểu dữ liệu của một cột;
➢ Bộ để chỉ một hàng trong bảng;
➢ Số các bộ của một quan hệ được gọi là lực lượng quan hệ và số các thành phần được
gọi là bậc của quan hệ.
• Khi nói đến 1 lược đồ quan hệ trong đó chỉ tập trung vào khía cạnh mô tả cấu trúc của một
quan hệ mà không quan tâm đến các ràng buộc thì ta kí hiệu:
R(A1,….,An) với R là tên quan hệ, A1,…,An là danh sách tên các thuộc tính.
• Ví dụ: Cho quan hệ NhanVien như sau
Kí hiệu là: NhanVien(HoNV,Tenlot,TenNV,MaNV,NgSinh,Dchi,Phai,Luong,MaNQL,Phong)
Cơ sở dữ liệu
11
1.4. BIỂU DIỄN QUAN HỆ

-- 11 of 34 --

Tính chất đặc trưng của 1 quan hệ:
• Một quan hệ có 1 tên phân biệt với tên các quan hệ khác;
• Mỗi ô trong bảng (quan hệ) chứa 1 giá trị nguyên tố;
• Mỗi thuộc tính trong quan hệ có một tên phân biệt;
• Các giá trị của một thuộc tính thuộc cùng 1 miền;
• Thứ tự các thuộc tính là không quan trọng;
• Các bộ trong quan hệ là phân biệt, nghĩa là không có 2 hai bộ giống hệt
nhau trong 1 quan hệ;
• Thứ tự các bộ không quan trọng về mặt lý thuyết.
Cơ sở dữ liệu 12
1.4. BIỂU DIỄN QUAN HỆ

-- 12 of 34 --

Cơ sở dữ liệu 13
2. ĐỊNH NGHĨA LƯỢC ĐỒ QUAN HỆ VỚI SQL

-- 13 of 34 --

• 2.1.Khái niệm miền giá trị và kiểu dữ liệu.
• 2.2.Create Database.
• 2.3.Create Table.
Cơ sở dữ liệu 14
2. ĐỊNH NGHĨA LƯỢC ĐỒ QUAN HỆ VỚI SQL

-- 14 of 34 --

• SQL-92 chuẩn hỗ trợ nhiều kiểu miền được cài sẵn:
➢Char (n): xâu ký tự độ dài cố định, độ dài n được xác định bởi người dùng;
➢VarChar(n):
➢Int: số nguyên;
➢SmallInt;
➢Numeric (p,d);
➢Real, Double precision;
➢Float (n);
➢Date;
➢Time.
• Giá trị Null là phần tử của mọi miền, tuy nhiên với một số thuộc tính việc sử
dụng giá trị null không thích hợp. Khóa chính của một lược đồ quan hệ không
cho phép nhận giá trị null.
Cơ sở dữ liệu 15
2.1. KHÁI NIỆM MIỀN GIÁ TRỊ VÀ KIỂU DỮ LIỆU

-- 15 of 34 --

• Để tạo 1 CSDL trong SQL, ta sử dụng cú pháp:
CREATE DATABASE database_name
• Ví dụ: Để tạo CSDL “SinhVien”, ta dùng câu lệnh:
Create database SinhVien
Cơ sở dữ liệu 16
2.2. CREATE DATABASE

-- 16 of 34 --

• Dạng đơn giản nhất của câu lệnh tạo bảng có cú pháp:
CREATE TABLE <tên bảng> (
<tên cột 1><kiểu dữ liệu 1> (<kích thước 1>),
<tên cột 2><kiểu dữ liệu 2> (<kích thước 2>),
…………………..
<tên cột n><kiểu dữ liệu n> (<kích thước n>),
);
• Ví dụ: Để tạo bảng nhan_vien có thể sử dụng câu lệnh sau:
Create table nhan_vien (
manv Number(2), ho_ten
Varchar(25), gioi_tinh Varchar(3)
);
Cơ sở dữ liệu 17
2.3. CREATE TABLE

-- 17 of 34 --

Cơ sở dữ liệu 18
3. ĐẠI SỐ QUAN HỆ

-- 18 of 34 --

• 3.1.Giới thiệu.
• 3.2.Các thao tác cơ bản.
• 3.3.Các thao tác mở rộng.
Cơ sở dữ liệu 19
3. ĐẠI SỐ QUAN HỆ

-- 19 of 34 --

• Ngôn ngữ đại số quan hệ là cơ sở quan trọng của ngôn ngữ bậc cao, sử
dụng để thao tác trên các quan hệ.
• Với dữ liệu được lưu trữ là những quan hệ nào đó, có thể sử dụng các
phép toán của đại số quan hệ để tạo ra quan hệ mới, quan hệ mới này là
thông tin trả ra theo yêu cầu người sử dụng;
• Các phép toán của đại số quan hệ thường được chia thành 2 nhóm.
➢Nhóm thứ nhất gồm các phép toán tập hợp (phép hợp, phép giao, phép trừ
và tích Descartes).
➢Nhóm thứ hai gồm phép toán đặc biệt trên quan hệ (phép chọn, phép
chiếu, phép kết nối, phép chia).
Cơ sở dữ liệu 20
3.1. GIỚI THIỆU

-- 20 of 34 --

Các phép toán tập hợp: Phép hợp (Union), phép giao (Intersection), phép trừ
(Difference):
• Yêu cầu: Hai quan hệ thỏa mãn điều kiện khả hợp; có cùng bậc (có số thuộc tính
bằng nhau) và thuộc tính thứ i của quan hệ này có miền trùng với miền của thuộc
tính thứ i của quan hệ kia.
• Giả sử có 2 quan hệ R(A1, A2, ..., An) và S (B1, B2, ..., Bn):
➢ Phép hợp: Ký hiệu là R	
 S là một quan hệ gồm tất cả các bộ thuộc R hoặc
thuộc S;
➢ Phép giao: Ký hiệu là R
 S là một quan hệ gồm tất cả các bộ vừa thuộc R vừa
thuộc S;
➢ Phép trừ: Ký hiệu là R-S là một quan hệ gồm tất cả các bộ thuộc R nhưng
không thuộc S.
• Tính chất:
➢ Phép hội và phép giao có tính giao hoán, liên hợp:
▪ R
 S = S
 R, and R
 S = S
 R;
▪ R
 (S
 T) = (R
 S)
 T, and (R
 S)
 T = R
 (S
 T).
➢ Phép trừ không có tính giao hoán và liên hợp: R - S ≠ S – R.
Cơ sở dữ liệu 21
3.2. CÁC THAO TÁC CƠ BẢN

-- 21 of 34 --

• Ví dụ:
• Phép giao: STUDENT
 INSTRUCTOR
•Phép hợp: STUDENT
 INSTRUCTOR
Cơ sở dữ liệu 22
3.2. CÁC THAO TÁC CƠ BẢN

-- 22 of 34 --

• Phép trừ:
• Phép tích Descartes (Castesian Product): r là một quan hệ của lược đồ R(A1, A2, ...,
An) và s là một quan hệ lược đồ S(B1, B2, ..., Bm). Tích Descartes của r và s được ký
hiệu là r x s là tập các (n+m)-bộ sao cho mỗi bộ này có n thành phần đầu làm thành
một bộ thuộc r và m thành phần sau làm thành một bộ thuộc s.
➢ Không cần r và s là hai quan hệ khả hợp;
➢ Ví dụ: Quan hệ r Quan hệ s
Cơ sở dữ liệu 23
3.2. CÁC THAO TÁC CƠ BẢN
r x s =

-- 23 of 34 --

• Phép chia: r là một quan hệ của lược đồ R(A1, A2, ..., Am, Am+1,…, An) và s là
một quan hệ lược đồ S(A1, A2, ..., Am). Phép chia của r và s được ký hiệu là r ÷
s là tập các (n-m)-bộ sao cho mỗi bộ này khi ghép với một bộ bất kỳ trong
quan hệ s cho một bộ trong quan hệ r.
• Ví dụ: Tìm những nhân viên vừa làm cả project P1 và P4.
R ÷ S
Cơ sở dữ liệu 24
ENO
E3
3.2. CÁC THAO TÁC CƠ BẢN

-- 24 of 34 --

Các thao tác mở rộng bao gồm:
• Phép chọn (select);
• Phép chiếu (project);
• Phép kết nối (join);
• Phép kết nối nửa (semi join);
• Phép kết nối ngoài trái (left outer join) và phép kết nối ngoài phải (right
outer join);
• Phép đổi tên.
Cơ sở dữ liệu 25
3.2. CÁC THAO TÁC MỞ RỘNG

-- 25 of 34 --

Dùng để xây dựng một tập con của các bộ của một quan hệ đã cho, các bộ
này phải thỏa mãn một điều kiện (được gọi là điều kiện chọn).
• Ký hiệu phép chọn trên quan hệ r với điều kiện C là: C(r)
• Ví dụ: Quan hệ r (Nhanvien):
Cơ sở dữ liệu 26
3.2.1. PHÉP CHỌN

-- 26 of 34 --

Tính chất của phép chọn:
• Bậc của quan hệ kết quả bằng với bậc của quan hệ ban đầu;
• Số dòng của quan hệ kết quả ít hơn hoặc bằng số dòng của quan hệ ban
đầu;
• Khi thực hiện các phép chọn liên tiếp có tính chất:
Cơ sở dữ liệu 27
3.2.1. PHÉP CHỌN

-- 27 of 34 --

Một quan hệ r trên tập các thuộc tính X của r dùng để xây dựng một quan hệ mới từ
quan hệ r đã cho bằng cách loại bỏ đi một số thuộc tính của quan hệ đó. Những
thuộc tính bị loại bỏ là những thuộc tính không thuộc tập X.
• Ký hiệu phép chiếu của một quan hệ r trên tập X:
X(r)
• Ví dụ: Quan hệ r (Nhanvien):
• Tính chất:
➢ Các thuộc tính kết quả là thuộc tính trong danh sách thuộc tính của phép chiếu;
➢ Bậc của quan hệ kết quả bằng số thuộc tính của phép chiếu.
Cơ sở dữ liệu
28
3.2.2. PHÉP CHIẾU

-- 28 of 34 --

• Cho quan hệ r(A1, A2,….., An) và quan hệ s(B1, B2,….., Bm) và θ là một trong các phép so
sánh. Kết quả của phép nối θ quan hệ r với quan hệ s theo điều kiện Ai θ Bj được ký hiệu là:
r<điều kiện kết nối> s trong đó điều kiện kết nối chính là Ai θ Bj
• Ví dụ:
• Trường hợp θ là “=” thì phép kết nối đó được gọi là kết nối bằng;
• Trường hợp kết nối bằng tại thuộc tính cùng tên của hai quan hệ r và s và một trong hai
thuộc tính đó được loại bỏ khỏi kết quả thì phép kết nối này được gọi là phép kết
nối tự nhiên và ký hiệu là r * s hoặc r s.Cơ sở dữ liệu 29
3.2.3. PHÉP KẾT NỐI (JOIN)

-- 29 of 34 --

• Phép kết nối nửa: Kết quả của phép kết nối nửa một quan hệ r với một quan
hệ s theo điều kiện F là một quan hệ gồm tất cả các bộ thuộc r có tính chất
kết nối được (theo F) với một bộ nào đó trong quan hệ s. Phép toán này
được xác định như sau:
A(r F s)
• Phép kết nối ngoài trái: Bao gồm không chỉ những bộ là kết quả việc xếp
cạnh nhau của hai bộ t, u kết nối được với nhau mà còn bao gồm những bộ
có phần bên trái là một bộ t không kết nối được với bộ nào trong s, phần bên
phải là các giá trị null. Ký hiệu r s.
• Phép kết nối ngoài phải: Bao gồm không chỉ những bộ là kết quả việc xếp
cạnh nhau của hai bộ t, u kết nối được với nhau mà còn bao gồm những bộ
có phần bên phải là một bộ s không kết nối được với bộ nào trong t, phần
bên trái là các giá trị null. Ký hiệu r s.
Cơ sở dữ liệu 30
3.2.4. PHÉP KẾT NỐI NỬA, KẾT NỐI
NGOÀI TRÁI, NGOÀI PHẢI

-- 30 of 34 --

Ví dụ: Kết nối ngoài trái:
Cơ sở dữ liệu 31
3.2.5.PHÉP KẾT NỐI NỬA, KẾT NỐI NGOÀI TRÁI,
NGOÀI PHẢI

-- 31 of 34 --

Lược đồ quan hệ cơ sở dữ liệu của 1 công ty (các thuộc tính khóa được gạch chân)
Cơ sở dữ liệu
32
3.2.6. PHÉP ĐẶT LẠI TÊN (RENAMING)

-- 32 of 34 --

• Để được quan hệ kết quả nhiều khi có thể cần nhiều phép toán quan hệ liên tiếp. Có 2
cách thực hiện:
➢ Cách 1: Viết 1 biểu thức đại số quan hệ mà các phép toán có thể xếp lồng nhau;
➢ Cách 2: Áp dụng mỗi phép toán tại 1 thời điểm và tạo ra các quan hệ là kết quả
trung gian. Những quan hệ trung gian như vậy cần được đặt lại tên.
• Ví dụ: Lấy Fname,Lname,Salary của những Employee có DNO là 5
➢
FNAME, LNAME, SALARY(
 DNO=5(EMPLOYEE));
➢ DEP5_EMPS
  DNO=5(EMPLOYEE);
RESULT
  FNAME, LNAME, SALARY (DEP5_EMPS).
• Toán tử đặt tên là

• Toán tử này có thể có các dạng sau:
➢
 S (B1, B2, …, Bn) ( R): Đổi tên quan hệ S dựa trên R với các cột B1,..,Bn;
➢
 S ( R): Đổi tên quan hệ S dựa trên quan hệ R(không chỉ rõ cột);
➢
 (B1, B2, …, Bn ) ( R): Quan hệ được đổi tên với các cột B1,…,Bn mà không tạo ra
tên quan hệ mới.
Cơ sở dữ liệu 33
3.2.6. PHÉP ĐẶT LẠI TÊN (RENAMING)

-- 33 of 34 --

• Khái niệm cơ bản trong mô hình dữ liệu quan hệ;
• Quan hệ, lược đồ quan hệ;
• Biểu diễn quan hệ;
• Lược đồ quan hệ với SQL;
• Giới thiệu đại số quan hệ;
• Các thao tác cơ bản và mở rộng với đại số quan hệ.
Cơ sở dữ liệu 34
TÓM LƯỢC CUỐI BÀI

-- 34 of 34 --
