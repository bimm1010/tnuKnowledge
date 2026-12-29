---
tags: [eTNU, 07 - Lập trình hướng đối tượng [11536]]
---

# BÃ i 5. Láº­p trÃ¬nh káº¿ thá»«a trong java

LẬP TRÌNH KẾ THỪA TRONG JAVA
BÀI 5	BÀI 5
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 1

-- 1 of 34 --

TÌNH HUỐNG DẪN NHẬP	TÌNH HUỐNG DẪN NHẬP
Vậy theo Anh Chị làm thế nào để hệ thống có thể tránh sự lặp lại trong
cách quản lý thông tin của nhân viên và sinh viên?
Bài toán: Xây dựng hệ thống quản lý nhân sự và sinh viên của trung tâm tin
học PT.
Giám đốc Trung tâm tin học PT muốn xây dựng hệ thống phần mềm để tiện quản
lý sinh viên và nhân sự trong Trung tâm. Có 2 yếu tố liên quan đến nhân sự cần
quản lý:
• Nhân Viên (có tên, ngày sinh, giới tính, ngày vào làm, điểm thi).
• Sinh Viên (có tên, ngày sinh, giới tính, ngày nhập học, tiền lương).
Vì sinh Viên và nhân Viên thuộc vào vị trí quản lý khác nhau mà lại có những
thông số quản lý giống nhau nhưng không thể gộp chung để quản lý được. Do đó
nếu có sự thay đổi về thông số trong cách quản lý (giả sử thay đổi về cách quản
lý ngày sinh) phải sửa lại thông tin cho cả nhân viên và sinh viên.
Nên một yêu cầu khác là làm sao để hệ thống có thể nhóm những thông tin giống
nhau của Sinh Viên và Nhân Viên để tiện quản lý.
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 2

-- 2 of 34 --

MỤC TIÊU BÀI HỌC	MỤC TIÊU BÀI HỌC
•Trình bày một số khái niệm cơ bản về tính kế thừa trong Java (Supper Class,
Sub-Class, Overriding).
• Xây dựng chương trình Java đơn giản sử dụng tính kế thừa.
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 3

-- 3 of 34 --

NỘI DUNG BÀI HỌC	NỘI DUNG BÀI HỌC
5.1. Tính kế thừa trong lập trình hướng đối tượng.
5.2. Lập trình kế thừa trong Java.
5.3. Vấn đề Upcasting – Downcasting.
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 4

-- 4 of 34 --

5.1. TÍNH KẾ THỪA	5.1. TÍNH KẾ THỪA
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 5

-- 5 of 34 --

• Kế thừa là là khái niệm dùng để chỉ quá trình
tạo ra các lớp mới dựa trên những đặc điểm
và phương thức của một lớp đã có.
• Kế thừa giúp tránh việc phải xây dựng lại các
đặc tính đã có của một lớp, tạo ra khả năng
mở rộng và nâng cấp một cách đơn giản,
hiệu quả.
Đối tượng sinh viên và nhân viên kế
thừa từ đối tượng con người.
5.1. TÍNH KẾ THỪA	5.1. TÍNH KẾ THỪA
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 6

-- 6 of 34 --

5.2. LẬP TRÌNH KẾ THỪA TRONG JAVA	5.2. LẬP TRÌNH KẾ THỪA TRONG JAVA
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 7

-- 7 of 34 --

5.2. LẬP TRÌNH KẾ THỪA TRONG JAVA	5.2. LẬP TRÌNH KẾ THỪA TRONG JAVA
5.2.1. Supper Class và Sub-Class.
5.2.2. Xây dựng kế thừa với ngôn ngữ Java.
5.2.3. Overriding, Overloading.
5.2.4. Từ khóa super.
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 8

-- 8 of 34 --

• Super Class là thuật ngữ dùng để chỉ các lớp cho phép các lớp khác kế thừa.
Có thể gọi là lớp Cơ sở hay lớp Cha. (lớp Person).
• Sub-class là thuật ngữ dùng để chỉ các lớp kế thừa. Có thể gọi là lớp Dẫn xuất
hay lớp Con. (lớp Student và Employee).
• Lớp kế thừa sẽ được thừa hưởng các đặc điểm từ lớp cơ sở bao gồm các
phương thức và các trường nếu được phép.
• Khi một lớp A kế thừa từ một lớp B, ta có mối quan hệ A là B:
➢ Trong bài toán tình huống ta phân tích lớp Student và Employee có chung
lớp Person. Vậy Student kế thừa từ lớp Person →Student là Person.
➢ Như vậy mọi đặc điểm mô tả trong lớp Person đều có thể xuất hiện trong
lớp Student.
5.2.1. SUPER CLASS VÀ SUB-CLASS	5.2.1. SUPER CLASS VÀ SUB-CLASS
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 9
Person
Student
Mark
• Name
• Age
• Address
Mọi Student, Employee đều có các
thuộc tính Name, Age, Address
Employee
Salary

