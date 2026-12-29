---
tags: [eTNU, 07 - Lập trình hướng đối tượng [11536]]
---

# BG TEXT_Láº­p trÃ¬nh hÆ°á»ng Äá»i tÆ°á»£ng

1
BÀI 1: GIỚI THIỆU VỀ LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG
VÀ NGÔN NGỮ JAVA
Nội dung của chương này tập trung trình bày các vấn đề chính về ngôn ngữ lập trình Java:
• Lịch sử ra đời và phát triển của Java
• Kiến trúc tổng quát một chương trình xây dựng trên Java
• Các toán tử và các cấu trúc dữ liệu cơ bản trên Java
• Các cấu trúc lệnh của Java
1.1 Lịch sử phát triển của ngôn ngữ Java
1.1.1 Java
Năm 1991, một nhóm kỹ sư của Sun Microsystems muốn lập trình để điều khiển các thiết
bị điện tử như tivi, máy giặt, lò nướng… Ban đầu, họ định dùng C và C++ nhưng trình biên dịch
C/C++ lại phụ thuộc vào từng loại CPU. Do đó, họ đã bắt tay vào xây dựng một ngôn ngữ chạy
nhanh, gọn, hiệu quả, độc lập thiết bị và ngôn ngữ “Oak” ra đời và vào năm 1995, sau đó được
đổi tên thành Java.
Ngôn ngữ lập trình Java được Sun Microsystems đưa ra giới thiệu vào tháng 6 năm 1995
và đã nhanh chóng trở thành một ngôn ngữ lập trình của các lập trình viên chuyên nghiệp. Java
được xây dựng dựa trên nền tảng của C và C++ nghĩa là Java sử dụng cú pháp của C và đặc trưng
hướng đối tượng của C++. Java là ngôn ngữ vừa biên dịch vừa thông dịch. Đầu tiên mã nguồn
được biên dịch thành dạng bytecode. Sau đó được thực thi trên từng loại máy nhờ trình thông
dịch. Mục tiêu của các nhà thiết kế Java là cho phép người lập trình viết chương trình một lần
nhưng có thể chạy trên các nền phần cứng khác nhau.
Ngày nay, Java được sử dụng rộng rãi, không chỉ để viết các ứng dụng trên máy cục bộ hay
trên mạng mà còn để xây dựng các trình điều khiển thiết bị di động, PDA, …
1.1.2 Đặc trưng của ngôn ngữ Java
Ngôn ngữ Java có những đặc trưng cơ bản sau:
• Đơn giản
• Hướng đối tượng
• Độc lập phần cứng và hệ điều hành
• Mạnh mẽ
• Bảo mật
• Phân tán
• Đa luồng
• Linh động

-- 1 of 89 --

2
Đơn giản
Những người thiết kế mong muốn phát triển một ngôn ngữ dễ học và quen thuộc với đa số
người lập trình. Do vậy Java loại bỏ các đặc trưng phức tạp của C và C++ như:
• Loại bỏ thao tác con trỏ, thao tác định nghĩa chồng toán tử (operator overloading)…
• Không cho phép đa kế thừa (Multi-inheritance) mà sử dụng các giao diện (interface)
• Không sử dụng lệnh “goto” cũng như file header (.h).
• Loại bỏ cấu trúc “struct” và “union”.
Hướng đối tượng
Java là ngôn ngữ lập trình hoàn toàn hướng đối tượng:
• Mọi thực thể trong hệ thống đều được coi là một đối tượng, tức là một thể hiện cụ thể
của một lớp xác định.
• Tất cả các chương trình đều phải nằm trong một class nhất định.
• Không thể dùng Java để viết một chức năng mà không thuộc vào bất kì một lớp nào. Tức
là Java không cho phép định nghĩa dữ liệu và hàm tự do trong chương trình.
Độc lập phần cứng và hệ điều hành
Đối với các ngôn ngữ lập trình truyền thống như C/C++, phương pháp biên dịch được thực
hiện như sau (Hình 3.1): Với mỗi một nền phần cứng khác nhau, có một trình biên dịch khác nhau
để biên dịch mã nguồn chương trình cho phù hợp với nền phần cứng ấy. Do vậy, khi chạy trên
một nền phần cứng khác, bắt buộc phải biên dịch lại mà nguồn.
Hình 1.1 Cách biên dịch truyền thống
Đối các chương trình viết bằng Java, trình biên dịch Javac sẽ biên dịch mã nguồn thành
dạng bytecode. Sau đó, khi chạy chương trình trên các nền phần cứng khác nhau, máy ảo Java
dùng trình thông dịch Java để chuyển mã bytecode thành dạng chạy được trên các nền phần cứng
tương ứng. Do vậy, khi thay đổi nền phần cứng, không phải biên dịch lại mã nguồn Java. Hình
3.2 minh hoạ quá trình biên dịch và thông dịch mã nguồn Java.

-- 2 of 89 --

3
Hình 1.2 Dịch chương trình Java
Mạnh mẽ
Java là ngôn ngữ yêu cầu chặt chẽ về kiểu dữ liệu:
• Kiểu dữ liệu phải được khai báo tường minh.
• Java không sử dụng con trỏ và các phép toán con trỏ.
• Java kiểm tra việc truy nhập đến mảng, chuỗi khi thực thi để đảm bảo rằng các truy nhập
đó không ra ngoài giới hạn kích thước mảng.
• Quá trình cấp phát, giải phóng bộ nhớ cho biến được thực hiện tự động, nhờ dịch vụ thu
nhặt những đối tượng không còn sử dụng nữa (garbage collection).
• Cơ chế bẫy lỗi của Java giúp đơn giản hóa qúa trình xử lý lỗi và hồi phục sau lỗi.
Bảo mật
Java cung cấp một môi trường quản lý thực thi chương trình với nhiều mức để kiểm soát
tính an toàn:
− Ở mức thứ nhất, dữ liệu và các phương thức được đóng gói bên trong lớp. Chúng chỉ
được truy xuất thông qua các giao diện mà lớp cung cấp.
− Ở mức thứ hai, trình biên dịch kiểm soát để đảm bảo mã là an toàn, và tuân theo các
nguyên tắc của Java.
− Mức thứ ba được đảm bảo bởi trình thông dịch. Chúng kiểm tra xem bytecode có đảm
bảo các qui tắc an toàn trước khi thực thi.
− Mức thứ tư kiểm soát việc nạp các lớp vào bộ nhớ để giám sát việc vi phạm giới hạn
truy xuất trước khi nạp vào hệ thống.
Phân tán
Java được thiết kế để hỗ trợ các ứng dụng chạy trên mạng bằng các lớp Mạng (java.net).
Hơn nữa, Java hỗ trợ nhiều nền chạy khác nhau nên chúng được sử dụng rộng rãi như là công cụ
phát triển trên Internet, nơi sử dụng nhiều nền khác nhau.
Đa luồng
Chương trình Java cung cấp giải pháp đa luồng (Multithreading) để thực thi các công việc
cùng đồng thời và đồng bộ giữa các luồng.

-- 3 of 89 --

4
Linh động
Java được thiết kế như một ngôn ngữ động để đáp ứng cho những môi trường mở. Các
chương trình Java chứa rất nhiều thông tin thực thi nhằm kiểm soát và truy nhập đối tượng lúc
chạy. Điều này cho phép khả năng liên kết động mã.
1.1.3 Cài đặt Java
Quá trình cài đặt môi trường Java trên máy bao gồm ba bước:
 Copy bộ cài đặt
 Chạy chương trình cài đặt
 Cập nhật biến môi trường
Copy bộ cài đặt
Có thể copy từ đĩa CD hoặc tải xuống miễn phí tại địa chỉ web site của nhóm Java:
http://www.java.sun.com/downloads/
Chạy chương trình cài đặt
Chạy tập tin vừa copy (hoặc vừa tải về). Chọn thư mục cài đặt, thư mục mặc định là:
C:\jdk1.5 (với phiên bản JDK1.5)
Cập nhật biến môi trường
Cập nhật biến môi trường (PATH) giúp việc thực thi và biên dịch mã Java có thể tiến hành
ở bất cứ một thư mục nào. Để cập nhật biến PATH, cần thêm đường dẫn đầy đủ của thư mục java
vừa cài đặt (C:\jdk1.5\bin) vào cuối của giá trị biến này.
− Đối với WindowsNT, WinXP khởi động Control Panel, chọn System,
chọn Environment (hoặc click chuột phải vào My Computer, chọn Properties,
chọn Advanced, click vào Environment Variables), click vào biến PATH trong phần
User Variables và System Variables. Sau đó, thêm vào cuối nội dung biến hiện có
dòng sau (phải có dấu chấm phẩy):
;C:\jdk1.5\bin
− Đối với Windows98/95, chọn START, chọn RUN, nhập dòng sysedit vào ô lệnh, nhấn
OK, chọn cửa sổ của AUTOEXEC.BAT. Tìm dòng khai báo biến PATH, nếu không có, thêm vào
một dòng mới theo mẫu: SET PATH=C:\jdk1.5\bin. Nếu có sẵn biến PATH, thêm vào
cuối dòng này nội dung:
;C:\jdk1.5\bin
1.2 Kiến trúc chương trình xây dựng trên Java
1.2.1 Kiến trúc chương trình Java
Dạng cơ bản của một tập tin mã nguồn Java có cấu trúc như sau :

-- 4 of 89 --

5
package packageName; // Khai báo tên gói, nếu có
import java.awt.*; // Khai báo tên thư viện sẵn có, nếu cần
dùng
class className // Khai báo tên lớp
{
/* Đây là dòng ghi chú */
int var; // Khai báo biến
public void methodName() // Khai báo tên phương thức {
/* Phần thân của phương thức */
statement (s); // Lệnh thực hiện
}
}
Một tệp mã nguồn Java có thể có ba phần chính:
− Phần khai báo tên gói (khối) bằng từ khoá package.
− Phần khai báo thư viện tham khảo bằng từ khoá import.
− Phần khai báo nội dung lớp bằng từ khoá class.
Khai báo Package
Package được dùng để đóng gói các lớp trong chương trình lại với nhau thành một khối.
Đây là một cách hữu hiệu để lưu trữ các lớp gần giống nhau hoặc có cùng một module thành một
khối thống nhất.
Cú pháp khai báo tên gói bằng từ khoá package:
package <Tên gói>;
Để đặt tên package trong chương trình, người ta có thể tiến hành như đặt tên thư mục trên
ổ đĩa. Nghĩa là bắt dầu bằng tên có phạm vi lớn, cho đến các tên có phạm vi nhỏ, cuối cùng là tên
các gói trực tiếp chứa các lớp. Phạm vi đặt tên gói, trên thực tế, được tiến hành theo thứ tự phạm
vi lớn đến nhỏ như sau:
 Tên tổ chức
 Tên công ty
 Tên dự án
 Tên modul trong dự án
 Tên các chức năng trong modul.
Ví dụ:
 Tên miền của công ty là syz.com

-- 5 of 89 --

6
 Tên dự án là pro
 Dự án có hai modul là mod1 và mod2
 Modul mod1 có hai chức năng là kết nối cơ sở dữ liệu connection và biểu diễn dữ liệu
bean.
 Modul mod2 có hai chức năng là giao tiếp interface và xử lí yêu cầu process.
Khi đó, cấu trúc khối của dự án được mô tả như hình 3.3
Hình 1.3: Kiến trúc khối của dự án
Khi đó, trong chức năng bean có lớp User, thì phải khai báo tên khối trong lớp này như sau:
package com.syz.pro.mod1.bean;
Ưu điểm của package:
 Cho phép nhóm các lớp vào với nhau thành các đơn vị nhỏ hơn. Việc thao tác trên các
đơn vị khối sẽ gọn hơn thao tác trên một tập các lớp.
• Tránh việc xung đột khi đặt tên lớp. Vì các lớp không cùng package thì có thể đặt tên
trùng nhau. Khi số lượng lớp của chương trình quá lớn ta có thể tránh phải đặt tên khác nhau cho
các lớp bằng cách đặt chúng vào các package khác nhau.
• Cho phép bảo vệ các lớp. Khi chương trình lớn, việc chia nhỏ chương trình thành các
package sẽ thuận lợi hơn cho việc quản lí và phát triển.
• Tên gói còn được dùng để định danh lớp trong ứng dụng.
Lưu ý:
• Dòng lệnh khai báo tên khối phải được đặt đầu tiên trong tện tin mã chương trình.
• Chỉ được khai báo tối đa một tên khối đối với mỗi tệp mã nguồn Java.
• Các tệp tin của các lớp nằm cùng gói ứng dụng phải được lưu trong cùng một thư mục
(tên thư mục là tên khối) theo cấu trúc khối của dự án.

-- 6 of 89 --

7
• Tên khối nên đặt theo chữ thường vì tên khối sẽ là tên thư mục tương ứng trong ổ đĩa,
tránh nhầm lẫn với tên các tệp tin là tên các lớp của chương trình.
• Khi không phân chia chương trình thành khối (chương trình đơn giản), không cần thiết
phải khai báo tên khối ở đầu chương trình.
Khai báo thư viện
Khai báo thư viện để chỉ ra những thư viện đã được định nghĩa sẵn mà chương trình sẽ tham
khảo tới. Cú pháp khai báo thư viện với từ khoá import như sau:
import <Tên thư viện>;
Java chuẩn cung cấp một số thư viện như sau:
• java.lang: cung cấp các hàm thao tác trên các kiểu dữ liệu cơ bản, xử lí lỗi và ngoại lệ,
xử lí vào ra trên các thiết bị chuẩn như bàn phím và màn hình.
• java.applet: cung cấp các hàm cho xây dựng các applet
• java.awt: cung cấp các hàm cho xây dựng các ứng dụng đồ hoạ với các thành phần giao
diện multi media
• java.io: cung cấp các hàm xử lí vào/ra trên các thiêt bị chuẩn và các thiết bị ngoại vi.
• java.util: cung cấp các hàm tiện ích trong xử lí liên quan đến các kiểu dữ liệu có cấu
trúc như Date, Stack, Vector.
Ví dụ, nếu trong chương trình cần đến các thao tác chuyển kiểu đổi dữ liệu tường minh (từ
kiểu string sang kiểu int), thì ta sẽ phải tham khảo thư viện java.lang:
import java.lang.*;
Lưu ý:
• Nếu muốn khai báo tham khảo nhiều thư viện, phải khai báo tham khảo mỗi thư viện với
một từ khoá import.
• Nếu chỉ tham khảo một vài lớp trong một thư viện, nên chỉ rõ tham khảo lớp nào, thay
vì phải khai báo tham khảo cả gói (bằng kí hiệu “*”) vì tham khảo cả gói sẽ tăng kích cỡ tệp tin
class sau khi biên dịch.
• Nếu không tham khảo thư viện nào, không cần thiết phải khai báo các tham khảo với từ
khoá import.
Khai báo lớp
Phần thứ ba là phần khai báo lớp và nội dung của lớp, phần này luôn bắt buộc phải có đối
với một tệp mã nguồn Java:
• Khai báo tên lớp với từ khoá class.
• Khái báo các thuộc tính của lớp.
• Khai báo các phương thức của lớp
Việc khai báo lớp với các thuộc tính và phương thức sẽ được trình bày chi tiết trong chương
4.

-- 7 of 89 --

8
1.2.2 Chương trình Java đầu tiên
Chương trình sau đây cho phép hiển thị một thông điệp (Nằm trong tệp mã nguồn First.java):
Chương trình 3.1
package vidu.chuong3;
// Đây là chương trình “First.java”
class First
{
public static void main(String args[])
{
System.out.println(“Hello World”);
}
}
Để biên dịch mã nguồn, ta sử dụng trình biên dịch javac. Trình biên dịch xác định tên của
file nguồn tại dòng lệnh như mô tả dưới đây (giả sử đang ở thư mục chứa package vidu và biến
môi trường PATH đã được thiết lập đúng qui cách):
>javac vidu/chuong3/First.java
Trình dịch javac tạo ra file First.class chứa các mã “bytecodes”. Những mã này chưa thể
thực thi được. Để chương trình thực thi được ta cần dùng trình thông dịch “java interpreter” với
lệnh java. Lệnh được thực hiện như sau:
>javac vidu.chuong3.First
Kết quả sẽ hiển thị trên màn hình như sau:
Hello World
1.2.3 Phân tích chương trình đầu tiên
Trong Java, tất cả mã lệnh đều phải được tổ chức vào trong một lớp nhất định. Do đó, mỗi
tệp tin mã nguồn xác định ít nhất một lớp Java và tên tệp tin phải trùng với tên lớp. Java phân biệt
chữ hoa và chữ thường, cho nên tên tập tin của chương trình trên phải trùng với tên lớp: First.java.
package vidu.chuong3;
Đây là dòng khai báo tên khối của chương trình, vì tên khối của chương trình được đặt theo
hai mức:
• Mức thứ nhất là kiểu bài: ví dụ (vidu) hoặc bài tập (baitap).
• Mức thứ hai là tên của chương: chuong3, chuong4, chuong5, chuong6.
Vì đây là ví dụ, nằm ở chương 3 nên thuộc vào gói vidu.chuong3. Đồng thời, tệp tin
First.java sẽ nằm trong thư mục: ../vidu/chuong3/.

-- 8 of 89 --

9
Chương trình này không tham khảo thư viện nào nên không cần lệnh import nào.
// Đây là chương trình “First.java”
Ký hiệu “// ” dùng để chú thích dòng lệnh. rình biên dịch sẽ bỏ qua dòng chú thích này.
Java hỗ trợ hai loại chú thích:
• Loại chú thích trên một dòng, dùng “//”. Trình biên dịch sẽ bỏ qua nội dung bắt đầu từ
kí hiệu “//” cho đến hết dòng lệnh chứa nó.
• Loại chú thích trên nhiều dòng có thể bắt đầu với “/*” và kết thúc với “*/”. Trình biên
dịch sẽ bỏ qua nội dung nằm giữa hai kí hiệu này.
Dòng kế tiếp khai báo lớp có tên First: Bắt đầu với từ khoá class, kế đến là tên lớp class
First
Một định nghĩa lớp nằm trọn vẹn giữa hai ngoặc móc mở “{“ và đóng “}”. Các ngoặc này
đánh dấu bắt đầu và kết thúc một khối lệnh.
public static void main(String args[ ])
Đây là phương thức chính, từ đây chương trình bắt đầu việc thực thi của mình. Tất cả các
ứng dụng java đều sử dụng một phương thức main này.
• Từ khoá public là một chỉ định truy xuất. Nó cho biết thành viên của lớp có thể được
truy xuất từ bất cứ đâu trong chương trình.
• Từ khoá static cho phép main được gọi tới mà không cần tạo ra một thể hiện (instance)
của lớp. Nó không phụ thuộc vào các thể hiện của lớp được tạo ra.
• Từ khoá void thông báo cho máy tính biết rằng phương thức sẽ không trả lại bất cứ giá
trị nào khi thực thi chương trình.
• String args[] là tham số dùng trong phương thức main. Khi không có một thông tin
nào được chuyển vào main, phương thức được thực hiện với các dữ liệu rỗng – không có gì trong
dấu ngoặc đơn.
• System.out.println(“Hello World”); Dòng lệnh này hiển thị chuỗi “Hello World” trên
màn hình. Lệnh println() cho phép hiển thị chuỗi được truyền vào lên màn hình.
Truyền đối số trong dòng lệnh
Chương trình 1.2 minh hoạ các tham số (argument) của các dòng lệnh được tiếp nhận như
thế nào trong phương thức main.

-- 9 of 89 --

10
Chương trình 1.2
package vidu.chuong2;
class PassArgument{
public static void main(String args[])
{
System.out.println(“ his is what the main method received”);
System.out.println(args[0]);
System.out.println(args[1]);
System.out.println(args[2]);
}
}
Biên dịch chương trình:
>javac PassArgumet.java
Thực thi chương trình với dòng lệnh:
>java PassArgument A 123 B1
Sẽ thu được trên màn hình kết quả:
This is what the main method received
A
123
B1
1.3 Các kiểu dữ liệu và toán tử trên Java
1.3.1 Khai báo biến
Cú pháp khai báo biến:
dataType varName;
Trong đó, dataType là kiểu dữ liệu của biến, varName là tên biến. Trong Java, việc đặt tên
biến phải tuân theo các quy tắc sau:
• Chỉ được bắt đầu bằng một kí tự (chữ), hoặc một dấu gạch dưới , hoặc một kí tự dollar
• Không có khoảng trắng giữa tên
• Bắt đầu từ kí tự thứ hai, có thể dùng các kí tự (chữ), chữ số, dấu dollar, dấu gạch dưới
• Không trùng với các từ khoá
• Có phân biệt chữ hoa chữ thường

-- 10 of 89 --

