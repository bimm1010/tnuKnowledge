---
tags: [eTNU, 07 - Lập trình hướng đối tượng [11536]]
---

# BÃ i 6. Láº­p trÃ¬nh tá»ng quÃ¡t trong java

BÀI 6	BÀI 6
LẬP TRÌNH TỔNG QUÁT TRONG JAVA
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 1

-- 1 of 32 --

Bài toán: Hệ thống quản lý các loại vật nuôi tại vườn thú Hà Nội
• Vườn thú Hà Nội muốn xây dựng một hệ thống để quản lý và giới thiệu các con
vật nuôi tại đó. Các loài vật nuôi cần quản lý như: hổ, khỉ, mèo, chó, sư tử, ngựa
v.v., các hoạt động liên quan đến từng vật nuôi: ăn, phát âm v.v.
• Nếu như nhóm tất cả các loài trên thuộc cùng nhóm động vật (animal) có khả
năng ăn và phát âm thì không thể hiện được hết các hành động của từng loài
vật như: chó là động vật có thể ăn thức ăn tạp và phát ra tiếng kêu gâu gâu,
mèo là động vật có thể ăn tạp và phát ra tiếng kêu meo meo, ngựa là động vật
có thể ăn cỏ và phát ra tiếng kêu hí hí v.v.. Cũng không thể quản lý chi tiết về
từng loài vật vì những loài vât này đều có những hành động chung là có thể ăn,
có thể phát âm, nhưng ăn gì và phát âm gì thì tùy vào từng loài vật.
Vậy theo Anh Chị để quản lý các loài vật nuôi ta nên xây dựng những
đối tượng
động vật trong hệ thống thế nào?
TÌNH HUỐNG DẪN NHẬP	TÌNH HUỐNG DẪN NHẬP
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 2

-- 2 of 32 --

MỤC TIÊU BÀI HỌC	MỤC TIÊU BÀI HỌC
• Trình bày về tính trừu tượng hóa, tính đa hình trong Java.
• Xây dựng chương trình đơn giản sử dụng lớp trừu tượng, interface.
• Phân tích một số bài toán đơn giản theo hướng đối tượng sử dụng các tính
chất về tính kế thừa, trừu tượng.
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 3

-- 3 of 32 --

NỘI DUNG BÀI HỌC	NỘI DUNG BÀI HỌC
6.1. Giới thiệu về tính trừu tượng trong lập trình hướng đối tượng.
6.2. Lập trình trừu tượng trong Java.
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 4

-- 4 of 32 --

6.1. TÍNH TRỪU TƯỢNG TRONG LẬP TRÌNH
HƯỚNG ĐỐI TƯỢNG
6.1. TÍNH TRỪU TƯỢNG TRONG LẬP TRÌNH
HƯỚNG ĐỐI TƯỢNG
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 5

-- 5 of 32 --

6.1. TÍNH TRỪU TƯỢNG TRONG LẬP TRÌNH
HƯỚNG ĐỐI TƯỢNG
6.1. TÍNH TRỪU TƯỢNG TRONG LẬP TRÌNH
HƯỚNG ĐỐI TƯỢNG
Một đặc tả trừu tượng cho ta biết một đối tượng có thể làm gì mà không bận tâm
vào việc nó làm như thế nào?
Sư tử có thể thực
hiện tất cả các chức
năng như: Nhìn,
ngửi, ăn, săn mồi…
mà không cần biết nó
thực hiện như thế
nào.
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 6

-- 6 of 32 --

6.2. LẬP TRÌNH TRỪU TƯỢNG TRONG JAVA	6.2. LẬP TRÌNH TRỪU TƯỢNG TRONG JAVA
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 7

-- 7 of 32 --

6.2. LẬP TRÌNH TRỪU TƯỢNG TRONG JAVA	6.2. LẬP TRÌNH TRỪU TƯỢNG TRONG JAVA
6.2.1. Lớp trừu tượng.
6.2.2. Interface – Giao diện.
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 8

-- 8 of 32 --

