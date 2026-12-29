---
tags: [eTNU, 06 - Cơ sở dữ liệu [11514]]
---

# BÃ i 7. RÃNG BUá»C VÃ TOÃN Váº¸N Dá»® LIá»U

RÀNG BUỘC VÀ TOÀN VẸN
DỮ LIỆU
Cơ sở dữ liệu 1
BÀI 7

-- 1 of 36 --

1.Vậy làm thể nào để thiết lập các điều kiện trên trong SQL?
2.Làm thế nào để toàn vẹn dữ liệu?
3.Quản lý nhiều thao tác trong SQL như thế nào?
Giả sử CSDL của một công ty A có lược đồ quan hệ Nhân viên như trên. Tuy
nhiên, hệ thống đó yêu cầu khi thêm mới dữ liệu, cập nhật dữ liệu lương của
một nhân viên thì bao giờ cũng phải đảm bảo:
• Lương của trưởng phòng không thấp hơn 5.000.000 VNĐ.
• Lương của một nhân viên là không được phép không có giá trị và lớn hơn
1.000.000 VNĐ.
MaNhanVien Phong ChucVu Luong
1001 Hành chính Trưởng phòng 6.000.000
1002 Tổ chức Cán bộ 4.000.000
1003 Tổ chức Trưởng phòng 7.000.000
Quan hệ nhân viên:

Cơ sở dữ liệu 2
TÌNH HUỐNG DẪN NHẬP

-- 2 of 36 --

Trình bày nội dung và ý nghĩa các loại ràng buộc.
Trình bày cách cài đặt chúng trong hệ quản trị cơ sở dữ liệu SQL Server.
Cơ sở dữ liệu 3
MỤC TIÊU

-- 3 of 36 --

Giới thiệu;
Ràng buộc khóa và khóa ngoài;
Ràng buộc trên các thuộc tính và bộ của quan hệ;
Assertion;
Trigger;
Quản lý giao dịch trong SQL.
2
1
4
3
5
6
Cơ sở dữ liệu 4
NỘI DUNG

-- 4 of 36 --

Cơ sở dữ liệu 5
1. GIỚI THIỆU

-- 5 of 36 --

• Vấn đề toàn vẹn dữ liệu là vấn đề đảm bảo-chừng nào có thể đảm bảo được
dữ liệu trong cơ sở dữ liệu được chính xác ở mọi lúc.
• Giữ gìn tính toàn vẹn của cơ sở dữ liệu có thể xem là là sự bảo vệ dữ liệu
trong cơ sở dữ liệu chống lại sự sửa đổi hay phá hủy không có căn cứ.
• Mỗi quan hệ trong cơ sở dữ liệu quan hệ có một tập các ràng buộc toàn vẹn
liên kết với nó.
• Trong 1 hệ có nhiều người sử dụng, nảy sinh thêm bài toán điều khiển tương
tranh.
• Nguyên nhân mất tính toàn vẹn:
➢ Hỏng hóc về phần cứng;
➢ Sai sót về phía người thao tác hay người sử dụng đầu cuối;
➢ Sai sót về lập trình trong hệ quản trị cơ sở dữ liệu hay hệ điều hành cơ sở;
➢ Sai sót về lập trình ở một trong những ứng dụng sử dụng CSDL.
Cơ sở dữ liệu 6
1. GIỚI THIỆU

-- 6 of 36 --

Cơ sở dữ liệu 7
2 RÀNG BUỘC KHÓA VÀ KHÓA NGOÀI

-- 7 of 36 --

• 2.1. Ràng buộc khóa;
• 2.2. Ràng buộc khóa ngoài.
Cơ sở dữ liệu 8
2. RÀNG BUỘC KHÓA VÀ KHÓA NGOÀI

-- 8 of 36 --

• Mệnh đề PRIMARY KEY khai báo một danh sách các thuộc tính cấu thành
khóa chính.
Dạng tổng quát khai báo ràng buộc khóa chính:
CONSTRAINT<tên ràng buộc>
PRIMARY KEY (<danh sách cột thuộc khóa chính>)
• Mệnh đề UNIQUE KEY khai báo một danh sách các thuộc tính cấu thành
khóa dự bị.
Dạng tổng quát khai báo ràng buộc khóa duy nhất (hay khóa dự bị) là:
CONSTRAINT <tên ràng buộc>
UNIQUE KEY (<danh sách cột thuộc khóa duy nhất>)
Cơ sở dữ liệu 9
2.1. RÀNG BUỘC KHÓA

-- 9 of 36 --