11
Phạm vi hoạt động của biến
Một biến có phạm vi hoạt động trong toàn bộ khối lệnh mà nó được khai báo. Một khối lệnh
bắt đầu bằng dấu “{” và kết thúc bằng dấu “}”:
• Nếu biến được khai báo trong một cấu trúc lệnh điều khiển, biến đó có phạm vi hoạt
động trong khối lệnh tương ứng.
• Nếu biến được khai báo trong một phương thức (Không nằm trong khối lệnh nào), biến
đó có phạm vi hoạt động trong phương thức tương ứng: có thể được sử dụng trong tất cả các khối
lệnh của phương thức.
• Nếu biến được khai báo trong một lớp (Không nằm trong trong một phương thức nào),
biến đó có phạm vi hoạt động trong toàn bộ lớp tương ứng: có thể được sử dụng trong tất cả các
phương thức của lớp.
1.3.2 Kiểu dữ liệu
Trong Java, kiểu dữ liệu được chia thành hai loại:
• Các kiểu dữ liệu cơ bản
• Các kiểu dữ liệu đối tượng
Kiểu dữ liệu cơ bản
Java cung cấp các kiểu dữ liệu cơ bản như sau:
byte: Dùng để lưu dữ liệu kiểu số nguyên có kích thước một byte (8 bít). Phạm vi biểu
diễn giá trị từ -128 đến 127. Giá trị mặc định là 0.
char: Dùng để lưu dữ liệu kiểu kí tự hoặc số nguyên không âm có kích thước 2 byte (16
bít). Phạm vi biểu diễn giá trị từ 0 đến u\ffff. Giá trị mặc định là 0.
boolean: Dùng để lưu dữ liệu chỉ có hai trạng thái đúng hoặc sai (độ lớn chỉ có 1 bít).
Phạm vi biểu diễn giá trị là {“True”, “False”}. Giá trị mặc định là False.
short: Dùng để lưu dữ liệu có kiểu số nguyên, kích cỡ 2 byte (16 bít). Phạm vi biểu diễn
giá trị từ - 32768 đến 32767. Giá trị mặc định là 0.
int: Dùng để lưu dữ liệu có kiểu số nguyên, kích cỡ 4 byte (32 bít). Phạm vi biểu diễn giá
trị từ -2,147,483,648 đến 2,147,483,647. Giá trị mặc định là 0.
float: Dùng để lưu dữ liệu có kiểu số thực, kích cỡ 4 byte (32 bít). Giá trị mặc định là 0.0f.
double: Dùng để lưu dữ liệu có kiểu số thực có kích thước lên đến 8 byte. Giá trị mặc định
là 0.00d
long: Dùng để lưu dữ liệu có kiểu số nguyên có kích thước lên đến 8 byte. Giá trị mặc định
là 0l.
Kiểu dữ liệu đối tượng
Trong Java, có 3 kiểu dữ liệu đối tượng:
Array: Một mảng của các dữ liệu cùng kiểu

-- 11 of 89 --

12
class: Dữ liệu kiểu lớp đối tượng do người dùng định nghĩa. Chứa tập các thuộc tính và
phương thức.
interface: Dữ liệu kiểu lớp giao tiếp do người dùng định nghĩa. Chứa các phương thức của
giao tiếp.
Ép kiểu (Type casting)
Ví dụ, nhiều khi gặp tình huống cần cộng một biến có dạng integer với một biến có dạng
float. Để xử lý tình huống này, Java sử dụng tính năng ép kiểu (type casting) của C/C++. Đoạn
mã sau đây thực hiện phép cộng một giá trị dấu phẩy động (float) với một giá trị nguyên (integer).
float c = 35.8f;
int b = (int)c + 1;
Đầu tiên giá trị dấu phảy động c được đổi thành giá trị nguyên 35. Sau đó nó được cộng với
1 và kết quả là giá trị 36 được lưu vào b.
Trong Java có hai loại ép kiểu dữ liệu:
• Nới rộng (widening): quá trình làm tròn số từ kiểu dữ liệu có kích thước nhỏ hơn sang
kiểu có kích thước lớn hơn. Kiểu biến đổi này không làm mất thông tin. Ví dụ chuyển từ int sang
float. Chuyển kiểu loại này có thế được thực hiện ngầm định bởi trình biên dịch.
• Thu hẹp (narrowwing): quá trình làm tròn số từ kiểu dữ liệu có kích thước lớn hơn sang
kiểu có kích thước nhỏ hơn. Kiểu biến đổi này có thể làm mất thông tin như ví dụ ở trên. Chuyển
kiểu loại này không thể thực hiện ngầm định bởi trình biên dịch, người dùng phải thực hiện chuyển
kiểu tường minh.
1.3.3 Các toán tử
Java cung cấp các dạng toán tử sau:
• Toán tử số học
• Toán tử bit
• Toán tử quan hệ
• Toán tử logic
• Toán tử điều kiện
• Toán tử gán
Toán tử số học
Các toán hạng của các toán tử số học phải ở dạng số. Các toán hạng kiểu boolean không sử
dụng được, song các toán hạng ký tự cho phép sử dụng loại toán tử này. Một vài kiểu toán tử được
liệt kê trong bảng dưới đây.
Toán tử Mô tả
+ Cộng.
Trả về giá trị tổng hai toán hạng

-- 12 of 89 --

13
- Trừ.
Trả về kết quả của phép trừ.
* Nhân.
Trả về giá trị là tích hai toán hạng.
/ Chia.
Trả về giá trị là thương của phép chia
% Phép lấy modul
Giá trị trả về là phần dư của phép chia
++ Tăng dần
Tăng giá trị của biến lên 1. Ví dụ a++ tương đương với a = a + 1
-- Giảm dần
Giảm giá trị của biến 1 đơn vị. Ví dụ a-- tương đương với a = a - 1
+=
Cộng và gán giá trị
Cộng các giá trị của toán hạng bên trái vào toán hạng bên phải và gán giá trị
trả về vào toán hạng bên trái. Ví dụ c += a tương đương c = c + a
-=
Trừ và gán giá trị
Trừ các giá trị của toán hạng bên trái vào toán toán hạng bên phải và gán giá
trị trả về vào toán hạng bên trái. Ví dụ c-=a tương đương với c = c - a
*=
Nhân và gán
Nhân các giá trị của toán hạng bên trái với toán hạng bên phải và gán giá trị
trả về vào toán hạng bên trái. Ví dụ c *= a tương đương c = c*a
/=
Chia và gán
Chia giá trị của toán hạng bên trái với toán hạng bên phải và gán giá trị trả
về vào toán hạng bên trái. Ví dụ c /= a tương đương c = c/a
%=
Lấy số dư và gán
Chia giá trị của toán hạng bên trái cho toán toán hạng bên phải và gán giá trị
số dư vào toán hạng bên trái. Ví dụ c %= a tương đương với c = %a
Bảng 3.1 Các toán tử số học
Toán tử Bit
Các toán tử dạng bit cho phép ta thao tác trên từng bit riêng biệt trong các kiểu dữ liệu
nguyên thuỷ.

-- 13 of 89 --

14
Toán tử Mô tả
~
Phủ định bit (NOT)
Trả về giá trị phủ định của một bít.
&
Toán tử AND bít
Trả về giá trị là 1 nếu các toán hạng là 1 và 0 trong các trường hợp khác
|
Toán tử OR bít
Trả về giá trị là 1 nếu một trong các toán hạng là 1 và 0 trong các trường hợp khác
^
Toán tử Exclusive OR bít
Trả về giá trị là 1 nếu chỉ một trong các toán hạng là 1 và trả về 0 trong các trường
hợp khác
>>
Dịch sang phải bít
Chuyển toàn bộ các bít cuả một số sang phải một vị trí, giữ nguyên dấu của số âm.
Toán hạng bên trái là số bị dịch còn số bên phải chỉ số vị trí mà các bít cần dịch.
<<
Dịch sang trái bít
Chuyển toàn bộ các bít cuả một số sang trái một vị trí, giữ nguyên dấu cuả số âm.
Toán hạng bên trái là số bị dịch còn số bên phải chỉ số vị trí mà các bít cần dịch.
Bảng 3.2 Các toán tử Bit
Các toán tử quan hệ
Các toán tử quan hệ kiểm tra mối quan hệ giữa hai toán hạng. Kết quả của một biểu thức có
dùng các toán tử quan hệ là những giá trị Boolean (logic “đúng” hoặc “sai”). Các toán tử quan hệ
được sử dụng trong các cấu trúc điều khiển.
Toán tử Mô tả
= = So sánh bằng
Toán tử này kiểm tra sự tương đương của hai toán hạng
!= So sánh khác
Kiểm tra sự khác nhau của hai toán hạng
> Lớn hơn
Kiểm tra giá trị của toán hạng bên phải lớn hơn toán hạng bên trái hay không
< Nhỏ hơn

-- 14 of 89 --

15
Kiểm tra giá trị của toán hạng bên phải có nhỏ hơn toán hạng bên trái hay không
=
Lớn hơn hoặc bằng
Kiểm tra giá trị của toán hạng bên phải có lớn hơn hoặc bằng toán hạng bên trái
hay không
<=
Nhỏ hơn hoặc bằng
Kiểm tra giá trị của toán hạng bên phải có nhỏ hơn hoặc bằng toán hạng bên trái
hay không
Bảng 3.3 Các toán tử quan hệ
Các toán tử logic
Các toán tử logic làm việc với các toán hạng Boolean. Một vài toán tử kiểu này được chỉ ra
dưới đây
Toán tử Mô tả
&& Và (AND)
Trả về một giá trị “Đúng” (True) nếu chỉ khi cả hai toán tử có giá trị “ True”
|| Hoặc (OR)
Trả về giá trị “True” nếu ít nhất một giá trị là True
^
XOR
Trả về giá trị True nếu và chỉ nếu chỉ một trong các giá trị là True, các trường
hợp còn lại cho giá trị False (sai)
! Toán hạng đơn tử NOT. Chuyển giá trị từ True sang False và ngược lại
Bảng 3.4 Các toán tử logic
Các toán tử điều kiện
Toán tử điều kiện là một loại toán tử đặc biệt vì nó bao gồm ba thành phần cấu thành biểu
thức điều kiện. Cú pháp:
<biểu thức 1> ? <biểu thức 2> : <biểu thức 3>;
• biểu thức 1: Biểu thức logic. Trả trả về giá trị True hoặc False
• biểu thức 2: Là giá trị trả về nếu <biểu thức 1> xác định là True
• biểu thức 3: Là giá trị trả về nếu <biểu thức 1> xác định là False
Toán tử gán

-- 15 of 89 --

16
Toán tử gán (=) dùng để gán một giá trị vào một biến và có thể gán nhiều giá trị cho nhiều
biến cùng một lúc. Ví dụ đoạn lệnh sau gán một giá trị cho biến var và giá trị này lại được gán
cho nhiều biến trên một dòng lệnh đơn.
int var = 20;
int p,q,r,s;
p=q=r=s=var;
Dòng lệnh cuối cùng được thực hiện từ phải qua trái. Đầu tiên giá trị ở biến var được gán
cho ‘s’, sau đó giá trị của ‘s’ được gán cho ‘r’ và cứ tiếp như vậy.
Thứ tự ưu tiên của các toán tử
Các biểu thức được viết ra nói chung gồm nhiều toán tử. Thứ tự ưu tiên quyết định trật tự
thực hiện các toán tử trên các biểu thức. Bảng dưới đây liệt kê thứ tự thực hiện các toán tử trong
Java
Thứ tự Toán tử
1. Các toán tử đơn như +,-,++,--
2. Các toán tử số học và các toán tử dịch như *,/,+,-,<<,>>
3. Các toán tử quan hệ như >,<,>=,<=,= =,!=
4. Các toán tử logic và Bit như &&,||,&,|,^
5. Các toán tử gán như =,*=,/=,+=,-=
Bảng 3.5 Thứ tự ưu tiên các toán tử
Thay đổi thứ tự ưu tiên
Để thay đổi thứ tự ưu tiên trên một biểu thức, bạn có thể sử dụng dấu ngoặc đơn ():
• Phần được giới hạn trong ngoặc đơn được thực hiện trước.
• Nếu dùng nhiều ngoặc đơn lồng nhau thì toán tử nằm trong ngoặc đơn phía trong sẽ
thực thi trước, sau đó đến các vòng phía ngoài.
• Trong phạm vi một cặp ngoặc đơn thì quy tắc thứ tự ưu tiên vẫn giữ nguyên tác dụng.
1.4 Phương pháp tiếp cận của lập trình truyền thống
Lập trình truyền thống đã trải qua hai giai đoạn:
• Giai đoạn sơ khai, khi khái niệm lập trình mới ra đời, là lập trình tuyến tính.
• Giai đoạn tiếp theo, là lập trình hướng cấu trúc.
1.4.1 Lập trình tuyến tính
Đặc trưng cơ bản của lập trình tuyến tính là tư duy theo lối tuần tự. Chương trình sẽ được
thực hiện tuần tự từ đầu đến cuối, lệnh này kế tiếp lệnh kia cho đến khi kết thúc chương trình.
Đặc trưng

-- 16 of 89 --

17
Lập trình tuyến tính có hai đặc trưng:
• Đơn giản: chương trình được tiến hành đơn giản theo lối tuần tự, không phức tạp.
• Đơn luồng: chỉ có một luồng công việc duy nhất, và các công việc được thực hiện tuần
tự trong luồng đó.
Tính chất
• Ưu điểm: Do tính đơn giản, lập trình tuyến tính có ưu điểm là chương trình đơn giản,
dễ hiểu. Lập trình tuyến tính được ứng dụng cho các chương trình đơn giản.
• Nhược điểm: Với các ứng dụng phức tạp, người ta không thể dùng lập trình tuyến tính
để giải quyết.
Ngày nay, lập trình tuyến tính chỉ tồn tại trong phạm vi các modul nhỏ nhất của các phương
pháp lập trình khác. Ví dụ trong một chương trình con của lập trình cấu trúc, các lệnh cũng được
thực hiện theo tuần tự từ đầu đến cuối chương trình con.
1.4.2 Lập trình cấu trúc
Trong lập trình hướng cấu trúc, chương trình chính được chia nhỏ thành các chương trình
con và mỗi chương trình con thực hiện một công việc xác định. Chương trình chính sẽ gọi đến
chương trình con theo một giải thuật, hoặc một cấu trúc được xác định trong chương trình chính.
Các ngôn ngữ lập trình cấu trúc phổ biến là Pascal, C và C++. Riêng C++ ngoài việc có đặc
trưng của lập trình cấu trúc do kế thừa từ C, còn có đặc trưng của lập trình hướng đối tượng. Cho
nên C++ còn được gọi là ngôn ngữ lập trình nửa cấu trúc, nửa hướng đối tượng.
Đặc trưng
Đặc trưng cơ bản nhất của lập trình cấu trúc thể hiện ở mối quan hệ:
Chương trình = Cấu trúc dữ liệu + Giải thuật
Trong đó:
• Cấu trúc dữ liệu là cách tổ chức dữ liệu, cách mô tả bài toán dưới dạng ngôn ngữ lập
trình
• Giải thuật là một quy trình để thực hiện một công việc xác định
Trong chương trình, giải thuật có quan hệ phụ thuộc vào cấu trúc dữ liệu:
• Một cấu trúc dữ liệu chỉ phù hợp với một số hạn chế các giải thuật.
• Nếu thay đổi cấu trúc dữ liệu thì phải thay đổi giải thuật cho phù hợp.
• Một giải thuật thường phải đi kèm với một cấu trúc dữ liệu nhất định.
Tính chất
• Mỗi chương trình con có thể được gọi thực hiện nhiều lần trong một chương trình chính.
• Các chương trình con có thể được gọi đến để thực hiện theo một thứ tự bất kì, tuỳ thuộc
vào giải thuật trong chương trình chính mà không phụ thuộc vào thứ tự khai báo của các chương
trình con.

-- 17 of 89 --

18
• Các ngôn ngữ lập trình cấu trúc cung cấp một số cấu trúc lệnh điều khiển chương trình.
Ưu điểm
• Chương trình sáng sủa, dễ hiểu, dễ theo dõi.
• Tư duy giải thuật rõ ràng.
Nhược điểm
• Lập trình cấu trúc không hỗ trợ việc sử dụng lại mã nguồn: Giải thuật luôn phụ thuộc
chặt chẽ vào cấu trúc dữ liệu, do đó, khi thay đổi cấu trúc dữ liệu, phải thay đổi giải thuật, nghĩa
là phải viết lại chương trình.
• Không phù hợp với các phần mềm lớn: tư duy cấu trúc với các giải thuật chỉ phù hợp
với các bài toán nhỏ, nằm trong phạm vi một modul của chương trình. Với dự án phần mềm lớn,
lập trình cấu trúc tỏ ra không hiệu quả trong việc giải quyết mối quan hệ vĩ mô giữa các modul
của phần mềm.
Vấn đề
Vấn đề cơ bản của lập trình cấu trúc là bằng cách nào để phân chia chương trình chính thành
các chương trình con cho phù hợp với yêu cầu, chức năng và mục đích của mỗi bài toán.
Thông thường, để phân rã bài toán trong lập trình cấu trúc, người ta sử dụng phương pháp
thiết kế trên xuống (top-down).
Phương pháp thiết kế trên xuống (top-down)
Phương pháp thiết kế top-down tiếp cận bài toán theo hướng từ trên xuống dưới, từ tổng
quan đến chi tiết. Theo đó, một bài toán được chia thành các bài toán con nhỏ hơn. Mỗi bài toán
con lại được chia nhỏ tiếp, nếu có thể, thành các bài toán con nhỏ hơn nữa.
Quá trình này còn được gọi là quá trình làm mịn dần. Quá trình làm mịn dần sẽ dừng lại khi
các bài toán con không cần chia nhỏ thêm nữa. Nghĩa là khi mỗi bài toán con đều có thể giải quyết
bằng một chương trình con với một giải thuật đơn giản.
Ví dụ, sử dụng phương pháp top-down để giải quyết bài toán là xây một căn nhà mới. Khi
đó, ta có thể phân rã bài toán theo các bước như sau:
• Ở mức thứ nhất, chia bài toán xây nhà thành các bài toán nhỏ hơn như: làm móng, đổ
cột, đổ trần, xây tường, lợp mái.
• Ở mức thứ hai, phân rã các công việc ở mức thứ nhất: việc làm móng nhà có thể phân
rã tiếp thành các công việc: đào móng, gia cố nền, làm khung sắt, đổ bê tông. Công việc đổ cột
được phần rã thành …
• Ở mức thứ ba, phân rã các công việc của mức thứ hai: việc đào móng có thể phân chia
tiếp thành các công việc: đo đạc, cắm mốc, chăng dây, đào và kiểm tra móng. Việc gia cố nền
được phân rã thành …
Quá trình phân rã có thể dừng ở mức này, bởi vì các công việc con thu được là: đo đạc, cắm
mốc, chăng dây, đào… có thể thực hiện được ngay, không cần chia nhỏ thêm nữa.
Lưu ý:

-- 18 of 89 --

19
• Cùng sử dụng phương pháp top-down với cùng một bài toán, nhưng có thể cho ra nhiều
kết quả khác nhau. Nguyên nhân là do sự khác nhau trong tiêu chí để phân rã một bài toán thành
các bài toán con.
Ví dụ, vẫn áp dụng phương pháp top-down để giải quyết bài toán xây nhà, nhưng nếu sử
dụng một cách khác để phân chia bài toán, ta có thể thu được kết quả khác biệt so với phương
pháp ban đầu:
• Ở mức thứ nhất, chia bài toán xây nhà thành các bài toán nhỏ hơn như: làm phần gỗ,
làm phần sắt, làm phần bê tông và làm phần gạch.
• Ở mức thứ hai, phân rã các công việc ở mức thứ nhất: việc làm gỗ có thể chia thành các
công việc như: xẻ gỗ, gia công gỗ, tạo khung, lắp vào nhà. Việc làm sắt có thể chia nhỏ thành…
Rõ ràng, với cách làm mịn thế này, ta sẽ thu được một kết quả khác hẳn với cách thức đã
thực hiện ở phần trên.
1.5 Phương pháp tiếp cận hướng đối tượng
1.5.1 Phương pháp lập trình hướng đối tượng
Xuất phát từ hai hạn chế chính của phương pháp lập trình cấu trúc:
• Không quản lí được sự thay đổi dữ liệu khi có nhiều chương trình cùng thay đổi một
biến chung. Vấn đề này đặc biệt nghiêm trọng khi các ứng dụng ngày càng lớn, người ta không
thể kiểm soát được sự truy nhập đến các biến dữ liệu chung.
• Không tiết kiệm được tài nguyên con người: Giải thuật gắn liền với cấu trúc dữ liệu, nếu
thay đổi cấu trúc dữ liệu, sẽ phải thay đổi giải thuật, và do đó, phải viết lại mã chương trình từ đầu.
Để khắc phục được hai hạn chế này khi giải quyết các bài toán lớn, người ta xây dựng một
phương pháp tiếp cận mới, là phương pháp lập trình hướng đối tượng, với hai mục đích chính:
• Đóng gói dữ liệu để hạn chế sự truy nhập tự do vào dữ liệu, không quản lí được.
• Cho phép sử dụng lại mã nguồn, hạn chế việc phải viết lại mã từ đầu cho các chương
trình.
Việc đóng gói dữ liệu được thực hiện theo phương pháp trừu tượng hoá đối tượng thành lớp
từ thấp lên cao như sau:
• Thu thập các thuộc tính của mỗi đối tượng, gắn các thuộc tính vào đối tượng tương ứng.
• Nhóm các đối tượng có các thuộc tính tương tự nhau thành nhóm, loại bỏ bớt các thuộc
tính cá biệt, chỉ giữ lại các thuộc tính chung nhất. Đây được gọi là quá trình trừu tượng hoá đối
tượng thành lớp.
• Đóng gói dữ liệu của các đối tượng vào lớp tương ứng. Mỗi thuộc tính của đối tượng trở
thành một thuộc tính của lớp tương ứng.
• Việc truy nhập dữ liệu được thực hiện thông qua các phương thức được trang bị cho lớp.
Không được truy nhập tự do trực tiếp đến dữ liệu.

