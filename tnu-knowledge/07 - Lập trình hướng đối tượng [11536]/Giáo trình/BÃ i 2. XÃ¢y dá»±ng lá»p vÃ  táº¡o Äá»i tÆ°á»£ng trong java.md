---
tags: [eTNU, 07 - Lập trình hướng đối tượng [11536]]
---

# BÃ i 2. XÃ¢y dá»±ng lá»p vÃ  táº¡o Äá»i tÆ°á»£ng trong java

BÀI 2	BÀI 2
XÂY DỰNG LỚP VÀ
TẠO ĐỐI TƯỢNG TRONG JAVA
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 1

-- 1 of 51 --

Pin (Battery)
Đèn (FlashLamp)
Chứa năng
lượng
Sử dụng năng
lượng
TÌNH HUỐNG DẪN NHẬP	TÌNH HUỐNG DẪN NHẬP
Bài toán: Mô phỏng sự hoạt động của một chiếc đèn pin.
Lâm là sinh viên, anh đang xây dựng chương trình nghiên cứu về sự hoạt động
của chiếc đèn pin thường dùng.
Qua tìm hiểu Lâm thấy có 2 yếu tố liên quan đến đèn pin là: pin (battery) và đèn
(flashlamp).
Pin mang trong mình thông tin về trạng thái năng lượng của nó. Đèn sẽ sử dụng
pin để cung cấp năng lượng cho hoạt động chiếu sáng. Vậy có sự tương tác và
trao đổi thông tin giữa đèn và pin.
Vậy theo Anh/chị để biểu diễn chi tiết thông tin cùng sự hoạt động của đèn-pin
và sự tương tác trao đổi năng lượng giữa đèn-pin, Lâm nên làm thế nào?
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 2

-- 2 of 51 --

MỤC TIÊU BÀI HỌC	MỤC TIÊU BÀI HỌC
• Trình bày được khái niệm về lớp, thuộc tính của lớp, phương thức, đối tượng.
• Mô tả cách tạo lớp, thuộc tính và phương thức của lớp, cách tạo và sử dụng đối
tượng trong Java.
• Xây dựng được chương trình Java có sử dụng lớp với đầy đủ loại thuộc tính,
tạo đối tượng.
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 3

-- 3 of 51 --

2.1. Thuộc tính và cách thức mô tả thuộc tính của đối tượng trong lớp.
2.2. Phương thức và cách thức mô tả phương thức trong lớp.
2.3. Vấn đề giao tiếp giữa các đối tượng.
NỘI DUNG BÀI HỌC	NỘI DUNG BÀI HỌC
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 4

-- 4 of 51 --

2.1. THUỘC TÍNH CỦA ĐỐI TƯỢNG	2.1. THUỘC TÍNH CỦA ĐỐI TƯỢNG
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 5

-- 5 of 51 --

2.1.1. Biến, kiểu dữ liệu – Toán tử và biểu thức.
2.1.2. Khai báo thuộc tính của đối tượng.
2.1.3. Cách truy xuất vào các giá trị thuộc tính của đối tượng.
2.1. THUỘC TÍNH CỦA ĐỐI TƯỢNG	2.1. THUỘC TÍNH CỦA ĐỐI TƯỢNG
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 6

-- 6 of 51 --

➢ Ví dụ biến energy (năng lượng của pin) có kiểu số nguyên:
• Quy tắc đặt tên biến:
➢ Tên biến chỉ được sử dụng các chữ cái và chữ số, ký hiệu _ và ký hiệu $;
➢ Tên biến không được bắt đầu bằng chữ số;
➢ Tên biến không được trùng với từ khóa hoặc các định danh đã dùng trong Java;
➢ Java là ngôn ngữ phân biệt chữ hoa, chữ thường.
• Những quy ước nên tuân theo khi đặt tên biến:
➢ Tên biến nên có ý nghĩa rõ ràng;
➢ Tên biến nên bắt đầu bằng chữ cái thường, khi trong tên có nhiều hơn một từ thì
các từ sau đó nên viết hoa;
➢ Ví dụ: oddNumber, evenNumber, theBestStudent.
2.1.1. BIẾN VÀ KIỂU DỮ LIỆU	2.1.1. BIẾN VÀ KIỂU DỮ LIỆU
• Biến:
➢ Khái niệm dùng để đại diện cho một vị trí nào đó trong vùng nhớ, nơi chứa các
giá trị có thể truy xuất được thông qua tên biến;
➢ Biến cần phải được khai báo trước khi sử dụng;
➢ Cú pháp khai báo biến:
<kiểu dữ liệu> <tên biến>; int energy;
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 7