• Khi mới giới thiệu khái niệm đối tượng, ta nói rằng chúng có thể được nhóm lại
thành các lớp, trong đó mỗi lớp là một tập các đối tượng có cùng thuộc tính và
hành vi.
• Ta cũng nói theo chiều ngược lại rằng ta có thể định nghĩa một đối tượng như
là một thể hiện của một lớp.
• Nghĩa là: Lớp có thể tạo đối tượng.
• Hầu hết các lớp ta đã gặp đều tạo được thể hiện. Ta có thể tạo thể hiện của lớp
Student hay Employee.
6.2.1. LỚP TRỪU TƯỢNG	6.2.1. LỚP TRỪU TƯỢNG
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 9

-- 9 of 32 --

• Tuy nhiên, với một số lớp, có thể không hợp lý khi nghĩ đến chuyện tạo thể hiện
của các lớp đó.
• Ví dụ: Trong hệ thống quản lý loài vật nuôi: Horse, Dog, Cat là các lớp đối tượng.
➢ Vậy một đối tượng animal (động vật) chính xác là cái gì? Phương
thức pronunciation() sẽ đưa ra cái gì khi không biết đó là horse, dog hay cat.
➢ Ta có thể nói rằng một đối tượng chó là một thể hiện của động vật, nhưng
thực ra không phải, nó là một thể hiện của lớp dẫn xuất của động vật.
<<abstract>>
Animal
Horse Dog Cat
6.2.1. LỚP TRỪU TƯỢNG	6.2.1. LỚP TRỪU TƯỢNG
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 10

-- 10 of 32 --

• Lớp trừu tượng (Abstract Base Class– ABC) là một lớp không thể tạo thể hiện.
• Thực tế, ta thường phân nhóm các đối tượng theo kiểu này:
➢ Chó và mèo đều là động vật, nhưng một con động vật là con gì?
➢ Hay bia và rượu đều là đồ uống, nhưng một thứ đồ uống chính xác là cái gì?
• Có thể xác định xem một lớp có phải là lớp trừu tượng hay không khi ta không thể
tìm được một thể hiện của lớp này mà lại không phải là thể hiện của một lớp con
➢ Có con động vật nào không thuộc một nhóm nhỏ hơn không?
➢ Có đồ uống nào không thuộc một loại cụ thể hơn không?
• Lớp trừu tượng chứa các phương thức trừu tượng. Cách thức mô tả lớp và
phương thức trừu tượng:
public abstract class ClassName {
public abstract <returntype> methodName(<params>);
}
<<abstract>>
ClassName
public abstract class ClassName {
}
6.2.1. LỚP TRỪU TƯỢNG	6.2.1. LỚP TRỪU TƯỢNG
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 11

-- 11 of 32 --

Giả sử lớp animal là lớp trừu
tượng, nó có các lợi ích gì?
<<abstract>>
Animal
Horse Cat	Dog
Sơ đồ quan hệ giữa các lớp trong bài tập tình huống
Mọi thuộc tính và hành vi của lớp
cơ sở (Animal) có mặt trong mỗi
thể hiện của các lớp dẫn xuất
(Horse, Dog, Cat).
/**
* Animal.java
*/
public abstract class Animal {
protected String name;
//Constructor for objects of class Animal
public Animal(){ }
public Animal(String _name){ this.name = _name; }
//Abstract methods
protected abstract String pronunciation();
protected abstract String action();
protected abstract void eat();
protected String getName() {return this.name;}
}
Giải quyết bài tập tình huống
6.2.1. LỚP TRỪU TƯỢNG	6.2.1. LỚP TRỪU TƯỢNG
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 12

-- 12 of 32 --

/**
* Cat.java
*/
public class Cat{
//Constructor for objects of class Cat
public Cat(){ }
public Cat(String _name){ super(_name); }
//overriden methods
}
/**
* Horse.java
*/
public class Horse{
//Constructor for objects of class Horse
public Horse(){ }
public Horse(String _name){ super(_name); }
//overriden methods
public String pronunciation() { return "hi hi"; }
public String action() { return "chay dua"; }
public void eat() { System.out.println("An co");}
}
public String pronunciation() { return "meo meo"; }
public String action() { return "bat chuot"; }
public void eat() { System.out.println("An chuot");}
public String pronunciation() { return "gau gau"; }
Giải quyết bài tập tình huống
6.2.1. LỚP TRỪU TƯỢNG	6.2.1. LỚP TRỪU TƯỢNG
13