-- 19 of 89 --

20
• Khi có thay đổi trong dữ liệu của đối tượng, ta chỉ cần thay đổi các phương thức truy
nhập thuộc tính của lớp, mà không cần phải thay đổi mã nguồn của các chương trình sử dụng lớp
tương ứng.
Việc cho phép sử dụng lại mã nguồn được thực hiện thông qua cơ chế kế thừa trong lập
trình hướng đối tượng. Theo đó:
• Các lớp có thể được kế thừa nhau để tận dụng các thuộc tính, các phương thức của nhau.
• Trong lớp dẫn xuất (lớp được kế thừa) có thể sử dụng lại các phương thức của lớp cơ sở
(lớp bị lớp khác kế thừa) mà không cần thiết phải cài đặt lại mã nguồn.
• Ngay cả khi lớp dẫn xuất định nghĩa lại các phương thức cho mình, lớp cơ sở cũng không
bị ảnh hưởng và không phải sửa lại bất kì một đoạn mã nguồn nào.
Ngôn ngữ lập trình hướng đối tượng phổ biến hiện nay là Java và C++. Tuy nhiên, C++ mặc
dù cũng có những đặc trưng cơ bản của lập trình hướng đối tượng nhưng vẫn không phải là ngôn
ngữ lập trình thuần hướng đối tượng. Java thật sự là một ngôn ngữ lập trình thuần hướng đối
tượng.
Đặc trưng
Lập trình hướng đối tượng có hai đặc trưng cơ bản:
• Đóng gói dữ liệu: dữ liệu luôn được tổ chức thành các thuộc tính của lớp đối tượng.
Việc truy nhập đến dữ liệu phải thông qua các phương thức của đối tượng lớp.
• Sử dụng lại mã nguồn: việc sử dụng lại mã nguồn được thể hiện thông qua cơ chế kế
thừa. Cơ chế này cho phép các lớp đối tượng có thể kế thừa từ các lớp đối tượng khác. Khi đó,
trong các lớp kế thừa, có thể sử dụng các phương thức (mã nguồn) của các lớp bị kế thừa, mà
không cần phải định nghĩa lại.
Ưu điểm
Lập trình hướng đối tượng có một số ưu điểm nổi bật:
• Không còn nguy cơ dữ liệu bị thay đổi tự do trong chương trình. Vì dữ liệu đã được
đóng gói vào các đối tượng. Nếu muốn truy nhập vào dữ liệu phải thông qua các phương thức cho
phép của đối tượng.
• Khi thay đổi cấu trúc dữ liệu của một đối tượng, không cần thay đổi các đổi mã nguồn
của các đối tượng khác, mà chỉ cần thay đổi một số hàm thành phần của đối tượng bị thay đổi.
Điều này hạn chế sự ảnh hưởng xấu của việc thay đổi dữ liệu đến các đối tượng khác trong chương
trình.
• Có thể sử dụng lại mã nguồn, tiết kiệm tài nguyên. Vì nguyên tắc kế thừa cho phép các
lớp kế thừa sử dụng các phương thức được kế thừa từ lớp khác như những phương thức của chính
nó, mà không cần thiết phải định nghĩa lại.
• Phù hợp với các dự án phần mềm lớn, phức tạp.
1.5.2 Phương pháp phân tích và thiết kế hướng đối tượng

-- 20 of 89 --

21
Một vấn đề cơ bản đặt ra cho phương pháp hướng đối tượng là từ một bài toán ban đầu, làm
sao để thu được một tập các đối tượng, với các chức năng được phối hợp với nhau, đáp ứng được
yêu cầu của bài toán đặt ra?
Phương pháp phân tích thiết kế hướng đối tượng ra đời nhằm trả lời cho câu hỏi này. Mục
đích là xây dựng một tập các lớp đối tượng tương ứng với mỗi bài toán, phương pháp này tiến
hành theo hai pha chính:
Pha phân tích: Chuyển đổi yêu cầu bài toán từ ngôn ngữ tự nhiên sang ngôn ngữ mô hình.
Pha thiết kế: Chuyển đổi đặc tả bài toán dưới dạng ngôn ngữ mô hình sang một mô hình
cụ thể có thể cài đặt được.
Hai pha phân tích và thiết kế này bao gồm nhiều bước khác nhau:
• Mô tả bài toán
• Đặc tả yêu cầu
• Trích chọn đối tượng
• Mô hình hoá lớp đối tượng
• Thiết kế tổng quan
• Thiết kế chi tiết.
Bước 1: Mô tả bài toán
Bài toán ban đầu được phát biểu dưới dạng ngôn ngữ tự nhiên, bao gồm:
• Mục đích, chức năng chung
• Các yêu cầu về thông tin dữ liệu
• Các yêu cầu về chức năng thực hiện
Bước 2: Đặc tả yêu cầu
Các yêu cầu được hình thức hoá lên một mức cao hơn bằng cách sử dụng ngôn ngữ kiểu
kịch bản (scenario) để mô tả. Trong một kịch bản, mỗi chức năng, mỗi hoạt động được mô tả bằng
một kịch bản, bao gồm:
• Các tác nhân tham gia vào kịch bản.
• Vai trò của mỗi tác nhân trong kịch bản.
• Thứ tự các hành động mà mỗi tác nhân thực hiện: khi nào thực hiện, tác động vào tác
nhân nào, thông tin nào được trao đổi.
Quá trình trên được tiến hành với tất cả các chức năng yêu cầu của hệ thống.
Bước 3: Trích chọn đối tượng
Bước này sẽ tiến hành đề xuất các đối tượng có thể có mặt trong hệ thống:
• Dựa vào các kịch bản được mô tả trong bước hai, chọn ra các tác nhân có xuất hiện để
đề xuất thành các đối tượng.

-- 21 of 89 --

22
• Lựa chọn các đối tượng bằng cách loại bỏ các tác nhân bên ngoài hệ thống, các tác nhân
trùng lặp.
• Cuối cùng, ta thu được tập các đối tượng của hệ thống.
Bước 4: Mô hình hoá lớp đối tượng
Bước này tiến hành trừu tượng hoá đối tượng thành các lớp:
• Thu thập tất cả các thuộc tính của mỗi đối tương vừa thu thập được, dựa vào yêu cầu về
thông tin trong yêu cầu hệ thống (từ bước 1).
• Thu thập các hành động mà mỗi đối tượng cần thực hiện, dựa vào các kịch bản mà đối
tượng tương ứng có tham gia (trong bước 2).
• Nhóm các đối tượng tương tự nhau, hoặc có nhiều thuộc tính gần giống nhau.
• Loại bỏ một số thuộc tính cá biệt, riêng tư của một số đối tượng trong nhóm.
• Mô hình mỗi nhóm đối tượng còn lại thành lớp: Các thuộc tính chung của các đối tượng
thành thuộc tính của lớp, các hành động của các đối tượng thành phương thức của lớp.
Kết quả thu được một tập các lớp đối tượng ban đầu của hệ thống.
Bước 5: Thiết kế tổng quát
Bước này sẽ tiến hành thiết kế vĩ mô, nghĩa là thiết kế mối quan hệ giữa các lớp trong hệ
thống:
• Xác định sơ đồ thừa kế, nếu có, giữa các lớp: Nếu hai lớp có một số thuộc tính chung,
thì tách các thuộc tính chung làm thành một lớp cơ sở, và hai lớp ban đầu đều dẫn xuất từ lớp cơ
sở đó. Thông thường, lớp các trừu tượng (chung nhất) sẽ làm lớp cơ sở, lớp càng cụ thể, càng chi
tiết thì làm lớp dẫn xuất (lớp con, cháu).
• Xác định tương tác, nếu có, giữa các lớp: Dựa vào các kịch bản được mô tả trong bước
2, hai tác nhân có tương tác với nhau thì hai lớp tương ứng ở bước này cũng có tương tác với nhau.
Kết quả thu được của bước này là một sơ đồ quan hệ bên ngoài giữa các lớp trong hệ thống.
Bước 6: Thiết kế chi tiết
Bước này sẽ thực hiện thiết kế ở mức vi mô, nghĩa là thiết kế kiến trúc bên trong của mỗi
lớp đối tượng:
• Tổ chức dữ liệu của lớp theo các thuộc tính. Qui định phạm vi truy nhập cho từng thuộc
tính.
• Thiết kế chi tiết cách cư xử của lớp đối tượng thông qua các phương thức của lớp: Xác
định kiểu dữ liệu trả về, kiểu tham số của phương thức, mô tả thuật toán chi tiết cho từng phương
thức, nếu cần.
Kết quả thu được của bước này là một tập các lớp với thiết kế chi tiết kiến trúc bên trong.
Sau các bước phân tích thiết kế hướng đối tượng từ một yêu cầu của bài toán ban đầu, ta
thu được một mô hình hệ thống hướng đối tượng chi tiết:

-- 22 of 89 --

23
• Có cái nhìn tổng quan, vĩ mô về hệ thống bằng mô hình thiết kế tổng quan, chỉ rõ số
lượng các lớp đối tượng, mối quan hệ kế thừa và quan hệ tương tác giữa các lớp đối tượng trong
hệ thống.
• Có cái nhìn chi tiết, vi mô về hệ thống bằng mô hình thiết kế chi tiết. Mô hình này chỉ
rõ bên trong mỗi lớp đối tương: các thuộc tính, các phương thức với kiểu trả về và kiểu tham số,
thuật toán chi tiết cho mỗi phương thức.
Sau pha phân tích và thiết kế hướng đối tượng, ta thu được đặc tả hệ thống dưới dạng mô
hình các lớp: quan hệ giữa các lớp và kiến trúc bên trong của mỗi lớp. Đây sẽ là đầu vào cho pha
tiếp theo, pha lập trình hướng đối tượng, như chúng ta đã biết.
1.6 So sánh hai phương pháp tiếp cận
Phương pháp tiếp cận hướng đối tượng có bản chất hoàn toàn khác với phương pháp tiếp
cận truyền thống (phương pháp tiếp cận hướng cấu trúc) trên nhiều mặt:
• Phương pháp mô hình bài toán khác nhau.
• Đặc trưng khác nhau về đóng gói
• Ưu / nhược điểm khác nhau.
• Lĩnh vực ứng dụng khác nhau.
Khác nhau về phương pháp mô hình
Hai phương pháp này khác nhau hoàn toàn ở cách tiếp cận và mô hình bài toán, phương
pháp hướng đối tượng tiến hành theo phương pháp từ dưới lên trên, từ thấp lên cao, từ cụ thể đến
trừu tượng. Trong khi đó, phương pháp cấu trúc tiếp cận theo phương pháp từ trên xuống dưới,
từ tổng quan đến chi tiết:
• Phương pháp hướng đối tượng bắt đầu bằng những đối tượng cụ thể, tập hợp các thuộc
tính của từng đối tượng. Sau đó, nhóm các đối tượng tương tự nhau thành nhóm, loại bỏ các thuộc
tính quá cá biệt, chỉ giữ lại các thuộc tính chung nhất, nhóm thành lớp. Cho nên, quá trình hình
thành lớp là quá trình đi từ thấp lên cao, từ cụ thể ở mức thấp đến trừu tượng hoá ở mức cao.
• Trong khi đó, phương pháp hướng cấu trúc lại đi theo chiều ngược lại. Phương pháp này
bắt đầu từ một bài toán tổng quan, ở mức khái quát cao, chia nhỏ dần và làm mịn dần cho đến khi
thu được một tập các bài toán con, nhỏ hơn, cụ thể hơn, chi tiết hơn.
Khác nhau về đặc trưng đóng gói
Hai phương pháp tiếp cận này cũng có những đặc trưng hoàn toàn khác nhau:
• Phương pháp hướng đối tượng có đặc trưng là dữ liệu được đóng gói để hạn chế truy
nhập tự do trực tiếp vào dữ liệu. Thứ hai là cho phép sử dụng lại mã nguồn để tiết kiệm tài nguyên
và công sức lập trình.
• Trong khi đó, đặc trưng của phương pháp cấu trúc là cấu trúc dữ liệu và giải thuật và
mối quan hệ phụ thuộc chặt nhẽ của giải thuật vào cấu trức dữ liệu.
Khác nhau về ưu nhược điểm
Hai phương pháp này cũng có những ưu nhược điểm trái ngược nhau:

-- 23 of 89 --

24
• Phương pháp hướng đối tượng có ưu điểm là bảo vệ được dữ liệu tránh bị truy nhập trực
tiếp tự do từ bên ngoài, tiết kiệm được tài nguyên và công sức lập trình do có thể dùng lại mã
nguồn. Tuy nhiên, phương pháp này lại khá phức tạp, khó theo dõi được luồng dữ liệu và hơn nữa,
giải thuật không phải là vấn đề trọng tâm của phương pháp này.
• Trái lại, phương pháp hướng cấu trúc lại có ưu điểm là tư duy giải thuật rõ ràng, dễ theo
dõi luồng dữ liệu, chương trình đơn giản và dễ hiểu. Tuy nhiên, không bảo về được an toàn dữ
liệu trong chương trình. Hơn nữa, hạn chế lớn nhất là sự phụ thuộc chặt chẽ của giải thuật vào cấu
trúc dữ liệu, khiến cho khi thay đổi cấu trúc dữ liệu, thường phải thay đổi giải thuật, và do đó, phải
viết lại mã cho chương trình.
Khác nhau về lĩnh vực áp dụng
Do sự khác nhau về các đặc trưng và sự khác nhau về ưu nhược điểm, cho nên hai phương
pháp này cũng có sự khác nhau đáng kể trong lĩnh vực áp dụng:
• Phương pháp hướng đối tượng thường được áp dụng cho các bài toán lớn, phức tạp, có
nhiều luồng dữ liệu khác nhau, không thể quản lí được bằng phương pháp cấu trúc. Khi đó, người
ta dùng phương pháp hướng đối tượng để tận dụng khả năng bảo vệ dữ liệu tránh bị truy nhập tự
do. Hơn nữa, tận dụng khả năng dùng lại mã nguồn của phương pháp này để tiết kiệm tài nguyên
và công sức.
• Trong khi đó, phương pháp cấu trúc thường phù hợp với các bài toán nhỏ, có luồng dữ
liệu rõ ràng, cần phải tư duy giải thuật rõ ràng và người lập trình vẫn có khả năng tự quản lí được
mọi truy nhập đến các dữ liệu của chương trình.
1.7 Xu hướng phát triển của lập trình hướng đối tượng
1.7.1 Lập trình hướng thành phần
Xuất phát từ lập trình hướng đối tượng, tư duy lập trình hướng thành phần (component-
oriented programming) theo ý tưởng:
• Giải quyết bài toán bằng cách xây dựng một tập các thành phần (component) có tính độc
lập tương đối với nhau. Mỗi thành phần đảm nhiệm một phần công việc nhất định.
• Sau đó, người ta ghép các thành phần với nhau để thu được một phần mềm thoả mãn
một tập các yêu cầu xác định.
Với lập trình hướng thành phần, người ta có thể tiến hành lập trình theo phương pháp sau:
• Xây dựng một thư viện các thành phần, mỗi thành phần thực hiện một công việc xác
định.
• Khi cần phát triển một phần mềm cụ thể, người ta chỉ cần chọn những thành phần có sẵn
trong thư viện để ghép lại với nhau. Người lập trình chỉ phải phát triển thêm các thành phần mình
cần mà chưa có trong thư viện.
Phương pháp này có những ưu điểm rất lớn:
• Lập trình viên có thể chia sẻ với nhau những thành phần mình đã xây dựng cho nhiều
người khác dùng chung.

-- 24 of 89 --

25
• Khi cần, lập trình viên có thể lắp ghép các thành phần có sẵn khác nhau để tạo thành các
chương trình có chức năng khác nhau. Tất cả chỉ cần dựa trên công nghệ lắp ghép thành phần, tiết
kiệm được rất nhiều công sức lập trình.
Trong xu hướng lập trình hướng thành phần, một số phương pháp lập trình khác đã nảy sinh
và đang phát triển mạnh mẽ:
• Lập trình hướng agent (agent-oriented programming)
• Lập trình hướng aspect (aspect-oriented programming)
1.7.2 Lập trình hướng agent
Lập trình hướng agent có thể xem là một mức trừu tượng cao hơn của lập trình hướng thành
phần. Trong đó, các agent là các thành phần có khả năng hoạt động độc lập, tự chủ để hoàn thành
công việc của mình. Hơn nữa, các agent có khả năng chủ động liên lạc với các agent khác để có
thể phối hợp, cộng tác hay cạnh tranh nhau để hoàn thành nhiệm vụ.
Lập trình hướng agent có hai đặc trưng cơ bản:
• Thứ nhất là khả năng tự chủ của mỗi agent để hoàn thành nhiệm vụ riêng của nó.
• Thứ hai là tính tổ chức xã hội giữa các agent, cho phép các agent phối hợp, cộng tác,
cạnh tranh nhau để hoàn thành nhiệm vụ chung của toàn hệ thống.
1.7.3 Lập trình hướng aspect
Lập trình hướng aspect cũng là một xu hướng của lập trình hướng thành phần. Theo đó, mỗi
thành phần có nhiệm vụ hoàn thành theo một luồng công việc hoặc một khía cạnh của vấn đề. Sau
đó, tổng hợp các thành phần của các luồng khác nhau, ta thu được giải pháp cho bài toán của
mình.
Lập trình hướng aspect có đặc trưng cơ bản:
• Tính đóng gói theo luồng công việc, hoặc đóng gói theo khía cạnh của vấn đề.
Tính đơn điệu theo luồng, trong một luồng công việc, các nhiệm vụ được thực hiện liên tiếp
nhau, tuần tự như trong lập trình tuyến tính.
1.8 Các khái niệm cơ bản trong lập trình hướng đối tượng
1.8.1 Đối tượng
Trong lập trình hướng đối tượng, tất cả các thực thể trong hệ thống đều được coi là các đối
tượng cụ thể. Đối tượng là một thực thể hoạt động khi chương trình đang chạy.
Ví dụ:
1. Trong bài toán quản lí buôn bán xe hơi của một cửa hàng kinh doanh, mỗi chiếc xe đang
có mặt trong cửa hàng được coi là một đối tượng. Chẳng hạn, một chiếc xe nhãn hiệu “Ford”,
màu trắng, giá 5000$ là một đối tượng.
2. Trong bài toán quản lí nhân viên của một văn phòng, mỗi nhân viên trong văn phòng
được coi là một đối tượng. Chẳng hạn, nhân viên tên là “Vinh”, 25 tuổi làm ở phòng hành chính
là một đối tượng.
Một đối tượng là một thực thể đang tồn tại trong hệ thống và được xác định bằng ba yếu tố:

-- 25 of 89 --