-- 9 of 34 --

• Trong Java, mặc định tất cả các lớp đều được kế thừa từ một lớp cơ sở là
lớp java.lang.Object.
• Java cho phép một lớp chỉ được kế thừa từ một lớp cơ sở.
• Hàm tạo là thành phần không được kế thừa.
• Trong bài toán tình huống xây dựng lớp Person, lớp Employee kế thừa lớp
Person:
public class Employee extends
Person
{
}
5.2.2. XÂY DỰNG KẾ THỪA TRONG JAVA	5.2.2. XÂY DỰNG KẾ THỪA TRONG JAVA
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 10

-- 10 of 34 --

TRUY XUẤT CÁC THÀNH PHẦN
Mặc dù lớp con chứa tất cả các thành phần của lớp cha, nhưng nó không thể
truy xuất các thành phần được khai báo là private trong lớp cha.
Person
Student
Mark
• Name
• Age
• Address
Mọi Student, Employee đều có các
thuộc tính Name, Age, Address
Employee
Salary
Giả sử các thuộc tính name, age, address được khai báo là private trong
lớp Person. Thì trong lớp Student, không thể truy xuất trực tiếp vào các thuộc
tính này. Để truy xuất được, ta xây dựng cặp hàm set/get (như trong
session1).
Student st01 = new Student();
st01.name = "Nguyen Van A"; //đoạn code này sẽ sinh lỗi
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 11
5.2.2. XÂY DỰNG KẾ THỪA TRONG JAVA	5.2.2. XÂY DỰNG KẾ THỪA TRONG JAVA

-- 11 of 34 --

BIẾN CỦA LỚP CHA CÓ THỂ THAM CHIẾU ĐẾN MỘT LỚP CON
Một biến tham chiếu của lớp cha có thể gán để tham chiếu đến một lớp con bất
kỳ dẫn xuất từ lớp cha.
Person peter = new Employee();
peter.mark = 20.5; //lỗi
peter là một tham chiếu đến đối tượng Employee, do đó chỉ có quyền truy
xuất những thành phần được định nghĩa bới lớp cha (Person).
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 12
5.2.2. XÂY DỰNG KẾ THỪA TRONG JAVA	5.2.2. XÂY DỰNG KẾ THỪA TRONG JAVA
Person
Student
Mark
• Name
• Age
• Address
Mọi Student, Employee đều có các
thuộc tính Name, Age, Address
Employee
Salary

-- 12 of 34 --

Sự khác nhau giữa lớp cha và lớp con?
CÂU HỎI TƯƠNG TÁC	CÂU HỎI TƯƠNG TÁC
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 13

-- 13 of 34 --

5.2.3. OVERRIDING, OVERLOADING	5.2.3. OVERRIDING, OVERLOADING
Overriding
Overloading.
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 14

-- 14 of 34 --

Overriding là cơ chế cho phép lớp con
có
phương thức đã được cài đặt ở lớp cha.
" "
public class Person {
protected String name;
/**
* Constructor for objects of
class Person
*/
public Person(String name) {
// To do:
this.name=name;
}
public void sayHello() {
System.out.println("Hello!"+name);
}
}
public class Employee extends Person
{
/**
* Constructor for objects of
class Employee
*/
public Employee(String name) {
// To do:
super(name);
}
//overriding
public void sayHello() {
System.out.println( Hi! +name);
}
}
Cài đặt lại phương thức
sayHello() của lớp Person
v
Kết quả chạy trên BlueJ
OVERRIDING
5.2.3. OVERRIDING, OVERLOADING	5.2.3. OVERRIDING, OVERLOADING
15

-- 15 of 34 --