-- 13 of 32 --

/**
* Client.java
*/
public class Client
{
public static void main(String[] args) {
Animal dog = new Dog();
Animal cat = new Cat();
Animal horse = new Horse();
System.out.println("Dog pronunciation: " + dog.pronunciation());
System.out.println("Dog eat:"); dog.eat();
System.out.println("Cat pronunciation: " + cat.pronunciation());
System.out.println("Cat eat:"); cat.eat();
System.out.println("Horse pronunciation:" + horse.pronunciation());
System.out.println("Horse eat:"); horse.eat();
}
}
Giải quyết bài tập tình huống
6.2.1. LỚP TRỪU TƯỢNG	6.2.1. LỚP TRỪU TƯỢNG
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 14

-- 14 of 32 --

6.2.1. LỚP TRỪU TƯỢNG	6.2.1. LỚP TRỪU TƯỢNG
Các đặc điểm của lớp trừu tượng:
• Không thể tạo một đối tượng trực tiếp từ lớp trừu tượng.
• Lớp trừu tượng có thể chứa các thuộc tính và phương thức như các lớp thông
thường.
• Một lớp phải được khai báo là lớp trừu tượng nếu chứa các phương thức trừu
tượng.
• Lớp trừu tượng cần được kế thừa và cài đặt chi tiết các phương thức trừu
tượng ở các lớp con.
• Lớp trừu tượng tạo ra khả năng lập trình với các đối tượng khi chỉ biết các mô
tả trừu tượng về nó mà chưa có cài đặt chi tiết.
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 15

-- 15 of 32 --

Hãy nêu sự khác nhau giữa phương thức trừu tượng và phương
thức thông thường?
CÂU HỎI TƯƠNG TÁC	CÂU HỎI TƯƠNG TÁC
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 16

-- 16 of 32 --

Bài tập: Chương trình sử dụng đối tượng đồ họa (graphic) để vẽ các đối
tượng hình học cơ bản (shape)
Đáp án tham khảo
6.2.1. LỚP TRỪU TƯỢNG	6.2.1. LỚP TRỪU TƯỢNG
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 17

-- 17 of 32 --

TỪ KHOÁ FINAL
Từ khoá final được sử dụng cho lớp và các thành phần của lớp.
• Khi sử dụng cho khai báo lớp thì lớp đó sẽ không có khả năng được kế thừa
(Do vậy lớp này sẽ không phải là lớp abstract);
public final class ClassN{}
• Khi sử dụng cho khai báo hằng số:
public static final double PI=3.1415;
• Khi sử dụng cho khai báo phương thức thì phương thức đó sẽ không được
overriden (ghi đè) lại trong lớp kế thừa.
final void eat(){}
6.2.1. LỚP TRỪU TƯỢNG	6.2.1. LỚP TRỪU TƯỢNG
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 18

-- 18 of 32 --

CÂU HỎI TRẮC NGHIỆM	CÂU HỎI TRẮC NGHIỆM
Lớp chứa ít nhất một phương thức trừu tượng thì phải là lớp gì?
A. Lớp cha
B. Lớp con
C. Lớp trừu tượng
D. Interface
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 19

-- 19 of 32 --