26
• Định danh đối tượng: xác định duy nhất cho mỗi đối tượng trong hệ thống, nhằm phân
biệt các đối tượng với nhau.
• Trạng thái của đối tượng: là sự tổ hợp của các giá trị của các thuộc tính mà đối tượng
đang có.
• Hoạt động của đối tượng: là các hành động mà đối tượng có khả năng thực hiện được.
Trạng thái hiện tại của đối tượng qui định tính chất đặc trưng của đối tượng. Ví dụ, nhân
viên trong ví dụ trên có trạng thái là:
• Tên là Vinh
• Tuổi là 25
• Vị trí làm việc là phòng hành chính.
Trong khi đó, trạng thái của chiếc xe trong cửa hàng là:
• Nhãn hiệu xe là Ford
• Màu sơn xe là trắng
• Giá bán xe là 5000$
Mỗi đối tượng sẽ thực hiện một số hành động. Ví dụ, đối tượng xe hơi có khả năng thực
hiện những hành động sau:
• Khởi động.
• Dừng lại.
• Chạy.
Để biểu diễn đối tượng trong lập trình hướng đối tượng, người ta trừu tượng hoá đối tượng
để tạo nên khái niệm lớp đối tượng.
1.8.2 Lớp đối tượng
Trong lập trình hướng đối tượng, đối tượng là một thực thể cụ thể, tồn tại trong hệ thống.
Trong khi đó, lớp là một khái niệm trừu tượng, dùng để chỉ một tập hợp các đối tượng có mặt
trong hệ thống.
Ví dụ:
1. Trong bài toán quản lí buôn bán xe hơi của một cửa hàng kinh doanh, mỗi chiếc xe đang
có mặt trong cửa hàng được coi là một đối tượng. Nhưng khái niệm “Xe hơi” là một lớp đối tượng
dùng để chỉ tất cả các loại xe hơi của của hàng.
2. Trong bài toán quản lí nhân viên của một văn phòng, mỗi nhân viên trong văn phòng
được coi là một đối tượng. Nhưng khái niệm “Nhân viên” là một lớp đối tượng dùng để chỉ chung
chung các nhân viên của văn phòng.
Lưu ý:
• Lớp là một khái niệm, mang tính trừu tượng, dùng để biểu diễn một tập các đối tượng.

-- 26 of 89 --

27
• Đối tượng là một thể hiện cụ thể của lớp, là một thực thể tồn tại trong hệ thống. Lớp
được dùng để biểu diễn đối tượng, cho nên lớp cũng có thuộc tính và phương thức:
• Thuộc tính của lớp tương ứng với thuộc tính của các đối tượng.
17
• Phương thức của lớp tương ứng với các hành động của đối tượng. Ví dụ, lớp xe ô tô
được mô tả bằng các thuộc tính và phương thức:
Lớp Xe ô tô
Thuộc tính:
Nhãn hiệu xe
Màu xe
Giá xe
Công suất xe (mã lực)
Phương thức:
Khởi động xe
Chạy xe
Dừng xe
Tắt máy
Lưu ý:
Một lớp có thể có một trong các khả năng sau:
• Hoặc chỉ có thuộc tính, không có phương thức.
• Hoặc chỉ có phương thức, không có thuộc tính.
• Hoặc có cả thuộc tính và phương thức, trường hợp này là phổ biến nhất.
• Đặc biệt, lớp không có thuộc tính và phương thức nào là các lớp trừu tượng. Các lớp này
không có đối tượng tương ứng.
Lớp và Đối tượng
Lớp và đối tượng, mặc dù có mối liên hệ tương ứng lẫn nhau, nhưng bản chất lại khác nhau:
• Lớp là sự trừu tượng hoá của các đối tượng. Trong khi đó, đối tượng là một thể hiện của
lớp.
• Đối tượng là một thực thể cụ thể, có thực, tồn tại trong hệ thống. Trong khi đó, lớp là
một khái niệm trừu tượng, chỉ tồn tại ở dạng khái niệm để mô tả các đặc tính chung của một số
đối tượng.
• Tất cả các đối tượng thuộc về cùng một lớp có cùng các thuộc tính và các phương thức.
• Một lớp là một nguyên mẫu của một đối tượng. Nó xác định các hành động khả thi và
các thuộc tính cần thiết cho một nhóm các đối tượng cụ thể.

-- 27 of 89 --

28
Nói chung, lớp là khái niệm tồn tại khi phát triển hệ thống, mang tính khái niệm, trừu tượng.
Trong khi đó, đối tượng là một thực thể cụ thể tồn tại khi hệ thống đang hoạt động.
1.8.3 Trừu tượng hoá đối tượng theo chức năng
Trừu tượng hoá đối tượng theo chức năng chính là quá trình mô hình hoá phương thức của
lớp dựa trên các hành động của các đối tượng. Quá trình này được tiến hành như sau:
• Tập hợp tất cả các hành động có thể có của các đối tượng.
• Nhóm các đối tượng có các hoạt động tương tự nhau, loại bỏ bớt các hoạt động cá biệt,
tạo thành một nhóm chung.
• Mỗi nhóm đối tượng đề xuất một lớp tương ứng.
• Các hành động chung của nhóm đối tượng sẽ cấu thành các phương thức của lớp tương
ứng.
Ví dụ, trong bài toán quản lí cửa hàng bán ô tô. Mỗi ô tô có mặt trong của hàng là một đối
tượng. Mặc dù mỗi chiếc xe có một số đặc điểm khác nhau về nhãn hiệu, giá xe, màu sắc… nhưng
có chung các hành động của một chiếc xe ô tô là:
• Có thể khởi động máy.
• Có thể chạy.
• Có thể dừng lại.
• Có thể tắt máy.
Ngoài ra, một số ít xe có thể thực hiện một số hành động cá biệt như:
• Có thể giấu đèn pha
• Có thể tự bật đèn pha
• Có thể tự động phát tín hiệu báo động.
Tuy nhiên, không phải xe nào cũng thực hiện được các hành động này. Cho nên ta loại bỏ
các hành động cá biệt của một số xe, chỉ giữ lại các hành động chung nhất, để mô hình thành các
phương thức của đối tượng xe ô tô tương ứng với các hành động chung nhất của các xe ô tô.
Lớp Xe ô tô
Phương thức:
Khởi động xe
Chạy xe
Dừng xe
Tắt máy
1.8.4 Trừu tượng hoá đối tượng theo dữ liệu

-- 28 of 89 --

29
Trừu tượng hoá đối tượng theo dữ liệu chính là quá trình mô hình hoá các thuộc tính của
lớp dựa trên các thuộc tính của các đối tượng tương ứng. Quá trình này được tiến hành như sau:
• Tập hợp tất cả các thuộc tính có thể có của các đối tượng.
• Nhóm các đối tượng có các thuộc tính tương tự nhau, loại bỏ bớt các thuộc tính cá biệt,
tạo thành một nhóm chung.
• Mỗi nhóm đối tượng đề xuất một lớp tương ứng.
• Các thuộc tính chung của nhóm đối tượng sẽ cấu thành các thuộc tính tương ứng của lớp
được đề xuất.
Ví dụ, trong bài toán quản lí cửa hàng bán ô tô. Mỗi ô tô có mặt trong của hàng là một đối
tượng. Mặc dù mỗi chiếc xe có một số đặc điểm khác nhau về nhãn hiệu, giá xe, màu sắc… nhưng
có chung các thuộc tính của một chiếc xe ô tô là:
• Các xe đều có nhãn hiệu.
• Các xe đều có màu sắc
• Các xe đều có giá bán
• Các xe đều có công suất động cơ
Ngoài ra, một số ít xe có thể có thêm các thuộc tính:
• Có xe có thể có dàn nghe nhạc
• Có xe có thể có màn hình xem ti vi
• Có xe có lắp kính chống nắng, chống đạn…
Tuy nhiên, đây là các thuộc tính cá biệt của một số đối tượng xe, nên không được đề xuất
thành thuộc tính của lớp ô tô. Do đó, ta mô hình lớp ô tô với các thuộc tính chung nhất của các ô
tô.
Lớp Xe ô tô
Thuộc tính:
Nhãn hiệu xe
Màu xe
Giá xe
Công suất xe (mã lực)
Ưu điểm của việc trừu tượng hóa
Những ưu điểm của việc trừu tượng hóa là:
• Tập trung vào vấn đề cần quan tâm
• Xác định những đặc tính thiết yếu và những hành động cần thiết

-- 29 of 89 --

30
• Giảm thiểu những chi tiết không cần thiết
Việc trừu tượng hóa dữ liệu là cần thiết, bởi vì không thể mô tả tất cả các hành động và các
thuộc tính của một thực thể. Vấn đề mấu chốt là tập trung đến những hành vi cốt yếu và áp dụng
chúng trong ứng dụng.
1.8.5 Khái niệm kế thừa
Xét trường hợp bài toán quản lí nhân sự và sinh viên của một trường đại học. Khi đó, ta có
hai lớp đối tượng chính là lớp Nhân viên và lớp Sinh viên:
Lớp Nhân viên Lớp Sinh viên
Thuộc tính: Thuộc tính:
Tên Tên
Ngày sinh Ngày sinh
Giới tính Giới tính
Lương Lớp
Phương thức: Phương thức:
Nhập/xem tên Nhập/xem tên
Nhập/xem ngày sinh Nhập/xem ngày sinh
Nhập/xem giới tính Nhập/xem giới tính
Nhập/xem lương Nhập/xem lớp
Ta nhận thấy rằng hai lớp này có một số thuộc tính và phương thức chung: tên, ngày sinh,
giới tính. Tuy nhiên, không thể loại bỏ các thuộc tính cá biệt để gộp chúng thành một lớp duy
nhất, vì các thuộc tính lương nhân viên và lớp của sinh viên là cần thiết cho việc quản lí. Vấn đề
nảy sinh như sau:
 Ta phải viết mã trùng nhau đến hai lần cho các phương thức: nhập/xem tên, nhập/xem
ngày sinh, nhập/xem giới tính. Rõ rang điều này rất tốn công sức.
 Nếu khi có sự thay đổi về kiểu dữ liệu, chẳng hạn kiểu ngày sinh được quản lí trong hệ
thống, ta phải sửa lại chương trình hai lần.
Để tránh rắc rối do các vấn đề nảy sinh như vậy, lập trình hướng đối tượng sử dụng kỹ thuật
kế thừa nhằm nhóm các phần giống nhau của các lớp thành một lớp mới, sau đó cho các lớp ban
đầu kế thừa lại lớp được tạo ra. Như vậy, mỗi lớp thừa kế (lớp dẫn xuất, lớp con) đều có các thuộc
tính và phương thức của lớp bị thừa kế (lớp cơ sở, lớp cha).
Quay lại với bài toán quản lí trường đại học, các thuộc tính và phương thức chung giứa lớp
Nhân viên và lớp Sinh viên là:
▪ Tên,
▪ Ngày sinh,

-- 30 of 89 --

31
▪ Giới tính,
▪ Nhập/xem tên,
▪ Nhập/xem ngày sinh
▪ Nhập/xem giới tính.
Ta tách phần chung này thành một lớp ở mức trừu tượng cao hơn, lớp Người. Lớp Người
sẽ làm lớp cha của lớp Nhân viên và lớp Sinh viên. Khi đó, các lớp trở thành:
Lớp người
Thuộc tính:
Tên
Ngày sinh
Giới tính
Phương thức:
Nhập/xem tên
Nhập/xem ngày sinh
Nhập/xem giới tính
Lớp Nhân viên kế thừa từ lớp Người Lớp Sinh viên kế thừa từ lớp Người
Thuộc tính: Thuộc tính:
Lương Lớp
Phương thức: Phương thức:
Nhập/xem lương Nhập/xem lớp
Như vậy, sự kế thừa trong lập trình hướng đối tượng:
▪ Cho phép lớp dẫn xuất có thể sử dụng các thuộc tính và phương thức của lớp cơ sở tương
tự như sử dụng các thuộc tính và phương thức của mình.
▪ Cho phép việc chỉ cần cài đặt phương thức ở một lớp cơ sở, mà có thể sử dụng được ở
tất cả các lớp dẫn xuất.
▪ Cho phép tránh sự cài đặt trùng lặp mã nguồn của chương trình.
▪ Cho phép chỉ phải thay đổi một lần khi cần phải thay đổi dữ liệu của các lớp.
1.8.6 Khái niệm đóng gói
Xét ví dụ bài toán quản lí nhân viên văn phòng với lớp Nhân viên như sau:
Lớp Nhân viên

-- 31 of 89 --

32
Thuộc tính:
Tên
Ngày sinh
Giới tính
Phòng ban
Hệ số lương
Phương thức:
Tính lương nhân viên
Khi đó, cách tính lương cho nhân viên là khác nhau đối với mỗi người:
<Tiền lương> = <Hệ số lương> * <Lương cơ bản> * <Tỉ lệ phần
trăm>
Trong đó, tỉ lệ phần trăm là khác nhau cho mỗi phòng ban, ví dụ:
▪ Phòng kế hoạch là 105%
▪ Phòng hành chính là 100%
▪ Phòng nhân sự là 110%
Khi đó, tuỳ vào thuộc tính phòng ban khác nhau mà ta phải dùng công thức tỉ lệ khác nhau
để tính lương cho mỗi nhân viên.
Tuy nhiên, cách tính cụ thể này là công việc bên trong của phương thức tính tiền lương của
lớp Nhân viên. Với mỗi ứng dụng, khi tạo một đối tượng cụ thể của lớp nhân viên, ta chỉ cần
truyền các tham số thuộc tính cho đối tượng, sau đó gọi phương thức tính tiền lương cho đối tượng
nhân viên đó, ta sẽ biết được tiền lương của nhân viên. Cách gọi phương thức tính tiền lương là
hoàn toàn giống nhau cho tất cả các đối tượng nhân viên của văn phòng.
Sự giống nhau về cách sử dụng phương thức cho các đối tượng của cùng một lớp, mặc dù
bên trong phương thức có các cách tính toán khác nhau với các đối tương khác nhau, được gọi là
tính đóng gói dữ liệu của lập trình hướng đối tượng. Như vậy, tính đóng gói dữ liệu của lập trình
hướng đối tượng:
• Cho phép che dấu sự cài đặt chi tiết bên trong của phương thức. Khi sử dụng chỉ cần gọi
các phương thức theo một cách thống nhất, mặc dù các phương thức có thể được cài đặt khác
nhau cho các trường hợp khác nhau.
• Cho phép che dấu dữ liệu bên trong của đối tượng. Khi sử dụng, ta không biết được thực
sự bên trong đối tượng có những gì, ta chỉ thấy được những gì đối tượng cho phép truy nhập vào.
• Cho phép hạn chế tối đa việc sửa lại mã chương trình. Khi phải thay đổi công thức tính
toán của một phương thức, ta chỉ cần thay đổi mã bên trong của phương thức, mà không phải thay
đổi các chương trình gọi đến phương thức bị thay đổi.
1.8.7 Khái niệm đa hình

-- 32 of 89 --

33
Trở lại với ví dụ về quản lí trường đại học, với hai lớp Nhân viên và lớp Sinh viên, đều kế
thừa từ lớp Người. Khi đó, ta thêm vào mỗi lớp một phương thức show():
▪ Phương thức show của lớp Người sẽ giới thiệu tên và tuổi của người đó.
▪ Phương thức show của lớp Nhân viên sẽ giới thiệu nhân viên đó có tiền lương là bao
nhiêu
▪ Phương thức show của lớp Sinh viên sẽ giới thiệu là sinh viên đó đang học ở lớp nào.
Lớp người
Thuộc tính:
Tên
Ngày sinh
Giới tính
Phương thức:
Nhập/xem tên
Nhập/xem ngày sinh
Nhập/xem giới tính
show
Lớp Nhân viên kế thừa từ lớp Người Lớp Sinh viên kế thừa từ lớp Người
Thuộc tính: Thuộc tính:
Lương Lớp
Phương thức: Phương thức:
Nhập/xem lương Nhập/xem lớp
Show
show
Khi đó, nếu trong hệ thống có các đối tượng cụ thể tương ứng với ba lớp, thì:
• Khi ta gọi hàm show từ đối tượng của lớp Người, sẽ nhận được tên và tuổi của người đó.
• Khi ta gọi phương thức show từ đối tượng của lớp Nhân viên, sẽ nhận được số tiền lương
của nhân viên đó.
• Khi ta gọi phương thức show từ đối tượng của lớp Sinh viên, ta sẽ biết được lớp học của
sinh viên đó.
Việc chỉ cần gọi cùng một phương thức, nhưng từ các đối tượng khác nhau, sẽ cho kế quả
khác nhau được gọi là tính đa hình trong lập trình hướng đối tượng. Như vậy, tính đa hình trong
lập trình hướng đối tượng:

-- 33 of 89 --

34
• Cho phép các lớp được định nghĩa các phương thức trùng nhau: cùng tên, cùng số lượng
và kiểu tham số, cùng kiểu trả về. Việc định nghĩa phương thức trùng nhau của các lớp kế thừa
nhau còn được gọi là sự nạp chồng phương thức.
• Khi gọi các phương thức trùng tên, dựa vào đối tượng đang gọi mà chương trình sẽ thực
hiện phương thức của lớp tương ứng, và do đó, sẽ cho các kết quả khác nhau.

-- 34 of 89 --

35
BÀI 2: XÂY DỰNG LỚP VÀ TẠO ĐỐI TƯỢNG TRONG JAVA
2.1 Các kiểu dữ liệu và toán tử cơ bản trên Java
2.1.1 Khai báo biến
Cú pháp khai báo biến: dataType varName;
Trong đó, dataType là kiểu dữ liệu của biến, varName là tên biến. Trong Java, việc đặt tên
biến phải tuân theo các quy tắc sau:
• Chỉ được bắt đầu bằng một kí tự (chữ), hoặc một dấu gạch dưới , hoặc một kí tự dollar
• Không có khoảng trắng giữa tên
• Bắt đầu từ kí tự thứ hai, có thể dùng các kí tự (chữ), chữ số, dấu dollar, dấu gạch dưới
• Không trùng với các từ khoá
• Có phân biệt chữ hoa chữ thường
Phạm vi hoạt động của biến
Một biến có phạm vi hoạt động trong toàn bộ khối lệnh mà nó được khai báo. Một khối lệnh
bắt đầu bằng dấu “{” và kết thúc bằng dấu “}”:
• Nếu biến được khai báo trong một cấu trúc lệnh điều khiển, biến đó có phạm vi hoạt
động trong khối lệnh tương ứng.
• Nếu biến được khai báo trong một phương thức (Không nằm trong khối lệnh nào), biến
đó có phạm vi hoạt động trong phương thức tương ứng: có thể được sử dụng trong tất cả các khối
lệnh của phương thức.
• Nếu biến được khai báo trong một lớp (Không nằm trong trong một phương thức nào),
biến đó có phạm vi hoạt động trong toàn bộ lớp tương ứng: có thể được sử dụng trong tất cả các
phương thức của lớp.
2.1.2 Kiểu dữ liệu
Trong Java, kiểu dữ liệu được chia thành hai loại:
• Các kiểu dữ liệu cơ bản
• Các kiểu dữ liệu đối tượng
Kiểu dữ liệu cơ bản
Java cung cấp các kiểu dữ liệu cơ bản như sau:
byte: Dùng để lưu dữ liệu kiểu số nguyên có kích thước một byte (8 bít). Phạm vi biểu
diễn giá trị từ -128 đến 127. Giá trị mặc định là 0.
char: Dùng để lưu dữ liệu kiểu kí tự hoặc số nguyên không âm có kích thước 2 byte (16
bít). Phạm vi biểu diễn giá trị từ 0 đến u\ffff. Giá trị mặc định là 0.
boolean: Dùng để lưu dữ liệu chỉ có hai trạng thái đúng hoặc sai (độ lớn chỉ có 1 bít).
Phạm vi biểu diễn giá trị là {“True”, “False”}. Giá trị mặc định là False.

-- 35 of 89 --