-- 7 of 51 --

2.1.1. BIẾN VÀ KIỂU DỮ LIỆU	2.1.1. BIẾN VÀ KIỂU DỮ LIỆU
Căn cứ vào vị trí khai báo biến ta có:
• Biến khai báo ngay trong lớp: thường gọi là các trường. Từ đây sẽ là khuôn
mẫu tạo ra các biến thuộc đối tượng dùng để lưu trữ các giá trị thuộc tính của
đối tượng.
• Biến khai báo bên trong phương thức và các khối lệnh trong đó: thường gọi là
biến địa phương. Biến địa phương sẽ hết giá trị sử dụng khi ra khỏi khối lệnh.
• Biến khai báo bên trong vùng danh sách các tham số của phương thức hoặc
hàm tạo: thường gọi là tham số hình thức.
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 8

-- 8 of 51 --

Trong Java, có 2 nhóm kiểu dữ liệu mà biến có thể lưu trữ hoặc truy xuất:
Kiểu dữ liệu cơ sở
(Primitive data types)
Kiểu dữ liệu tham chiếu
(Reference data types)
Kiểu dữ liệu Mô tả
byte
Kiểu dữ liệu Mô tả
Array
short
Tập các phần tử thuộc cùng
một kiểu dữ liệu
Clas
s
long
Tập các đối tượng có cùng
thuộc tính và hành vi
Interface
int
8-bit, số nguyên có dấu
16-bit, số nguyên
có dấu
64-bit, số nguyên
có dấu
32-bit, số nguyên
có dấu
float 32-bit, số thực
boolean
char
Lưu trữ giá trị đúng/sai
16-bit ký tự
2.1.1. BIẾN VÀ KIỂU DỮ LIỆU	2.1.1. BIẾN VÀ KIỂU DỮ LIỆU
9
Kiểu dữ liệu

-- 9 of 51 --

2.1.2. CÁC PHÉP TOÁN VÀ BIỂU THỨC	2.1.2. CÁC PHÉP TOÁN VÀ BIỂU THỨC
• Java cho phép sử dụng biến với các giá trị như là các toán hạng kết hợp với
các toán tử để xây dựng biểu thức.
• Các toán tử cơ bản trong Java gồm:
➢ Toán tử gán: =, +=, -=, *=, %=
➢ Toán tử số học: +, -, *, /, %
➢ Toán tử quan hệ: <, >, <=, >=, ==, !=
➢ Toán tử logic: &&, ||, !
➢ Toán tử bitwise: ^, >>, <<
➢ Toán tử lượng giá: ?:
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 10

-- 10 of 51 --

• Thuộc tính là những đặc điểm đặc trưng của đối tượng, thể hiện thông qua
những giá trị cụ thể.
• Sử dụng các trường để lưu trữ giá trị thuộc tính của đối tượng. Cú pháp khai
báo trường:
<bổ_từ_truy_xuất> <kiểu_dữ_liệu> <tên_biến>;
private int energy;
Thuộc tính energy của
đối tượng battery
2.1.3. MÔ TẢ THUỘC TÍNH CỦA ĐỐI TƯỢNG TRONG LỚP	2.1.3. MÔ TẢ THUỘC TÍNH CỦA ĐỐI TƯỢNG TRONG LỚP
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 11

-- 11 of 51 --

public class Battery {
/**
Các trường có phạm vi hoạt động bên
trong class.
Mỗi một đối tượng khi được tạo ra sẽ
có một biến name, và biến energy
riêng, do vậy, mỗi đối tượng pin mang
những giá trị thuộc tính khác nhau.* Fields
*/
private String name;
private int energy;
/**
* Constructor for objects
of class Battery
*/
public Battery(int _energy) {
name = "Con tho";
this.energy = _energy;
}
}
Battery
energy=80 energy=30
energy=50
energy=40
2.1.4. ĐẶC ĐIỂM CỦA BIẾN THUỘC
ĐỐI TƯỢNG (INSTANCE VARIABLE)
2.1.4. ĐẶC ĐIỂM CỦA BIẾN THUỘC
ĐỐI TƯỢNG (INSTANCE VARIABLE)
Ví dụ khai báo các trường name và
energy trong lớp Battery như sau:
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 12