• Nhược điểm của ứng dụng này là sự liên kết giữa SwitchButton và ElectricLamp khá
chặt. Như vậy mỗi switchbutton được tạo ra chỉ có thể điều khiển bật và tắt được
một loại đối tượng là ElectricLamp. Tuy nhiên trên thực tế, có rất nhiều loại đối
tượng cũng có khả năng bật tắt được ví dụ như quạt điện (ElectricFan), hay đài
(Radio), khi đó khả năng tái sử dụng của SwitchButton cho các thiết bị mới này là
không thể.
• Ngôn ngữ Java đưa ra một giải pháp cho vấn đề này đó là khái niệm về Interface.
Interface giúp cho người phân tích thiết kế có thể phân loại một nhóm các đối tượng
thuộc các lớp khác nhau dựa trên các hành vi tương tự nhau.
• Như trong ví dụ trên ta có ElectricLamp, ElectricFan, Radio v.v là các nhóm đối
tượng đều có khả năng bật và tắt (Switchable), do vậy trong thiết kế ta có thể tạo ra
một Interface lấy tên là Switchable với các tính năng được mô tả trước (bật và tắt).
Khi đó đối tượng SwitchButton chỉ cần kết nối tới một Switchable là có thể điều
khiển được đối tượng này, và do vậy SwitchButton lúc này có thể được sử dụng để
điều khiển rất nhiều các loại thiết bị Switchable khác nhau như ElectricLamp,
Radio, ElectricFan v.v…
Trong casestudy của Session 02 sự tương tác
giữa hai đối tượng: công tắc và bóng đèn:
6.2.2. INTERFACE	6.2.2. INTERFACE
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 20

-- 20 of 32 --

public interface InterfaceName {
}
public interface InterfaceName {
public <returntype> methodName1(<params>);
public <returntype> methodName2(<params>);
}
6.2.2. INTERFACE	6.2.2. INTERFACE
• Khái niệm Inteface giúp tạo ra các quy tắc bao gồm các mô tả trừu tượng về
khả năng của một đối tượng để từ đó làm cơ sở phân nhóm các lớp khác
nhau dựa trên khả năng của chúng.
• Interface gần giống như một lớp trừu tượng, tuy nhiên nó chỉ chứa các phương
thức trừu tượng và các hằng số thuộc lớp.
• Cách khai báo:
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 21

-- 21 of 32 --

6.2.2. INTERFACE	6.2.2. INTERFACE
Các đặc điểm cơ bản:
• Interface không cho phép tạo ra các thể hiện trực tiếp.
• Inteface có thể được kế thừa để tạo ra một interface mới.
• Một lớp không thể kế thừa từ một interface.
• Một lớp được phép mang 1 hoặc nhiều interface thông qua cơ chế cài đặt interface.
• Khi một lớp mang một interface nào thì các đối tượng thuộc lớp đó được coi như là
thể hiện của interface đó.
• Interface thường được nhắc đến như là cách thức nhằm bù lại hạn chế không hỗ trợ
đa kế thừa trong Java.
• Interface giúp mô tả mối quan hệ “có tính năng” giữa các đối tượng: Ví dụ: Quạt
điện“có khả năng bật tắt”, Radio “có khả năng bật tắt” v.v.. Khi đó có thể nói quạt điện
và radio là những đối tượng “Có khả năng bật tắt”.
• Cách sử dụng và cài đặt interface:
➢ Một lớp bất kỳ có thể mang (cài đặt) một hoặc nhiều interface khác nhau bằng
cách sử dụng từ khoá implements theo sau là danh sách các interface.
➢ Một lớp khi cài đặt interface sẽ tiến hành cài đặt chi tiết các phương thức đã mô
tả trong các interface đó nếu không phải thay thế phương thức không cài đặt
bằng một phương thức trừu tượng 22

-- 22 of 32 --

Ví dụ: Cách cài đặt và sử dụng interface.
6.2.2. INTERFACE	6.2.2. INTERFACE
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 23

-- 23 of 32 --

/**
* Write a description of interface Switchable here.
*
* @author (your name)
* @version (a version number or a date)
*/
public interface Switchable
{
void switchOn();
void switchOff();
}
/**
* Write a description of class SwitchButton here.
* @author (your name)
* @version (a version number or a date)
public class SwitchButton{ private
Switchable switchObj;
/**
* Constructor for objects of class SwitchButton
*/
public SwitchButton() { }
public void connectTo(Switchable switchObj) {
this.switchObj=switchObj;
}
public void switchOn() {
switchObj.switchOn();
}
public void switchOff() {
switchObj.switchOff();
}
}
6.2.2. INTERFACE	6.2.2. INTERFACE
Ví dụ:
24