36
short: Dùng để lưu dữ liệu có kiểu số nguyên, kích cỡ 2 byte (16 bít). Phạm vi biểu diễn
giá trị từ - 32768 đến 32767. Giá trị mặc định là 0.
int: Dùng để lưu dữ liệu có kiểu số nguyên, kích cỡ 4 byte (32 bít). Phạm vi biểu diễn giá
trị từ -2,147,483,648 đến 2,147,483,647. Giá trị mặc định là 0.
float: Dùng để lưu dữ liệu có kiểu số thực, kích cỡ 4 byte (32 bít). Giá trị mặc định là 0.0f.
double: Dùng để lưu dữ liệu có kiểu số thực có kích thước lên đến 8 byte. Giá trị mặc định
là 0.00d
long: Dùng để lưu dữ liệu có kiểu số nguyên có kích thước lên đến 8 byte. Giá trị mặc
định là 0l.
Kiểu dữ liệu đối tượng
Trong Java, có 3 kiểu dữ liệu đối tượng:
Array: Một mảng của các dữ liệu cùng kiểu
class: Dữ liệu kiểu lớp đối tượng do người dùng định nghĩa. Chứa tập các thuộc tính và
phương thức.
interface: Dữ liệu kiểu lớp giao tiếp do người dùng định nghĩa. Chứa các phương thức của
giao tiếp.
Ép kiểu (Type casting)
Ví dụ, nhiều khi gặp tình huống cần cộng một biến có dạng integer với một biến có dạng
float. Để xử lý tình huống này, Java sử dụng tính năng ép kiểu (type casting) của C/C++. Đoạn
mã sau đây thực hiện phép cộng một giá trị dấu phẩy động (float) với một giá trị nguyên (integer).
float c = 35.8f;
int b = (int)c + 1;
Đầu tiên giá trị dấu phảy động c được đổi thành giá trị nguyên 35. Sau đó nó được cộng với
1 và kết quả là giá trị 36 được lưu vào b.
Trong Java có hai loại ép kiểu dữ liệu:
• Nới rộng (widening): quá trình làm tròn số từ kiểu dữ liệu có kích thước nhỏ hơn sang
kiểu có kích thước lớn hơn. Kiểu biến đổi này không làm mất thông tin. Ví dụ chuyển từ int sang
float. Chuyển kiểu loại này có thế được thực hiện ngầm định bởi trình biên dịch.
• Thu hẹp (narrowwing): quá trình làm tròn số từ kiểu dữ liệu có kích thước lớn hơn sang
kiểu có kích thước nhỏ hơn. Kiểu biến đổi này có thể làm mất thông tin như ví dụ ở trên. Chuyển
kiểu loại này không thể thực hiện ngầm định bởi trình biên dịch, người dùng phải thực hiện chuyển
kiểu tường minh.
2.1.3 Các toán tử
Java cung cấp các dạng toán tử sau:
• Toán tử số học
• Toán tử bit

-- 36 of 89 --

37
• Toán tử quan hệ
• Toán tử logic
• Toán tử điều kiện
• Toán tử gán
Toán tử số học
Các toán hạng của các toán tử số học phải ở dạng số. Các toán hạng kiểu boolean không sử
dụng được, song các toán hạng ký tự cho phép sử dụng loại toán tử này. Một vài kiểu toán tử được
liệt kê trong bảng dưới đây.
Toán tử Mô tả
+
Cộng.
Trả về giá trị tổng hai toán hạng
-
Trừ
Trả về kết quả của phép trừ.
*
Nhân
Trả về giá trị là tích hai toán hạng.
/
Chia
Trả về giá trị là thương của phép chia
%
Phép lấy modul
Giá trị trả về là phần dư của phép chia
++
Tăng dần
Tăng giá trị của biến lên 1. Ví dụ a++ tương đương với a = a + 1
--
Giảm dần
Giảm giá trị của biến 1 đơn vị. Ví dụ a-- tương đương với a = a - 1
+=
Cộng và gán giá trị
Cộng các giá trị của toán hạng bên trái vào toán hạng bên phải và gán giá trị
trả về vào toán hạng bên trái. Ví dụ c += a tương đương c = c + a
-=
Trừ và gán giá trị
Trừ các giá trị của toán hạng bên trái vào toán toán hạng bên phải và gán giá
trị trả về vào toán hạng bên trái. Ví dụ c -= a tương đương c = c - a
*= Nhân và gán

-- 37 of 89 --

38
Nhân các giá trị của toán hạng bên trái với toán hạng bên phải và gán giá trị
trả về vào toán hạng bên trái. Ví dụ c *= a tương đương c = c*a
/=
Chia và gán
Chia giá trị của toán hạng bên trái với toán hạng bên phải và gán giá trị trả
về vào toán hạng bên trái. Ví dụ c /= a tương đương c = c/a
%=
Lấy số dư và gán
Chia giá trị của toán hạng bên trái cho toán toán hạng bên phải và gán giá trị
số dư vào toán hạng bên trái. Ví dụ c %= a tương đương với c = %a
Bảng 2.1 Các toán tử số học
Toán tử Bit
Các toán tử dạng bit cho phép ta thao tác trên từng bit riêng biệt trong các kiểu dữ liệu
nguyên thuỷ.
Toán tử Mô tả
~
Phủ định bit (NOT)
Trả về giá trị phủ định của một bít.
&
Toán tử AND bít
Trả về giá trị là 1 nếu các toán hạng là 1 và 0 trong các trường hợp khác
|
Toán tử OR bít
Trả về giá trị là 1 nếu một trong các toán hạng là 1 và 0 trong các trường hợp khác
^
Toán tử Exclusive OR bít
Trả về giá trị là 1 nếu chỉ một trong các toán hạng là 1 và trả về 0 trong các trường
hợp khác
>>
Dịch sang phải bít
Chuyển toàn bộ các bít cuả một số sang phải một vị trí, giữ nguyên dấu của số âm.
Toán hạng bên trái là số bị dịch còn số bên phải chỉ số vị trí mà các bít cần dịch.
<<
Dịch sang trái bít
Chuyển toàn bộ các bít cuả một số sang trái một vị trí, giữ nguyên dấu cuả số âm.
Toán hạng bên trái là số bị dịch còn số bên phải chỉ số vị trí mà các bít cần dịch.
Bảng 2.2 Các toán tử Bit
Các toán tử quan hệ

-- 38 of 89 --

39
Các toán tử quan hệ kiểm tra mối quan hệ giữa hai toán hạng. Kết quả của một biểu thức có
dùng các toán tử quan hệ là những giá trị Boolean (logic “đúng” hoặc “sai”). Các toán tử quan hệ
được sử dụng trong các cấu trúc điều khiển.
Toán tử Mô tả
= =
So sánh bằng
Toán tử này kiểm tra sự tương đương của hai toán hạng
!=
So sánh khác
Kiểm tra sự khác nhau của hai toán hạng
>
Lớn hơn
Kiểm tra giá trị của toán hạng bên phải lớn hơn toán hạng bên trái hay không
<
Nhỏ hơn
Kiểm tra giá trị của toán hạng bên phải có nhỏ hơn toán hạng bên trái hay không
=
Lớn hơn hoặc bằng
Kiểm tra giá trị của toán hạng bên phải có lớn hơn hoặc bằng toán hạng bên trái
hay không
<=
Nhỏ hơn hoặc bằng
Kiểm tra giá trị của toán hạng bên phải có nhỏ hơn hoặc bằng toán hạng bên trái
hay không
Bảng 2.3. Các toán tử quan hệ
Các toán tử logic
Các toán tử logic làm việc với các toán hạng Boolean. Một vài toán tử kiểu này được chỉ ra
dưới đây
Toán tử Mô tả
&&
Và (AND)
Trả về một giá trị “Đúng” (True) nếu chỉ khi cả hai toán tử có giá trị “ True”
||
Hoặc (OR)
Trả về giá trị “True” nếu ít nhất một giá trị là True
^
XOR
Trả về giá trị True nếu và chỉ nếu chỉ một trong các giá trị là True, các trường
hợp còn lại cho giá trị False (sai)

-- 39 of 89 --

40
! Toán hạng đơn tử NOT. Chuyển giá trị từ True sang False và ngược lại
Bảng 2.4 Các toán tử logic
Các toán tử điều kiện
Toán tử điều kiện là một loại toán tử đặc biệt vì nó bao gồm ba thành phần cấu thành biểu
thức điều kiện. Cú pháp:
<biểu thức 1> ? <biểu thức 2> : <biểu thức 3>;
• biểu thức 1: Biểu thức logic. Trả trả về giá trị True hoặc False
• biểu thức 2: Là giá trị trả về nếu <biểu thức 1> xác định là True
• biểu thức 3: Là giá trị trả về nếu <biểu thức 1> xác định là False
Toán tử gán
Toán tử gán (=) dùng để gán một giá trị vào một biến và có thể gán nhiều giá trị cho nhiều
biến cùng một lúc. Ví dụ đoạn lệnh sau gán một giá trị cho biến var và giá trị này lại được gán
cho nhiều biến trên một dòng lệnh đơn.
int var = 20;
int p,q,r,s;
p=q=r=s=var;
Dòng lệnh cuối cùng được thực hiện từ phải qua trái. Đầu tiên giá trị ở biến var được gán
cho ‘s’, sau đó giá trị của ‘s’ được gán cho ‘r’ và cứ tiếp như vậy.
Thứ tự ưu tiên của các toán tử
Các biểu thức được viết ra nói chung gồm nhiều toán tử. Thứ tự ưu tiên quyết định trật tự
thực hiện các toán tử trên các biểu thức. Bảng dưới đây liệt kê thứ tự thực hiện các toán tử trong
Java
Thứ tự Toán tử
1. Các toán tử đơn như +,-,++,--
2. Các toán tử số học và các toán tử dịch như *,/,+,-,<<,>>
3. Các toán tử quan hệ như >,<,>=,<=,= =,!=
4. Các toán tử logic và Bit như &&,||,&,|,^
5. Các toán tử gán như =,*=,/=,+=,-=
Bảng 2.5 Thứ tự ưu tiên các toán tử
Thay đổi thứ tự ưu tiên
Để thay đổi thứ tự ưu tiên trên một biểu thức, bạn có thể sử dụng dấu ngoặc đơn ():
• Phần được giới hạn trong ngoặc đơn được thực hiện trước.

-- 40 of 89 --

41
• Nếu dùng nhiều ngoặc đơn lồng nhau thì toán tử nằm trong ngoặc đơn phía trong sẽ
thực thi trước, sau đó đến các vòng phía ngoài.
• Trong phạm vi một cặp ngoặc đơn thì quy tắc thứ tự ưu tiên vẫn giữ nguyên tác dụng.
2.2 Các cấu trúc lệnh trên Java
Java cung cấp hai loại cấu trúc điều khiển:
Điều khiển rẽ nhánh
• Mệnh đề if-else
• Mệnh đề swich-case
Vòng lặp (Loops)
• Vòng lặp while
• Vòng lặp do-while
• Vòng lặp for
2.2.1 Câu lệnh if-else
Câu lệnh if-else thì chỉ có khối được thực hiện.
kiểm tra giá trị dạng boolean của điều kiện. Nếu giá trị điều kiện là True lệnh sau if sẽ được
thực hiện, nếu là False thì chỉ có khối lệnh sau else Cú pháp:
if (conditon)
{
action1 statements;
}
else
{
action2 statements;
}
Condition: Biểu thức boolean như toán tử so sánh.
action 1: Khối lệnh được thực thi khi giá trị điều kiện là True
action 2: Khối lệnh được thực thi nếu điều kiện trả về giá trị False Đoạn chương trình sau
kiểm tra xem các số có chia hết cho 5 hay không.

-- 41 of 89 --

42
Chương trình 2.2
package vidu.chuong2;
class CheckNumber
{
public static void main(String args[])
{
int num = 10;
if(num%5 == 0)
System.out.println (num + “ is divisable for 5!”); else
System.out.println (num + ” is indivisable for 5!”);
}
}
Ở đoạn chương trình trên num được gán giá trị nguyên là 10. Trong câu lệnh if-else điều
kiện num %5 trả về giá trị 0 và điều kiện thực hiện là True. Thông báo “10 is divisable for 5!”
được in ra. Lưu ý rằng vì chỉ có một câu lệnh được viết trong đoạn “if” và “else”, bởi vậy không
cần thiết phải được đưa vào dấu ngoặc móc “{” và “}”.
2.2.2 Câu lệnh switch-case
Khối lệnh switch-case có thể được sử dụng thay thế câu lệnh if-else trong trường hợp một
biểu thức cho ra nhiều kết quả. Cú pháp:
swich (expression)
{
case ‘value1’: action 1 statement; break;
case ‘value2’: action 2 statement; break;
…………………
case ‘valueN’: actionN statement;
break;
default: default_action statement;
}
expression - Biến chứa một giá trị xác định
value1,value 2,….valueN: Các giá trị hằng số phù hợp với giá trị trên biến expression
action1,action2…actionN: Khối lệnh được thực thi khi trường hợp tương ứng có giá trị
True

-- 42 of 89 --

43
break: Từ khoá được sử dụng để bỏ qua tất cả các câu lệnh sau đó và giành quyền điều
khiển cho cấu trúc bên ngoài switch
default: Từ khóa tuỳ chọn được sử dụng để chỉ rõ các câu lệnh nào được thực hiện chỉ khi
tất cả các trường hợp nhận giá trị False
default - action: Khối lệnh được thực hiện chỉ khi tất cả các trường hợp nhận giá trị False
Đoạn chương trình sau xác định giá trị trong một biến nguyên và hiển thị ngày trong tuần
được thể hiện dưới dạng chuỗi. Để kiểm tra các giá trị nằm trong khoảng từ 0 đến 6, chương trình
sẽ thông báo lỗi nếu nằm ngoài phạm vi trên.
Chương trình 2.2
package vidu.chuong2;
class SwitchDemo
{
public static void main(String agrs[])
{
int day = 2;
switch(day)
{
case 0 : System.out.println(“Sunday”); break;
case 1 : System.out.println(“Monday”); break;
case 2 : System.out.println(“Tuesday”); break;
case 3 : System.out.println(“Wednesday”); break;
case 4 : System.out.println(“Thursday”); break;
case 5: System.out.println(“Friday”);
break;
case 6 : System.out.println(“Satuday”); break;
default:
System.out.println(“Invalid day of week”);
}
}
}
Nếu giá trị của bíến day là 2, chương trình sẽ hiển thị Tuesday, và cứ tiếp như vậy .
2.2.3 Vòng lặp While

-- 43 of 89 --

44
Vòng lặp while thực thi khối lệnh khi điều kiện thực thi vẫn là True và dừng lại khi điều
kiện thực thi nhận giá trị False. Cú pháp:
while(condition)
{
action statements;
}
condition: có giá trị bool; vòng lặp sẽ tiếp tục cho nếu điều kiện vẫn có giá trị True.
action statement: Khối lệnh được thực hiện nếu condition nhận giá trị True
Đoạn chương trình sau tính tổng của 5 số tự nhiên đầu tiên dùng cấu trúc while.
Chương trình 3.5
package vidu.chuong3;
class WhileDemo
{
public static void main(String args[])
{
int a = 5, sum = 1;
while (a >= 1)
{
sum +=a;
a--;
}
System.out.println(“The sum is “ + sum);
}
}
Ở ví dụ trên, vòng lặp được thực thi cho đến khi điều kiện a>=1 là True. Biến a được khai
báo bên ngoài vòng lặp và được gán giá trị là 5. Cuối mỗi vòng lặp, giá tri của a giảm đi 1. Sau
năm vòng giá trị của a bằng 0. Điều kiện trả về giá trị False và vòng lặp kết thúc. Kết quả sẽ được
hiển thị “ The sum is 15”
2.3.4 Vòng lặp do-while
Vòng lặp do-while thực thi khối lệnh khi mà điều kiện là True, tương tự như vòng lặp while,
ngoại trừ do-while thực hiện lệnh ít nhất một lần ngay cả khi điều kiện là False. Cú pháp:
do{
action statements;

-- 44 of 89 --

45
}while(condition);
condition: Biểu thức bool; vòng lặp sẽ tiếp tục khi mà điều kiện vẫn có giá trị True.
action statement: Khối lệnh luôn được thực hiện ở lần thứ nhất, từ vòng lặp thứ hai, chúng
được thực hiện khi condition nhận giá trị True.
Ví dụ sau tính tổng của 5 số tự nhiên đầu tiên dùng cấu trúc do-while.
Chương trình 2.3.4
package vidu.chuong2;
class DoWhileDemo
{
public static void main(String args[])
{
int a = 1, sum = 0;
do{
sum += a;
a++;
}while (a <= 5);
System.out.println(“Sum of 1 to 5 is “ + sum);
}
}
Biến a được khởi tạo với giá trị 1, sau đó nó vừa được dùng làm biến chạy (tăng lên 1 sau
mỗi lần lặp) vừa được dùng để cộng dồn vào biến sum. Tại thời điểm kết thúc, chương trình sẽ in
ra Sum of 1 to 5 is 15.
2.3.5 Vòng lặp for
Vòng lặp for cung cấp một dạng kết hợp tất cả các đặc điểm chung của tất cả các loại vòng
lặp: giá trị khởi tạo của biến chạy, điều kiện dừng của vòng lặp và lệnh thay đổi giá trị của biến
chạy. Cú pháp:
for(initialization statements; condition; increment
statements) {
action statements;
}
initialization statements: khởi tạo giá trị ban đầu cho các biến chạy, các lệnh khởi tạo được
phân cách nhau bởi dấu phẩy và chỉ thực hiện duy nhất một lần vào thời điểm bắt đầu của vòng
lặp.

-- 45 of 89 --

46
condition: Biểu thức bool; vòng lặp sẽ tiếp tục cho đến khi nào điều kiện có giá trị False.
increment statements: Các câu lệnh thay đổi giá trị của biến chạy. Các lệnh này luôn được
thực hiện sau mỗi lần thực hiện khối lệnh trong vòng lặp. Các lệnh phận biệt nhau bởi dấu phẩy.
Đoạn chương trình sau hiển thi tổng của 5 số đầu tiên dùng vòng lặp for.
Chương trình 2.3.5
package vidu.chuong2;
class ForDemo
{
public static void main(String args[])
{
int sum = 0;
for (int i=1; i<=5; i++)
sum += i;
System.out.println (“The sum is “ + sum);
}
}
ví dụ trên, i và sum là hai biến được gán các giá trị đầu là 1 và 0 tương ứng. Điều kiện được
kiểm tra và khi nó còn nhận giá trị True, câu lệnh tác động trong vòng lặp được thực hiện. Tiếp
theo giá trị của i được tăng lên 2 để tạo ra số chẵn tiếp theo. Một lần nữa, điều kiện lại được kiểm
tra và câu lệnh tác động lại được thực hiện. Sau năm vòng, i tăng lên 6, điều kiện trả về giá trị
False và vòng lặp kết thúc. Thông báo: The sum is 15 được hiển thị.
2.3 Lớp
Java coi lớp là một khuôn mẫu (Template) của một đối tượng, trong đó lớp chứa các thuộc
tính và các phương thức hoạt động của đối tượng.
2.3.1 Khai báo lớp
Một lớp được khai báo với cú pháp:
<tính chất> class <tên lớp>
{
}
Lớp trong java có ba tính chất đặc trưng bởi ba từ khoá:
• public: Lớp thông thường, có thể được truy cập từ các gói (package) khác. public là giá
trị mặc định cho tính chất của lớp.

-- 46 of 89 --

47
• final: Khai báo lớp hằng, lớp này không thể tạo dẫn xuất. Tức là không có lớp nào kế
thừa được từ các lớp có tính chất final.
• abstract: Khai báo lớp trừu tượng, lớp này chỉ được phép chứa các phương thức trừu
tượng. Hơn nữa, không thể tạo các thể hiện (Instance) của các lớp trừu tượng bằng toán tử new
như các lớp thông thường.
Chương trình 2.1 khai báo một lớp thông thường với kiểu mặc định là public với dòng khai
báo.
Chương trình 2.1
package vidu.chuong4;
class Person
{
}
2.3.2 Sử dụng lớp
Lớp được sử dụng khi chương trình cần một đối tượng có kiểu của lớp đó. Khi đó, đối tượng
được khai báo dựa vào toán tử new:
<tên lớp> <tên đối tượng> = new <tên lớp>();
Ví dụ, muốn tạo một đối tượng có kiểu là lớp Person trong chương trình 4.1, ta dùng lệnh
sau:
Person myClass = new Person();
2.3.3 Khai báo thuộc tính của lớp
Thuộc tính của lớp được khai báo theo cú pháp:
<tính chất> <kiểu dữ liệu> <tên thuộc tính>;
• Kiểu dữ liệu: có thể là các kiểu dữ liệu cơ bản sẵn có của java, có thể là các lớp do
người dùng tự định nghĩa.
• Tên thuộc tính: được đặt tên theo quy tắc đặt tên biến của java.
• Tính chất: Các thuộc tính và phương thức của lớp có các tính chất được đặc trưng bởi
các từ khoá sau (giá trị mặc định là public):
- public: có thể được truy cập từ bên ngoài lớp định nghĩa.
- protected: chỉ được truy cập từ lớp định nghĩa và các lớp kế thừa từ lớp đó.
- private: chỉ được truy cập trong phạm vi bản thân lớp định nghĩa.
- static: được dùng chung cho một thể hiện của lớp, có thể được truy cập trực tiếp bằng
<tên lớp>.<tên thuộc tính> mà không cần khởi tạo một thể hiện của lớp.

-- 47 of 89 --