-- 12 of 51 --

Vậy qua tìm hiểu phần thứ nhất, bạn nào có thể cho tôi biết sự khác nhau giữa
biến địa phương và biến thuộc đối tượng?
CÂU HỎI THẢO LUẬN	CÂU HỎI THẢO LUẬN
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 13

-- 13 of 51 --

• Các đối tượng khi được tạo ra cần phải được khởi tạo các giá trị ban đầu.
• Các cách thức khởi tạo giá trị cho thuộc tính:
➢ Khởi tạo ngay sau khai báo trường;
➢ Khởi tạo trong Hàm tạo;
➢ Khởi tạo từ các giá trị truyền vào từ tham số của phương thức.
public class Battery {
/** Trường energy sẽ có giá trị là -1
với mọi đối tượng được tạo	* Fields
*/
private String name;
private int energy = -1;
/**
* Constructor for objects
of class Battery
*/
public Battery(int energy) {
Trường name sẽ có giá trị “con
tho” khi khởi tạo từ hàm tạo.
name = "Con tho";
this.energy = _energy;
}
}
Trường name và energy có thể
được khởi tạo từ các giá trị truyền
vào từ tham số của phương thức
hoặc hàm tạo.
2.1.5. KHỞI TẠO CÁC GIÁ TRỊ CHO THUỘC TÍNH	2.1.5. KHỞI TẠO CÁC GIÁ TRỊ CHO THUỘC TÍNH
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 14

-- 14 of 51 --

• Mặc định, các trường với chỉ định truy xuất là private sẽ không thể đọc/ghi
được trực tiếp từ các đối tượng bên ngoài.
• Để kiểm soát khả năng truy xuất vào các biến này ta sử dụng phương pháp
gián tiếp thông qua các cặp phương thức get/set (còn gọi là các getter/setter).
• Nếu một trường có cả hai phương
thức get/set thì được coi là trường
có đặc tính đọc/ghi.
• Nếu một trường chỉ có phương thức
get thì có nghĩa là chỉ đọc.
• Nếu một trường chỉ có phương thức
set thì có nghĩa là chỉ ghi.
2.1.6. CÁCH THỨC TRUY XUẤT VÀO THUỘC TÍNH	2.1.6. CÁCH THỨC TRUY XUẤT VÀO THUỘC TÍNH
public class Battery{
private int energy;
public Battery(){
energy=100;
}
public void setEnergy(int value) {
energy=value;
}
public int getEnergy() { return
energy;
}
public void decreaseEnergy() {
energy--;
}
}
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 15

-- 15 of 51 --

CÂU HỎI TRẮC NGHIỆM	CÂU HỎI TRẮC NGHIỆM
Đâu là khai báo biến đúng trong java?
(1) rollNumber
(2) $ready_salary
(3) double
(4) $$_
(5) mount#balance
A. 12345
B. 123
C. 124
D. 125
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 16

-- 16 of 51 --

2.2. PHƯƠNG THỨC	2.2. PHƯƠNG THỨC
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 17

-- 17 of 51 --

2.2.1. Mô tả phương thức.
2.2.2. Giá trị trả về của phương thức.
2.2.3. Tham số truyền vào cho phương thức.
2.2.4. Các kiểu truyền tham số.
2.2.5. Overloading phương thức.
2.2.6. Các cấu trúc lập trình cơ bản sử dụng trong phương thức.
2.2. PHƯƠNG THỨC	2.2. PHƯƠNG THỨC
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 18

-- 18 of 51 --

• Phương thức là những mô tả cách thức mà qua đó đối tượng thể hiện sự
hoạt động hay chức năng của chúng.
• Cú pháp khai báo phương thức:
Bổ_từ_truy_xuất kiểu_dữ_liệu tên_phương_thức (danh_sách_tham_số) {
//thân phương thức
}
• Ví dụ phương thức decreaseEnergy()trong lớp Battery
public void decreaseEnergy() {
energy--;
}
2.2.1. MÔ TẢ PHƯƠNG THỨC CỦA
ĐỐI TƯỢNG TRONG LỚP
2.2.1. MÔ TẢ PHƯƠNG THỨC CỦA
ĐỐI TƯỢNG TRONG LỚP
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 19