Mệnh đề FOREIGN KEY khai báo một danh sách các thuộc tính cấu thành
khóa ngoài và chỉ định tên quan hệ được tham chiếu bởi khóa ngoài này
Dạng tổng quát khai báo ràng buộc khóa ngoài là:
CONSTRAINT <tên ràng buộc>
FOREIGN KEY (<danh sách cột thuộc khóa ngoài>)
REFERENCES <tên bảng được tham chiếu>[<danh sách cột khóa>]
Cơ sở dữ liệu 10
2.2. RÀNG BUỘC KHÓA NGOÀI

-- 10 of 36 --

Cơ sở dữ liệu 11
3. RÀNG BUỘC TRÊN CÁC THUỘC TÍNH VÀ
BỘ CỦA QUAN HỆ

-- 11 of 36 --

• 3.1. Ràng buộc Not Null;
• 3.2. Ràng buộc Check trên bộ và thuộc tính.
Cơ sở dữ liệu 12
3. RÀNG BUỘC TRÊN CÁC THUỘC TÍNH VÀ
BỘ CỦA QUAN HỆ

-- 12 of 36 --

• Dạng tổng quát ràng buộc NOT NULL:
<Tên cột dữ liệu> <Kiểu dữ liệu> NOT NULL
• Ví dụ: D# CHAR (5) NOT NULL.
Cơ sở dữ liệu 13
3.1. RÀNG BUỘC NOT NULL

-- 13 of 36 --

• Mệnh đề CHECK cho phép các miền được hạn chế rất mạnh mà hầu hết các
hệ thống kiểu ngôn ngữ lập trình không cho phép.
➢ Dạng tổng quát khai báo ràng buộc miền là:
CONSTRAINT <tên ràng buộc> CHECK <điềukiện>
➢ Ví dụ: CONTRAINT LUONG CHECK SAL < 5.000.000
• Mệnh đề CHECK có thể được sử dụng để hạn chế một miền không chứa một
giá trị nào đó hay chỉ chứa một tập các giá trị được đặc tả:
Dạng tổng quát:
CONSTRAINT <tên ràng buộc>
CHECK (<tên cột> {IN/NOT IN}(tập giá trị))
Cơ sở dữ liệu 14
3.2. RÀNG BUỘC CHECK TRÊN BỘ VÀ THUỘC TÍNH

-- 14 of 36 --

Cơ sở dữ liệu 15
4. ASSERTION

-- 15 of 36 --

• 4.1. Khái niệm;
• 4.2. Tạo Assertion;
• 4.3. Sử dụng Assertion
Cơ sở dữ liệu 16
4. ASSERTION

-- 16 of 36 --

• Assertion là 1 biểu thức SQL luôn mang giá trị TRUE tại mọi thời điểm;
• Các ràng buộc miền và ràng buộc về khóa là các dạng đặc biệt của Assertion;
• Assertion được kiểm tra dễ dàng và được áp dụng đối với nhiều các ứng
dụng cơ sở dữ liệu;
• Chú ý: Có nhiều ràng buộc mà ta không thể biểu thị nếu chỉ sử dụng
Assertion.
Cơ sở dữ liệu 17
4.1. KHÁI NIỆM ASSERTION

-- 17 of 36 --

• Dạng tổng quát:
CREATE ASSERTION <tên khẳng định> CHECK <điều kiện>
• Ví dụ: Xét một ràng buộc trên cơ sở dữ liệu gồm ba quan hệ S, P và SP.
Số lượng mặt hàng được cung ứng đối với mỗi mặt hàng bởi một hãng có
STATUS<15 phải nhỏ hơn 100.
CREATE ASSSERTION Soluonghang CHECK
NOT EXISTS
(SELECT * FROM S WHERE STATUS<15
AND S# IN
(SELECT S# FROM SP WHERE QTY>99)
)
)
Cơ sở dữ liệu 18
4.2. TẠO ASSERTION

-- 18 of 36 --

Chú ý:
• Khi 1 Assertion được tạo lập, hệ thống sẽ kiểm tra tính hiệu lực của nó.
Nếu Assertion có hiệu lực thì một sự thay đổi trong tương lai đối với CSDL
được phép thực hiện nếu nó không dẫn đến Assertion này bị vi phạm. Việc
kiểm tra này có thể dẫn đến một tổng chi phí đáng kể nếu Assertion phức
tạp được tạo ra.
• Các Assertion cần được sử dụng thận trọng. Chi phí cao đối với việc kiểm
tra và bảo trì các Assertion dẫn đến loại bỏ sự hỗ trợ đối với các Assertion
chung mà chỉ cung cấp các dạng đặc biệt của Assertion mà dễ kiểm tra.
Cơ sở dữ liệu 19
4.3. SỬ DỤNG ASSERTION

-- 19 of 36 --

Cơ sở dữ liệu 20
5. TRIGGER