48
- abstract: định nghĩa một thuộc tính trừu tượng. Thuộc tính này không thể truy nhập
trong lớp nhưng có thể bị định nghĩa chồng ở các lớp kế thừa.
- final: một thuộc tính hằng, không bị định nghĩa chồng ở các lớp kế thừa.
- native: dùng cho phương thức khi cài đặt phụ thuộc môi trường trong một ngôn ngữ
khác, như C hay hợp ngữ.
- synchronized: dùng cho phương thức tới hạn, nhằm ngăn các tác động của các đối
tượng khác khi phương thức đang được thực hiện.
Chương trình 2.2 minh hoạ việc khai báo hai thuộc tính là tên và tuổi của lớp Người
(Person).
Chương trình 2.2
package vidu.chuong4;
class Person
{
public String name;
public int age;
}
2.3.4 Khai báo phương thức của lớp
Phương thức của lớp được khai báo theo cú pháp
<tính chất> <kiểu trả về> <tên phương thức> ([<các tham số>])
[throws <các ngoại lệ>]
{
}
• Tính chất: đặc trưng bởi các từ khoá tương tự như tính chất của thuộc tính. Giá trị mặc
định là public.
• Kiểu trả về: Kiểu dữ liệu trả về của phương thức, có thể là kiểu dữ liệu sẵn có của java
hoặc là kiểu do người dùng tự định nghĩa.
• Tên phương thức: tuân theo qui tắc đặt tên biến của java.
• Các ngoại lệ: là một đối tượng đặc biệt được tạo ra khi chương trình gặp lỗi. Java sẽ trả
lại cho chương trình ngoại lệ này theo từ khoá throws. Các ngoại lệ, nếu có, được phân cách nhau
bởi dấu phẩy.
• Các tham số: các tham số của phương thức, được liệt kê theo cặp <kiểu tham số>
<tên tham số>, các tham số được phân biệt bởi dấu phẩy.

-- 48 of 89 --

49
Chương trình 2.3 mô tả việc khai báo phương thức show() để hiển thị thông tin cá nhân của
lớp Person.
Chương trình 2.3
package vidu.chuong2;
class Person
{
public String name;
public int age;
public void show()
{
System.out.println( name + “ is ” + age + “ years old!”);
}
}
2.3.5 Phương thức khởi tạo của lớp
Phương thức khởi tạo (Constructor) được dùng để khởi tạo một thể hiện cụ thể của một lớp,
nghĩa là gán các giá trị khởi đầu cho các thuộc tính, nếu có, và tạo ra một đối tượng cụ thể. Phương
thức khởi tạo phải cùng tên với lớp.
Lưu ý:
• Phương thức khởi tạo phải có tên trùng với tên của lớp
• Phương thức khởi tạo không có giá trị trả về
• Phương thức khởi tạo có tính chất public
• Có thể có nhiều phương thức khởi tạo của cùng một lớp
Chương trình 2.4a minh hoạ một phương thức khởi tạo của lớp Person bằng cách gán giá trị
cho các thuộc tính tên và tuổi.

-- 49 of 89 --

50
Chương trình 2.4a
package vidu.chuong2;
class Person
{
public String name;
public int age;
// Phương thức khởi dựng
public Person(String name1, int age1)
{
name = name1;
age = age1;
}
public void show()
{
System.out.println( name + “ is ” + age + “ years old!”);
}
}
Chương trình 2.4b minh hoạ cách dùng lớp Person mà chúng ta vừa định nghĩa trong chương
trình 2.4a. Chương trình này sẽ tạo ra một đối tượng myPerson của lớp Person với các thuộc tính
có giá trị khởi tạo: name = ”Minh” và age = ”21”. Sau đó, chương trình sử dụng phương thức
show() của đối tượng myPerson để in ra dòng thông báo “Minh is 21 years old!”.
Chương trình 2.4b
package vidu.chuong4;
class PersonDemo
{
public static void main(String args[])
{
Person myPerson = new Person(“Minh”, 21); myPerson.show();
}
}

-- 50 of 89 --

51
2.3.6 Biến this
Biến this là một biến ẩn đặc biệt luôn tồn tại trong các lớp java: một lớp có đúng một biến
ẩn this. Biến này được sử dụng trong khi chạy và nó trỏ đến bản thân lớp chứa nó. Biến this
thường được sử dụng trong các hàm khởi tạo của lớp.
Chương trình 2.4c khai báo một lớp hoàn toàn giống với lớp được khai báo trong chương
trình 2.4a, nhưng chỉ khác là có dùng biến this trong hàm khởi tạo của lớp.
Chương trình 2.4c
package vidu.chuong4;
class Person
{
public String name;
public int age;
// Phương thức khởi dựng
public Person(String name, int age)
{
this.name = name;
this.age = age;
}
public void show()
{
System.out.println( name + “ is ” + age + “ years old!”);
}
}
Trong chương trình 2.4c, ta chú ý đến hàm khởi tạo của lớp, hàm này có hai biến cục bộ là
name và age, trùng với các biến của lớp. Do đó, trong phạm vi hàm này, biến this.name và this.age
sẽ chỉ các biến của lớp, còn các biến name và age sẽ chỉ các biến cục bộ của hàm. Cho nên, các
lệnh gán vẫn thực thi như trong chương trình 2.4a.

-- 51 of 89 --

52
BÀI 3: TÍNH BAO GÓI TRONG LẬP TRÌNH JAVA
3.1. Gói
3.1.1 Tạo gói cho chương trình và cách sử dụng gói
Gói tương tự như thư mục lưu trữ những lớp, interface và các gói con khác.
Những ưu điểm khi dùng gói (Package):
▪ Cho phép tổ chức các lớp vào những đơn vị nhỏ hơn
▪ Giúp tránh được tình trạng trùng lặp khi đặt tên.
▪ Cho phép bảo vệ các lớp đối tượng
▪ Tên gói (Package) có thể được dùng để nhận dạng chức năng của các lớp. Tạo gói:
Sử dụng lệnh: package <tên gói>; Những lưu ý khi tạo gói:
▪ Mã nguồn phải bắt đầu bằng lệnh „package‟
▪ Mã nguồn phải nằm trong cùng thư mục mang tên của gói
▪ Tên gói nên bắt đầu bằng ký tự thường (lower case) để phân biệt giữa lớp đối tượng và
gói
▪ Những lệnh khác phải viết phía dưới dòng khai báo gói là mệnh đề import, kế đến là các
mệnh đề định nghĩa lớp đối tượng
▪ Những lớp đối tượng trong gói cần phải được biên dịch
Sử dụng gói:
Để chương trình Java có thể sử dụng những gói này, ta phải import gói vào trong mã nguồn
▪ Cú pháp: import gói (importing packages):
▪ Xác định tập tin cần được import trong gói Hoặc có thể import toàn bộ gói Các bước tạo
ra gói (Package)
Khai báo gói
Import những gói chuẩn cần thiết
Khai báo và định nghĩa các lớp đối tượng có trong gói
Lưu các định nghĩa trên thành tập tin .java, và biên dịch những lớp đối tượng đã được định
nghĩa trong gói.
Sử dụng những gói do người dùng định nghĩa (user-defined packages):
▪ Mã nguồn của những chương trình này phải ở cùng thư mục của gói do người dùng định
nghĩa.
▪ Để những chương trình Java khác sử dụng những gói này, import gói vào trong mã nguồn
▪ Import những lớp đối tượng cần dùng
▪ Import toàn bộ gói
▪ Tạo tham chiếu đến những thành viên của gói
Xác lập CLASSPATH

-- 52 of 89 --

53
Là danh sách các thư mục, giúp cho việc tìm kiếm các tập tin lớp đối tượng tương ứng nên
xác lập CLASSPATH trong lúc thực thi (runtime), vì như vậy nó sẽ xác lập đường dẫn cho quá
trình thực thi hiện hành
Gói và điều khiển truy xuất (Packages & Access Control)
3.1.2 Giới thiệu một số gói quan trọng của Java
java.lang: Chứa các lớp quan trọng nhất của ngôn ngữ Java. Chúng bao gồm các kiểu dữ
liệu cơ bản như Character, Integer,… Chúng cũng chứa các lớp làm nhiệm vụ xử lý lỗi và
các lớp nhập xuất chuẩn. Một vài lớp quan trọng khác như String hay StringBuffer.
java.applet: Đây là package nhỏ nhất chứa một mình lớp Applet. Các lớp Applet nhúng
trong trang Web đều dẫn xuất từ lớp này.
java.awt: Package này đươợc gọi là Abstract Window Toolkit (AWT). Chúng chứa các tài
nguyên dùng để tạo giao diện đồ họa. Một số lớp bên trong là: Button, GridBagLayout,
Graphics.
java.io: Cung cấp thư viện nhập xuất chuẩn của ngôn ngữ. Chúng cho phép tạo và quản lý
dòng dữ liệu theo một vài cách.
java.util: Package này cung cấp một số công cụ hữu ích. Một vài lớp của package này là:
Date, Hashtable, Stack, Vector và StringTokenizer.
java.net: Cung cấp khả năng giao tiếp với máy từ xa. Cho phép tạo và kết nối với Socket
hoặc URL.
java.awt.event: Chứa các lớp dùng để xử lý các sự kiện trong chương trình như chuột, bàn
phím.
java.rmi: Công cụ để gọi hàm từ xa. Chúng cho phép tạo đối tượng trên máy khác và sử
dụng các đối tượng đó trên máy cục bộ.

-- 53 of 89 --

54
java.security: Cung cấp các công cụ cần thiết để mã hóa và đảm bảo tính an toàn của dữ
liệu truyền giữa máy trạm và máy chủ.
java.sql: Package này chứa Java DataBase Connectivity (JDBC), dùng để truy xuất cơ sở
dữ liệu quan hệ như Oracle, SQL Server.
java.math: Package này chứa các hàm toán học như abs, sqrt, sin, cos, max, min, round, exp
…
3.2 Lớp đối tượng
3.2.1 Định nghĩa lớp
▪ Lớp là mô hình khái quát đặc tính của một họ thực thể vật lý hoặc trừu tượng trong
chương trình.
▪ Định nghĩa lớp là đặc tả một kiểu dữ liệu mới và mô tả cách cài đặt kiểu dữ
▪ liệu đó.
▪ Mỗi đối tượng là một thể hiện của lớp.
* Cú pháp định nghĩa lớp:
[<Phạm vi hoặc kiểm soát truy nhập>] class <Tên lớp>
[extends <Tên lớp cha>] [implements <Tên giao diện>]
{ <Các thành phần của lớp> }
* Giải thích:
Phạm vi: Xác định phạm vi hoặc kiểm soát truy nhập.
▪ absstract: Không thể tạo ra một đối tượng cụ thể của lớp, lớp loại này là khung cơ sở
nhất để dẫn xuất ra các lớp con cháu.
▪ public: (công cộng) Cho phép sử dụng mọi nơi trong hệ thống.
▪ final: (lớp cuối cùng) Không thể sản sinh dẫn xuất ra các lớp con - Nếu không khai báo
phạm vi là truy cập trong gói chứa lớp đó.
▪ tên_lớp_cha: Tên lớp được phép kế thừa
▪ DS_tên_các_giao_diện: Tên các giao diện (được viết phân cách nhau bới dấu „,‟) được
phép sử dụng các phương thức và các hằng.
▪ class, extends, implements là các từ khoá.
Những phần trong cặp [ và ] là tùy chọn. Những phần này sẽ được đề cập chi tiết ở các
phần sau.
▪ Các thành phần của lớp gồm:
▪ Các biến thành phần : Xác định các thuộc tính(dữ liệu) của các đối tượng thuộc lớp đó
▪ Các toán tử tạo lập: Xác định cách cài đặt một đối tượng thuộc lớp
▪ Các phương thức: Xác định hành vi của các đối tượng thuộc lớp đó

-- 54 of 89 --

