---
tags: [eTNU, 07 - Lập trình hướng đối tượng [11536]]
---

# BÃ i 3. TÃ­nh bao gÃ³i trong láº­p trÃ¬nh java

BÀI 3	BÀI 3
TÍNH BAO GÓI
TRONG LẬP TRÌNH JAVA
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 1

-- 1 of 27 --

TÌNH HUỐNG DẪN NHẬP	TÌNH HUỐNG DẪN NHẬP
Bài toán: Hệ thống quản lý chuột máy tính
Chủ cửa hàng Nam Việt chuyên cung cấp các loại chuột máy tính muốn xây
dựng một phần mềm để tiện cho việc quản lý. Qua tìm hiểu ta thấy có 2 loại
chuột cơ bản là chuột không dây và chuột có dây chúng thuộc loại chuột quang
hoặc chuột laser.
Một yêu cầu khác là chủ cửa hàng muốn sau khi xây dựng phần mềm này có thể
tái sử dụng lại một số lớp đối tượng để mình tự viết một số chương trình khác.
Vậy theo Anh Chị làm thế nào để có thể phân loại để quản lý được thông tin về
các loại chuột? Và làm sao để có thể tái sử dụng lại một số chương trình đã
được xây dựng?
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 2

-- 2 of 27 --

• Trình bày về tính bao gói trong lập trình hướng đối tượng.
• Mô tả cách tổ chức lớp sử dụng package và cách thức kiểm soát truy xuất
vào các thành phần của đối tượng thông qua các từ khóa (private, public,
protected, default).
• Xây dựng chương trình gồm các lớp với các thành phần sử dụng các từ khóa
truy xuất được tổ chức trong package.
MỤC TIÊU BÀI HỌC	MỤC TIÊU BÀI HỌC
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 3

-- 3 of 27 --

3.1. Giới thiệu về tính bao gói trong lập trình hướng đối tượng.
3.2. Cách thức tổ chức lớp sử dụng Package.
3.3. Cách thức kiểm soát truy xuất vào các thành phần của đối tượng.
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 4
NỘI DUNG BÀI HỌC	NỘI DUNG BÀI HỌC

-- 4 of 27 --

3.1. TÍNH BAO GÓI TRONG LẬP TRÌNH
HƯỚNG ĐỐI TƯỢNG
3.1. TÍNH BAO GÓI TRONG LẬP TRÌNH
HƯỚNG ĐỐI TƯỢNG
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 5

-- 5 of 27 --

Khả năng truy xuất vào các thành phần của một đối tượng trong khi vẫn đảm
bảo các thông tin riêng tư bên trong đối tượng được gọi là tính che giấu thông
tin (hay còn gọi là tính bao gói).
3.1. TÍNH BAO GÓI TRONG LẬP TRÌNH
HƯỚNG ĐỐI TƯỢNG
3.1. TÍNH BAO GÓI TRONG LẬP TRÌNH
HƯỚNG ĐỐI TƯỢNG
Chương trình quản lý chuột
được đóng gói trong đĩa CD.
Người sử dụng có thể sử dụng
dữ liệu được đóng gói.
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 6

-- 6 of 27 --

3.2. TỔ CHỨC LỚP TRONG CÁC PACKAGE	3.2. TỔ CHỨC LỚP TRONG CÁC PACKAGE
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 7

-- 7 of 27 --

3.2. TỔ CHỨC LỚP TRONG CÁC PACKAGE	3.2. TỔ CHỨC LỚP TRONG CÁC PACKAGE
3.2.1. Package và cách thức tổ chức các lớp trong Java.
3.2.2. Truy xuất vào các lớp trong package.
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 8

-- 8 of 27 --

3.2.1. PACKAGE VÀ CÁCH THỨC
TỔ CHỨC LỚP VÀO PACKAGE
3.2.1. PACKAGE VÀ CÁCH THỨC
TỔ CHỨC LỚP VÀO PACKAGE
• Khi số lượng lớp có trong một ứng dụng
tăng lên có thể nảy sinh các vấn đề:
➢ Tìm kiếm;
➢ Tên lớp dài;
➢ Vấn đề lớp trùng tên;
➢ Chia sẻ, tái sử dụng và tích hợp.
• Java cho phép tổ chức các lớp vào các
package. Package là cơ chế tổ chức lớp
giống như tổ chức cây thư mục trong
máy tính.
Với bài tập tình huống có thể tổ
chức quản lý loại chuột như trên
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 9

-- 9 of 27 --

Tổ chức file trong thư mục Tổ chức lớp trong package
GeniusMouse.java
package ChuotDay.ChuotLaser; public
class GeniusMouse{}
RazerNageMouse.java
package ChuotDay.ChuotQuang;
public class RazerNageMouse{}
GeniusMouse.java
package ChuotKhongDay.ChuotLaser;
public class GeniusMouse{}
RazerNagaMouse.java
package ChuotKhongDay.ChuotQuang;
public class RazerNagaMouse{}
Sử dụng từ khóa package ở dòng đầu tiên của file mã nguồn java, theo sau là
tên package.
3.2.1. PACKAGE VÀ CÁCH THỨC
TỔ CHỨC LỚP VÀO PACKAGE
3.2.1. PACKAGE VÀ CÁCH THỨC
TỔ CHỨC LỚP VÀO PACKAGE
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 10