-- 19 of 51 --

• Sử dụng đối tượng tham chiếu để truy xuất, sử dụng các phương thức được
phép truy xuất của đối tượng.
• Ví dụ:
➢ Tạo đối tượng tham chiếu:
Battery b = new Battery();
➢ Truy xuất vào phương thức của đối tượng:
b.getEnergy(); b.decreaseEnergy();
2.2.2. TRUY XUẤT VÀO PHƯƠNG THỨC CỦA ĐỐI TƯỢNG	2.2.2. TRUY XUẤT VÀO PHƯƠNG THỨC CỦA ĐỐI TƯỢNG
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 20

-- 20 of 51 --

• Phương thức có thể có giá trị trả về.
• Các đối tượng khác có thể nhận được kết quả trả về sau lời gọi phương thức.
• Ví dụ:
public int getEnergy() {
return energy;
}
Thực hiện lời gọi và nhận giá trị trả về:
int e;
e = b.getEnergy();
2.2.3. GIÁ TRỊ TRẢ VỀ CỦA PHƯƠNG THỨC	2.2.3. GIÁ TRỊ TRẢ VỀ CỦA PHƯƠNG THỨC
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 21

-- 21 of 51 --

• Một phương thức có thể có các tham số truyền vào.
• Các tham số truyền vào cho phương thức cung cấp cho phương thức thông tin
mà nó cần trong quá trình xử lý.
• Ví dụ:
public void setEnergy(int value) {
energy=value;
}
Truyền tham số khi thực hiện lời gọi:
b.setEnergy(100);
2.2.4. THAM SỐ TRUYỀN VÀO CHO PHƯƠNG THỨC	2.2.4. THAM SỐ TRUYỀN VÀO CHO PHƯƠNG THỨC
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 22

-- 22 of 51 --

Căn cứ vào kiểu dữ liệu truyền vào cho phương thức ta có 2 kiểu truyền tham số:
• Truyền tham trị: Áp dụng cho các kiểu dữ liệu cơ sở.
Phương thức chỉ nhận bản sao các giá trị từ tham số.
• Truyền tham biến: Áp dụng cho các kiểu dữ liệu tham chiếu.
Giá trị truyền vào chính là các đối tượng tham chiều, do vậy đối tượng có
thể bị thay đổi bên trong phương thức.
2.2.5. CÁC KIỂU TRUYỀN THAM SỐ	2.2.5. CÁC KIỂU TRUYỀN THAM SỐ
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 23

-- 23 of 51 --

• Từ khóa this giúp tham chiếu tới đối tượng hiện thời theo ngữ cảnh.
• Được sử dụng để thao tác trong quá trình mô tả lớp, giúp lập trình viên truy
xuất vào các thành phần của đối tượng sẽ được tạo ra.
• Ví dụ:
public void setEnergy(int value) {
this.energy=value;
}
2.2.6. TỪ KHÓA THIS	2.2.6. TỪ KHÓA THIS
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 24

-- 24 of 51 --

Hãy nhìn đoạn mã này, bạn nào có thể cho tôi biết ta nên sửa đoạn mã sau thế
nào (không được đổi tên biến) để phân biệt đâu là thuộc tính của lớp Battery
trong phương thức setEnergy.
1: class Battery {
2: int energy;
3: void setEnergy(int energy){
4: energy = energy;
5: }
6:}
CÂU HỎI THẢO LUẬN	CÂU HỎI THẢO LUẬN
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 25

-- 25 of 51 --

• Java cho phép overloading các phương thức. Tức là, các phương thức có thể
trùng tên nhưng phải khác số lượng tham số hoặc kiểu dữ liệu truyền của
tham số.
• Việc overloading tránh được hiện tượng có nhiều phương thức có chung một
ngữ nghĩa nhưng lại phải đặt tên khác nhau.
• Giúp cho người lập trình dễ nhớ, dễ truy cập vào các phương thức hơn.
• Ví dụ:
public boolean equals(int a, int b) {
return a==b;
}
public boolean equals(int a, int b, int c) {
return (a==b && a==c);
}
2.2.6. OVERLOADING	2.2.6. OVERLOADING
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 26

-- 26 of 51 --