55
3.2.2 Các thuộc tính dữ liệu của lớp
▪ Biến thành phần có thể thuộc kiểu nguyên thuỷ, kiểu tham chiếu. Có thể khai báo các
biến kiểu nguyên thuỷ, kiểu mảng, kiểu String, hay kiểu lớp
* Mẫu khai báo:
<Phạm_vi> <Kiểu> <tên_biến>;
<Phạm_vi> <Kiểu> <tên_biến> = <Giá_trị_khởi_tạo>;
▪ Phạm vi: xác định phạm vi truy cập của các đối tượng đến hàm. có thể chọn một trong
các phạm vi.
▪ static: Biến tĩnh gắn với lớp, các đối tượng thuộc lớp có truy cập đến được.
▪ public: Có thể truy cập mọi nơi trong hệ thống (các đối tượng khác lớp có thể truy cập
được)
▪ protected: cho phép truy cập trong gói và trong các lớp thuộc gói khác nhưng được kế
thừa.
▪ private: của riêng đối tượng chí bên trong đối tượng.
▪ final: Không thể thay đổi
▪ volatile: có thể thay đổi bất thường và thông báo cho chương tình dịch không nên thực
hiện tối ưu đối với những biến như thế
3.2.3 Các hàm thành phần của lớp
▪ Hành vi của các đối tượng thuộc một lớp được xác định bởi các hàm thành phần của lớp
đó.
▪ Là các hàm, thủ tục thực hiện các phép xử lý trên các biến thành phần.
* Khai báo
<Phạm_vi> <Kiểu_giá_tri> <tên_hàm>(<DS các tham số hình thức>) <các_mệnh_đề_throws>
{//Thân hàm}
- phạm vi:
▪ public: Cho phép truy cập mọi nơi trong hệ thống
▪ private: Chỉ được truy xuất bên trong lớp chứa nó •protected: lớp đó và lớp con của nó
được truy xuất
▪ final: Không cho phép nạp chồng và ghi đè
▪ static: Không phụ thuộc vào đối tượng cụ thể, nó tác động lên toàn thể các mẫu tạo ra
từ lớp chứa nó
▪ abstract: Phương thức trừu tượng, không cài đặt gì ở lớp khai báo nó
▪ native: dùng cho phương thức khi cài đặt phụ thuộc môi trường trong một ngôn ngữ
khác, như C hay hợp ngữ.
▪ synchronized: dùng cho phương thức tới hạn, nhằm ngăn các tác động của các đối tượng
khác khi phương thức đang được thực hiện.
▪ Giá trị mặc định là public.

-- 55 of 89 --

56
➢ <Kiểu trả lại> có thể là kiểu nguyên thủy, kiểu lớp hoặc không có giá trị trả lại (kiểu
void).
➢ <Danh sách tham biến hình thức> bao gồm dãy các tham biến (kiểu và tên) phân cách
với nhau bởi dấu phẩy.
* Sử dụng phương thức
- Nếu phương thức không phải là static thì cần phải tạo ra một đối tượng, sau đó các phương
thức được thực hiện trên các đối tượng cụ thể. Để sử dụng phương thức ta dùng cấu trúc:
<tên đối tượng>.<tên_hàm>(<DS các tham số thực sự>) Khai báo đối tượng: <tên lớp>
<tên đối tượng> ;
Khởi tạo giá trị cho đối tượng :
<tên đối tượng> = new <tên lớp> (<danh sách tham số>) ;
Khai báo đối tượng và khởi tạo gía trị luôn :
<tên lớp> <tên đối tượng> = new <tên lớp> (<danh sách tham số>) ;
- Nếu phương thức là static thì gọi thông qua tên lớp
<tên_lớp>.<tên_hàm_tĩnh> (<Ds các tham số thực sự>)
- Các tham số trong các lời gọi hàm cung cấp cách thức trao đổi thông tin giữa đối tượng gửi và
đối tượng nhận thông điệp.
▪ Số các tham biến của danh sách hình thức phải bằng số các tham biến của danh sách
hiện thời.
▪ Kiểu của các tham biến hiện thời phải tương thích với kiểu của tham biến hình thức
tương ứng.
Kiểu của tham biến hình thức Giá trị được truyền
Các kiểu nguyên thủy Giá trị kiểu nguyên thủy
Kiểu lớp (class) Giá trị tham chiếu
Kiểu mảng (array) Giá trị tham chiếu
Ví dụ1: Tệp Demo.java

-- 56 of 89 --

57
public class Demo{
public static void main(String args[]){
int i =5;
if (i = = 0) return;
output(checkValue(args.length));
}
static void output(int value){
System.out.println(value);
}
static int checkValue(int i){
if (i > 3) return 1;
else return 2; }
}
Ví dụ2: Tệp Demo2.java
public class Demo2{
public static void main(String args[]){
int i =5;
Demo2 d = new Demo2();
if (i = = 0) return;
output(d.checkValue(args.length));
}
static void output(int value){
System.out.println(value);
}
public int checkValue(int i){
if (i > 3) return 1;
else return 2; }
}
* Phương thức và thuộc tính static: Phương thức và thuộc tính độc lập với đối tượng, có thể
sử dụng mà không cần có đối tượng,
Phương thức tĩnh: không sử dụng được thuộc tính thông thường (non-static), không gọi
được các phương thức thông thường.
* Điều khiển việc truy cập đến các thành viên của một lớp

-- 57 of 89 --

58
Khi xây dựng một lớp ta có thể hạn chế sự truy cập đến các thành viên của lớp, từ một đối
tượng khác.
Ta tóm tắt qua bảng sau:
Từ khóa
Truy cập
trong chính
lớp đó
Truy cập
trong lớp con
cùng gói
Truy cập
trong lớp con
khác gói
Truy cập
trong lớp
khác cùng
gói
Truy cập
trong lớp
khác khác gói
private X - - 	- 	-
protected X X X X -
public X X X X X
default X X - 	X -
Trong bảng trên thì X thể hiện cho sự truy cập hợp lệ còn – thể hiện không thể truy cập vào
thành phần này.
* Ví dụ: Các thành phần private
Các thành viên private chỉ có thể sử dụng bên trong lớp, ta không thể truy cập các thành
viên private từ bên ngoài lớp này.
Ví dụ
class Alpha{
private int iamprivate;
private void privateMethod()
{
System.out.println("privateMethod");
}
}
class Beta {
void accessMethod(){
Alpha a = new Alpha();
a.iamprivate = 10;// không hợp lệ
a.privateMethod();// không hợp lệ }
}
* Ví dụ
Các thành viên public có thể truy cập từ bất cứ đâu, ta se xem ví dụ sau: package Greek;
public class Alpha {

-- 58 of 89 --

59
public int iampublic;
public void publicMethod() {
System.out.println("publicMethod");
}
}
package Roman; import Greek.*;
class Beta {
void accessMethod() {
Alpha a = new Alpha();
a.iampublic = 10;// hợp lệ
a.publicMethod();// hợp lệ
}
}
* Ví dụ t gói
khi ta khai báo các thành viên mà không sử dụng một trong các từ public, private, protected
thì java mặc định thành viên đó có mức truy cập gói.Ví dụ
package Greek;
class Alpha {
int iampackage;
void packageMethod() {
System.out.println("packageMethod");
}
}
package Greek;
class Beta {
void accessMethod() {
Alpha a = new Alpha();

-- 59 of 89 --

60
BÀI 4: MẢNG VÀ CHUỖI TRONG JAVA
4.1 Khai báo mảng
<Kiểu các phần tử>[] <Tên mảng>; hoặc
<Kiểu các phần tử> <Tên mảng>[];
Trong đó <Kiểu các phần tử> có thể là kiểu nguyên thủy hoặc là kiểu lớp (tên lớp).
Kích thước của mảng chưa xác định khi khai báo
4.2 Tạo lập mảng
Để tạo lập đối tượng mảng thì phải xác định số phần tử của mảng đó.
<Tên mảng> = new <Kiểu các phần tử >[<Số phần tử>];
Trong đó:
<Kiểu các phần tử> là kiểu tương thích với kiểu mà mảng đã khai báo. Giá trị cực tiểu của
<Số phần tử> là 0.
Kết hợp cả khai báo với tạo lập mảng như sau:
<Kiểu các phần tử 1> <Tên mảng>[] = new <Kiểu các phần tử 2>[<Số phần tử>]; Khai báo
và tạo lập mảng <Tên mảng> kiểu <Kiểu các phần tử 1> để chứa <Số phần tử> các phần tử có
<Kiểu các phần tử 2>.
▪ <Kiểu các phần tử 1> và <Kiểu các phần tử 2> là hai kiểu tương thích với nhau. Nếu
mảng đó có kiểu nguyên thủy thì hai kiểu đó phải trùng nhau. Nếu là kiểu lớp thì <Kiểu các phần
tử 2> là lớp con của <Kiểu các phần tử 1> ( một lớp cũng được xem là lớp con của chính nó).
▪ Khi một mảng được tạo lập thì tất cả các phần tử của nó được khởi tạo giá trị mặc định
(0 hoặc 0.0 đối với kiểu số, false đối với kiểu boolean, null cho kiểu lớp).
Ví dụ:
float mangFloat[] = new float[20];// Các phần tử được gán trị mặc định
Object[] dayDen = new BongDen[5];// Các phần tử được gán mặc định
null Khởi tạo các mảng
Khai báo, tạo lập và gán ngay các giá trị ban đầu:
<Kiểu các phần tử >[] <Tên mảng> = {<Các giá trị ban đầu>};
Ví dụ: int[] mangInt = {1, 3, 5, 7, 9};
Tạo ra mangInt có 5 phần tử với phần tử đầu có giá trị là 1 (mangInt[0] = 1), phần tử thứ
hai là 3 (mangInt[1] = 3) , v.v.
Object[] dayDT = {new BongDen(), new BongDen(), null};
char[] charArr = {„a‟, „b‟, „a‟}; // mảng 3 ký tự và hoàn toàn khác với “aba”
4.3 Truy cập các phần tử của mảng
<Tên mảng>.length

-- 60 of 89 --

61
Phần tử thứ i của mảng là phần tử có chỉ số i - 1 (<Tên mảng>[i-1]). Truy cập vào phần tử
của mảng: <tên mảng>[i]
4.4 Mảng nhiều chiều
Định nghĩa:
<Kiểu các phần tử>[][]...[] <Tên mảng>;
hoặc
<Kiểu các phần tử> <Tên mảng>[][]...[];
Ví dụ : int[][] mang1; // Mảng hai chiều
tương đương với int mang1[][]; tương đương với int[] mang1[];
Khai báo với thiết lập mảng nhiều chiều tương tự mảng đơn. int[][] mangA = new int[4][5];
// Ma trận có 4 hàng, 5 cột
Truy nhập tới từng phần tử : mangA[i][j].
Kích thước của mangA là mangA.length = 4 và mỗi phần tử của nó lại là mảng có kích
thước là mangA[i].length = 5, i = 1, 2, ..., 4.
double[][] maTran = {
{1, 2, 3, 4}, // hàng 1
{0, 2, 0, 0}, // hàng 2
{0, 0, 3, 0}, // hàng 3
{0, 0, 0, 4}, // hàng 4
};
Lưu ý: Các mảng trong mảng nhiều chiều không nhất thiết phải có số phần tử giống nhau.
+ Chuyển từ kiểu mảng về Object (Mở rộng kiểu),
+ Chuyển từ Object sang kiểu mảng ( Thu hẹp kiểu).
Sao chép mảng :
Sử dụng phương thức arrayCopy của System public static void arraycopy( ArrayType[]
source, int srcIndex, ArrayType[] dest, int destIndex, int length)

-- 61 of 89 --

62
4.5 Các lớp cơ sở trong gói java.lang
4.5.1 Lớp String
Lớp String dựng cho những xâu ký tự bất biến (xâu chỉ đọc ), khi được khởi tạo giá trị đầu,
giá trị đó không thay đổi được nữa.
Phương thức khởi tạo (Constructor):
String(String s) String(<Kieu>[] mang) String(StringBuffer buf)
Ví dụ:
byte[] bytes = {97, 98,98,97};
char[] characters = {„a‟, „b‟, „b‟,„a‟};
StringBuffer buff = new StringBuffer(“abba”);
String byteStr = new String(bytes);// Chuyển mảng bytes về xâu
String charStr = new String(charactes);//charStr = “abba”
String buffStr = new String(buff);

-- 62 of 89 --

63
String str = new String(“abba”);
+ Có thể sử dụng: String str = “Dung dong den toi”;
Ví dụ: Khởi tạo chuỗi trong Java (String Initialization Sample Code).
Đây là ví dụ mô tả các phương pháp khác nhau để khởi tạo một chuỗi.
public class StringInitialization {
public static void main(String a[]){
String objStr_01 = "This is a string object";
String objStr_02 = new String("This is also string object"); char[] arrChar =
{'V','N','L','I','V','E','S'}; String objStr_03 = new String(arrChar);
String objStr_04 = objStr_03 + " This is another String object";
System.out.println("objStr_01: " + objStr_01);
System.out.println("objStr_02: " + objStr_02);
System.out.println("objStr_03: " + objStr_03);
System.out.println("objStr_04: " + objStr_04);
}
}
Kết quả chạy chương trình:
objStr_01: This is a string object
objStr_02: This is also string object
objStr_03: VNLIVES
objStr_04: VNLIVES This is another String object Đọc từng ký tự
+ int length(): kích thước xâu.
+ char charAt(int index): cho lại ký tự thứ index (bắt đầu từ 0) của xâu hiện thời (0 index
length()). (ngoại lệ StringIndexOutOfBoundsException).
So sánh các xâu
boolean equals(Object obj: kiểm tra xem đối tượng lớp String và đối tượng ở tham số có
cùng tập ký hiệu hay không
boolean equalsIgnoreCase(String str2) kiểm tra xem đối tượng lớp String và đối
tượng ở tham số có cùng tập ký hiệu hay không (phân biệt chữ hoa và chữ thường)
boolean startWith(String str)
boolean endWith(String str)
Hai hàm này cho kết quả true nếu xâu bắt đầu (kết thuc) bằng đối số str.
int compareTo(String str2)
int compareTo(Object obj)

-- 63 of 89 --

64
+ 0 nếu xâu hiện thời bằng xâu đối số,
+ nhỏ hơn 0, nếu xâu đó nhỏ hơn xâu đối số theo thứ tự từ điển,
+ lớn hơn 0, nếu xâu đó lớn hơn xâu đối số theo thứ tự từ điển,
Hàm compareTo() thứ hai thực hiện tương tự như như hàm đầu nếu đối số là chuyển về
được đối tượng xâu, ngược lại sẽ cho qua để xử lý ngoại lệ
ClassCastException.
Chuyển đổi xâu:
String toUpperCase()
String toLowerCase()
Ghép xâu
String concat(String str)
Tìm các ký tự và các xâu con
Nếu không tìm được các hàm này sẽ cho kết quả là -1.
int indexOf(int ch) Tìm chỉ số của lần xuất hiện đầu tiên của ch trong xâu.
int indexOf(int ch, int fromIndex) Tìm chỉ số của lần xuất hiện đầu tiên của ch trong xâu bắt
đầu từ fromIndex.
int indexOf(String str) Tìm chỉ số của lần xuất hiện đầu tiên của xâu con str trong xâu hiện
thời.
int indexOf(String str, int fromIndex) Tìm chỉ số của lần xuất hiện đầu tiên của xâu con str
bắt đầu từ fromIndex trong xâu hiện thời.
int lastindexOf( int ch)Tìm chỉ số của lần xuất hiện cuối cùng của ký tự ch trong xâu.
int lastindexOf(int ch, int fromIndex) Tìm chỉ số của lần xuất hiện cuối cùng của ch bắt đầu
từ fromIndex trong xâu.
int lastindexOf(String str) Tìm chỉ số của lần xuất hiện cuối cùng của xâu con str trong xâu
hiện thời.
int lastindexOf(String str, int fromIndex) Tìm chỉ số của lần xuất hiện cuối cùng của xâu
con str bắt đầu từ fromIndex trong xâu hiện thời.
String replace(char cu, char moi) Thay tất cả các lần xuất hiện của ký tự cu bằng ký tự moi
trong xâu.
Trích ra các xâu con
String trim() tạo một xâu mới, các ký tự “trắng” (những ký tự có giá trị nhỏ hơn giá trị dấu
cách „ „) ở trong xâu đều bị loại bỏ.
String substring(int startIndex)Cho kết quả là một xâu con được triết ra từ vị trí startIndex
đến cuối của xâu.
String substring(int startIndex, int endIndex) Cho kết quả là một xâu con được triết ra từ
vị trí startIndex đến vị trí endIndex của xâu.

-- 64 of 89 --

65
( ngoại lệ StringIndexOutOfBoundsException.)
Chuyển các đối tượng của Object về String
static String valueOf(Object obj)
static String valueOf(char[] characters)
Hai hàm này được nạp chồng để chuyển các đối tượng obj và mảng các ký tự
characters về xâu ký tự.
static String valueOf(boolean b)
static String valueOf(char c)Hàm đầu được nạp chồng để chuyển hai giá trị boolean:
true, false về xâu ký tự “true”, “false” tương ứng.
static String valueOf(int i)
static String valueOf(long l)
static String valueOf(float f)
static String valueOf(double d)
Các hàm này được nạp chồng để chuyển các giá trị số về dạng xâu ký tự.
Ví dụ: Sử dụng các hàm cơ bản của chuỗi.
package javaandroidvn;
public class JavaAndroidVn {
public static void main(String[] args) {
String str = "Android.Vn Android.Vn";
System.out.println("str = " + str);
// Lấy từ vị trí số 8 tới cuối cùng của chuỗi
System.out.println("str.substring(8) = " + str.substring(8));
//Lấy từ vị trí số 3 tới vị trí số 9 System.out.println("str.substring(3,9) = " + str.substring(3,
9));
//Độ dài chuỗi:
System.out.println("Độ dài chuỗi: str.length() = " + str.length());
//Lấy ra ký tự trong chuỗi theo chỉ số char ch; ch = str.charAt(4);
System.out.println("str.charAt(4) = " + ch);
// Thay 1 ký tự bằng ký tự khác trong chuỗi:
System.out.println("Thay tất cả ký tự 'n' bằng ký tự 'x' = " + str.replace('n', 'x')); //Tìm chuỗi
"And" là chuỗi con của chuỗi str, thay kết quả đầu tiên bằng chuỗi "xxx"
System.out.println("Thay And đầu tiên bằng xxx = " + str.replaceFirst("And", "xxx"));
//Thay toàn bộ chuỗi "And" của chuỗi str bằng chuỗi "xxx":
System.out.println("Thay tất cả And bằng xxx = " + str.replaceAll("And", "xxx"));

-- 65 of 89 --

66
//Chuyển thành chữ thường:
System.out.println("str chuyển về viết thường: " + str.toLowerCase()); //Chuyển thành chữ
hoa:
System.out.println("str chuyển về viết hoa: " + str.toUpperCase()); //Loại bỏ khoảng trống
2 bên chuỗi
String str1 = " "+str+" ";
System.out.println(" Android.Vn Android.Vn --> "+str1.trim());
}
}
4.5.2 Lớp StringBuilder
Trong java, lớp StringBuilder được sử dụng để tạo chuỗi có thể thay đổi (mutable). Lớp
StringBuilder trong java tương tự như lớp StringBuilder ngoại trừ nó không đồng bộ(non-
synchronized).
4.5.2.1 Các Constructor quan trọng của lớp StringBuilder trong java
1. StringBuilder(): Tạo ra một Builder chuỗi với dung lượng ban đầu là 16.
2. StringBuilder(String str): Tạo ra một Builder chuỗi với chuỗi cụ thể.
3. StringBuilder(int capacity): Tạo ra một Builder chuỗi với dung lượng được chỉ định
như độ dài chuỗi.
4.5.2.2 Các phương thức của lớp StringBuilder trong java
1. public StringBuilder append(String s): được sử dụng để nối thêm các chuỗi được chỉ
định với chuỗi này. Các phương thức append() được nạp chồng như append(char),
append(boolean), append(int), append(float), append(double), ...
2. public StringBuilder insert(int offset, String s): được sử dụng để chèn chuỗi chỉ định
với chuỗi này tại vị trí quy định. Các phương thức insert() được nạp chồng như insert(int, char),
insert(int, boolean), insert(int, int), insert(int, float), insert(int, double), ...
3. public StringBuilder replace(int startIndex, int endIndex, String str): được sử dụng
để thay thế chuỗi từ vị trị startIndex đến endIndex bằng chuỗi str.
4. public StringBuilder delete(int startIndex, int endIndex): được sử dụng để xóa chuỗi
từ vị trí startIndex đến endIndex.
5. public StringBuilder reverse(): được sử dụng để đảo ngược chuỗi.
6. public int capacity(): được sử dụng để trả về dung lượng hiện tại.
7. public void ensureCapacity(int minimumCapacity): được sử dụng để đảm bảo dung
lượng ít nhất bằng mức tối thiểu nhất định.
8. public char charAt(int index): được sử dụng trả về ký tự tại vị trí quy định.
9. public int length(): được sử dụng trả về chiều dài của chuỗi nghĩa là tổng số ký tự.

-- 66 of 89 --

67
10. public String substring(int beginIndex): được sử dụng trả về chuỗi con bắt đầu từ vị
trí được chỉ định.
11. public String substring(int beginIndex, int endIndex): được sử dụng trả về chuỗi con
với vị trí bắt đầu và vị trí kết thúc được chỉ định.
4.5.2.3 Các ví dụ về lớp StringBuilder trong java
Dưới đây là các ví dụ về các phương thức của lớp StringBuilder trong java
1) Phương thức append() của lớp StringBuilder trong java
Phương thức append() của lớp StringBuilder nối thêm tham số vào cuối chuỗi.
1
2
3
4
5
6
7
public class StringBuilderExam1 {
public static void main(String args[]) {
StringBuilder sb = new StringBuilder("Hello ");
sb.append("Java");//đến đây chuỗi ban đầu đã bị thay đổi
System.out.println(sb);//in Hello Java
}
}
2) Phương thức insert() của lớp StringBuilder trong java
Phương thức insert() của lớp StringBuilder chèn chuỗi vào chuỗi này từ vị trí quy định.
1
2
3
4
5
6
7
public class StringBuilderExam2 {
public static void main(String args[]) {
StringBuilder sb = new StringBuilder("Hello ");
sb.insert(1, "Java");//đến đây chuỗi ban đầu đã bị thay đổi
System.out.println(sb);//in -> HJavaello
}
}
3) Phương thức replace() của lớp StringBuilder trong java
Phương thức replace() của lớp StringBuilder thay thế chuỗi bằng chuỗi khác từ vị trị bắt
đầu và kết thúc được quy định.
1
2
3
4
5
6
7
public class StringBuilderExam3 {
public static void main(String args[]) {
StringBuilder sb = new StringBuilder("Hello");
sb.replace(1, 3, "Java");
System.out.println(sb);//in -> HJavalo
}
}
4) Phương thức delete() của lớp StringBuilder trong java

-- 67 of 89 --

68
Phương thức replace() của lớp StringBuilder xóa chuỗi từ vị trị bắt đầu và kết thúc được
quy định.
1
2
3
4
5
6
7
public class StringBuilderExam4 {
public static void main(String args[]) {
StringBuilder sb = new StringBuilder("Hello");
sb.delete(1, 3);
System.out.println(sb);//in -> Hlo
}
}
5) Phương thức reverse() của lớp StringBuilder trong java
Phương thức reverse() của lớp StringBuilder đảo ngược chuỗi hiện tại.
1
2
3
4
5
6
7
public class StringBuilderExam5 {
public static void main(String args[]) {
StringBuilder sb = new StringBuilder("Hello");
sb.reverse();
System.out.println(sb);//in -> olleH
}
}
6) Phương thức capacity() của lớp StringBuilder trong java
Phương thức capacity() của lớp StringBuilder trả về dung lượng của bộ nhớ đệm. Dung
lượng mặc định của bộ nhớ đệm là 16. Nếu số lượng ký tự của chuỗi tăng lên thì dung lượng được
tính theo công thức (dung lượng cũ*2)+2. Ví dụ: Nếu dung lượng hiện tại là 16, nó sẽ tăng lên
(16*2)+2=34.
1
2
3
4
5
6
7
8
9
public class StringBuilderExam6 {
public static void main(String args[]) {
StringBuilder sb = new StringBuilder();
System.out.println(sb.capacity());//mặc định là 16
sb.append("Hello");
System.out.println(sb.capacity());//đến đây vẫn là 16
sb.append("java is my favourite language");
System.out.println(sb.capacity());//đến đây là (16*2)+2=34 i.e
(dung lượng cũ*2)+2
}
}
7) Phương thức ensureCapacity() của lớp StringBuilder trong java
Phương thức ensureCapacity() của lớp StringBuilder đảm bảo rằng dung lượng đã cho là
tối thiểu với dung lượng hiện tại. Nếu nó lớn hơn dung lượng hiện tại, dung lượng hiện tại được

-- 68 of 89 --

69
tăng theo công thức (dung lượng cũ*2)+2. Ví dụ, dung lượng hiện tại là 16, nó sẽ tăng lên là
(16*2)+2=34.
1
2
3
4
5
6
7
8
9
10
11
12
13
14
public class StringBuilderExam7 {
public static void main(String args[]) {
StringBuilder sb = new StringBuilder();
System.out.println(sb.capacity());//mặc định là 16
sb.append("Hello");
System.out.println(sb.capacity());//đến đây là 16
sb.append("java is my favourite language");
System.out.println(sb.capacity());//đến đây là (16*2)+2=34 i.e
(dung lượng cũ*2)+2
sb.ensureCapacity(10);//đến đây không có sự thay đổi
System.out.println(sb.capacity());//đến đây là 34
sb.ensureCapacity(50);//đến đây là (34*2)+2
System.out.println(sb.capacity());//đến đây là 70
}
}
4.5.3 Lớp StringTokenizer
Lớp java.util.StringTokenizer cho phép bạn phân tách một chuỗi thành các phần tử token
của nó.
4.5.3.1 Các constructor của lớp StringTokenizer trong java
Constructor Mô tả
StringTokenizer(String str) tạo ra một lớp StringTokenizer với chuỗi chỉ định.
StringTokenizer(String str,
String delim)
tạo ra một lớp StringTokenizer dựa trên chuỗi chỉ
định và dấu phân cách.
StringTokenizer(String str,
String delim, boolean
returnValue)
tạo ra một lớp StringTokenizer dựa trên chuỗi
định, dấu phân cách và cờ hiệu. Nếu cờ hiệu là
true, dấu phân cách được xem như là các phần tử
token. Nếu là false, dấu phân cách không được
tính là các phần tử token.
4.5.3.2 Các phương thức của lớp StringTokenizer trong java
Các phương thức non-private của lớp StringTokenizer được tóm tắt trong bảng sau:
Phương thức Public Mô tả

-- 69 of 89 --

70
boolean hasMoreTokens() Trả về true nếu còn nhiều token trong chuỗi.
String nextToken() Trả về token tiếp theo khi duyệt đối tượng
StringTokenizer.
String nextToken(String
delim) Trả về token tiếp theo dựa trên dấu phân tách.
boolean hasMoreElements() Giống như phương thức hasMoreTokens().
Object nextElement() Giống như nextToken() nhưng nó trả về một đối
tượng.
int countTokens() Trả về tổng số lượng của các token.
4.5.3.3 Các ví dụ về lớp StringTokenizer trong java
Ví dụ 1: Dấu phân tách mặc định là khoẳng trắng (space). Nếu bạn không khai báo dấu
phân tách khi khởi tạo lớp StringTokenizer, thì mặc định sẽ là một hoặc nhiều khoảng trắng.
1
2
3
4
5
6
7
8
9
10
11
12
13
package vn.javavd1.string;
import java.util.StringTokenizer;
public class StringTokenizerSample1 {
public static void main(String args[]) {
StringTokenizer st = new StringTokenizer("Toi ten la Lan");
System.out.println("Tổng số token: " + st.countTokens());
while (st.hasMoreTokens()) {
System.out.println(st.nextToken());
}
}
}
Output:
Toi
ten
la
Lan

-- 70 of 89 --

71
Ví dụ 2: Chỉ định dấu phân cách. Dấu phân cách được chỉ định trong ví dụ này là dấu trừ (-
).
1
2
3
4
5
6
7
8
9
10
11
12
13
package vn.javavd2.string;
import java.util.StringTokenizer;
public class StringTokenizerSample2 {
public static void main(String args[]) {
StringTokenizer st = new StringTokenizer("Toi-ten-la---Lan", "-");
System.out.println("Tổng số token: " + st.countTokens());
while (st.hasMoreTokens()) {
System.out.println(st.nextToken());
}
}
}
Output:
Tổng số token: 4
Toi
ten
la
Lan
Ví dụ 3: Chỉ định tham số thứ 3 (returnValue) là false thì dấu phân cách không được tính là
các phần tử token.
1
2
3
4
5
6
7
8
9
10
11
12
13
package vn.javavd.string;
import java.util.StringTokenizer;
public class StringTokenizerSample3 {
public static void main(String args[]) {
StringTokenizer st = new StringTokenizer("Toi-ten-,la-Lan", "-,",false);
System.out.println("Tổng số token: " + st.countTokens());
while (st.hasMoreTokens()) {
System.out.println(st.nextToken());
}
}
}
Output:
Tổng số token: 4

-- 71 of 89 --