-- 24 of 32 --

/**
* Write a description of class ElectricLamp here.
*
* @author (your name)
* @version (a version number or a date)
*/
public class ElectricLamp implements Switchable
{
/**
* Fields
*/
private String status;
/**
* Constructor for objects of class ElectricLamp
*/
public ElectricLamp()
{
// To do:
status="Dark!";
}
public void switchOn() {
status="Light!";
System.out.println(status);
}
public void switchOff() {
status="Dark!";
System.out.println(status);
}
}
6.2.2. INTERFACE	6.2.2. INTERFACE
Ví dụ:
25

-- 25 of 32 --

/**
* Write a description of class Radio here.
*
* @author (your name)
* @version (a version number or a date)
*/
public class Radio implements Switchable
/**
* Fields
*/
private String status;
/**
* Constructor for objects of class Radio
*/
public Radio()
{
// To do: status="............";
}
public void switchOn() {
status="^&%&^%^$^%@!)(^#!";
System.out.println(status);
}
public void switchOff() {
status="............";
System.out.println(status);
}
}
Đáp án bài tập tham khảo
6.2.2. INTERFACE	6.2.2. INTERFACE
Ví dụ:
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 26

-- 26 of 32 --

Sự khác biệt giữa lớp trừu tượng và Interface?
CÂU HỎI TƯƠNG TÁC	CÂU HỎI TƯƠNG TÁC
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 27

-- 27 of 32 --

CÂU HỎI TRẮC NGHIỆM	CÂU HỎI TRẮC NGHIỆM
Tạo interface có đúng không?
Public interface NewInterface { }
A. Đúng
B. Sai
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 28

-- 28 of 32 --

Sau khi học xong bài này chúng ta đã nắm được các kiến thức sau:
• Hiểu về tính trừu tượng trong lập trình hướng đối tượng;
• Cài đặt chương trình sử dụng lớp trừu tượng trong java;
• Cài đặt chương trình sử dụng interface trong java;
• Hiểu về tính đa hình trong lập trình hướng đối tượng.
TÓM LƯỢC CUỐI BÀI	TÓM LƯỢC CUỐI BÀI
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 29

-- 29 of 32 --

CÂU HỎI TRẮC NGHIỆM	CÂU HỎI TRẮC NGHIỆM
Câu 1: Phương thức được khai báo với từ khóa abstract được sử dụng khi
bạn muốn viết các đonạ code đầy đủ trong nó.
Câu 2: Phương thức được khai báo với từ khóa final được sử dụng khi bạn
muốn viết các đoạn code đẩy đủ trong nó.
A. Câu 1 đúng, câu 2 sai
B. Câu 1 sai, câu 2 đúng
C. Cả 2 câu đúng
D. Cả 2 câu sai
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 30

-- 30 of 32 --

CÂU HỎI THƯỜNG GẶP	CÂU HỎI THƯỜNG GẶP
• Sự khác biệt giữa lớp abstract và interface là gì?
Gợi ý: Lớp abstract:
✓Đơn kế thừa: tại 1 thời điểm chỉ cho phép 1 lớp kế thừa từ nó.
✓Có thể chứa các phương thức là abstract hoặc các phương thức thông thường.
✓Có thể chứa các thuộc tính.
Interface:
✓Đa kế thừa: Tại 1 thời điểm nhiều lớp có thể thực thi được nhiều interface khác
nhau.
✓Chỉ chứa các phương thức abstract.
✓Chỉ chứa các thuộc tính hằng.
• Tính đa hình là gì?
• Các phương thức trong interface có được khai báo với bổ từ private không?
• Lớp abstract là lớp như thế nào?
• Phương thức abstract là phương thức như thế nào?
• Interface là gì?
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 31

-- 31 of 32 --

THUẬT NGỮ	THUẬT NGỮ
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 32

-- 32 of 32 --