-- 10 of 27 --

• Sử dụng từ khóa import:
package demo;
import ChuotDay.ChuotLaser.GeniusMouse;
public class
PackageDemo{ public
void runDemo {
GeniusMouse s=new GeniusMouse();
ChuotKhongDay.ChuotLaser.GeniusMouse gen
= new
ChuotKhongDay.ChuotLaser.GeniusMouse();
}
}
• Sử dụng tên đầy đủ của một lớp khi có sự xung đột về tên lớp.
3.2.2. TRUY XUẤT VÀO CÁC LỚP TRONG PACKAGE	3.2.2. TRUY XUẤT VÀO CÁC LỚP TRONG PACKAGE
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 11

-- 11 of 27 --

• Nền tảng java cung cấp cho lập trình viên một tập các Java API cơ bản để lập
trình ứng dụng.
• Các gói cơ bản:
➢ java: chứa các gói thư viện chuẩn của java.
▪ java.lang: các lớp thư viện mặc định được import trong chương trình
java.
▪ java.util: các lớp tiện ích. Ví dụ lớp Scanner giới thiệu trong bài 1.
➢ javax: chứa các gói thư viện chuẩn mở rộng
• Các gói này được nén vào trong file jar đặt trong thư mục lib của JDK. Khi sử
dụng cần cung cấp CLASSPATH dẫn tới.
• Sử dụng công cụ jar của Java người dùng có thể tự nén các lớp trong chương
trình thành một file jar duy nhất tiện cho việc chia sẻ và cài đặt.
3.2.3. CÁC PACKAGE XÂY DỰNG SẴN	3.2.3. CÁC PACKAGE XÂY DỰNG SẴN
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 12

-- 12 of 27 --

/**
* Write a description of class Client here.
* Client.java
*/
import java.util.Scanner;
import ChuotDay.ChuotLaser.GeniusMouse;
public class Client {
public void inputMouse() {
Scanner scan = new Scanner(System.in);
System.out.println("Name Mouse: ");
String nameMouse = scan next();
GeniusMouse gen = new GeniusMouse(nameMouse);
System.out.println("Name of genius mouse: " +
gen.toString());
}
}
Đáp án tham khảo
3.2.3. CÁC PACKAGE XÂY DỰNG SẴN	3.2.3. CÁC PACKAGE XÂY DỰNG SẴN
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 13

-- 13 of 27 --

3.3. KIỂM SOÁT TRUY XUẤT	3.3. KIỂM SOÁT TRUY XUẤT
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 14

-- 14 of 27 --

3.3. KIỂM SOÁT TRUY XUẤT	3.3. KIỂM SOÁT TRUY XUẤT
Các từ khóa truy xuất:
• Sử dụng từ khóa truy xuất private
• Sử dụng từ khóa truy xuất public
• Sử dụng từ khóa truy xuất <default>
• Bảng tổng kết.
• Các từ khóa truy xuất được dùng để điều khiển cách thức truy cập vào các
thành phần trong một lớp.
• Các từ khóa truy xuất cũng quyết định xem một thành phần của lớp này có
được truy xuất bởi một thành phần của lớp khác hay không.
• Java cung cấp các mức truy xuất tương ứng với các từ khóa sau:
➢ public
➢ private
➢ <default>: không chỉ định từ khóa truy xuất
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 15

-- 15 of 27 --

• Từ khóa public tạo ra mức độ truy
xuất lớn nhất.
• Từ khóa public được áp dụng cho
lớp, interface, trường, hàm tạo và
phương thức.
➢ Áp dụng cho lớp hoặc interface:
Có thể truy xuất vào lớp, interface
này từ các gói khác.
➢ Áp dụng cho trường, hàm tạo và
phương thức: Có thể truy xuất
vào các thành phần này từ các
lớp khác.
package mouse.wiredmouse;
public class GeniusMouse {
public String name;
private String publisher;
String description;
public GeniusMouse() {}
public GeniusMouse(String
name, String publisher, String
description) {
this.name = name;
this.publisher =
publisher;
this.description =
description;
}
@Override
public String toString() {
return "Name: " +
this.name;
}
}
3.3.1. SỬ DỤNG TỪ KHÓA PUBLIC	3.3.1. SỬ DỤNG TỪ KHÓA PUBLIC
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 16

-- 16 of 27 --