72
Toi
ten
la
Lan
Ví dụ 4: Chỉ định tham số thứ 3 (returnValue) là true thì dấu phân cách được tính là các
phần tử token.
1
2
3
4
5
6
7
8
9
10
11
12
13
package vn.javavd.string;
import java.util.StringTokenizer;
public class StringTokenizerSample4 {
public static void main(String args[]) {
StringTokenizer st = new StringTokenizer("Toi-ten-,la-Lan", "-,", true);
System.out.println("Tổng số token: " + st.countTokens());
while (st.hasMoreTokens()) {
System.out.println(st.nextToken());
}
}
}
Output:
Tổng số token: 8
Toi
-
ten
-
,
la
-
Lan
Ví dụ 5: chỉ định dấu phân cách trong hàm nextToken().
1
2
3
4
5
6
7
8
package vn.javavd5.string;
import java.util.StringTokenizer;
public class StringTokenizerSample5 {
public static void main(String args[]) {
StringTokenizer st = new StringTokenizer("Toi-ten-,la-Lan", "-,",
false);

-- 72 of 89 --

73
9
10
11
12
13
System.out.println("Tổng số token: " + st.countTokens());
// in chuỗi token dựa trên dấu phân cách
System.out.println("Chuỗi token: " + st.nextToken("-,"));
System.out.println("Chuỗi token kế tiếp: " + st.nextToken("e"));
}
}
Output:
Tổng số token: 4
Chuỗi token: Toi
Chuỗi token kế tiếp: -t

-- 73 of 89 --

74
BÀI 5: LẬP TRÌNH KẾ THỪA TRONG JAVA
5.1 Tính kế thừa
Tính kế thừa trong Java là môt kỹ thuật mà trong đó một đối tượng thu được tất cả thuộc tính
và hành vi của đối tượng cha. Ý tưởng đằng sau tính kế thừa trong Java là bạn có thể tạo các lớp
mới mà được xây dựng dựa trên các lớp đang tồn tại. Khi bạn kế thừa từ một lớp đang tồn tại, bạn
có thể tái sử dụng các phương thức và các trường của lớp cha, và bạn cũng có thể bổ sung thêm
các phương thức và các trường khác. Tính kế thừa biểu diễn mối quan hệ IS-A, còn được gọi là
mối quan hệ cha-con.
Khi chúng ta nói về tính kế thừa, từ khóa thường xuyên nhất được sử dụng là extends trong
java và implements trong java. Những từ khóa này có thể định nghĩa một kiểu là loại IS-A của loại
khác. Sử dụng những từ khóa, chúng ta có thể tạo một đối tượng sử dụng thuộc tính của đối tượng
khác. Chúng ta sử dụng từ khóa extends của lớp con để có thể kế thừa các thuộc tính của lớp cha
trừ các thuộc tính private của lớp cha.
5.2 Tại sao sử dụng tính kế thừa trong Java?
Để ghi đè phương thức (Method Overriding), do đó có thể thu được tính đa hình tại runtime.
Để làm tăng tính tái sử dụng của code.
5.2.1 Cú pháp của Tính kế thừa trong Java
class ten_lop_con extends ten_lop_cha
{
//cac phuong thuc va cac truong
}
Từ khóa extends chỉ rằng bạn đang tạo một lớp mới mà kế thừa từ một lớp đang tồn tại. Trong
Java, một lớp mà được kế thừa được gọi là một lớp cha. Lớp mới được gọi là lớp con.
Trong ví dụ sau, Programmer là lớp con và Employee là lớp cha. Mối quan hệ giữa hai lớp
là Programmer IS-A Employee. Nghĩa là Programmer là một kiểu của Employee.
class Employee{
float salary=40000;
}
class Programmer extends Employee{
int bonus=10000;
public static void main(String args[]){
Programmer p=new Programmer();
System.out.println("Luong Lap trinh vien la:"+p.salary);
System.out.println("Bonus cua Lap trinh vien la:"+p.bonus);
}

-- 74 of 89 --

75
}
Ở trên, đối tượng Programmer có thể truy cập trường của riêng lớp nó cũng như của lớp
Employee, đó là ví dụ cho tính tái sử dụng.
5.2.2 Các loại kế thừa trong Java
Trên cơ sở các lớp thì có 3 loại kế thừa trong Java, đó là single (đơn), multilevel (nhiều tầng)
và hierarchical (có cấu trúc). Trong lập trình Java, đa kế thừa (multiple) và kế thừa lai (hybrid) chỉ
được hỗ trợ thông qua Interface. Chúng ta sẽ tìm hiểu về Interface trong chương sau đó.
Ghi chú: Đa kế thừa không được hỗ trợ trong Java thông qua lớp. Khi một lớp kế thừa từ
nhiều lớp, thì đây là đa kế thừa.
Câu hỏi: Tại sao đa kế thừa không được hỗ trợ trong Java thông qua lớp?
Trả lời: Để giảm tính phức tạp và làm đơn giản hóa ngôn ngữ, đa kế thừa không được hỗ trợ
trong Java. Giả sử có tình huống có ba lớp là A, B và C. Lớp C kế thừa lớp A và B. Nếu các lớp A
và B có cùng phương thức và bạn gọi nó từ đối tượng lớp con, thì điều này gây là tính lưỡng nghĩa
là để gọi phương thức của lớp A hoặc lớp B.
Bởi vì, compile time error thì tốt hơn là runtime error, Java sẽ thông báo một compile time
error nếu bạn kế thừa 2 lớp. Do đó, dù bạn có hay không có cùng phương thức hay khác phương
thức, thì đó cũng là một lỗi tại compile time.
class A{
void msg(){System.out.println("Hello");}
}
class B{
void msg(){System.out.println("Welcome");}
}
class C extends A,B
{ //gia su neu no da co
Public Static void main(String args[]){

-- 75 of 89 --

76
C obj=new C();
obj.msg();//Bay gio phuong thuc msg() nao se duoc goi?
}
}
Chương trình trên sẽ cho một Compile Time Error.
Khi bạn đã hiểu rõ về từ khóa extends, chúng ta cùng tìm hiểu về từ khóa implements trong
quan hệ IS-A.
Từ khóa implements được sử dụng bởi các lớp mà kế thừa từ Interface. Interface có thể không
bao giờ được kết thừa bởi các lớp.Ví dụ:
public interface A {}
public class B implements A{
}
public class C extends B{
}
Từ khóa instanceof trong Java
Bây giờ chúng ta sẽ dùng toán tử instanceof để kiểm tra xem B có phải là một A và dog có
phải là một A.
interface A{}
class B implements A{}
public class C extends B{
public static void main(String args[]){
B m = new B();
C d = new C();
System.out.println(m instanceof A);
System.out.println(d instanceof B);
System.out.println(d instanceof A);
}
}
Kết quả in ra sẽ như sau:
true
true
true
Quan hệ HAS-A trong Java
Có những quan hệ chủ yếu dựa vào cách sử dụng. Nó xác định có hay không một lớp cụ thể
HAS-A. Quan hệ này giúp chúng ta giảm được dư thừa trong code cũng như tránh các bug.

-- 76 of 89 --

77
Cùng xem ví dụ dưới đây:
public class Vehicle{}
public class Speed{}
public class Van extends Vehicle{
private Speed sp;
}
Điều này chỉ ra rằng lớp Van có quan hệ HAS-A với lớp Speed. Việc sử dụng lớp riêng rẽ
cho lớp Speed, chúng ta không cần thiết phải đặt toàn bộ code của lớp Speed bên trong lớp Van,
điều này tăng tính tái sử dụng của lớp Speed cho nhiều ứng dụng.
Một đặc điểm quan trọng nữa phải ghi nhớ là Java chỉ hỗ trợ kế thừa đơn. Điều này nghĩa là
một lớp không thể kế thừa từ nhiều hơn một lớp. Do đó, đoạn code dưới đây là không hợp lệ:
public class C extends A, B{}
Mặc dù vậy một lớp vẫn có thể implement một hoặc nhiều interface. Điều này loại bỏ khả
năng không thể đa kế thừa trong Java.
5.2.3 Overloading (Nạp chồng phương thức) là gì?
Overloading là một kĩ thuật cho phép trong cùng một class có thể có nhiều phương thức cùng
tên nhưng khác nhau về số lượng tham số hoặc kiểu dữ liệu tham số. Ví dụ chúng ta có
hàm tinhTong dùng để cộng hai số nguyên. Khi muốn cộng ba số nguyên không lẽ tôi lại phải viết
một hàm với tên khác(chẳng hạn tinhTong1) và truyền vào 3 số nguyên hay sao? Như vậy thì code
sẽ trở nên phức tạp hơn trong khi hai hàm có cùng một mục đích là cộng các số nguyên lại với
nhau. Như vậy chúng ta sẽ overload hàm tinhTong như sau:

-- 77 of 89 --

78
Khi gọi hàm tinhTong và truyền vào số lượng tham số khác nhau thì sẽ gọi tới hàm có số
lượng tham số tương ứng
Chú ý vào cửa sổ "Watch 1" ta thấy giá trị của hai biến a và b lần lượt là giá trị trả về của hai
hàm tinhTong(int a, int b) và hàm tinhTong(int a, int b, int c)
Tương tự chứ ta có thể overload kiểu dữ liệu của tham số. Thay vì hàm tinhTong cộng hai số
nguyên thì tôi cũng có thể cộng hai số thực, chỉ cần truyền vào 2 tham số kiểu double.

-- 78 of 89 --

79
Tương tự giá trị biến c là giá trị trả về của hàm tinhTong(double a, double b) sau khi truyền
vào hai tham số kiểu double.

-- 79 of 89 --

80
Tạo constructor với số lượng tham số khác nhau cũng là một dạng của oveloading.
5.2.4 Overriding (Ghi đè phương thức) là gì?
Overrding (tên đầy đủ là Method Overriding), được sử dụng trong trường hợp lớp con kế
thừa từ lớp cha và muốn định nghĩa lại một phương thức đã có mặt ở lớp cha. Một lớp cha thông
thường có thể có nhiều lớp con kế thừa, tuy nhiên phương thức ở lớp cha có thể phù hợp với lớp
con này nhưng không phù hợp với lớp con khác, do đó lớp con cần ghi đè lại phương thức đó cho
phù hợp. Ví dụ class Animal có phương thức animalSound đại diện cho tiếng kêu của động vật.
Class Dog và Cat kế thừa từ class Animal, nhưng chó và mèo có tiếng kêu khác nhau nên phải
implement phương thức animalSound cho mỗi lớp khác nhau. Vì vậy cần phải ghi đè lại phương
thức animalSound ở hai lớp Dog và Cat bằng cách sử dụng từ khóa override như sau(lưu ý ví dụ
minh họa sử dụng code C#, những ngôn ngữ khác nhau sẽ overriding theo cú pháp khác nhau nhưng
về bản chất là như nhau).

-- 80 of 89 --

81
Ở hàm main tạo instance của class Animal, Dog và Cat sẽ cho kết quả như sau.

-- 81 of 89 --

82
=> Kết quả

-- 82 of 89 --

83
BÀI 6: LẬP TRÌNH TỔNG QUÁT TRONG JAVA
6.1 Khái niệm về tính trừu tượng
Tính trừu tượng là một tiến trình ẩn các chi tiết triển khai và chỉ hiển thị tính năng tới người
dùng. Nói cách khác, nó chỉ hiển thị các thứ quan trọng tới người dùng và ẩn các chi tiết nội tại, ví
dụ: để gửi tin nhắn, người dùng chỉ cần soạn text và gửi tin. Bạn không biết tiến trình xử lý nội tại
về phân phối tin nhắn. Tính trừu tượng giúp bạn trọng tâm hơn vào đối tượng thay vì quan tâm đến
cách nó thực hiện.
Trong trường hợp chúng ta muốn định nghĩa một lớp cha theo một cấu trúc trừu tượng cho
trước mà không cần hiện thực đầy đủ các phương thức. Tức là ta muốn tạo một lớp cha có dạng
chung cho tất cả các lớp con và để các lớp con hiện thực chi tiết. Khi đó, bạn muốn chắc chắn lớp
con có chồng lắp phương thức.
Như vậy, những phương thức phải được chồng lắp trong lớp con gọi là phương thức trừu
tượng, được khai báo abstract và không có phần thân phương thức.
Ví dụ: Trong các ứng dụng, bạn có thể vẽ đường tròn, hình chữ nhật, đoạn thẳng, đường
cong… Mỗi một đối tượng đồ hoạ này đều chứa các thuộc tính (vị trí, nét viền) và hành vi (di
chuyển, thay kích thước, vẽ). Bạn có thể khai báo chúng kế thừa lớp Graphic. Tuy nhiên vẽ một
đường tròn là hoàn toàn khác với vẽ một hình chữ nhật, nên lớp Graphic được khai báo là lớp trừu
tường, chứa các phương thức đã được hiện thực như moveTo, và phương thức trừu tượng như
draw:
Mỗi một lớp con không trừu tượng của lớp Graphic như Circle, Rectangle sẽ phải cài đặt đầy
đủ cho phương thức draw:

-- 83 of 89 --

84
6.2 Phương thức trừu tượng trong Java
Một phương thức được khai báo là abstract và không có chi tiết triển khai thì đó là phương
thức trừu tượng.
Nếu bạn muốn một lớp chứa một phương thức cụ thể nhưng bạn muốn triển khai thực sự
phương thức đó để được quyết định bởi các lớp con, thì bạn có thể khai báo phương thức đó trong
lớp cha ở dạng abstract.
Từ khóa abstract được sử dụng để khai báo một phương thức dạng abstract. Một phương thức
abstract không có thân phương thức.
Phương thức abstract sẽ không có định nghĩa, chỉ gồm tên phương thức:
// lop truu tuong Shape
abstract class Shape {
abstract void draw();
}
//Trong tinh huong nay, trinh trien khai duoc cung cap boi ai do, vi du: nguoi su dung cuoi
cung nao do
class Rectangle extends Shape {
void draw() {
System.out.println("Ve hinh chu nhat");
}
}
class Circle1 extends Shape {
void draw() {
System.out.println("Ve hinh tron");
}
}
//Trong tinh huong nay, phuong thuc duoc goi boi lap trinh vien hoac nguoi dung
class TestAbstraction1 {
public static void main(String args[]) {
Shape s = new Circle1(); //Trong tinh huong nay, doi tuong
duoc cung cap thong qua phuong thuc, chang han nhu getShape()
s.draw();
}
}

-- 84 of 89 --

85
6.3. Đặc điểm của Abstract Class
Một lớp được khai báo với từ khóa abstract là lớp trừu tượng (abstract class).
Lớp trừu tượng có thể có các phương thức abstract hoặc non-abtract.
Lớp trừu tượng có thể khai báo 0, 1 hoặc nhiều method trừu tượng bên trong.
Không thể khởi tạo 1 đối tượng trực tiếp từ một class trừu tượng.
Một lớp kế thừa từ lớp trừu tượng (subclass – lớp con) không cần phải implement non-
abstract methods, nhưng những method nào có abstract thì bắt buộc phải override. Trừ khi subclass
cũng là abstract.
Lớp trừu tượng có thể có thành viên dữ liệu, phương thức trừu tượng, constructor, và có thể
cả phương thức main().
6.4. Đặc điểm của Abstract Method
Một phương thức được khai báo là abstract và không có trình triển khai thì đó là phương thức
trừu tượng (abstract method).
Nếu bạn muốn một lớp chứa một phương thức cụ thể nhưng bạn muốn triển khai thực sự
phương thức đó để được quyết định bởi các lớp con, thì bạn có thể khai báo phương thức đó trong
lớp cha ở dạng abstract.
Từ khóa abstract được sử dụng để khai báo một phương thức dạng abstract. Phương thức
abstract sẽ không có định nghĩa, được theo sau bởi dấu chấm phẩy, không có dấu ngoặc nhọn theo
sau.

-- 85 of 89 --

86
BÀI 7: LẬP TRÌNH XỬ LÝ NGOẠI LỆ TRONG JAVA
7.1 Xử lý ngoại lệ
Exception Handling trong java hay xử lý ngoại lệ trong java là một cơ chế mạnh mẽ để xử lý
các lỗi runtime để có thể duy trì luồng bình thường của ứng dụng.
Trong bài này, chúng ta sẽ tìm hiểu về ngoại lệ (Exception) trong java, các kiểu ngoại lệ và
sự khác biệt giữa các ngoại lệ checked và unchecked.
7.1.1 Nội dung chính
Exception là gì?
Theo từ điển: Exception (ngoại lệ) là một tình trạng bất thường.
Trong java, ngoại lệ là một sự kiện làm gián đoạn luồng bình thường của chương trình. Nó
là một đối tượng được ném ra tại runtime.
Exception Handling là gì?
Exception Handling (xử lý ngoại lệ) là một cơ chế xử lý các lỗi runtime như ClassNotFound,
IO, SQL, Remote, vv
Lợi thế của Exception Handling trong java
Lợi thế cốt lõi của việc xử lý ngoại lệ là duy trì luồng bình thường của ứng dụng. Ngoại lệ
thường làm gián đoạn luồng bình thường của ứng dụng đó là lý do tại sao chúng ta sử dụng xử lý
ngoại lệ. Hãy xem xét kịch bản sau:
statement 1;
statement 2;
statement 3;
statement 4;
statement 5; //ngoại lệ xảy ra
statement 6;
statement 7;
statement 8;
statement 9;
statement 10;
Giả sử có 10 câu lệnh trong chương trình của bạn và xảy ra trường hợp ngoại lệ ở câu lệnh
5, phần còn lại của chương trình sẽ không được thực thi, nghĩa là câu lệnh 6 đến 10 sẽ không chạy.
Nếu chúng ta thực hiện xử lý ngoại lệ, phần còn lại của câu lệnh sẽ được thực hiện. Đó là lý do tại
sao chúng ta sử dụng xử lý ngoại lệ trong java.
7.1.2 Hệ thống cấp bậc của các lớp ngoại lệ trong Java

-- 86 of 89 --

87
7.1.3 Các kiểu của ngoại lệ
Có hai loại ngoại lệ chính là: checked và unchecked. Còn Sun Microsystem nói rằng có ba
loại ngoại lệ:
Checked Exception
Unchecked Exception
Error
Sự khác nhau giữa các ngoại lệ checked và unchecked
Checked Exception

-- 87 of 89 --

88
Các lớp extends từ lớp Throwable ngoại trừ RuntimeException và Error được gọi là checked
exception, ví dụ như Exception, SQLException vv. Các checked exception được kiểm tra tại
compile-time.
Ví dụ: ta có hàm testCheckedException() ném ra một ngoại lệ được extends từ lớp Exception,
nên khi nó được gọi ra trong hàm main, trình biên dịch sẽ check(báo lỗi) tức là trình biên dịch sẽ
nói ràng hàm này có ném lỗi ra đấy phải xử lý lỗi đi.
Unchecked Exception
Các lớp extends từ RuntimeException được gọi là unchecked exception, ví dụ:
ArithmeticException, NullPointerException, ArrayIndexOutOfBoundsException,... Các ngoại lệ
unchecked không được kiểm tra tại compile-time mà chúng được kiểm tra tại runtime.
Ví dụ: ta có hàm testUncheckedException() ném ra một ngoại lệ được extends từ lớp
RuntimeException, nên khi nó được gọi ra trong hàm main, trình biên dịch sẽ không check (không
báo lỗi). Mà khi chạy nếu có lỗi sẽ bắn ra tại runtime.
7.2. Error

-- 88 of 89 --

89
Error là lỗi không thể cứu chữa được, ví dụ: OutOfMemoryError, VirtualMachineError,
AssertionError, vv
Các kịch bản phổ biến nơi ngoại lệ có thể xảy ra
Có một số kịch bản mà ngoại lệ unchecked có thể xảy ra. Như các trường hợp sau:
7.2.1 Kịch bản ArithmeticException xảy ra
Nếu chúng ta chia bất kỳ số nào cho số 0, xảy ra ngoại lệ ArithmeticException.
int a=50/0;//ArithmeticException
7.2.2 Kịch bản NullPointerException xảy ra
Nếu chúng ta có bất kỳ biến nào có giá trị null , thực hiện bất kỳ hoạt động nào bởi biến đó
sẽ xảy ra ngoại lệ NullPointerException.
String s=null;
System.out.println(s.length());//NullPointerException
7.2.3 Kịch bản NumberFormatException xảy ra
Sự định dạng sai của bất kỳ giá trị nào, có thể xảy ra NumberFormatException. Giả sử ta có
một biến String có giá trị là các ký tự, chuyển đổi biến này thành số sẽ xảy ra
NumberFormatException
String s="abc";
int i=Integer.parseInt(s);//NumberFormatException
Kịch bản ArrayIndexOutOfBoundsException xảy ra
Nếu bạn chèn bất kỳ giá trị nào vào index sai, sẽ xảy ra ngoại lệ
ArrayIndexOutOfBoundsException như thể hiện dưới đây:
int a[]=new int[5];
a[10]=50; //ArrayIndexOutOfBoundsException
7.3 Các từ khóa xử lý ngoại lệ trong java
Có 5 từ khóa được sử dụng để xử lý ngoại lệ trong java, đó là:
try
catch
finally
throw
throws

-- 89 of 89 --