• Cấu trúc rẽ nhánh.
➢ if
➢ if..else
➢ if…else if …else
➢ switch..case
• Cấu trúc lặp.
➢ for
➢ while
➢ do…while
• Lệnh nhảy
➢ break
➢ continue
➢ return
2.2.7. CÁC CẤU TRÚC LẬP TRÌNH CƠ BẢN
DÙNG TRONG PHƯƠNG THỨC V
2.2.7. CÁC CẤU TRÚC LẬP TRÌNH CƠ BẢN
DÙNG TRONG PHƯƠNG THỨC V
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 27

-- 27 of 51 --

Bài toán: Quản lý sinh viên
Một trung tâm đào tạo lập trình viên yêu cầu một ứng dụng quản lý sinh viên của
trung tâm, là lập trình viên bạn được yêu cầu lập trình các thực thể cơ bản trong
ứng dụng đó. Một trong số những thực thể đó là sinh viên, bạn phải viết một lớp
các đối tượng sinh viên lấy tên là Student, mỗi một đối tượng sinh viên đều có
những đặc điểm sau:
• Có thuộc tính mã số sinh viên;
• Có thuộc tính giới tính;
• Có thuộc tính họ và tên;
• Có tính năng in ra màn hình console thông tin cơ bản của sinh viên;
• Có khả năng thay đổi các thông tin thuộc tính thông qua các phương thức
get/set.
BÀI TẬP	BÀI TẬP
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 28

-- 28 of 51 --

/**
* Write a description of class Student her
* Student.java
Xây dựng lớp đối tượng Student như sau:
{
* @author (your name)
* @version (a version number or a date)
*/
// To do:
this.id = -1;
this.name = "noname";
this.gender = true;
public class Student{
/**
* Khai bao cac truong dung de luu g
tri cua cac thuoc tinh trong lop
*/
private int id;
}
/**
* Constructor co doi so
*/
_id, String _name,
private String name;
private boolean gender;
/**
public Student(int
boolean _gender) {
this.id = _id;
* Constructor khong co doi so
*/
public Student()
this.name = name;
this.gender = _gender;
}
GIẢI PHÁP THAM KHẢO	GIẢI PHÁP THAM KHẢO
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 29

-- 29 of 51 --

GIẢI PHÁP THAM KHẢO	GIẢI PHÁP THAM KHẢO
public int getId() {
return id;
}
public void setId(int id) {
this.id = id;
}
public String getName() {
return name;
}
public void setName(String name)
{
this.name = name;
}
public void setInfo(String Info)
{
this.info = info;
}
}
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 30

-- 30 of 51 --