-- 20 of 36 --

• 5.1. Khái niệm;
• 5.2. Tạo trigger;
• 5.3. Sử dụng trigger.
Cơ sở dữ liệu 21
5. TRIGGER

-- 21 of 36 --

• Trigger (kích hoạt) là một chỉ thị được thực hiện một cách tự động bởi hệ thống như một tác
động phụ của một thay đổi đối với CSDL.
• Để thiết kế 1 trigger cần đáp ứng 2 yêu cầu:
➢ Đặc tả các điều kiện mà dưới điều kiện đó kích hoạt này sẽ được thực hiện;
➢ Đặc tả các hành động được lấy khi kích hoạt này thực hiện.
• Trigger là cơ chế giúp cảnh báo người sử dụng và thực hiện những nhiệm vụ nhất
định 1 cách tự động khi các điều kiện nhất định được đáp ứng.
• Các kích hoạt còn được gọi là các luật ECA (Event – Condition - Action).
• Trigger khác với các kiểu ràng buộc:
➢ Trigger chỉ được kiểm tra khi các sự kiện (được đặc tả bởi người lập trình CSDL) xuất hiện;
➢ Thay cho ngăn chặn ngay lập tức sự kiện vừa được phát ra như ràng buộc thì một Trigger
kiểm tra một điều kiện.
▪ Nếu điều kiện không được thỏa mãn, không một hành động nào kết hợp với kích hoạt
này xảy ra;
▪ Nếu điều kiện thỏa mãn, hành động kết hợp với kích hoạt này được thực hiện. Hành
động này có thể ngăn cấm sự kiện đó xảy ra hoặc có thể xóa bỏ sự kiện đó. Hành động
này có thể là một dãy các thao tác CSDL bao gồm các thao tác không liên quan đến
sự kiện đang được kích hoạt.
Cơ sở dữ liệu
22
5.1. KHÁI NIỆM TRIGGER

-- 22 of 36 --

Dạng tổng quát:
CREATE TRIGGER <Tên trigger>
AFTER|BEFORE INSERT|UPDATE|DELETE ON<tên bảng>
REFERENCING
NEW ROW|TABLE AS <tên 1> OLD ROW|TABLE
AS <tên 2>
FOR EACH ROW|FOR EACH STATEMENT
WHEN (<điều kiện>)<tập lệnh T-SQL>
Cơ sở dữ liệu 23
5.2. TẠO TRIGGER

-- 23 of 36 --