• Từ khóa tạo ra mức độ truy xuất hẹp
nhất.
• Từ khóa private có thể áp dụng
cho lớp, interface, trường, hàm tạo và
phương thức.
➢ Áp dụng cho lớp và interface:
Không thể truy xuất vào các
lớp, interface này từ các gói
khác.
➢ Áp dụng cho trường, hàm tạo
và phương thức: Không thể
truy xuất vào được các thành
phần này từ các lớp khác.
package mouse.wiredmouse;
public class GeniusMouse {
public String name;
private String publisher;
String description;
public GeniusMouse() {}
public GeniusMouse(String
name, String publisher, String
description) {
this.name = name;
this.publisher =
publisher;
this.description =
description;
}
@Override
public String toString() {
return "Name: " +
this.name;
}
}
3.3.2. SỬ DỤNG TỪ KHÓA PRIVATE	3.3.2. SỬ DỤNG TỪ KHÓA PRIVATE
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 17

-- 17 of 27 --

3.3.3. SỬ DỤNG CHỈ THỊ TRUY XUẤT MẶC ĐỊNH
<DEFAULT>
3.3.3. SỬ DỤNG CHỈ THỊ TRUY XUẤT MẶC ĐỊNH
<DEFAULT>
• Khi không chỉ định từ khóa truy xuất thì
java sẽ áp dụng chỉ thị truy xuất mặc
định default.
• Chỉ thị truy xuất mặc định có thể áp
dụng cho lớp, interface, trường, hàm
tạo và phương thức.
➢ Áp dụng cho lớp, interface: Chỉ
truy xuất được các lớp, interface
này khi cùng một package.
➢ Áp dụng cho trường, hàm tạo,
phương thức: Chỉ truy xuất được từ
các lớp trong cùng một package.
package mouse.wiredmouse;
public class GeniusMouse {
public String name;
private String publisher;
String description;
public GeniusMouse() {}
public GeniusMouse(String
name, String publisher, String
description) {
this.name = name;
this.publisher =
publisher;
this.description =
description;
}
@Override
public String toString() {
return "Name: " +
this.name;
}
}
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 18

-- 18 of 27 --

/**
* Write a description of class Client here.
* Client.java
* @author (your name)
* @version (a version number or a date)
*/
public class Client {
public static void demoStudent() {
CD objCD = new CD("MAXELL", "DVD-R", 10);
System.out.println("speed: " + objCD.speed);
System.out.println(“publisher: " + objCD.publisher);
}
}
speed: 10
Exception in thread "main" java.lang.RuntimeException:
Uncompilable source code - publisher has private access in CD
at Client.main(Client.java:5)
Java Result: 1
VÍ DỤ	VÍ DỤ
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 19

-- 19 of 27 --

CÂU HỎI THẢO LUẬN	CÂU HỎI THẢO LUẬN
Bổ từ public và protected có gì khác nhau.
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 20

-- 20 of 27 --

CASE STUDY	CASE STUDY
Mô phỏng sự hoạt động của đồng hồ điện tử:
Lớp các đối tượng đồng hồ lấy tên là DigitalClock, với những đặc điểm được
mô tả như sau:
• Có khả năng hiển thị giờ, phút, giây theo định dạng: hh:mm:ss
• Có khả năng thay đổi trạng thái giờ, phút, giấy sau mỗi lần chạy.
• Một đối tượng đầu cuối sẽ sử dụng đối tượng đồng hồ và chạy trong
khoảng 1000s.
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 21

-- 21 of 27 --

Elements Visible in
Access
modifier Class Package Subclass Outside
package
public yes yes yes yes
protected yes yes yes no
private yes no no no
no modifier yes yes no no
BẢNG TÓM TẮT	BẢNG TÓM TẮT
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 22

-- 22 of 27 --

CÂU HỎI THẢO LUẬN	CÂU HỎI THẢO LUẬN
Vì sao cần sử dụng đến package?
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 23

-- 23 of 27 --

Sau khi học xong bài này chúng ta đã nắm được các kiến thức sau:
• Hiểu được cách tạo gói.
• Sử dụng được gói đã tạo và các gói được cung cấp sẵn.
• Hiểu cách sử dụng các bổ từ truy xuất: private, public, protected, default.
• Xây dựng ứng dụng phân chia trong các gói khác nhau.
TÓM LƯỢC CUỐI BÀI	TÓM LƯỢC CUỐI BÀI
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 24

-- 24 of 27 --

CÂU HỎI TRẮC NGHIỆM	CÂU HỎI TRẮC NGHIỆM
Bạn đang viết một đoạn mã cho 1 lớp, lớp này nằm trong package test và sử
dụng các thành phần trong gói java.util. Lựa chọn đoạn mã để khởi đầu cho file
dữ liệu nguồn.
A. Import java.unit.*;
B. Package test;
import java.util.*;
C. Import java.util.*;
Package test;
D. Package test;
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 25

-- 25 of 27 --

CÂU HỎI THƯỜNG GẶP	CÂU HỎI THƯỜNG GẶP
• Thuộc tính của lớp khi không xác định chính xác với bổ từ truy xuất, thì
sẽ lấy bổ từ nào là mặc định?
Gợi ý: Thuộc bổ từ mặc định default.
• Bổ từ public và protected có gì khác nhau?
• Tại sao không nên sử dụng java.util.*; mà nên sử dụng java.util.Scanner;?
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 26

-- 26 of 27 --

THUẬT NGỮ	THUẬT NGỮ
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 27

-- 27 of 27 --