/**
* Write a description of class Client here.
* Client.java
* @author (your name)
* @version (a version number or a date)
*/
public class Client {
public static void main(String[] args) {
Student studentA;
Student studentB;
//Khoi tao doi tuong sinh vien su dung constructor
khong tham so
studentA = new Student();
//Khoi tao doi tuong sinh vien su dung constructor
voi tham so truyen vao
studentB = new Student(1,"Nguyen Van A",true);
studentB.printInfo();
studentB.setName("Nguyen Van B");
studentB.printInfo();
}
GIẢI PHÁP THAM KHẢO	GIẢI PHÁP THAM KHẢO
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 31

-- 31 of 51 --

2.3. LẬP TRÌNH GIAO TIẾP GIỮA CÁC ĐỐI TƯỢNG	2.3. LẬP TRÌNH GIAO TIẾP GIỮA CÁC ĐỐI TƯỢNG
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 32

-- 32 of 51 --

2.3.1. Khái niệm thông điệp và phương thức
2.3.2. Truyền thông điệp giữa các đối tượng
2.3.3. Ví dụ về giao tiếp giữa các đối tượng
2.3. LẬP TRÌNH GIAO TIẾP GIỮA CÁC ĐỐI TƯỢNG	2.3. LẬP TRÌNH GIAO TIẾP GIỮA CÁC ĐỐI TƯỢNG
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 33

-- 33 of 51 --

• Thông điệp là một yêu cầu được gửi tới một đối tượng để thực thi một
hành động hoặc trả về một kết quả.
• Phương thức là những mô tả chi tiết về cách thức thực thi hành động cũng
như làm thế nào để có kết quả trả về.
• Phương thức sẽ được thực thi khi có một yêu cầu được gửi tới đối tượng.
2.3.1. THÔNG ĐIỆP VÀ PHƯƠNG THỨC	2.3.1. THÔNG ĐIỆP VÀ PHƯƠNG THỨC
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 34

-- 34 of 51 --

• Việc truyền thông điệp giữa các đối tượng chính là việc thực thi các yêu cầu
bằng cách gọi phương thức của đối tượng nhận yêu cầu.
• Như vậy có thể hình dung một thông điệp có dạng sau:
Thông điệp yêu cầu: đối tượng someone thay đổi ngay tên
thành “Nguyen Van A” và không cần nhận giá trị trả về!!!
someone.setName("Nguyen Van A");	void
Đối tượng
nhận yêu cầu
Giá trị trả về Tham số	Phương thức
được yêu cầu
2.3.2. TRUYỀN THÔNG ĐIỆP GIỮA CÁC ĐỐI TƯỢNG	2.3.2. TRUYỀN THÔNG ĐIỆP GIỮA CÁC ĐỐI TƯỢNG
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 35

-- 35 of 51 --

• Các đối tượng giao tiếp với nhau bằng cách truyền thông điệp. Qua đó các đối
tượng trao đổi thông tin hoặc cộng tác để thực thi các nghiệp vụ.
• Ví dụ quá trình giao tiếp giữa các đối tượng thuộc lớp Manager và lớp
Employee:
➢ Chương trình yêu cầu: Đối tượng thuộc lớp Manager yêu cầu đối tượng
thuộc lớp Employee đổi tên thành “007”, sau khi đổi thành công trả về
chuỗi “ok”.
➢ Đối tượng Manager yêu cầu: Đối tượng thuộc lớp Employee đổi tên
thành “007” và không yêu cầu giá trị trả về.
2.3.3. VÍ DỤ VỀ GIAO TIẾP GIỮA CÁC ĐỐI TƯỢNG	2.3.3. VÍ DỤ VỀ GIAO TIẾP GIỮA CÁC ĐỐI TƯỢNG
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 36

-- 36 of 51 --

/**
* Manager.java
*/
public class Manager {
/**
* Constructor for objects of class Manager
*/
public Manager() { }
public String request(Employee employee) {
employee.setName("007");
return "ok";
}
}
/**
* Employee.java
*/
public class Employee { private String name;
/**
* Constructor for objects of class Employee
*/
public Employee(String _name) {
this.name = name;
}
public void setName(String value) {
name = value;
}
public String getName() {
return name;
}
}
2.3.3. VÍ DỤ VỀ GIAO TIẾP GIỮA CÁC ĐỐI TƯỢNG	2.3.3. VÍ DỤ VỀ GIAO TIẾP GIỮA CÁC ĐỐI TƯỢNG
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 37

-- 37 of 51 --

public class Test{
public static void main(String[] args) { Manager man =
new Manager();
Employee emp = new Employee("Nguyen Van A");
if(man.request(emp).equals("ok")){ System.out.println("Doi
ten thanh cong");
moi cua employee:	System.out.println("Ten " +
emp.getName());
}else{
System.out.println("Khong doi ten duoc");
}
}
}
2.3.3. VÍ DỤ VỀ GIAO TIẾP GIỮA CÁC ĐỐI TƯỢNG	2.3.3. VÍ DỤ VỀ GIAO TIẾP GIỮA CÁC ĐỐI TƯỢNG
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 38

-- 38 of 51 --

Qua tìm hiểu phần này bạn nào có thể cho tôi biết, làm thế nào để 2 đối tượng có
thể truyền thông điệp cho nhau.
CÂU HỎI THẢO LUẬN	CÂU HỎI THẢO LUẬN
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 39

-- 39 of 51 --

Giải quyết bài toán tình huống:
• Mô tả chi tiết lớp các đối tượng pin và
đèn như sau:
•Ở đây, Battery được coi như là một thành phần trong cấu tạo của FlashLamp.
Mô tả chi tiết lớp các đối tượng pin và đèn như sau:
CASE STUDY	CASE STUDY
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 40

-- 40 of 51 --

CASE STUDY	CASE STUDY
/**
* Write a description of class here.
*
* @author (your name)
* @version (a version number or a date)
*/
public class
{
/**
* Fields
*/
private int energy;
/**
* Constructor for objects of class
*/ public ()
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 41

-- 41 of 51 --

{
// To do:
energy=100;
}
/**
* Method
*/
public void setEnergy(int value) {
energy=value;
}
public int getEnergy() { return
energy;
}
public void decreaseEnergy() { energy--;
}
}
CASE STUDY	CASE STUDY
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 42

-- 42 of 51 --

Sử dụng các lớp vừa định nghĩa xây dựng chương trình java với kịch bản
như sau:
• Khai báo và khởi tạo một đối tượng.
• Khai báo và khởi tạo một đối tượng FlashLamp.
• Lắp pin cho đèn pin.
• Bật và tắt đèn pin 10 lần.
• Hiển thị ra màn hình mức năng lượng còn lại trong pin.
CASE STUDY	CASE STUDY
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 43

-- 43 of 51 --

/**
* FlashLamp.java
*/
public class FlashLamp
{
private boolean status;
private battery;
/**
* Constructor for objects of class FlashLamp
*/
public FlashLamp(){
status=false;
}
/**
* Methods
*/
public void setBattery( battery) {
this.battery=battery;
}
CASE STUDY	CASE STUDY
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 44

-- 44 of 51 --

public void light() {
if(status==true&&battery!=null&&battery.getEnergy
()>0) {
battery.decreaseEnergy();
}
}
public void turnOn() {
if(battery!=null&&battery.getEnergy()>0)
{
status=true;
}
light();
}
public void turnOff() {
status=false;
}
}
Đáp án tham khảo
CASE STUDY	CASE STUDY
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 45

-- 45 of 51 --

Viết chương trình thể hiện sự tương tác giữa hai đối tượng: công tắc và bóng đèn.
Khi công tắc bật hoặc tắt, hiển thị ra màn hình trạng thái của bóng đèn.
Sử dụng các lớp vừa tạo xây dựng chương trình java theo kịch bản sau:
• Khai báo và khởi tạo một đối tượng công tắc và một đối tượng bóng đèn điện.
• Kết nối công tắc với bóng đèn.
• Bật tắt công tắc 10 lần.
• Đáp án tham khảo
BÀI TẬP	BÀI TẬP
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 46

-- 46 of 51 --

CÂU HỎI TRẮC NGHIỆM	CÂU HỎI TRẮC NGHIỆM
Câu 1: Thông điệp là một yêu cầu được gửi tới một đối tượng để thực thi
một hành động hoặc trả về một kết quả.
Câu 2: Phương thức là những mô tả chi tiết về cách thức thực thi hành
động cũng như làm thế nào để có kết quả trả về.
A. Câu 1 đúng, câu 2 sai
B. Câu 1 sai, câu 2 đúng
C. Cả 2 câu đúng
D. Cả 2 câu sai
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 47

-- 47 of 51 --

Sau khi học xong bài này chúng ta đã nắm được các kiến thức sau:
• Thuộc tính và cách thức mô tả thuộc tính của đối tượng trong lớp;
• Phương thức và cách thức mô tả phương thức trong lớp;
• Vấn đề giao tiếp giữa các đối tượng;
• Xây dựng các đối tượng trong chương trình với các thuộc tính và phương
thức cần thiết.
TÓM LƯỢC CUỐI BÀI	TÓM LƯỢC CUỐI BÀI
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 48

-- 48 of 51 --

CÂU HỎI TRẮC NGHIỆM	CÂU HỎI TRẮC NGHIỆM
Đâu là khai báo biến đúng trong java?
(1) rollNumber
(2) $ready_salary
(3) double
(4) $$_
(5) mount#balance
A. 12345
B. 123
C. 124
D. 125
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 49

-- 49 of 51 --

CÂU HỎI THƯỜNG GẶP	CÂU HỎI THƯỜNG GẶP
• Phân biết Unchecked Exception và Checked Exception
Gợi ý:
Checked Exception: Khi một Checked Exception được tung ra thì bắt buộc đoạn
mã xử lý phải bắt ngoại lệ này.
Unchecked Exception: Khi một Unchecked Exception được tung ra lập trình viên
có thể bắt hoặc không bắt ngoại lệ này.
• Phương thực printStackTrace của lớp Exception dùng để làm gì?
• Tại sao không nên catch (Exception ex)?
• Phương thức getMessage() của lớp Exception dùng để làm gì?
• Exception là gì?
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 50

-- 50 of 51 --

THUẬT NGỮ	THUẬT NGỮ
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 51

-- 51 of 51 --