Ví dụ:
CREATE TRIGGER TR_PB_UPD
AFTER UPDATE OF TRPHG ON PHGBAN
REFERENCING
NEW ROW AS Newtuple FOR EACH ROW
WHEN(5000>=(SELECT Luong FROM Nhanvien WHERE Manv =
Newtuple.TRPGH) thông báo lỗi.
Cơ sở dữ liệu 24
5.2. TẠO TRIGGER

-- 24 of 36 --

• Các Action có thể được thực thi trước, sau hoặc thay vì sự kiện kích hoạt;
• Các Action có thể tham chiếu đến giá trị cũ, mới của các bộ khi Update, giá
trị cũ trong bảng tạm Deleted, các giá trị mới trongbảng tạm Inserted;
• Sự kiện Update có thể cho 1 cột hoặc nhiều cột;
• Điều kiện được chỉ định bởi mệnh đề WHEN;
• Có 2 lựa chọn cho việc các Action được thực thi:
➢ Thực thi đối với mỗi bộ bị thay đổi được gọi là kích hoạt ở mức độ hàng
(row-level trigger): FOR EACH ROW
➢ Thực thi một lần cho tất cả các bộ bị thay đổi trong một thao tác CSDL
(statement-level trigger).
• Các Action bao gồm nhiều câu lệnh SQL, mỗi câu lệnh được ngăn cách bởi
dấu ;
Cơ sở dữ liệu 25
5.3. SỬ DỤNG TRIGGER

-- 25 of 36 --

MovieExec(name, address, cert#, netWorth)
Khôi phục lại giá trị của netWorth nếu thao tác cập nhật làm giảm NetWorth của
MovieExecutives:
CREATE TRIGGER NetWorthTrigger
AFTER UPDATE of netWorth on MovieExec // Event
REFERENCING
OLD AS OldTuple, NEW AS
NewTuple
WHEN (OldTuple.netWorth > NewTuple.netWorth) // Condition
update MovieExec // Action
Set netWorth = OldTuple.netWorth
where cert# = NewTuple.cert#
FOR EACH ROW
Cơ sở dữ liệu 26
5.3. SỬ DỤNG TRIGGER

-- 26 of 36 --

MovieExec(name, address, cert#, netWorth)
Không cho phép giá trị trung bình netWorth của movie executives thấp hơn
$500,000.
// Kích hoạt cho sự kiện Update
CREATE TRIGGER AvgNetWorthTrigger
INSTEAD OF UPDATE OF netWorth ON MovieExec
REFERENCING
OLD_TABLE AS OldStuff, NEW_TABLE
AS NewStuff
WHEN (500000 <= (select avg(netWorth) // evaluated after
modification
from ((MovieExec except OldStuff) union NewStuff)))
delete from MovieExec where (name, address, cert#, netWorth) in
OldStuff;
insert into MovieExec (select * from NewStuff);
Cơ sở dữ liệu 27
5.3. SỬ DỤNG TRIGGER

-- 27 of 36 --

Cơ sở dữ liệu 28
6. QUẢN LÝ GIAO DỊCH TRONG SQL

-- 28 of 36 --

• 6.1. Giới thiệu;
• 6.2. Tính khả tuần tự (serializability);
• 6.3. Tính nguyên tố (atomic);
• 6.4. Sự cách ly và các mức độ cách ly (isolation levels).
Cơ sở dữ liệu 29
6. QUẢN LÝ GIAO DỊCH TRONG SQL

-- 29 of 36 --

• Giao dịch (transaction) là một đơn vị thực hiện chương trình mà nó truy nhập
và có thể cập nhật các khoản mục dữ liệu khác nhau.
Ví dụ: chuyển 50$ từ tài khoản A sang tài khoản B
• Để đảm bảo tính toàn vẹn dữ liệu, đòi hỏi hệ CSDL phải bảo trì các tính chất
sau:
➢ Tính nguyên tố;
➢ Tính nhất quán;
➢ Tính độc lập;
➢ Tính bền vững.
Cơ sở dữ liệu 30
6.1. GIỚI THIỆU

-- 30 of 36 --

• Hệ CSDL phải điều khiển sự thực hiện đồng thời để đảm bảo rằng trạng thái
CSDL còn toàn vẹn.
• Các dạng tương đương lịch:
➢ Tiêu chuẩn khả tuần tự mâu thuẫn;
➢ Tiêu chuẩn khả tuần tự nhìn thấy.
Cơ sở dữ liệu 31
6.2. TÍNH KHẢ TUẦN TỰ (SERIALIZABILITY)

-- 31 of 36 --

Lịch: Giao dịch T1 chuyển 50$ từ A sang B, giao dịch T2 chuyển 10% tài khoản A
sang B.
Cơ sở dữ liệu 32
6.2. TÍNH KHẢ TUẦN TỰ (SERIALIZABILITY)

-- 32 of 36 --

A+B không được bảo toàn:
Cơ sở dữ liệu 33
6.2. TÍNH KHẢ TUẦN TỰ (SERIALIZABILITY)

-- 33 of 36 --

• Tính nguyên tố có nghĩa là hoặc tất cả các thao tác của giao dịch được phản
ánh một cách thực sự trong CSDL hoặc không một thao tác nào như vậy.
• Ví dụ:
1.read(A)
2. A := A – 50
3.write(A)
4.read(B)
5. B := B + 50
6. write(B)
• Nếu giao dịch thất bại sau bước 3 và trước bước 6 thì hệ thống phải đảm
bảo quá trình thay đổi (update) không được cập nhật vào CSDL.
Cơ sở dữ liệu 34
6.3. TÍNH NGUYÊN TỐ (ATOMIC)

-- 34 of 36 --

• Tính chất của một lịch phải có để đảm bảo tính nhất quán của CSDL và cho
phép các lỗi giao dịch được điều khiển trong một phương pháp an toàn: Các
lịch là khả tuần tự mâu thuẫn hay khả tuần tự nhìn thấy và không lan truyền
thỏa mãn các yêu cầu này.
• Các sơ đồ điều khiển tương tranh khác nhau được sử dụng để đảm bảo: Khi
nhiều giao dịch đồng thời chỉ các lịch chấp nhận được sinh ra.
• Điều khiển tương tranh:
➢ Các giao dịch dựa trên khóa;
➢ Các giao dịch dựa trên nhãn thời gian.
Cơ sở dữ liệu 35
6.4. SỰ CÁCH LY VÀ CÁC MỨC ĐỘ CÁCH LY
(ISOLATION LEVELS)

-- 35 of 36 --

• Ràng buộc khóa;
• Ràng buộc ngoài;
• Ràng buộc Not null;
• Ràng buộc Check;
• Assertion;
• Trigger;
• Quản lý giao dịch trong SQL.
Cơ sở dữ liệu 36
TÓM LƯỢC CUỐI BÀI

-- 36 of 36 --