OVERLOADING
• Overloading là cơ chế cho phép trong một lớp có thể có nhiều hơn một
phương thức có cùng tên, kiểu dữ liệu trả về nhưng khác nhau về số lượng
tham số truyền vào;
• Constructor cũng là phương thức, do đó constructor cũng được overloaded.
Overloading constructor:
Person p1 = new Person();
Person p2 = new
Person("person");
public class Person {
protected String name;
public Person(){ //no body }
/**
* Constructor for objects of class
Person
*/
public Person(String name) {
// To do:
this.name=name;
}
public void sayHello() {
System.out.println("Hello!"+name);
}
}
5.2.3. OVERRIDING, OVERLOADING	5.2.3. OVERRIDING, OVERLOADING
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 16

-- 16 of 34 --

Hãy phân biệt hai quá trình Overloading và
Overriding?
CÂU HỎI TƯƠNG TÁC	CÂU HỎI TƯƠNG TÁC
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 17

-- 17 of 34 --

• Sử dụng từ khoá super giúp lập trình viên có thể tái sử dụng các hàm tạo
cũng như các phương thức đã được cài đặt ở lớp cơ sở từ lớp con.
• Sử dụng từ khóa super để gọi lại hàm tạo của lớp cha trong hàm tạo của lớp
con.
public class Person {
protected String name;
/**
* Constructor for objects of
class Person
*/
public Person(String name) {
this.name=name;
}
public void count() {
System.out.println("1 2 3");
}
}
public class Employee extends Person
{
/**
* Constructor Employee
*/
public Employee(String name) {
super(name);
}
public void count() {
super.count();
System.out.println("4 5 6");
}
}
5.2.4. TỪ KHOÁ SUPER	5.2.4. TỪ KHOÁ SUPER
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 18

-- 18 of 34 --

Kết quả chạy trên BlueJ
5.2.4. TỪ KHOÁ SUPER	5.2.4. TỪ KHOÁ SUPER
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 19

-- 19 of 34 --

CÂU HỎI TRẮC NGHIỆM	CÂU HỎI TRẮC NGHIỆM
Một lớp kế thừa từ một lớp khác được gọi là super-class:
A. Đúng
B. Sai
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 20

-- 20 of 34 --

5.3. UPCASTING, DOWNCASTING	5.3. UPCASTING, DOWNCASTING
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 21

-- 21 of 34 --

5.3. UPCASTING, DOWNCASTING	5.3. UPCASTING, DOWNCASTING
Upcasting.
Downcasting.
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 22

-- 22 of 34 --

• Upcasting là một biểu hiện đặc trưng
của lập trình kế thừa, khi một đối
tượng thuộc lớp con được coi như là
một thể hiện của lớp cha (up-
casting).
• Ví dụ:
Client Person
Employee
public class Person {
protected String name;
public Person(String name) {
this.name=name;
}
public void sayHello() {
System.out.println("Hello!"+name);
public class Employee extends
Person {
/**
* Constructor for objects of
class Employee
*/
}
{
public Employee(String name)
public void communication(Person someone) {
this.sayHello();
someone.sayHello();
}
}
// To do:
super(name);
}
}
5.3.1. UPCASTING	5.3.1. UPCASTING
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 23

-- 23 of 34 --

5.3.1. UPCASTING	5.3.1. UPCASTING
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 24

-- 24 of 34 --

• Downcasting là cơ chế ép kiểu ngược lại với upcasting.
• Downcasting được sử dụng khi một đối tượng ban đầu được khai báo như là
một thể hiện của lớp cha nhưng trong tình huống cụ thể cần phải hành xử như
là một thể hiện của lớp con.
• Downcasting thông thường được sử dụng kèm với từ khoá instaceof giúp quá
trình ép kiểu an toàn hơn.
public class Person {
protected String name;
/**
* Constructor for objects of class
Person
*/
public Person(){ }
public Person(String name) {
// To do:
this.name=name;
}
public void check(Person someone) {
if(someone instanceof Employee) {
((Employee)
someone).printSalary();
}
}
}
public class Employee extends Person {
protected double salary=100;
/**
* Constructor for objects of class
Employee
*/
public Employee(String name) {
// To do:
super(name);
}
public double getSalary() {
return salary;
}
public void printSalary() {
System.out.println(salary+"$");
}
}
5.3.2. DOWNCASTING	5.3.2. DOWNCASTING
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 25

-- 25 of 34 --

Ví dụ tham khảo
5.3.2. DOWNCASTING	5.3.2. DOWNCASTING
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 26

-- 26 of 34 --

public class Animal {
private String name;
public Animal() {
}
public Animal(String name) {
this.name = name;
}
public String getName() {
return name;
}
public void phatAm(){
System.out.println("Phat Am");
}
}
public class Cat extends Animal {
public Cat(String _name) {
super(_name);
}
@Override
public void phatAm() {
System.out.println("Meo meo");
}
}
public class Dog extends Animal{
public Dog(String _name) {
super(_name);
}
@Override
public void phatAm() {
System.out.println( "Gau gau");
}
public class Main {
public static void main(String[] args) {
Animal dog = new Dog("Dog keu: ");
System.out.print(dog.getName());
dog.phatAm();
Animal cat = new Cat("Cat keu: ");
System.out.print(cat.getName());
cat.phatAm();
}
}
CASE STUDY	CASE STUDY
27

-- 27 of 34 --

• Viết một lớp các đối tượng Person với những đặc tính sau: Có thuộc tính tên, Có thuộc tính tuổi,
Có thuộc tính giới tính.
• Từ lớp Person phát triển các lớp Employee, Manager, Student và Programmer với những đặc
điểm được mô tả lần lượt như sau:
➢Lớp Employee: Kế thừa những đặc điểm của Person (Employee là Person)
o Có thuộc tính số tiền lương cơ bản.
o Có thuộc tính hệ số cơ bản.
o Có tính năng tính lương theo công thức.
Ví du: Tiền lương = Hệ số × lương cơ bản.
➢ Lớp Manager: Manager cũng là Employee do vậy mang những đặc điểm của Employee.
o Có thêm thuộc tính lương trách nhiệm.
o Tính năng tính lương sẽ thay đổi lại: Tiền lương=(tiền lương tính như
Employee) + lương trách nhiệm.
➢ Lớp Student: Phát triển từ lớp Person. Thêm thuộc tính mã sinh viên.
➢ Lớp Programmer: Phát triển từ lớp Student. Thêm thuộc tính số năm kinh nghiệm.
• Các ngôn ngữ lập trình thành thạo.
• Có khả năng viết chương trình HelloWorld với ngôn ngữ lựa chọn.
BÀI TẬP	BÀI TẬP
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 28

-- 28 of 34 --

Kịch bản 1:
Sử dụng các lớp vừa định nghĩa xây dựng chương trình java với kịch bản sau:
• Tạo một danh sách các Employee.
• Nhập các thông số cần thiết cho employee và hiển thị ra bảng lương của các
employee.
Kịch bản 2:
Sử dụng các lớp vừa định nghĩa xây dựng chương trình java với kịch bản sau:
• Khai báo và khởi tạo một đối tượng Programmer.
• Hiển thị các thông tin của Programmer.
• In ra mã nguồn chương trình HelloWorld của ngôn ngữ được chọn bằng khả năng
của đối tượng Programmer.
Bài tập tham khảo 2
BÀI TẬP	BÀI TẬP
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 29

-- 29 of 34 --

CÂU HỎI TRẮC NGHIỆM	CÂU HỎI TRẮC NGHIỆM
class A {}
class B {}
class C extend A, B{}
Khai báo trên có đúng không?
A. Đúng
B. Sai
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 30

-- 30 of 34 --

TÓM LƯỢC CUỐI BÀI	TÓM LƯỢC CUỐI BÀI
Sau khi học xong bài này chúng ta đã nắm được các kiến thức sau:
• Nắm được khái niềm về tính kế thừa trong lập trình hướng đối tượng;
• Nắm được cách lập trình kế thừa trong Java;
• Hiểu về vấn đề Upcasting – Downcasting.
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 31

-- 31 of 34 --

CÂU HỎI TRẮC NGHIỆM	CÂU HỎI TRẮC NGHIỆM
Cho một phần của mã trong lớp Widget, ý nghĩa của từ private trong dòng 2 là
gì?
1: class Widget extends Thinggee {
2: private int widgetCound = 0;
3: int addWidget(){
4: widgetCount(){
5: return widgetCount;
6: }
7: String wName;
8: public Widget(int mx, String t){
9: wName = “I am Widget #” + addWWidget();
10: }
11: }
A. Vì widgetCount là private, nên tất cả phương thức trong lớp Widget và các lớp
khác đều có thể truy xuất tới.
B. Vì widgetCount là private, nên chỉ phương thức addWidget() mới có thể truy
xuất nó LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 32

-- 32 of 34 --

CÂU HỎI THƯỜNG GẶP	CÂU HỎI THƯỜNG GẶP
• Một lớp tại 1 thời điểm có thể kế thừa được nhiều lớp cùng một lúc hay
không?
Gợi ý: Một lớp tại 1 thời điểm chỉ có thể kế thừa một lớp, không được phép
kế thừa nhiều lớp cùng 1 lúc.
• Để thực hiện việc đa kế thừa phải làm thế nào?
• Lớp được khai báo với từ khóa là final có ý nghãi gì?
• Phương thức được khia báo với từ khóa final có ý nghĩa là gì?
• Phân biệt Overloading và Overriding?
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 33

-- 33 of 34 --

THUẬT NGỮ	THUẬT NGỮ
LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG 34

-- 34 of 34 --
