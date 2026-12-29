---
tags: [eTNU, 06 - Cơ sở dữ liệu [11514]]
---

# CÆ¡ sá» dá»¯ liá»u_ BGTEXT. V1

1
BÀI 1: TỔNG QUAN VỀ CƠ SỞ DỮ LIỆU
1.1 Các hệ thống quản lý tệp truyền thống
Hệ thống quản lý tệp truyền thống thường được tổ chức riêng rẽ, phục vụ cho một mục đích
của một đơn vị hoặc một đơn vị con trực thuộc cụ thể.
Hệ thống quản lý tệp truyền thống cho phép ta tạo các tệp, truy cập và xử lý thông tin trong các
tệp thông qua các chương trình ứng dụng. Các phần mềm ứng dụng này được viết bằng các ngôn ngữ
lập trình đa năng như PASCAL, C ...
- Ưu điểm:
• Việc xây dựng hệ thống các tệp tin riêng tại từng đơn vị quản lý ít tốn thời gian bởi khối lượng
thông tin cần quản lý và khai thác là nhỏ, không đòi hỏi đầu tư vật chất và chất xám nhiều, do
đó triển khai ứng dụng nhanh.
• Thông tin được khai thác chỉ phục vụ mục đích hẹp nên khả năng đáp ứng nhanh chóng, kịp
thời.
- Nhược điểm:
• Thông tin được tổ chức riêng rẽ ở nhiều nơi nên việc cập nhật dễ làm mất tính nhất quán dữ
liệu.
• Hệ thống thông tin được tổ chức thành các hệ thống file riêng lẻ nên thiếu sự chia sẻ thông tin
giữa các nơi.
• Có sự dư thừa dữ liệu rất lớn qua việc trùng lặp các tệp tin trong các ứng dụng khác nhau.
• Không gian đĩa bị lãng phí, khó khăn trong việc bảo trì hệ thống.
• Khó khăn trong việc truy xuất dữ liệu.
Một ví dụ điển hình về sự trùng lắp dữ liệu như trong Hệ quản lý nguồn nhân lực bao gồm ba hệ
chính:
1. Hệ lương, hệ này duy trì ngày công và lương cho tất cả nhân viên.
2. Hệ nhân sự, hệ này duy trì lý lịch cá nhân, dữ liệu về tổ chức, công việc đào tạo và vị trí thăng tiến.
3. Hệ hưu, hệ này quản trị các qui tắc liên quan đến nghỉ hưu, loại nghỉ hưu. Chi tiết về hưu của từng
nhân viên.
Vấn đề bất lợi là Hệ quản lý lương thông thường được quản lý bởi phòng Tài chính, trong khi
Hệ quản lý nhân sự và Hệ quản lý hưu được quản lý bởi phòng Tổ chức cán bộ. Rõ ràng, có nhiều dữ
liệu về nhân viên là chung cho cả ba hệ. Thường những hệ này thực hiện và lưu trữ riêng biệt nên
chúng tạo ra sự trùng lặp dữ liệu.
Qua phân tích trên, chúng ta nhận thấy việc tổ chức dữ liệu theo hệ thống tệp hoàn toàn không
phù hợp với những hệ thống thông tin lớn. Việc xây dựng một hệ thống thông tin đảm bảo được tính
nhất quán dữ liệu, đáp ứng được nhu cầu khai thác đồng thời của nhiều người là thực sự cần thiết.
1.2. Hệ cơ sở dữ liệu
1.2.1 Định nghĩa cơ sở dữ liệu
Cơ sở dữ liệu là một hệ thống các thông tin có cấu trúc được lưu trữ trên các thiết bị lưu trữ
thông tin (như băng từ, đĩa từ…), để có thể thoả mãn yêu cầu khai thác thông tin đồng thời của nhiều
người sử dụng hay nhiều chương trình ứng dụng với những mục đích sử dụng khác nhau.
1.2.2 Các thành phần của hệ cơ sở dữ liệu.

-- 1 of 96 --

2
Các thành phần trong hệ CSDL gồm:
- Người dùng (User), gồm có 4 đối tượng sử dụng:
+ Người quản trị cơ sở dữ liệu: Trong những tổ chức có nhiều người cùng sử dụng chung một
nguồn dữ liệu thì nhất thiết phải có một người đứng đầu quản lý, chịu trách nhiệm đối với nguồn dữ
liệu này. Đó chính là người quản trị cơ sở dữ liệu (Database Administrators - DBA ). DBA có nhiệm
vụ tổ chức nội dung của cơ sở dữ liệu, tạo và cấp quyền truy cập cơ sở dữ liệu cho người dùng, đưa
ra yêu cầu về phần cứng và phần mềm… nếu cần thiết. DAB cũng phải chịu trách nhiệm bảo vệ an
toàn, Backup thông tin…khi có sự cố.
+ Người phân tích và thiết kế hệ thống: Là người chịu trách nhiệm: (a) xác định những dữ liệu
nào cần lưu trữ trong CSDL; (b) lựa chọn những cấu trúc thích hợp để biểu diễn và lưu trữ; (c) phỏng
vấn tất cả những người sử dụng CSDL sau này để hiểu được những yêu cầu của họ đối với CSDL;
(d) tiến hành phân tích thiết kế hệ thống sau khi thống nhất được tất cả các yêu cầu của người sử
dụng.
+ Người viết chương trình ứng dụng: Là người viết phần mềm phục vụ cho việc thực hiện các
chức năng của hệ thống bằng những ngôn ngữ phù hợp, ngoài ra còn có các nhiệm vụ: (a) chạy thử
chương trình (test); (b) chữa lỗi và gỡ rối chương trình (debug); (c) viết tài liệu, hướng dẫn sử dụng;
(d) bảo trì hệ thống
+ Người dùng cuối (EndUser): Người dùng cuối là những người truy cập CSDL để: (a) cập
nhật dữ liệu; (b) cruy vấn dữ liệu; (c) thống kê, báo cáo. Mỗi EndUse chỉ có một quyền hạn trong
phạm vi nhất định đỗi với cơ sở dữ liệu như quyền đọc, ghi, copy...)
- Các ứng dụng: Các thao tác cần thiết truy cập vào cơ sở dữ liệu như tạo lập, xử lý, cập nhật dữ liệu.
- Hệ quản trị cơ sở dữ liệu: Hệ quản trị cơ sở dữ liệu là phần mềm cho phép định nghĩa các cấu trúc
để lưu trữ dữ liệu và các thao tác trên dữ liệu sao cho đảm bảo sự an toán và bí mật của dữ liệu. Hiện
nay có một số hệ quản trị cơ sở dữ liệu thông dụng như FOXPRO, ACCESS, SQL SERVER,
ORACLE...
- Phần cứng: Phần cứng là các thiết bị và các phương tiện được sử dụng để lưu trữ và truy cập vào
cơ sở dữ liệu.
Người dùng
Các ứng
dụng
Hệ quản trị cơ sở dữ
liệu
Phần cứng
Cơ sở dữ
Hình 1.1 : Các thành phần của một
hệ cơ sở dữ liệu

-- 2 of 96 --

3
- Cơ sở dữ liệu: Cơ sở dữ liệu là một hệ thống các thông tin có cấu trúc được lưu trữ trên các thiết bị
lưu trữ thông tin (như băng từ, đĩa từ…), để có thể thoả mãn yêu cầu khai thác thông tin đồng thời
của nhiều người sử dụng hay nhiều chương trình ứng dụng với những mục đích sử dụng khác nhau.
1.2.3. Kiến trúc của một hệ cơ sở dữ liệu
Cấu trúc một hệ cơ sở dữ liệu gồm ba mức:
+ Mức ngoài: Là mức sát với người sử dụng nhất, là cách nhìn, là quan niệm của từng người
sử dụng đối với cơ sở dữ liệu mức khái niệm. Khả năng truy nhập tuỳ thuộc vào quyền hạn từng
USER.
+ Mức logic (CSDL mức khái niệm): Là tập các dữ liệu được biểu diễn dưới dạng trừu tượng
của cơ sở dữ liệu vật lý.
+ Mức vật lý: Là tập các dữ liệu được biểu diễn theo một cấu trúc nào đó, được lưu trên các
thiết bị nhớ thứ cấp (như đĩa từ, băng từ …).
1.3. Những ưu điểm của việc xây dựng một hệ cơ sở dữ liệu
- Đảm bảo sự độc lập dữ liệu: Dữ liệu độc lập với chương trình làm cho dữ liệu được sử dụng rộng
rãi và thuận lợi hơn.
- Giảm thiểu việc dư thừa dữ liệu: Khác với hệ thống tệp, hệ thống cơ sở dữ liệu tổ chức theo cấu trúc
thống nhất, hợp lý hạn chế việc lưu trữ tại nhiều nơi.
- Đảm bảo tính nhất quán và toàn vẹn dữ liệu: Do ít dư thừa nên hạn chế được sự dị thường khi thay
đổi, cập nhật.
- Tăng tính dùng chung: Cơ sở dữ liệu có khả năng cho nhiều người truy cập sử dụng mỗi người nhìn
vào cơ sở dữ liệu như nó là của riêng mình không bị ảnh hưởng bởi người khác.
- Tăng khả năng phát triển các ứng dụng: Do có sự mở rộng giao lưu nên khả năng sáng tạo cải tiến
thuận lợi hơn.
- Tính chuẩn hoá cao.
- Chất lượng dữ liệu được cải thiện.
- Giảm bớt chi phí bảo trì hệ thống.
1.4. Tính độc lập dữ liệu
Tính độc lập dữ liệu là sự bất biến của chương trình ứng dụng đối với các thay đổi trong cấu
trúc lưu trữ và chiến lược truy nhập vào cơ sở sữ liệu. Tính độc lập dữ liệu ở đây có hai mặt:
- Độc lập về vật lý: Là sự độc lập trong lưu trữ, chương trình ứng dụng không phụ thuộc vào
việc dữ liệu được lưu giữ ở đâu hoặc lưu giữ như thế nào trên thiết bị nhớ thứ cấp.
Hình 1.2: Cấu trúc của một hệ cơ sở dữ liệu
CSDL
mức khái
niệm
CSDL
mức
trong
Khung nhìn 1
Khung nhìn 2
Khung nhìn k
USER
1
USER 2
USER k
Mức ngoài
Mức lô gic Mức vật lý

-- 3 of 96 --

4
- Độc lập về lôgic: Sự thay đổi, thêm bớt thông tin về các thực thể ở mức quan niệm không đòi
hỏi thay đổi các khung nhìn của người sử dụng dẫn tới không cần thay đổi chương trình ứng dụng.
1.5. Các mô hình dữ liệu.
Mô hình dữ liệu cho phép người dùng biểu diễn cơ sở dữ liệu dưới cấu trúc thuật ngữ dễ hiểu.
Một mô hình dữ liệu là một hình thức mô tả toán học bao gồm:
+ Một hệ thống các ký hiệu để mô tả dữ liệu.
+ Tập các phép toán để thao tác trên cơ sở dữ liệu.
Vào những năm đầu của thập kỷ 60 (thế kỷ 20), mô hình mạng và mô hình phân cấp là thế hệ
đầu tiên của họ các mô hình dữ liệu. Sang đầu thập kỷ 70. E.F. Codd đề xuất mô hình quan hệ mới,
đó chính là thế hệ thứ hai. Mô hình quan hệ này có cấu trúc chặt chẽ, sáng sủa, nhất quán và có tính
trực quan cao.
- Mô hình dữ liệu phân cấp: Mô hình dữ liệu phân cấp (Hierachical Data Model) - được gọi tắt là mô
hình phân cấp được đưa ra vào những năm 60, trong mô hình dữ liệu này dữ liệu được tổ chức thành
cấu trúc cây, trong đó các nút (node) của cây biểu diễn các bản ghi, giữa các bản ghi liên kết với
nhau theo mối quan hệ cha con:
• Một cha có nhiều con.
• Một con chỉ có một cha.
Ưu điểm:
• Thể hiện dễ dàng quan hệ 1-n.
• Việc phân chia dữ liệu dễ thể hiện, đảm bảo an toàn dữ liệu
• Tính độc lập của chương trình và các dữ liệu được đảm bảo
Nhược điểm:
• Không thể hiện được mối quan hệ n-n
• Trong một hệ thống phân cấp, dữ liệu được tổ chức như trên dẫ đến khó sửa đổi dữ liệu.
• Lặp lại dữ liệu, lãng phí bộ nhớ và tốn nhiều công sức tạo lập.
- Mô hình dữ liệu mạng:
Mô hình dữ liệu mạng (Network Data Model) được gọi tắt là mô hình mạng (Network Model)
là mô hình dữ liệu được biểu diễn bởi một đồ thị có hướng. Trong mô hình mạng người ta dùng hai
yếu tố là bản ghi và liên kết. Khái niệm bản ghi giống như mô hình phân cấp, liên kết là tập các con
trỏ vật lý thiết lập quan hệ chủ sở hữu giữa tập bản ghi này với tập bản ghi khác. So sánh hai mô hình
ta thấy bản ghi “đơn hàng” liên kết với bản ghi “ số lượng” bản ghi “số lượng” cũng có liên kết với
bản ghi “ mặt hàng” và bản ghi “số lượng “ là thành viên của hai bản ghi chủ khác nhau.
Mô hình mạng người ta đã khắc phục được việc dư thừa dữ liệu của mô hình phân cấp. Tuy vậy
cấu trúc hệ thống phức tạp ngoài nội dung thông tin, mỗi bản ghi còn có thêm thông tin nữa là địa
chỉ để truy nhập tới bản ghi thành viên. Với mỗi liên kết phải có nhãn để xác định liên kết.
Ưu điểm:
• Dễ thể hiện mối liên kết n-n
• Kiểu truy cập dữ liệu mềm dẻo hơn kiểu phân cấp
Nhược điểm:
• Việc sửa đổi số liệu khó khăn.
• Với những lập trình viên, việc thiết kế CSDL khó.

-- 4 of 96 --

5
- Mô hình quan hệ:
Mô hình cơ sở dữ liệu Quan hệ (gọi tắt là mô hình Quan hệ) do E.F Codd đề xuất năm 1971. Mô hình
này bao gồm:
- Một hệ thống các ký hiệu để mô tả dữ liệu dưới dạng dòng và cột như quan hệ, bộ, thuộc tính,
khóa chính, khoá ngoại, ...
- Một tập hợp các phép toán thao tác trên dữ liệu như phép toán tập hợp, phép toán quan hệ.
Vì tính chất chặt chẽ của toán học về lí thuyết tập hợp nên mô hình này đã mô tả dữ liệu một
cách rõ ràng, uyển chuyển và trở thành rất thông dụng.
Ngày nay hầu hết các HQTCSDL đều tổ chức dữ liệu theo mô hình dữ liệu quan hệ.
Thí dụ 1.11:
Xét một hệ thông tin phân phối hàng, hệ này quản lý hoạt động bán hàng cho khách với quy
trình được mô tả như sau:
Một cửa hàng cần tin học hóa công tác quản lý bán hàng.
Khi khách hàng có nhu cầu mua hàng tại cửa hàng, bộ phận quản lý sẽ kiểm tra thông tin và số
lượng hàng trong kho. Nếu đáp ứng được nhu cầu của khách hàng, bộ phận này sẽ lập phiếu xuất
hàng với các thông tin cụ thể như sau: Số phiếu xuất, Ngày xuất, Mã khách hàng, Tên khách hàng,
tuổi, Địa chỉ khách hàng, Mã hàng, Tên hàng, giá, Màu sắc, đơn vị tính, Số lượng xuất, Đơn giá bán,
Thành tiền.
Các kiểu thực thể chính của hệ thống bao gồm:
Kiểu thực thể Khách Hàng gồm các thuộc tính: Mã khách hàng (MaKH), Tên khách hàng
(TenKH), tuổi (Tuoi), Địa chỉ khách hàng (DiaChi)
Kiểu thực thể Hàng Hoá gồm các thuộc tính: Mã hàng hoá (MaHang), Tên hàng hoá
(TenHang), Giá (Gia), Màu sắc của mặt hàng (Mau), Đơn vị tính (DVT)
Kiểu thực thể Bán Hàng gồm các thuộc tính: MaKH, MaHang, số lượng (SoLuong)
Ứng với mỗi kiểu thực thể ta có một bảng dữ liệu sau:
Bảng Khách Hàng
Mã Khách Tên Khách Tuổi Địa Chỉ
KH1 A 20 Hà nội
KH2 B 21 Hà tây
KH3 C 19 Thái Nguyên
Bảng Hàng Hoá
Mã Hàng Tên Hàng Giá ĐVT Màu
MH1 Bóng rổ 500 Quả Vàng
MH2 Bóng đá 150 Quả Đỏ
Bảng 1.1: Khách hàng
Bảng 1.2: Hàng hoá

-- 5 of 96 --

6
MH3 Bóng chuyền 100 Quả Xanh
Bảng Bán Hàng
Mã Khách Mã Hàng Số Lượng
KH1 MH2 50
KH1 MH3 40
KH2 MH3 60
KH2 MH1 90
KH3 MH 3 80
Một cơ sở dữ liệu theo mô hình quan hệ thực chất là một tập các bảng mà:
• Mỗi bảng gọi là một quan hệ/ kiểu thực thể/ tệp.
• Mỗi hàng gọi là một bộ/ thực thể/ bản ghi.
Mỗi cột gọi là một thuộc tính/ trường.
- Mô hình thực thể liên kết
a) Thực thể
Thực thể (entity) là đối tượng cụ thể hay trừu tượng mà ta cần quan tâm trong công tác quản lý.
Tên thực thể là danh từ.
Thí dụ 1.1: Quản lý thư viện ta có các thực thể như: “Sách”, “Độc giả”... là các đối tượng cụ
thể. Các đối tượng trừu tượng có thể là: Khoa công nghệ thông tin, Ngành toán ứng dụng….
b) Kiểu thực thể
Kiểu thực thể là tập hợp các thực thể (đối tượng) cùng được mô tả bằng những đặc trưng, tính
chất giống nhau.
Thí dụ 1.2: Một nhân viên là một thực thể, tập hợp các nhân viên của cùng một hệ thống tạo
thành một kiểu thực thể.
Biểu diễn một kiểu thực thể: Là một hình chữ nhật bên trong ghi tên của kiểu thực thể.
Thí dụ 1.3: Biểu diễn các thực thể « Nhân viên », « Sách », « Độc giả »:
Ghi chú: Thể hiện của kiểu thực thể là một thực thể, nó là một phần tử trong tập hợp hay lớp của kiểu
thực thể. Vì vậy trong các ứng dụng để tránh sử dụng nhiều khái niệm ta đồng nhất thực thể và kiểu
thực thể.
c) Thuộc tính (Attribute)
Thuộc tính là dữ liệu dùng để mô tả một đặc trưng của thực thể. Mỗi thực thể có một tập các
thuộc tính. Tên thuộc tính phải là danh từ.
Thí dụ 1.4: Thực thể “Sách” có các thuộc tính: Tên sách, tên tác giả, nhà xuất bản...
Bảng 1.3 Hàng bán
<tên kiểu thực thể>
Nhân viên Sách Độc giả

-- 6 of 96 --

7
d) Liên kết và kiểu liên kết
Liên kết: Là một sự ghép nối giữa hai hay nhiều thực thể phản ánh một thực tế quản lý.
Thí dụ 1.5: Ông Nguyễn Văn Hưng làm việc ở phòng Đào tạo; Hoá đơn số 60 gửi cho khách hàng
Trần Văn Hùng; Sinh viên Dương Văn Việt thuộc lớp CNTT1A
Phân loại liên kết:
+ Liên kết 1-1 (liên kết một - một): Hai kiểu thực thể A và B có mối liên kết 1-1 nếu một thực thể
kiểu A tương ứng với một thực thể kiểu B và ngược lại.
Kí hiệu:
Thí dụ 1.6:
Ghi chú: Trong biểu đồ cấu trúc dữ liệu hai kiểu thực thể có mối liên kết 1-1 có thể được đồng nhất
thành một kiểu thực thể.
+ Liên kết 1-n (một - nhiều): Hai kiểu thực thể A và B có mối liên kết 1-n nếu một thực thể kiểu A
tương ứng với nhiều thực thực thể kiểu B và ngược lại một thực thể kiểu B tương ứng với duy nhất
một thực thể kiểu A.
Kí hiệu:
Thí dụ 1.7:
+ Liên kết n-n (nhiều - nhiều): Hai kiểu thực thể A và B có mối liên kết n - n nếu một thực thể kiểu
A tương ứng với nhiều thực thể kiểu B và ngược lại.
Kí hiệu:
Thí dụ 1.8:
Ghi chú: Trong biểu đồ cấu trúc dữ liệu nếu tồn tại mối liên kết n-n giữa các kiểu thực thể, ta cần
chuẩn hoá nó đưa về dạng liên kết một-nhiều:
Thí dụ 1.9:
A B
Nhân viên Bản sơ yếu lý lịch
A B
Khách hàng Hoá đơn
A B
Nhân viên Dự án
A B
A A/B B
Nhân viên Tham gia Dự án
Đưa về dạng
một - nhiều
Dạng nhiều- nhiều

-- 7 of 96 --

8
BÀI 2: MÔ HÌNH DỮ LIỆU QUAN HỆ
2.1. Thuộc tính
-Thuộc tính (Attribute): Thuộc tính là dữ liệu dùng để mô tả một đặc trưng của thực thể. (Các thuộc
tính đơn thường ký hiệu là các chữ cái A,B,C,.... Tập thuộc tính thường ký hiệu là các chữ cái X, Y,
Z…). Các thuộc tính được phân biệt qua tên gọi và phải thuộc 1 kiểu dữ liệu nhất định (kiểu dữ liệu
là kiểu đơn). Tên nên đặt sát với ý nghĩa của nó, mang tính gợi nhớ và không nên quá dài.
-Miền thuộc tính: Là tập hợp các thuộc tính của thực thể, các thực thể thường có rất nhiều thuộc tính,
tuy vậy để quản lý ta chỉ cần quản lý một số thuộc tính cần thiết cho thông tin về thực thể.
-Miền trị của thuộc tính (Domain): Là một tập hợp các giá trị của thuộc tính, ký hiệu là DOM(Ai) với
i=1,…,n.
Ví dụ 2.1: Thuộc tính GIOITINH có miền trị là DOM(GIOITINH) = {nam, nữ}
2.2. Quan hệ
Định nghĩa: Gọi U = {A1, A2, A3, ... An} là tập hữu hạn của các thuộc tính, mỗi thuộc tính Ai với
i=1,...,n có miền giá trị tương ứng là DOM(Ai). Quan hệ R xác định trên tập thuộc tính U là tập con
của tích Đề – Các.
R(U)  DOM(A1) x DOM(A2) x ... xDOM(An)
Ký hiệu quan hệ R xác định trên tập thuộc tính U là R(U) hoặc R(A1, A2, ..., An).
Hay có thể viết dưới dạng sau:
R (U) = A1 A2 ... An
a11 a12 ... a1n
a21 a22 ... a2n
... ... ... ...
am1 am2 ... am n
Trong đó: A1, A2,...An: Gọi là miền thuộc tính của quan hệ R
DOM(A1) = {a11, a21, ... am1}: Gọi là miền trị của thuộc tính A1
n: Gọi là bậc của quan hệ R
m: Gọi là lực lượng của quan hệ R
Ta thấy so với một bảng thì:
• Mỗi quan hệ tương ứng với một bảng dữ liệu (là một tệp dữ liệu)
• Mỗi thuộc tính tương ứng vơi một cột dữ liệu trong bảng (là một trường)
• Mỗi bộ tương ứng với một hàng của bảng dữ liệu (là một bản ghi)
Ví dụ 2.2 :
Cho tập thuộc tính U gồm có các thuộc tính: TÊN, Giới tính và tuổi Ta có miền trị của chúng như
sau:
DOM(Tên) = {Mai, Trung, Hoa, Anh}
DOM(Giới tính) = {Nam, Nữ}
DOM(Tuổi) = {15,16,17}
n thuộc tính
m bộ

-- 8 of 96 --

9
Từ đó, ta xây dựng được quan hệ học sinh là một tập con Tích Đề các của miền trị các thuộc tính trên
như sau:
Tên Giới Tính Tuổi
Mai Nữ 15
Anh Nam 16
Trung Nam 15
Mai Nữ 16
Anh Nữ 15
Trung Nam 17
2.3. Khoá của một quan hệ
Cho quan hệ r xác định trên tập thuộc tính U, K ⊆ U. Gọi K là khóa của quan hệ r nếu với ∀ ti,
tj ∈ r; i ≠ j sao cho ti[K] = tj[K] thì ti ≡ tj.
Xét thêm rằng nếu với ∀ ti, tj ∈ r; ti ≠ tj thì ti[K] ≠ tj[K] (tức là giá trị trên K của một bộ nào đó
khác giá trị trên K của mọi bộ còn lại, hay nói cách khác bộ đó là xác định duy nhất).
Chú ý:
• Nếu K là khóa thì mọi K' chứa K cũng là khóa, một quan hệ có nhiều tập khóa.
• K gọi là khóa tối thiểu nếu mọi K' ⊂ K thì K' không là khóa.
• K gọi là khóa ngoài nếu K không là khóa của r mà K là khóa của quan hệ khác có liên kết với
r, khóa ngoài chỉ thể hiện sự liên kết giữa các quan hệ.
Ví dụ 2.3: Xét quan hệ r sau
r (A B C D)
t1= a1 b1 c1 d1
t2= a2 b2 c2 d2
t3= a3 b3 c2 d2
t4= a1 b2 c2 d2
Xét thấy: K1=AB, K2=ABC, K3=AB... là các khoá của r.
Nhưng X=BC không là khoá của r vì t2[X] = t4[X] nhưng t2  t4
Ví dụ 2.4: Xét quan hệ SinhVien sau
SinhVien(MaSV, TenSV, NgaySinh, GT, QueQuan). Ta xét các tập thuộc tính sau:
K1={MaSV, TenSV} Là khóa
K2={NgaySinh, QueQuan} Không là khoá
K3={NgaySinh, TenSV, QueQuan} Không là khoá
K4={MaSV} Là khoá
Bảng 2.1: Chứa thông tin về học sinh

-- 9 of 96 --

10
K5={MaSV, TenSV, NgaySinh, GT, QueQuan} Là khoá
K6={MaSV, NgaySinh} Là khoá
2.4 Mô hình CSDL quan hệ
Mô hình CSDL quan hệ là mô hình bao gồm một hệ thống các kí hiệu để mô tả dữ liệu dưới dạng
bảng (các hàng, các cột) như quan hệ bộ, thuộc tính, khoá chính, khoá ngoại. Trong mô hình bao
gồm một tập hợp các phép toán tập hợp, các phép toán quan hệ, các ràng buộc toàn vẹn quan hệ.
2.4.1 Lược đồ CSDL
Thuộc tính (trường) là đặc điểm của đối tượng cần quản lý.
Ví dụ: Đối tượng Sinh Viên có các thuộc tính như: Mã SV, Tên SV, Ngày Sinh, …
Lược đồ quan hệ là tập hợp tất cả các thuộc tính cần quản lý của một đối tượng với mối liên hệ giữa
chúng.
Ví dụ: SinhVien(MaSV,TenSV,NgaySinh,Lop)
Nhiều lược đồ quan hệ cùng nằm trong một hệ thống quản lý gọi là 1 lược đồ CSDL.
Ví dụ: Để quản lý Điểm của sinh viên, ta có 1 lược đồ CSDL sau:
SinhVien(MaSV,TenSV,NgaySinh,DiaChi,Lop)
Diem(MaSV,MaMH,DiemTB)
MonHoc(MaMH,TenMH,HeSo,HocKi)
Bản ghi (cách gọi khác: bộ) là tập nội dung của các thuộc tính nằm trên cùng một hàng trong lược
đồ quan hệ.
Ví dụ: Trong đối tượng SinhVien chúng ta có nhiều sinh viên, mỗi sinh viên là 1 bộ bao gồm các
thuộc tính liên quan đến sinh viên đó.
MaSV TenSV NgaySinh NoiSinh
001 Nguyễn Văn Anh 01/11/1990 Đà Nẵng
002 Lê Văn Bình 01/11/1991 Quảng Nam
003 Nguyễn Văn Anh 01/11/1990 Đà Nẵng
004 Trần Thy Anh 05/07/1990 Quảng Ngãi
005 Trương Quang
Bình
01/11/1990 Đà Nẵng
006 Võ Duy Minh 07/07/1989 Đà Nẵng
007 Lê Thị Ngọc Minh 25/07/1989 Quảng Nam
Chú ý:
– Các thuộc tính phân biệt với nhau qua tên gọi. Mỗi thuộc tính phải thuộc kiểu dữ liệu
nhất định và tương ứng với một miền trị.
Ví dụ: thuộc tính DiemTB thuộc kiểu số nguyên và có giá trị từ 0-10
– Trong các thuộc tính của mỗi đối tượng phải có ít nhất một thuộc tính là nét đặc trưng
để phân biệt các thành phần khác nhau của đối tượng đó (khoá).

-- 10 of 96 --

11
Ví dụ: đối tượng sinh viên có thể giống nhau về TenSV,NgaySinh,…nhưng MaSV phải khác
nhau
– Thứ tự thuộc tính trong lược đồ nên sắp xếp cho gần gũi với thực tế, với người khai thác dữ
liệu.
Ví dụ: SinhVien(MaSV,TenSV,NgaySinh,DiaChi,Lop) → hợp lý
SinhVien(NgaySinh,Lop,TenSV,MaSV,DiaChi) → không hợp lý, khó nhìn
2.4.2 Các phép tính trên CSDL quan hệ
1.Phép thêm
Thêm vào lược đồ r một bộ mới là t, với giá trị các thuộc tính tương ứng của t là A1=d1, A2=d2, …,
An=dn
r = r∪t
Insert( r ; A1=d1, A2=d2, …, An=dn )
Ví dụ: Insert( Diem ; MaSV="001", MaMH="LTC01",DiemTB=7 )
Các yếu tố phụ xảy ra trong phép thêm:
– Thêm 1 bộ không phù hợp với lược đồ ban đầu
Ví dụ:
Insert( Diem ; masv='001', mahp="LTC", luong=500000 )
→ không phù hợp vì trong Diem ko có thuộc tính luong
– Thêm 1 bộ mà giá trị của nó vượt khỏi miền trị tương ứng
Ví dụ:
Insert( Diem ; masv="001", mahp="LTC",diem=15 )
→ diem chỉ nằm từ 0-10
– Thêm 1 bộ có khoá trùng với giá trị thuộc tính khoá của bộ khác đã có trong CSDL
Ví dụ: Trong lược đồ đã có masv='003' mà ta lại thêm vào 1 bộ có masv='003' →trùng lặp
– Thêm 1 bộ mà ngữ nghĩa ko phù hợp
Ví dụ: luong=1 tỷ
2. Phép sửa
r = (r-t)∪t'
Change( r ; A1=d1, A2=d2, …, An=dn ; C1=c1, C2=c2, …,
Cn=cn ; )
Các yếu tố phụ xảy ra trong phép sửa giống như phép thêm
3. Phép xoá

-- 11 of 96 --

12
Xoá khỏi lược đồ r một bộ t, với giá trị các thuộc tính tương ứng của t là A1=d1, A2=d2, …, An=dn
r = r-t
Delete( r ; A1=d1, A2=d2, …, An=dn )
2.5 Ràng buộc toàn vẹn quan hệ
Trong CSDL, tồn tại nhiều mối liên hệ giữa các thuộc tính, giữa các bản ghi. Sự liên hệ này có thể
xảy ra trong 1 lược đồ quan hệ hoặc giữa các lược đồ quan hệ với nhau trong cùng 1 CSDL. Các mối
quan hệ này là điều kiện bất biến mà tất cả các bộ của những quan hệ có liên quan trong CSDL điều
phải thoả mãn ở mọi thời điểm. Những điều kiện bất biến đó gọi là ràng buộc toàn vẹn.
Ràng buộc toàn vẹn được xem là công cụ để diễn đạt ngữ nghĩa của 1 CSDL
Công việc ràng buộc toàn vẹn thường được tiến hành vào thời điểm cập nhật dữ liệu (thêm, sửa, xoá).
Những ràng buộc phát sinh phải được ghi nhận và xử lý bởi 1 hàm hay 1 đoạn chương trình.
2.5.1 Ràng buộc trong một lược đồ quan hệ
▪ Ràng buộc toàn vẹn liên bộ
Là sự ràng buộc giữa các bản ghi trong cùng 1 quan hệ (còn gọi là ràng buộc toàn vẹn về khoá
chính).
▪ Ràng buộc toàn vẹn miền giá trị
Là sự ràng buộc liên quan đến miền giá trị của các thuộc tính trong 1 quan hệ (tức là tính hợp
lệ của giá trị dữ liệu nhập vào cho thuộc tính).
▪ Ràng buộc toàn vẹn liên thuộc tính
Là mối liên hệ giữa các thuộc tính trong 1 lược đồ quan hệ
Mô tả sự phát sinh ràng buộc
R Thêm Sửa Xoá
r + + –
Dấu cộng "+" → ràng buộc phát sinh, yêu cầu phải ghi nhận và có phương pháp xử lý
Dấu trừ "–" → không quan tâm
Ví dụ: Với lược đồ CSDL sau:
SinhVien(MaSV,TenSV,NgaySinh,DiaChi,Lop,NgayNhapHoc)
Diem(MaSV,MaMH,DiemTB)
MonHoc(MaMH,TenMH,HeSo,HocKi)
Gọi t là bản ghi bất kỳ:
" t1, t2 ∈ SinhVien ; t1[MaSV] ≠ t2[MaSV] → ràng buộc toàn vẹn liên bộ (khoá)
" t1, t2 ∈ Diem ; t1[MaSV,MaMH] ≠ t2[MaSV,MaMH] → ràng buộc toàn vẹn liên bộ
(khoá)
" t ∈ Diem ; t[DiemTB]≥0 and T[DiemTB]≤10 → ràng buộc toàn vẹn miền giá trị

-- 12 of 96 --

13
" t ∈ SinhVien ; t[NgaySinh]<t[NgayNhapHoc] → ràng buộc toàn vẹn liên thuộc tính
2.5.2 Ràng buộc giữa các lược đồ quan hệ
▪ Ràng buộc toàn vẹn phụ thuộc tồn tại
Là sự ràng buộc về khoá ngoại
Khoá ngoại hay khoá tham chiếu là tập thuộc tính (các thuộc tính không khoá hoặc chỉ là một phần
của khoá chính) của lược đồ này nhưng là khoá chính cho lược đồ khác.
Nói cách khác: một khoá chính của lược đồ này nhưng trong lược đồ kia nó không phải là khoá hoặc
chỉ là một phần của khoá chính. Thì trong lược đồ kia nó là khoá ngoại.
Khoá ngoại dùng để liên kết các lược đồ quan hệ.
R Thêm Sửa Xoá
r + + –
s - + +
Ví dụ:
Gọi r là quan hệ của lược đồ Diem(MaSV,MaMH,Diem)
s là quan hệ của lược đồ MonHoc(MaMH,TenMH)
Thì r[MaMH] Í s[MaMH]
Ràng buộc toàn vẹn liên thuộc tính liên quan hệ
Là mối quan hệ giữa các thuộc tính trong nhiều lược đồ quan hệ.
R Thêm Sửa Xoá
r + + +
s + + +
Ví dụ:
Gọi r là quan hệ của lược đồ DatHang(MaH,NgayDat)
s là quan hệ của lược đồ XuatHang(MaH,NgayXuat,ThanhTien)
Với mọi t1Îr và t2 tương ứng (cùng MaH với t1) Îs thì t1[NgayDat] ≤ t2[NgayXuat]
▪ Ràng buộc toàn vẹn về thuộc tính tổng hợp
Là ràng buộc được xác định trong trường hợp thuộc tính A của một lược đồ quan hệ Q được
tính toán giá trị từ các thuộc tính khác của Q hoặc của các lược đồ quan hệ khác.
R Thêm Sửa Xoá
r - + +
s - - -
Ví dụ:

-- 13 of 96 --

14
Với r & s là quan hệ của PhongKS & HoaDon, TienTra là thuộc tính thuộc lược đồ
HoaDon thì:
TienTra=(HoaDon.NgayDi – HoaDon.NgayDen)*PhongKS.GiaTien
Chú ý:
Giả sử ngân hàng có 2 lược đồ quan hệ là Gui(MaKH, TienGui, NgayGui)
và Nhan(MaKH,TienNhan,NgayNhan)
NgayGui<NgayNhan → là ràng buộc toàn vẹn liên thuộc tính liên quan hệ
TienGui<TienNhan → không phải là ràng buộc toàn vẹn liên thuộc tính liên quan hệ vì
TienNhan là ràng buộc toàn vẹn về thuộc tính tổng hợp, TienNhan được máy tính toán nên
luôn thoả mãn ràng buộc về việc TienGui<TienNhan

-- 14 of 96 --

15
BÀI 3: MÔ HÌNH THỰC THỂ - LIÊN KẾT
3.1. Tổng quan về thiết kế cơ sở dữ liệu
Quá trình thiết kế một cơ sở dữ liệu bắt đầu với một sự phân tích những thông tin nào của thế
giới thực mà cơ sở dữ liệu phải lưu trữ và các mối quan hệ giữa các thành phần của những thông tin
này. Thông thường, cấu trúc của cơ sở dữ liệu hay còn được gọi là sơ đồ cơ sở dữ liệu được đặc tả
bởi một ngôn ngữ đặc biệt hay một tập các ký hiệu thích hợp để biểu thị một thiết kế cơ sở dữ liệu.
Mô hình dữ liệu là một sự hình thức hóa toán học đối với một tập ký hiệu để mô tả dữ liệu và một tập
các phép toán được sử dụng để thao tác các dữ liệu này.
3.2. Mô hình Thực thể-Liên kết
Mô hình thực thể liên kết dựa trên cơ sở sự nhận thức của thế giới thực bao gồm một tập các
đối tượng cơ sở được gọi là các thực thể và một tập các liên kết giữa các đối tượng này. Mô hình dữ
liệu ER là một trong các mô hình dữ liệu ngữ nghĩa. Khía cạnh ngữ nghĩa của mô hình ở chỗ cố gắng
biểu diễn các ngữ nghĩa của dữ liệu trong thế giới thực. Mô hình ER cực kỳ có ích trong việc ánh xạ
các ngữ nghĩa và các tương tác của các đối tượng trong thế giới thực về các lược đồ khái niệm.
Lương Tên
Điện thoại Nhân viên Thuộc Phòng ban
Vị
trí
Tên
Quản
lý
3.3. Thực thể và thuộc tính
Có ba ký hiệu cơ sở mà mô hình ER sử dụng: Tập các thực thể, các liên kết và thuộc tính. Một
thực thể là một đối tượng cụ thể hay trừu tượng trong thế giới thực mà nó tồn tại và có thể phân biệt
được với các đối tượng khác. Ví dụ một quyển sách là một thực thể. Một nhóm bao gồm các thực thể
giống nhau hình thành một tập thực thể. Ví dụ tập thực thể khách hàng.
Các tập thực thể có các đặc tính, được gọi là các thuộc tính, mà nó kết hợp với một thực thể trong tập
thực thể một giá trị từ miền giá trị của thuộc tính. Thông thường, miền giá trị của một thuộc tính là
tập các số nguyên, số thực hay các xâu kí tự.
Tên Người quản

-- 15 of 96 --

16
Việc lựa chọn các thuộc tính thích đáng đối với các tập thực thể là một bước quan trọng
trong việc thiết kế cơ sở dữ liệu. Một thuộc tính hay một tập con các thuộc tính mà giá trị của nó
xác định duy nhất mỗi thực thể trong tập thực thể được gọi là một khóa đối với tập thực thể này.
Về nguyên tắc, mỗi tập thực thể có một khóa do chúng ta giả định rằng mỗi thực thể là được phân
biệt với các thực thể khác.
3.4. Quan hệ giữa các thực thể
Một liên kết là sự kết hợp giữa một số thực thể. Ví dụ, có thể xác định một liên kết mà nó
kết hợp một nhân viên A với một phòng D. Liên kết này đặc tả rằng nhân viên A là một thành viên
của phòng D. Một tập liên kết là một tập các liên kết cùng kiểu. Một cách hình thức, một liên kết
giữa các tập thực thể là một danh sách có thứ tự các tập thực thể, một tập thực thể đặc biệt có thể
xuất hiện nhiều hơn một lần trong danh sách.
Việc tóm tắt những thông tin cần lưu trữ trong một cơ sở dữ liệu đối với một thiết kế sử dụng
các sơ đồ ER là rất có ích. Trong sơ đồ ER chúng ta sử dụng các kí hiệu sau để biểu diễn các thành
phần của sơ đồ.
R Các hình chữ nhật biểu diễn các tập thực thể.
S Các hình ô van biểu diễn các thuộc tính. Chúng được nối đến các tập thực thể của chúng
bởi các cạnh vô hướng. Đôi khi, các thuộc tính thuộc khóa đối với tập thực thể của
chúng sẽ được gạch chân.
T Các hình thoi biểu diễn các liên kết. Chúng được nối đến các tập thực thể cấu thành bởi
các cạnh, các cạnh có thể là có hướng hay không hướng.
Để mô hình hóa thế giới thực một cách thích hợp, người ta thường cần phải phân loại các liên
kết phù hợp với thực tế có bao nhiêu thực thể từ một tập thực thể có thể được kết hợp với bao
nhiêu thực thể của một tập thực thể khác.
3.4.1 Liên kết một – một:
Dạng liên kết đơn giản nhất và hiếm gặp của liên kết trên hai tập thực thể là dạng một – một,
có nghĩa với mỗi thực thể trong tập thực thể này có nhiều nhất một thực thể trong tập thực thể kia
kết hợp với nó và ngược lại. Ví dụ, liên kết Quản lý giữa Phòng ban và Người quản lý trong hình
3.1. có thể được khai báo là liên kết một – một. Nó thể hiện trong một phòng không thể có nhiều
hơn 1 người quản lý, cũng không có một người quản lý hai hay nhiều phòng.
3.4.2 Liên kết nhiều – một:

-- 16 of 96 --

17
Trong một liên kết nhiều – một, một thực thể trong tập thực thể E2 được kết hợp với không
hay nhiều thực thể trong tập thực thể E1, nhưng mỗi thực thể trong tập thực thể E1 chỉ được kết
hợp nhiều nhất với một thực thể trong tập thực thể E2. Điều này có nghĩa là liên kết này là một
hàm bộ phần từ E1 đến E2. Ví dụ, liên kết giữa Nhân viên và Phòng ban như hình 3.1 có thể là
liên kết
nhiều một từ Nhân viên đến Phòng ban. Có nghĩa là mỗi nhân viên được sắp xếp vào nhiều
nhất một phòng.
3.4.3 Liên kết nhiều – nhiều:
Chúng ta cũng hay bắt gặp các liên kết nhiều – nhiều, ở đây không có sự hạn chế nào trên số
các thực thể của một tập thực thể này liên kết với không hoặc nhiều thực thể của một tập thực thể
khác và ngược lại.
Trong các sơ đồ ER, chúng ta sử dụng các cung, có nghĩa là các cạnh có một hướng được
chỉ định bởi một mũi tên để xác định một liên kết. Trong trường hợp đơn giản nhất, một liên kết
nhiều –một R từ A đến B, chúng ta đặt một cung từ hình hình chữ nhật biểu diễn A qua hình thoi
biểu diễn R đến hình chữ nhật biểu diễn B. Nếu R là một liên kết một – một giữa A và B, chúng
ta vẽ các mỗi tên từ R đến cả hai A và B. Các liên kết nhiều – nhiều thì được biểu diễn bằng các
cạnh vô hướng. Tuy nhiên khi thiết kế sơ đồ ER người ta thường tìm cách đưa các liên kết nhiều
– nhiều về thành các liên kết nhiều một bằng cách thêm các thực thể mới.

-- 17 of 96 --

18
BÀI 4: CHUẨN HÓA LƯỢC ĐỒ QUAN HỆ
4.1. Giới thiệu
4.1.1. Vấn đề thiết kế cơ sở dữ liệu
Một cơ sở dữ liệu quan hệ gồm tập các quan hệ. Muốn xây dựng một cơ sở dữ liệu quan hệ
cần xác định trong cơ sở dữ liệu đó có những quan hệ gì, mỗi quan hệ có những thuộc tính nào, sự
liên kết giữa các quan hệ như thế nào?...
Từ cơ sở phân tích chúng ta mới xây dựng nên sơ đồ thực thể liên kết, xác định các quan hệ
và các liên kết cần thiết, chỉnh sửa chuẩn hoá các quan hệ trong hệ thống cơ sở dữ liệu
Bước cuối cùng là nhập dữ liệu theo dõi bảo trì cập nhật, hoàn thiện các quan hệ, các liên
kết... trong hệ thống theo yêu cầu của người dùng
4.1.2 Bài toán ví dụ
Giả sử một cửa hàng bán buôn/lẻ các nhân viên mở sổ theo dõi việc bán hàng hàng ngày là một
bảng (quan hệ) như sau:
Ngày Số
HĐ
Mã
KH
Tên
KH
Địa
chỉ Mã
hàng
Tên
hàng
Đơn
giá SL Thành
tiền
15/01/09 HD01 1 Anh TN A1 Xe đạp 800 3 2.400
15/01/09 HD01 1 Anh TN A2 Xe
máy 1.200 2 2.400
17/01/09 HD02 2 Hùng BG A2 Xe
máy 1.200 1 1.200
18/01/09 HD03 3 Hương TB A1 Xe đạp 800 2 1.600
18/01/09 HD03 3 Hương TB A2 Xe
máy 1.200 4 4.800
Nhận xét: Quan hệ trên được thiết kế chưa tối ưu vì tồn tại một số dị thường về dữ liệu, cụ thể
như:
-Dư thừa dữ liệu: Thông tin về khách hàng và hàng hoá bị lặp lại nhiều lần. Nếu khách hàng
có mã 1 mua 15 mặt hàng thì thông tin về khách hàng này bị lặp lại 15 lần, tương tự đối với mặt
hàng nếu mặt hàng có mã A1, nếu có 2000 khách hàng mua thì thông tin về mặt hàng đó cũng lặp
lại 2000 lần
-Không nhất quán: Là hệ quả của dư thừa dữ liệu. Giả sử sửa bản ghi thứ nhất, tên khách
hàng được chữa thành An thì dữ liệu này lại không nhất quán với bản ghi thứ 2 (vẫn có tên là Anh).
Bảng 4.1: Sổ theo dõi việc bán hàng

-- 18 of 96 --

19
-Dị thường khi thêm bộ: Nếu muốn thêm thông tin về một mặt hàng mới nhập (chưa bán cho
bất kỳ khách nào) vào quan hệ thì không được vì khoá chính của quan hệ trên gồm 2 thuộc tính Số
hoá đơn, Mã hàng.
-Dị thường khi xoá bộ: Giả sử muốn xoá thông tin về mặt hàng có mã là A1 thì ta phải rò tất
cả các dòng trong bảng có liên quan đến mặt hàng này để xoá, ngược lại thông tin về mặt hàng đó
vẫn tồn tại.
Qua phân tích trên, chúng ta nên tìm cách tách quan hệ trên thành các quan hệ nhỏ hơn.
Vậy ta tách quan hệ trên thành 4 quan hệ sau:
Bảng 4.2: Chứa thông tin về hàng hoá
Mã hàng Tên hàng Đơn giá
A1 Xe đạp 800000
A2 Xe máy 12000000
Bảng 4.3 Chứa thông tin về khách hàng
Mã khách Tên khách Địa chỉ
1 Anh TN
2 Hùng BG
3 Hương TB
Bảng 4.4: Chứa thông tin về hoá đơn bán hàng
Số hoá đơn Ngày Mã khách
HD01 15/01/09 1
HD02 17/01/09 2
HD03 18/01/09 2
Bảng 4.5 : Chứa thông tin về chi tiết hoá đơn bán hàng
Số hoá đơn Mã hàng Số lượng
HD01 A1 3

-- 19 of 96 --

20
HD01 A2 2
HD02 A2 1
HD03 A1 2
HD03 A2 4
Với cách tổ chức này ta thấy:
• Cơ sở dữ liệu gồm 4 bảng.
• Trong mỗi quan hệ không có sự dư thừa dữ liệu.
4.1.3. Kết luận
Cách tổ chức dữ liệu thứ hai (tách thành 4 quan hệ) tốt hơn thuận lợi hơn cho việc áp dụng
máy tính vào xử lý, khắc phục những dị thường về dữ liệu khi cập nhật, sửa chữa dữ liệu như:
-Dư thừa dữ liệu
-Không nhất quán về dữ liệu....
Cơ sở để tách các quan hệ dựa trên sự phụ thuộc giữa các thuộc tính (gọi là phụ thuộc hàm)
nghĩa là từ thuộc tính này có thể suy ra thuộc tính kia:
Ví dụ 3.1: Từ mã hàng ta có thể suy ra tên hàng
Mã hàng là “A1” thì “tên hàng” phải là xe đạp
Mã hàng là “A2” thì “tên hàng” phải là xe máy
Việc tách các quan hệ thành các quan hệ con ta gọi là phép chuẩn hoá
4.2. Phụ thuộc hàm (Functional Dependencies)
4.2.1 Định nghĩa
- Định nghĩa:
Cho quan hệ R(U); X, Y là 2 tập thuộc tính (X,YU) và một PTH f: X →Y Ta nói quan hệ
R thoả PTH f và viết R(f) nếu với mọi 2 bộ bất kỳ ti, tj  R giống nhau trên X thì chúng cũng giống
nhau trên Y. Hay ta viết:
R(X →Y)  (u,v R): u.X=v.X  u.Y = v.Y.
Trong đó u, v là hai bộ bất kỳ thuộc quan hệ R.
Nếu f:X →Y là một phụ thuộc hàm xác định trên R(U) thì ta nói rằng tập thuộc tính Y phụ
thuộc hàm vào tập thuộc tính X, (hay tập thuộc tính X xác định hàm tập thuộc tính Y.
Nếu Y không phụ thuộc hàm vào X ta có thể viết X! →Y
- Cách xác định phụ thuộc hàm.
Ví dụ 3.2: Cho bảng (quan hệ) SINH VIÊN sau:
Bảng 3.6: Chứa thông tin về sinh viên

-- 20 of 96 --

21
Mã SinhViên HọTên GiớiTính Ngày Sinh Quê Quán
SV01 Lan Nữ 14/07/86 Hà Nội
SV02 Mai Nữ 02/05/87 Thái Nguyên
SV04 Anh Nam 12/05/85 Nam Định
SV05 Hoa Nữ 20/01/86 Hà Nội
- Ký hiệu một phụ thuộc hàm là f. Ký hiệu một tập phụ thuộc hàm là F. Ví dụ trong bảng 3.6 ta có
các phụ thuộc hàm sau:
-Tên sinh viên phụ thuộc vào mã sinh viên (MãSinhViên → HọTên )
- Quê quán phụ thuộc hàm vào mã sinh viên (MãSinhViên → QuêQuán)
- Giới tính phụ thuộc hàm vào mã sinh viên (MãSinhViên → GiớiTính)
- Ngày Sinh phụ thuộc hàm vào mã sinh viên (MãSinhViên → NgàySinh)
Vậy ta có tập phụ thuộc hàm:
F={MãSinhViên→HọTên; MãSinhViên→QuêQuán;
MãSinhViên→GiớiTính; Mã Sinh Viên → Ngày Sinh}
Ghi chú:
• - Phụ thuộc hàm là cơ sở cho việc chuẩn hoá lược đồ quan hệ.
• - Phụ thuộc hàm là những ràng buộc dữ liệu được suy ra từ ý nghĩa và các mối liên
quan giữa các thuộc tính.
4.2.2 Các loại phụ thuộc hàm
a) Phụ thuộc hàm đầy đủ
Cho R(U) X,Y  U, Y gọi là phụ thuộc hàm đầy đủ vào X, Nếu X →Y và A X; (X –
{A}) ! →Y
Phụ thuộc hàm đầy đủ ký hiệu là X+→Y
b) Phụ thuộc hàm bắc cầu
Cho R(U) X,Y  U Y gọi là phụ thuộc hàm bắc cầu vào X
Nếu  Z  U: Y-Z  , X →Z, Z!→X, Z →Y, Y!→X
Phụ thuộc hàm bắc cầu ký hiệu là X%→Y
4.2.3 Hệ tiên đề Armstrong

-- 21 of 96 --

22
Ta thấy với các bài toán quản lý khác nhau thì ta phải làm việc với các loại dữ liệu khác
nhau, như vậy sẽ không có một phương pháp tổng quát cho mọi loại dữ liệu. Hay nói cách khác
sẽ không có một lý thuyết mà có thể áp dụng cho mọi cơ sở dữ liệu. Điều đó dẫn đến bài toán tổ
chức cơ sở dữ liệu chỉ là một bài toán thủ công không thể áp dụng các công cụ toán học và quá
trình xử lý trên máy tính được.
Từ đó người ta tìm một giải pháp sao cho có thế khái quát hoá các cơ sở dữ liệu bằng mô
hình toán học và có thể áp dụng được các công cụ toán học. Trong cơ sở dữ liệu khái quát đó, các
thuật toán xử lý không phụ thuộc vào ý nghĩa của các thuộc tính cụ thể mà chỉ phụ thuộc vào các
ràng buộc đã xác định qua tập thuộc tính và tập phụ thuộc hàm.
Ví dụ 3.3: Ta có lược đồ quan hệ r(U, F) với U là tập hữu hạn các thuộc tính U = {A, B,
C}, F là tập các PTH F = {A →BC}
Ta có thể coi A là số báo danh; B là tên; C là tuổi
Cũng có thể coi A là tên hàng; B đơn giá; C là khối lượng
Dù tên cụ thể của A, B, C là gì thì tập U và F cũng vẫn đúng không phụ thuộc vào tên cụ thể
của các thuộc tính.
Từ vấn đề trên Armstrong đã nghiên cứu và đưa ra mô hình bài toán khái quát với các tiên
đề áp dụng cho mọi cơ sở dữ liệu
a) Hệ tiên đề Armstrong
Cho lược đồ quan hệ r(U,F) với U={A1, A2, …, An} là tập các thuộc tính và F là tập PTH.
Giả sử X, Y, Z  U, ta có hệ tiên đề Armstrong sau:
1. Tiên đề phản xạ
Nếu Y  X thì X → Y (Mọi tập con của X thì đều phụ thuộc hàm vào X)
2. Tiên đề tăng trưởng
Nếu X → Y và Z  U thì XZ → YZ
3. Tiên đề bắc cầu
Nếu X → Y và Y → Z thì X → Z
Từ các tiên đề ta có các tính chất trên sơ đồ quan hệ r(U,F); X,Y,Z,W  U
1. Tính phản xạ chặt
Nếu X → X
2. Tính tựa bắc cầu:
Nếu X → Y và YZ → W thì XZ → W
3. Tính mở rộng vế trái và thu hẹp vế phải
Nếu X → Y thì XZ →Y\W
4. Tính cộng đầy đủ
Nếu X → Y và Z → W thì XZ → YW

-- 22 of 96 --

23
5. Tính mở rộng vế trái
Nếu X →Y thì XZ → Y
6. Tính cộng ở vế phải (Luật hợp)
Nếu X → Y và X → Z thì X → YZ
7. Tính bộ phận ở vế phải (Luật tách)
Nếu X → YZ thì X → Y và X → Z
8. Tính tích luỹ
Nếu X → Y Z, Z → W thì X → YZW
Khi giải quyết các bài toán ta có thể áp dụng các tiên đề Amstrong và các tính chất trên.
b) Bài toán áp dụng
Cho lược đồ quan hệ R(U,F) với
U={ A, B, C}
F = { AB → C; C → A}. Chứng minh BC → ABC
Giải:
Từ C → A (gt)
Theo tiên đề tăng trưởng thêm vào hai vế B ta có: BC → AB (1)
Từ AB → C (gt)
Thêm AB vào hai vế ta có: AB → ABC (2)
Từ (1) và (2) theo tiên đề bắc cầu ta có:
BC → ABC đó là điều phải chứng minh
c) Kiểm tra tính đúng đắn của hệ tiên đề Armstrong
Giả sử có bảng DS cán bộ: MãCB, TênCB, MãLương, BậcLương
Trong đó: MãCB →TênCB, MãLương, BậcLương
MãLương → BậcLương
Mô hình hoá bằng các thuộc tính sau:
Cho lược đồ quan hệ R(U,F). Trong đó
U = {A,B,C,D}
F = { A → B,C,D; C → D}
1). Kiểm tra tiên đề 1
Nếu đặt X = AB rõ ràng A  AB
Với hai bộ bất kỳ t1, t2 ta đều có
Nếu t1.[AB] = t2.[AB]
Thì t1.[A] = t2.[A]
Hiển nhiên ta thấy AB → A

-- 23 of 96 --

24
2) Kiểm tra tiên đề 2
Đặt X = AB và XC = ABC
Đặt Y = D và YC = DC
Với hai bộ bất kỳ t1, t2 ta thấy
Nếu t1.[ABC]= t2.[ABC]
Thì t1.[DC] = t2.[DC]
Như vậy tiên đề thứ hai là đúng đắn
3). Kiểm tra tiên đề 3
Theo tiên đề 3 ta thấy A →C ; C → D thì có thể suy ra A → D
Với hai bộ bất kỳ t1, t2
Nếu t1.[A] = t2.[A]
Thì t1.[D] = t2.[D]
Vậy tiên đề này hoàn toàn đúng
4.3. Lược đồ quan hệ (sơ đồ quan hệ)
Lược đồ quan hệ r là một cặp gồm hai thành phần (U,F) trong đó U là tập hữu hạn các thuộc
tính, F là tập các phụ thuộc hàm xác định trên U.
Ký hiệu là: r(U,F)
Ví dụ 3.4: Cho lược đồ quan hệ r(U,F), với U = {A,B,C,D,E}
và F = {A→BC, B →D, AD → E}
Ghi chú:
▪ Thể hiện của lược đồ quan hệ là quan hệ (bảng dữ liệu)
▪ Quan hệ luôn xác định trên một lược đồ quan hệ
▪ Thể hiện của một lược đồ quan hệ có thể khác nhau tại mỗi thời điểm
▪ Một lược đồ quan hệ có thể tương đương với một tập lược đồ quan hệ nhỏ hơn nhưng
có cấu trúc tốt hơn trong việc áp dụng các thao tác dữ liệu.
4.4 Bao đóng
4.4.1 Bao đóng của tập phụ thuộc hàm
Cho lược đồ quan hệ r(U,F), Trong đó U là tập hữu hạn các thuộc tính và F là tập phụ thuộc
hàm. X,Y là các tập thuộc tính (X,Y  U).
Nói rằng phụ thuộc hàm X →Y được suy dẫn logíc từ F nếu quan hệ R xác định trên r(U,F)
thoả mãn tất cả các phụ thuộc hàm của F thì cũng thoả mãn phụ thuộc hàm X →Y .
Bao đóng của tập phụ thuộc hàm F (kí hiệu là F+) là tập tất cả các phụ thuộc hàm được suy
dẫn logíc là F
F+ = {f:X → Y| X,Y  U F ⊦f}
Nếu có F = F+ thì F là họ đầy đủ của các phụ thuộc hàm.

-- 24 of 96 --

25
Ví dụ 3.5: Cho lược đồ quan hệ r(U,F), với U = { A,C,B}và F = { A →B, B →C} ta có thể suy ra
A → C. Rõ ràng phụ thuộc hàm A → C được suy diễn ra từ F.
Ta có F+ = { A →B, B →C, A → C}
4.4.2 Bao đóng của tập thuộc tính
a) Định nghĩa bao đóng của tập thuộc tính
Cho lược đồ quan hệ r(U,F), với U={A1, A2,…, An} và F là tập phụ thuộc hàm, X là một tập
thuộc tính (XU). Bao đóng của tập thuộc tính X đối với tập phụ thuộc hàm F (ký hiệu là X +) là
tập các thuộc tính có thể suy dẫn logíc từ X qua các phụ thuộc hàm có trong F.
X+ = { A | A U; X →A  F+}
b) Thuật toán tìm bao đóng của tập thuộc tính
Cho lược đồ quan hệ r(U,F). Trong đó U là tập hữu hạn các thuộc tính và F là tập phụ thuộc hàm.
Tìm bao đóng của X (X+)
Tính liên tiếp các tập X0, X1, X2,…theo phương pháp sau:
Bước 0: Đặt X0 = X
Bước i: Lần lượt xét các phụ thuộc hàm của F
Tính Xi ={ Xi-1  {A}/ nếu Y →Z F; A  Z và A Xi-1 ; Y  Xi-1; loại Y →Z khỏi F}
Vì X1  X2  … U nên j sao cho Xj = X j-1 (tập X không tăng nữa)
Đặt X+ = Xj; Gọi X+ là bao đóng của X
Mô tả thuật toán bằng ngôn ngữ giả Pascal:
Proc Closure;
Input: r=(U,F); Tập thuộc tính X  U
Output: Y = X+ = {A  U | X → A  F+}
Begin
Y:= X
Repeat
Z:=Y;
For each f L →R in F do
if L  Y then
Y:=Y  R;
endif;
endfor;
Until Y=Z;
return Y;
End;

-- 25 of 96 --

26
Ví dụ 4.6:
Cho lược đồ quan hệ r(U,F) với U= {A,B,C,D,E,G,H}
và F = { A →BC; C →B; D →EH; AD →G}. Tính (AD)+?
Bài giải:
Đặt X1 = (AD)
Chọn các phụ thuộc hàm có vế trái là A,D,AD có A →BC nên
X2 = X1B= AD B=ABD
X3 = X2C=ADB C=ABCD
Vì D →EH nên
X4 = X3E= ADBC E=ABCDE
X5 = X4H=ADBCE H=ABCDEH
Vì AD →G nên
X6 = X5G=ABCDEHG = ABCDEHG
X7=X6= ABCDEHG
Kết luận: (AD)+ = ABCDEFG
Bài toán thành viên: Cho lược đồ quan hệ r(U,F) với U là tập hữu hạn các thuộc tính và F là tập
phụ thuộc hàm, X, Y là hai tập thuộc tính (X,YU). Hỏi rằng X→Y có là thành viên của F hay
không? (có nghĩa là X→Y F+ hay không?)
Để trả lời cho câu hỏi này ta có thể tính F+ rồi xác định xem X→Y có thuộc F+ hay không.
Nhưng việc tính F+ đòi hỏi thời gian và công sức. Tuy nhiên, thay vì tính F+ chúng ta có thể sử
dụng định lý sau:
Định lý 3.2: X → Y  F+ Khi và chỉ khi Y  X+
4.5 Khoá của lược đồ quan hệ.
4.5.1 Định nghĩa
Cho lược đồ quan hệ r(U,F), K  U. K được gọi là khoá tối thiểu của lược đồ quan hệ nếu:
(1) K+ = U
(2) A K; (K –{A})+  U
Hai điều kiện trên tương ứng với:

-- 26 of 96 --

27
(3) K → U
(4) A K; (K –{A})+ ! → U
Chú ý:
- K chỉ thoả mãn điều kiện (1) thì K gọi là siêu khoá.
- Trong một số tài liệu thuật ngữ khoá được dùng theo nghĩa siêu khoá và thuật ngữ khoá
tối thiểu dùng theo nghĩa khoá
- Một sơ đồ quan hệ có ít nhất một tập khoá. Goi M là giao của các khoá:
- L\R là thuộc tính chỉ xuất hiện ở vế trái và không xuất hiện ở vế phải của các phụ thuộc
hàm có trong F
- Nếu M + = U thì r có một khoá duy nhất ngược lại M +  U thì r có nhiều hơn một tập
khoá.
4.5.2 Thuật toán tìm khóa tối thiểu
Cho lược đồ quan hệ r (U, F). với U={A1, A2, ...An} và F là tập phụ thuộc hàm.
Tìm khoá tối thiểu của r(U,F)
Bước 1: Đặt K0 = U
Ki-1 \ Aj nếu (Ki-1 \ Aj)+ = U, j=1,2…n
Bước i: Tính Ki =
Ki-1 nếu ngược lại
Lặp lại bước i n lần
Kết luận: Khoá tối thiểu của r(U,F) là Ki.
Mô tả thuật toán bằng ngôn ngữ giả PASCAl
Proc Key;
Input: Tập thuộc tính U; Tập F
Output: K  U thoả điều kiện
(1) K+ = U
(2) A K; (K –{A})+  U
Begin
M=  (L\R)

-- 27 of 96 --

28
K:=U;
For each attribute A in U do
if A  (K- A)+ then
K:=K-A;
endif;
endfor;
return K;
End;
Ví dụ 4.7: Cho lược đồ quan hệ r(U,F) có:
U = {A,B,C,D,E,L,G,H}
F = { A → BC; C → B; D → EL; ADC → G}. Tìm một khoá cho r(U,F)?
Bài giải:
Bước 0: Đặt K0=U={A,B,C,D,E,L,G,H}
Bước 1: K1=K0 \A = {A,B,C,D,E,L,G,H} vì (K0\A)+≠U
Bước 2: K2 =K1 \B={A,C,D,E,L,G,H} vì (K1 \B)+ =U
Bước 3: K3 =K2\C ={A,D,E,L,G,H} vì (K2 \C)+ =U
Bước 4: K4 =K3 ={A,D,E,L,G,H} vì (K3 \D)+ ≠ U
Bước 5: K5 = K4 \E ={A,D,L,G,H} vì (K4 \E)+ =U
Bước 6: K6 = K5\L ={A,D,G,H} vì (K5 \L)+ =U
Bước 7: K7 = K6\G ={A,D,H} vì (K6 \G)+ = U
Bước 8: K8 =K7={A,D,H} vì (K7\H)+ ≠U
Vậy khóa là K ={A,D,H}
4.5.3 Thuật toán tìm tất cả các khóa
Cho lược đồ quan hệ r(U,F) với U là tập hữu hạn các thuộc tính và F là tập phụ thuộc hàm.
Tìm tất cả các khoá cho r(U,F)?
Phương pháp: Thực hiện theo các bước sau:
Bước 1: Tạo các tập thuộc tính nguồn (TN) và tập thuộc tính trung gian (TG).

-- 28 of 96 --

29
TN- Chứa các thuộc tính chỉ xuất hiện ở vế trái và không xuất hiện ở về phải của các phụ
thuộc hàm có trong F.
TG- Chứa các thuộc tính vừa xuất hiện ở vế trái vừa xuất hiên ở vế phải của các phụ thuộc
hàm có trong F.
Bước 2:
Nếu TG= thì r(U,F) chỉ có một khoá K
K=TN
kết thúc thuật toán
Ngược lại
Qua bước 3
Bước 3: Tìm tất cả các tập con Xi của tập trung gian TG.
Bước 4: Tìm các siêu khoá Si bằng cách với Xi
Nếu (TNXi)+=U thì Si= TNXi
Bước 5: Tìm khoá bằng cách loại các khoá không tối thiểu
Gọi S là tập siêu khoá xác định được ở bước 4, S=(S1, S2,…, Sn)
Nếu SiSj thì loại Sj ra khỏi tập siêu khoá S
S còn lại chính là tập khoá cần tìm.
Ví dụ 3.8:
Cho lược đồ quan hệ r(U,F) với U={CDEKGH} và F={CK→H, C→D, E→C, E→G
CK→E}. Tìm tất cả các khoá cho r(U,F) ?
Bưới 1 : Xác định các tập thuộc tính TN, TG với TN={K} và TG={CE}
Từ bước 2 đến bước 5: Minh hoạ qua bảng dữ liệu sau
Gọi Xi là tập con của TG
Xi TNXi (TNXi)+ Siêu khoá Khoá
 K K
C KC U KC KC
E KE U KE KE
EC KCE U KCE
Kết luận : Các khoá của r(U,F) là: KC và KE

-- 29 of 96 --

30
Ví dụ 3.9:
Cho r(U,F) với U=( A, B, C, D, E, I ).
Và F={ACD→EBI; CE→AD}. Tìm tất cả các khoá cho r(U,F)?
Bài giải:
TN= ; TG=
X1 ( TN ) Siêu khóa Khóa
C C
A AC AC
D CD CD
AD ACD ABCDEI ACD ACD
E CE ABCDEI CE CE
AE ACE ABCDEI ACE
DE CDE ABCDEI CDE
ADE ADCE ABCDEI ACDE
Kết luận : Tất cả các khoá của r(U,F) là : CE và ACD
4.6. Phủ của tập phụ thuộc hàm.
4.6.1 Định nghĩa phủ của tập phụ thuộc hàm
Cho hai tập phụ thuộc hàm F và G cùng xác định trên tập thuộc tính U. Nói rằng F và G là
tương đương nếu F+ = G + . Nếu F và G tương đương thì ta có thế nói F là một phủ của G (hoặc G
là một phủ của F)
- Phủ không dư thừa: Cho tập phụ thuộc hàm F xác định trên tập thuộc tính U. F được gọi
là phủ không dư thừa nếu không tồn tại phụ thuộc hàm X → YG mà (G - { X → Y})  G
Ví dụ 3.10: Cho lược đồ quan hệ r(U,F) với F = { A → B ; B → C ; A → C}
Ta thấy A → C là thừa vì F - {A → C} tương đương với F. Vậy F là phủ dư thừa.
4.6.2 Tính tương đương của phụ thuộc hàm
Bài toán thành viên: Cho tệp thuộc tính U, một tập các phụ thuộc hàm F. Cho một phụ thuộc hàm
f: X →Y. Hỏi X →Y có thuộc F không?
Kết quả bài toán thành viên:
Định lý: X → Y  F+ khi và chỉ khi Y  X+

-- 30 of 96 --

31
Thuật toán 3: Kiểm tra tính tương đương của hai tập phụ thuộc hàm
Cho F = {Xi → Yi} | i= 1..m; G = {Xj → Yj} | j = 1..n
Kiểm tra xem F có tương đương với G không
Bước 1: Với i = 1..m kiểm tra xem Xi → Yi có thuộc G+ không. Theo định lý trên ta kiểm tra
xem có thoả Yi  XJ+ nếu thoả thì F+  G+
Bước 2: Với j = 1..n kiểm tra xem Xj → Yj có thuộc F+ không. Theo định lý trên ta kiểm tra xem
có thoả Yj  Xi+ nếu thoả thì G+  F+
Nếu thoả cả hai điều kiện trên thì G+ = F+ và ta nói F và G tương đương
4.6.3 Định nghĩa phủ tối thiểu
Gọi tập các phụ thuộc hàm F là tối thiểu nếu thoả mãn ba điều kiện:
(1) Mọi phụ thuộc hàm thuộc F đều có dạng: {Xi → Ai | i = 1..m} (nói cách khác về phải
mỗi phụ thuộc hàm thuộc F chỉ có một thuộc tính).
(2) F là phủ không dư thừa :
Có nghĩa là không tồn tại PTH X → A  F mà F+= (F - { X → A})+
(3) F không dư thừa thuộc tính nào ở vế trái, nói cách khác không tồn tại một phụ thuộc hàm
X → A  F; Z  X mà : F+ = (F - {X →A }  {Z →A})+
Định lý 4.6: Mối phụ thuộc hàm F đều tương đương với một phủ tối thiểu F’.
4.6.4 Thuật toán tìm phủ tối thiểu
Cho lược đồ quan hệ r(U,F) với U là tập hữu hạn các thuộc tính và F là tập phụ thuộc hàm. Tìm
phủ tối thiểu của F.
Bước 1: Tách các PTH sao cho vế phải của mỗi PTH chỉ có một thuộc tính.
Giả sử xét phụ thuộc hàm X →Y , với Y = A1A2A3...An Ta có thể tách thành các phụ thuộc hàm
sau:
X → A1
X → A2
...
X → Am
Kết quả ta được F1 tương đương với F
Bước 2: Loại bỏ các phụ thuộc hàm (PTH) dư thừa.
Gải sử có Fi có dạng Xj → Aj | j = 1,2.. m
Đặt F0 = F1
Fi-1 \ {Xj →Aj } nếu Fi-1 \ {Xj →Aj } tương đương với F i-1
Fi =

-- 31 of 96 --

32
Fi-1 nếu ngược lại
Sau m lần ta được Fm = Fm-1
Đặt F2 =Fm tương đương với F1.
Bước 3: Loại bỏ các thuộc tính dư thừa bên trái của mỗi phụ thuộc hàm
Sau bước 2 có F2 = {Xi → Aj | với i =1..n và Xi có dạng Xi =A1,A2,... An
-Đặt X0 = Xi
Xj-1\{Aj} nếu {F2\ (Xi-1 →Ai)  (Xi-1\Aj) →Ai} tương đương với F2
Xj =
Xj-1 nếu ngược lại
Lặp lại quy tắc trên n lần thì ta xét xong phụ thuộc hàm Xi → Aj ( Có nghĩa là đã loại bỏ tất cả các
thuộc tính dư thừa bên trái trong phụ thuộc hàm trên).
Sau bước này ta được F3 tương đương với F2. F3 là phủ tối thiểu của F
Ví dụ 4.11:
Cho lược đồ quan hệ r(U,F) với U={A,B,C,D,E,G,H,L}
và F={A→BC; C→B; D→EL; ADC→G}. Tìm phủ tối thiểu của F?
Bước 1: Tách các phụ thuộc hàm:
Ta có F1={A→C;C→B;A→B;D→E;D→L;ADC→G}
Bước 2: Loại bỏ các phụ thuộc hàm dư thừa :
A→C không dư thừa vì C ∉A+ =AB
C→B không dư thừa vì B ∉C+ =C
A→B dư thừa vì có B A+ =ABC
D→E không dư thừa vì có E ∉D+ =D
D→Lkhông dư thừa vì có L∉D+ =D
ADC→G không dư thừa vi có G ∉(ADC)+ =(ABCDEL)
Ta có F2={C→B;A→C;D→E;D→L;ADC→G}
Bước 3: Loại bỏ các thuộc tính dư thừa ở vế trái:
Vì A→C nên phụ thuộc hàm ADC→G thừa thuộc tính C nên ta có AD→G
Ta có F3={C→B;A→C;D→E;D→F;AD→G}
Kết luận: Phủ tối thiểu của F là :Ftt=F3={C→B;A→C;D→E;D→F;AD→G}
4.7 Chuẩn hóa lược đồ quan hệ
Khi thiết kế một lược đồ quan hệ phải tuân theo một số nguyên tắc để khi thao tác trên cơ sở
dữ liệu không dẫn đến sự dị thường vê dữ liệu. Công việc thiết kế dữ liệu theo một dạng chuẩn
nào đó gọi là chuẩn hoá dữ liệu.

-- 32 of 96 --

33
Quan hệ được chuẩn hoá là quan hệ trong đó mỗi miền của một thuộc tính chỉ chứa những
giá trị nguyên tố, tức là không phân nhỏ được nữa và do đó mỗi giá trị trong quan hệ cũng là
nguyên tố.
Quan hệ có chứa các miền giá trị là không nguyên tố gọi là quan hệ chưa chuẩn hoá.
Chuẩn hoá dữ liệu là quá trình phân rã lược đồ quan hệ chưa chuẩn hoá (có dạng chuẩn thấp)
thành các lược đồ quan hệ nhỏ hơn nhưng ở dạng chuẩn cao hơn (có cấu trúc tốt hơn) và không
làm mất mát thông tin.
Có các dạng chuẩn sau: 1NF, 2NF, 3NF, BCNF
4.7.1 Định nghĩa các dạng chuẩn
a) Một số định nghĩa
Thuộc tính khoá
Cho lược đồ quan hệ r(U) với tập thuộc tính U, Ai  U; A gọi là thuộc tính khoá của R nếu
tồn tại K  U,
Nếu A  K mà K là khoá thì A là thuộc tính khoá (A có mặt trong ít nhất một tập khoá
của r(U,F)).
Ngược lại A không có mặt trong bất kỳ tập khoá nào của r(U,F) thì A là thuộc tính không
khoá.
b) Dạng chuẩn 1NF (1st Normal Form)
Lược đồ quan hệ r gọi là ở dạng chuẩn một (1NF) nếu toàn bộ các miền trị có mặt trong quan
hệ R đều chỉ chứa các giá trị nguyên tố.
Ví dụ 3.12: Cho thông tin của bảng đăng ký học của sinh viên:
Quan hệ này không phải là dạng chuẩn 1NF vì giá trị trong thuộc tính Đăng ký học không
phải là nguyên tố.
c) Dạng chuẩn 2NF (2nd Normal Form)
Lược đồ quan hệ r gọi là dạng chuẩn hai (2NF) nếu r ở dạng chuẩn 1NF và mọi thuộc tính
không khoá của r đều phụ thuộc hàm đầy đủ vào khoá.
Mã
sinh
viên
Tên SV Ngày sinh Kỳ
học
Đăng ký học
Mã môn Tên môn Số
TC
SV01 Hùng 09/12/1990 1 M01 CSDL 2
M02 Tin ĐC 3
SV02 Trường 07/09/1990 1 M02 Tin ĐC 3
M03 Tiếng Anh 3
Bảng 3.7: Bảng đăng ký học của sinh viên

-- 33 of 96 --

34
Ví dụ 3.13 :Xét lược đồ quan hệ: r(SAIP); Trong đó F={SI →P; S →A}
Ta thấy r là dạng chuẩn 1
Xét dạng chuẩn 2: Ta có S → A
và SI → S  SI →A
Thuộc tính A không phụ thuộc đầy đủ vào khoá của r là SI, như vậy r không phải là 2 NF
d) Dạng chuẩn 3NF (3rd Normal Form)
Lược đồ quan hệ r gọi là dạng chuẩn 3NF nếu đã ở dạng chuẩn 2 và mọi thuộc tính không
khoá của r không phụ thuộc hàm bắc cầu vào khoá .
Ví dụ 3.14:
Xét lược đồ quan hệ: r(SIDM); F={SI → D; SD →M}
-Ta thấy r là dạng chuẩn 2
-Xét dạng chuẩn 3:
SI →D  SI →SD; (theo luật tăng trưởng); Mà SD →M  SI → M
Vậy M phụ thuộc bắc cầu vào SI nên r không là 3 NF
e) Dạng chuẩn BCNF (Boye - Code)
Lược đồ quan hệ r gọi là dạng chuẩn BCNF nếu X →A thoả trên r, nếu A không thuộc X và
X là khoá của r.
Ghi chú:
- Các lược đồ quan hệ ở dạng chuẩn 1NF, 2NF vẫn tồn tại các dị thường về dữ liệu.
- Trong một cơ sở dữ liệu tốt, các quan hệ phải được chuẩn hoá về 3NF hoặc BCNF.
- Một lược đồ quan hệ r ở dạng chuẩn BCNF thì r là 3NF
4.7.2 Thuật toán nhận biết dạng chuẩn cao nhất của một lược đồ quan hệ
Vào: Cho lược đồ quan hệ r(U,F)
Ra: Khẳng định r(U) đạt dạng chuẩn gì?
Bước 1. Tìm tất cả các khóa của r(U)
Bước 2. Kiểm tra dạng chuẩn BCNF nếu đúng thì r(U) đạt BCNF, kết thúc thuật
toán. Ngược lại qua bước 3
Bước 3. Kiểm tra dạng chuẩn 3NF nếu đúng thì r(U) đạt 3NF, kết thúc thuật toán.
Ngược lại qua bước 4
Bước 4. Kiểm tra dạng chuẩn 2NF nếu đúng thì r(U) đạt 2NF, kết thúc thuật toán.
Ngược lại r(U) đạt dạng chuẩn 1NF
4.7.3 Thuật toán chuẩn hóa một lược đồ quan hệ về 3NF

-- 34 of 96 --

35
Cho lược đồ quan hệ r(U,F) với U là tập hữu hạn các thuộc tính và F là tập phụ thuộc hàm. Hãy
chuẩn hoá r(U,F) về dạng 3NF và phép tách  là không mất mát thông tin
 = {r1(U1), r2(U2)... rn(Un)}, sao cho ri(Ui) là dạng chuẩn 3NF
Bước 1: Tìm khoá của r
Bước 2: Sử dụng thuật toán 2 tìm phủ tối thiểu của F
Bước 3: Xác định các lược đồ con
Mỗi phụ thuộc hàm thuộc F’ tương đương với một lược đồ con.
Giả sử xét Y → Ai  Ftốithiểu ta có lược đồ rj(Uj), với Uj =YAi khoá của rj(Uj) là Y với j  (1,…,n)
và Y  U
Lưu ý:
Nếu  Xi → Ai1 ; Xi → Ai2 ; ...; Xi → Ail thì Ui = (XiA1A2...Ai) và ta có lược đồ quan hệ ri(Ui) với
khoá là Xi , i  (1,,n) và Xi  U.
Kết quả ta có các lược đồ: {r1(U1), r2(U2)... rn(Un)}
Bước 4: Kết luận phép chuẩn hoá
Nếu tồn tại ít nhất một thuộc tính khoá không có mặt trong các lược đồ {r1(U1), r2(U2)... rn(Un)}
thì kết luận phép chuẩn hoá r(U,F) về 3NF là
 = {r0(U0), r1(U1), r2(U2)... rn(Un)} với r0(U0)=K
Ngược lại phép chuẩn hoá r(U,F) về 3NF là  = {r1(U1), r2(U2)... rn(Un)}
Ví dụ 4.15:
Cho lược đồ quan hệ r(U,F) với U = {A,B,C,D,E,L,G,H}
và F = { A → BC; C → B; D → EL; ADC → G}
Chuẩn hoá r thành dạng 3NF
Bước 1: Tìm khoá tối thiểu:
K0 = U = {A,B,C,D,E,G,H,L} dùng thuật toán 4 loại bỏ dần ta có
K = ADH
Bước 2:
Tìm phủ tối thiểu
2.1 Tách các phụ thuộc hàm

-- 35 of 96 --

36
F = { A → C; C → B; A → B; D → E; D → L; ADC → G}
2.2 Loại bỏ các phụ thuộc hàm dư thừa: Có A → B thừa vì có A→C và C →B
Ta có F = {C → B; A → C; D → E; D →L; ADC → G}
2.3 Bỏ các thuộc tính thừa ở vế trái
Vì A → C nên phụ thuộc hàm ADC → G thừa thuộc tính C nên ta có: AD → G
 F = {C → B; A → C; D → E; D → L; AD → G}
Bước 3: Ta có các ri như sau:
A → C  R1(U1) = (AC) khoá K1 = {A}
C → B  R2(U2) = (CB) khoá K2 = {B}
D → E; D → L;R3(U3) = (DEL) khoá K3 = {D}
AD → G  R4 (U4) = (ADG) khoá K4 ={AD}
Bước 4: Kết quả
 = {r0(ADH), r1(AC), r2(CB), r3(DEL), r4(ADG)}
Thoả mãn Ri(Ui) là 3NF
4.8 Phép tách một quan hệ
4.8.1 Định nghĩa
Cho lược đồ quan hệ r xác định trên tập thuộc tính U và F là tập các phụ thuộc hàm. Phép
tách lược đồ quan hệ r(U,F) là việc thay thế lược đồ quan hệ r(U,F) bằng các tập lược đồ r1(U1),
r2(U2), ..., rm(Um) , sao cho U = U1  U2 ...Um Trong đó Ui  U và ri(Ui) =Ui(R) với i=1,...,
m
Ký hiệu phép tách của r(U,F) là . Vậy  = {r1(U1), r2(U2), ..., rm(Um)}
Nói rằng  là phép tách – kết nối không mất mát thông tin đối với F nếu với mỗi quan hệ R
xác định trên r(U,F) thì R = U1(R)* U2(R)* U3(R)*...* Um(R).
Định lý 3.8: Cho lược đồ quan hệ r(U,F) nếu = {R1(U1), R2 (U2)} là một phép tách của r thì  là
phép tách không mất mát thông tin đối với F khi và chỉ khi:
U1U2 → U1 \ U2
Hoặc U1U2 → U2 \ U1
Chứng minh:
Ta phải chứng minh hai vấn đề:
-U1U2  

-- 36 of 96 --

37
-Và R(U) = R(U1) * R(U2) theo tính chất trên
 Giả sử xét bảng dữ liệu sau:
Tên Phách Điểm
Nam 01 7
Bắc 02 6
Nam 03 4
U = {tên, phách, điểm}
Nếu tách U1 = {tên}; U2 = {phách, điểm} Thì U1 U2 = 
Rõ ràng ta thấy dữ liệu không còn chính xác. Minh hoạ bằng bảng sau ta thấy:
 Giả sử chọn bộ t nào đó thuộc R. Khi tách thành R1, R2 ta được t1, t2
Ta thấy t = t1 * t2 hay R  R1 * R2
Mặt khác  t1  R1 ; và  t2  R2 ta có:
t1[U1 U2] = t2[U1 U2]
Theo tính chất phép toán kết nối tự nhiên ta có:
t1 * t2 = t Hay R1* R2  R
Như vậy ta có R1* R2 = R
Định lý được chứng minh
Nhận xét: Nếu ta tách một lần được hai quan hệ , tách hai lần được 3 quan hệ vậy muốn tách m
quan hệ phải tách (m-1) lần.
4.8.2 Kiểm tra phép tách không mất mát thông tin
Cho lược đồ quan hệ r(U,F), Trong đó, tập các thuộc tính U ={A1,A2, …, An} và tập các phụ
thuộc hàm F; phép tách . Hãy kiểm tra phép tách :
 = (r1, r2, ...rm ) có mất mát thông tin không?
Thuật toán 1:
Bước 1: Lập một bảng gồm có n cột, m hàng. Cột thứ j ứng với thuộc tính Aj hàng thứ i ứng với
lược đồ ri. Tại hàng i cột j điền ký hiệu aj nếu Aj  ri ; ngược lại điền ký hiệu bij
Bước 2: Đồng nhất giá trị trên bảng
Áp dụng quy trình thay thế đuổi trên bảng:
t1 t2
R1(U1) R2(U2)	R(U)
t

-- 37 of 96 --

38
Xét các phụ thuộc hàm từ F : Giả sử xét PTH X →Y F. Ta xét các hàng có giá trị bằng
nhau tại thuộc tính X thì làm bằng giá trị tại thuộc tính Y giữa các hàng đó.
Chú ý: Khi làm bằng giá trị trên Y, nếu một trong các giá trị là aj thì ưu tiên làm bằng về ký
hiệu aj ngược lại làm bằng chúng bằng một trong các ký hiệu bij.
Tiếp tục áp dụng các phụ thụôc hàm có trong F (kể cả việc lập lại các phụ thuộc hàm đã
được áp dụng) cho tới khi không áp dụng được nữa hay trên bảng kết quả đã xuất hiện ít nhất một
hàng có đủ các ký hiệu (a1, a2, a3, … an ) thì dừng và chuyển sang bước 3.
Bước 3: Xét bảng kết quả nếu xuất hiện ít nhất một hàng gồm các ký hiệu a1, a2, a3, … an thì ta
kết luận phép tách  là không mất mát thông tin (bảo toàn thông tin). Ngược lại phép tách  không
bảo toàn thông tin (mất mát thông tin).
Ví dụ 3.16:
Cho quan hệ: HOCSINH (SBD, TEN, DTOAN, DTIN)
Với các phụ thuộc hàm: SBD → TEN; SBD →DTOAN, DTIN
Tách thành hai quan hệ:
HS1(SBD, TEN)
HS2(SBD, DTOSN,DTIN)
+ Lập bảng kiểm tra như sau:
SBD TEN DTOAN DTIN
HS1 a1 a2 b13 b14
HS2 a1 b22 a3 a4
+ Làm bằng các giá trị
Ta thấy dòng 2 tại thuộc tính TEN có giá tri là a2 và b22 mà SBD của hai dòng này có giá trị
là a2. Vậy theo phụ thuộc hàm SBD → TEN nên ta thay giá trị b22 của thuộc tính TEN tại dòng 2
là a2
Ta có bảng:
SBD TEN DTOAN DTIN
HS1 a1 a2 b13 b14
HS2 a1 a2 a3 a4
Vậy bảng có dòng 2 toàn là giá trị aj (j = 1..4), nên phép tách trên là không mất mát thông tin.

-- 38 of 96 --

39
BÀI 5: NGÔN NGỮ ĐẠI SỐ QUAN HỆ MỞ RỘNG
5.4 Các phép toán của đại số quan hệ
Quan hệ khả hợp
Hai quan hệ R, S gọi là khả hợp nếu chúng có cùng bậc (số các thuộc tính bằng nhau) và
miền trị của thuộc tính thứ i của quan hệ này bằng miền trị của thuộc tính thứ i trong quan hệ kia.
Ví dụ 2.5 :
Cho hai quan hệ R = { A1, A2, ... A n} và S= { A’1, A’2, ...A’n}
nếu thoả mãn DOM(Ai) = DOM(A’i), với i=1,...,n thì R và S gọi là hai quan hệ khả hợp.
Chú ý: Nếu hai quan hệ có cùng bậc và tên thuộc tính thứ i trong quan hệ này khác tên với
thuộc tính thứ i trong quan hệ kia nhưng chúng có cùng miền trị thì hai quan hệ này cũng là hai
quan hệ khả hợp.
5.4.1 Phép hợp
Hợp của hai quan hệ R và S khả hợp là tập các bộ thuộc R hoặc thuộc S.
Ký hiệu phép hợp là R  S.
Biểu diễn hình thức phép hợp có dạng:
R  S = { t | t  R hoặc t  S }
Ví dụ 2.6: Cho hai quan hệ R và S có dạng sau:
R A B C S A B C
a1 b1 c1 a1 b1 c1
a1 b2 c2 a2 b2 c2
Ta có :
R  S = A B C
a1 b1 c1
a1 b2 c2
a2 b2 c2
Ví dụ 2.7: Cho hai quan hệ R và S có dạng sau:
R A B C S A’ B’ C
a1 2 c1 a1 2 c1
a1 3 c2 a2 4 c2
a2 4 c2 a3 5 c3

-- 39 of 96 --

40
Ta có :
R  S = A B C
a1 2 c1
a1 3 c2
a2 4 c2
a3 5 c3
5.4.2 Phép giao
Ví dụ 2.8: Cho hai quan hệ R và S có dạng sau :
R A B C S A B C
a1 b1 c1 a1 b1 c1
a1 b2 c2 a2 b2 c2
a2 b2 c2
Ta có :
R  S = A B C
a1 b1 c1
a2 b2 c2
Ví dụ 2.9: Cho hai quan hệ R và S có dạng sau :
R A B C S A’ B’ C’
a1 2 c1 a1 2 c1
a1 3 c2 a2 4 c2
a2 4 c2 a3 5 c3
Ta có :
R  S = A B C
a1 2 c1
a2 4 c2

-- 40 of 96 --

41
5.4.3 Phép trừ
Hiệu của hai quan hệ R và S khả hợp là tập các bộ thuộc R nhưng không thuộc S. Ký hiệu
phép từ là R - S .
Biểu diễn hình thức phép trừ có dạng:
R - S = { t| t  R và t  S }
Ví dụ 2.10: Cho hai quan hệ R và S có dạng sau :
R A B C S A B C
a1 b1 c1 a1 b1 c1
a1 b2 c2 a2 b2 c2
a2 b2 c2
Ta có :
R - S = A B C
a1 b2 c2
Ví dụ 2.11: Cho hai quan hệ R và S có dạng sau :
R A B C S A’ B’ C’
a1 2 c1 a1 2 c1
a2 4 c2 a2 4 c2
a3 5 c3
a1 3 c2
Ta có :
S - R = A’ B’ C’
a3 5 c3
a1 3 c2
Chú ý: Ta thấy R - S = R - (R  S)
5.4.4 Phép tích Đề - các
Cho R là một quan hệ xác định trên tập thuộc tính (A1, A2, ... An) và quan hệ S xác định
trên tập thuộc tính ( B1, B2,... B m). Tích Đề - các của R và S là một quan hệ gồm (n+m) thuộc tính

-- 41 of 96 --

42
và mỗi bộ của quan hệ kết quả có dạng n thành phần đầu là một bộ thuộc R và m thành phần sau
là một bộ thuộc S
R x S = { t | t có dạng (a1, a2, ... an, b1, b2, ..., bm) trong đó {a1, a2,..., an}  R; {b1, b2,...,
bm}  S}
Ví dụ 2.14: Cho hai quan hệ R và S có dạng sau:
R A B C S D E F
a1
a1
b1
b2
c1
c2
d
d’
e
e’
f
f’
Ta có kết quả của phép tích Đề các:
R x S = A B C D E F
a1
a1
a1
a1
b1
b1
b2
b2
c1
c1
c2
c2
d
d’
d
d’
e
e’
e
e’
f
f’
f
f’
Ví dụ 2.15: Cho hai quan hệ R và S có dạng sau:
R A B S B C D
 1  4 d1
 2  5 d2
 3 d3
 7 d4
Ta có phép Tích Đề Các của R và S là:
RxS= A R.B S.B C D
 1  4 d1
 1  5 d2
 1  3 d3

-- 42 of 96 --

43
 1  7 d4
 2  4 d1
 2  5 d2
 2  3 d3
 2  7 d4
5.4.5 Phép chiếu
Phép chiếu của quan hệ R trên tập thuộc tính X (X U), ký hiệu X(R ) là một tập các bộ,
được xây dung bằng cách loại bỏ đi từ các bộ t trong quan hệ R những thuộc tính không nằm trong
X.
Để thuận tiện cho việc biểu diễn hình thức phép chiếu, quy ước một số ký hiệu như sau: Gọi
t là một bộ thuộc R, A là một thuộc tính (A U), t[A] là giá trị của bộ t tại thuộc tính A. Giả sử
X U với X={B1, B2,…, Bm}khi đó t[X] =(t[B1], t[B2], …, t[Bm] ). Vậy ta có X (R ) = { t [X] | t
 R}
Ví dụ 2.12: Cho quan hệ R và tập thuộc tính X (với X=AB)
Vậy phép chiếu trên tập thuộc tính X của quan hệ R có dạng
sau:
5.4.6 Phép chọn
-Phép chọn là phép toán lọc ra trong một quan hệ một tập con các bộ thoả mãn các điều kiện
của biểu thức chọn F.
X (R ) = A B
a1 b1
a2 b2
a1 b2
R A B C
a1 b1 c1
a2 b2 c2
a1 b2 c2

-- 43 of 96 --

44
-Biểu thức chọn F: là một tổ hợp Boolean của các toán hạng, mỗi toán hạng là một phép so
sánh đơn giản giữa hai biến là hai thuộc tính hoặc giữa một biến là một thuộc tính và một hằng,
cho giá trị đúng hoặc sai đối với mỗi bộ dữ liệu.
Các phép so sánh: >, >, =, <, < = , < >
Các phép logic là: ∧ (và ), ∨ (hoặc), ⌐ (phủ định)
-Biểu diễn hình thức của phép chọn:
 F(R) = {t / tR và t(F)=True}
Ví dụ 2.13: Cho quan hệ R có dạng sau:
Với biểu thức chọn F: B = “b1”, ta có
Với biểu thức chọn F: B <> “b1”, ta có
Với biểu thức chọn F: (A = “b2”) ∧ (C = “c2”)
5.4.7 Phép kết nối
Phép kết nối là phép toán với hai quan hệ dựa trên các điều kiện để liên kết với nhau:
-Gọi  là một trong các phép so sánh: >; <; <=; >=; <>; =
-Biểu thức kết nối có dạng: F = A  B
Từ đó ta có phép kết nối được xác định như sau:
R A B C
a1 b1 c1
a2 b2 c2
a3 b3 c3
 F ( R) = A B C
a1 b1 c1
 F ( R) = A B C
a2 b2 c2
a3 b3 c3
 F ( R) = A B C
a2 b2 c2

-- 44 of 96 --

45
R S = { t(u,v) /u  R; v  S và thoả mãn biểu thức chọn F }
F
Ví dụ 2.16: Cho hai quan hệ R và S có dạng sau:
R A B C S E D
a1 b1 1 1 d1
a2 b2 2 2 d2
a3 b3 3
Gọi F là biểu thức kết nối hai quan hệ R và S ( F = C  E)
Ta có R S = ( A B C E D )
F a1 b1 1 1 d1
a2 b2 2 1 d1
a2 b2 2 2 d2
a3 b3 3 1 d1
a3 b3 3 2 d2
Chú ý:
-Hai quan hệ muốn kết nối được thì miền thuộc tính kết nối A của quan hệ R phải so sánh
được với miền thuộc tính B của quan hệ S
-Nếu T’ = R x S mà T =R S thì T  T’. Như vậy phép kết nối có thể coi là phép
chọn của phép tích Đề các.
-Nếu phép kết nối  là “ = ” thì gọi là kết nối bằng. Nếu kết nối bằng qua hai thuộc tính
cùng tên và một trong hai thuộc tính được loại bỏ thì gọi là kết nối tự nhiên, ký hiệu “*”
Ví dụ 2.17: Cho hai quan hệ R và S có dạng sau:
R A B C S C D
a1 b1 1 1 d1
a2 b2 2 2 d2
a3 b3 3
Gọi F là biểu thức kết nối tự nhiên giữa R và S, (F có dạng: R.C=S.C)
Vậy phép kết nối tự nhiên giữa R và S là:

-- 45 of 96 --

46
R*S= A B C D
a1 b1 1 d1
a2 b2 2 d2
5.4.8 Phép chia
Cho R là quan hệ xác định trên tập thuộc tính U, với U={A1,A2,...,An} và quan hệ S xác
định trên tập thuộc tính V với V ={ B1,B2,...,Bm }sao cho n > m, S   và V U. Phép chia R
 S là một quan hệ P(M) có dạng sau:
P(M)=R  S ={t.M với tR, (t.M) x SR và M=U-V}
Ví dụ 2.18: Cho hai quan hệ R và S có dạng sau:
R A B C D S C D
a b c d c d
a b e F e f
b c e F
c d c d
c d e F
a b d e
Ta có phép chia của R và S là:
R S= A B
a B
c D
Nhận xét:
-Nếu P x S= R thì phép chia không dư
-Nếu P x S  R thì phép chia có dư
(9) Một số hàm tiện ích:
1. Hàm SUM(R,A) cho tổng cá giá trị số trong cột A của R
SUM(R,A) =  {t.A | tR}

-- 46 of 96 --

47
2. Hàm AVG(R,A)
3. Hàm MAX(R,A)
4. Hàm (MIN(R,A)
Một số ví dụ
Cho cơ sở dữ liệu cung cấp hàng gồm các bảng dữ liệu sau:
Bảng Công Ty (CONGTY) gồm các thuộc tính: Mã công ty (MaCongTy), Tên công ty
(TenCongTy), Ngân sách (NganSach), Địa chỉ (DiaChi).
Bảng Hàng Hoá (HANGHOA) gồm các thuộc tính: Mã hàng (MaHang), Tên hàng
(TenHang), Mầu sắc (Mau), Đơn vị tính (DonViTinh).
Bảng Cung Cấp hàng (CUNGCAP) gồm các thuộc tính: MaCongTy, MaHang, Số lượng
(SoLuong), Đơn giá (DonGia).
Hãy viêt biểu thức đại số quan hệ để thực hiện các câu hỏi sau:
▪ Cho biết danh sách các mặt hàng màu đỏ
 Mau = “ Đỏ”(HANGHOA)
▪ Cho biết mã các công ty cung cấp mặt hàng H1
MaCongTy ( MaHang = “H1”(CUNGCAP))
▪ Cho biết tên các công ty cung cấp mặt hàng H1
TenCongTy (( MaHang =”H1”(CUNGCAP)) * CONGTY)
MaCongTy
▪ Cho biết những công ty cung cấp cả hai mặt hàng H1 và H2
TenCongTy [(CONGTY * ( MaHang=”H1” (CUNGCAP)) 
MaCongTy
 ((CONGTY * ( MaHang=”H2” (CUNGCAP)]
MaCongTy
Câu hỏi tối ưu hơn:
TenCongTy {CONGTY * [ MaCongTy ( MaHang=”H1”(CUNGCAP))
MaCongTy  MaCongTy ( MaHang=”H2”(CUNGCAP))]}
▪ Cho biết tên các công ty cung cấp ít nhất một mặt hàng màu đỏ
TenCongTy(CONGTY * CUNGCAP * (màu=”Đổ”(HANGHOA))
MaCongTy MaCongTy
▪ Cho biết tên những công ty cung cấp tất cả các mặt hàng
TenCongTy { CONGTY * [ MaCongTy, ,MaHang CUNGCAP) MaHang(HANGHOA)]

-- 47 of 96 --

48
BÀI 6: NGÔN NGỮ TRUY VẤN CƠ SỞ DỮ LIỆU SQL
6.1 Giới thiệu về hệ quản trị cơ sở dữ liệu
- Hệ quản trị cơ sở dữ liệu: Hệ quản trị cơ sở dữ liệu là phần mềm cho phép định nghĩa các cấu
trúc để lưu trữ dữ liệu và các thao tác trên dữ liệu sao cho đảm bảo sự an toàn và bí mật của dữ
liệu. Hiện nay có một số hệ quản trị cơ sở dữ liệu thông dụng như FOXPRO, ACCESS, SQL
SERVER, ORACLE...
- Microsoft SQL Server 2005: là một hệ quản trị CSDL quan hệ (RDBMS), cung cấp cách tổ chức
dữ liệu bằng cách lưu chúng vào các bảng. Dữ liệu quan hệ có thể được nhóm vào các bảng và các
quan hệ có thể được định nghĩa giữa các bảng với nhau. Người dùng truy cập dữ liệu trên Serrver
thông qua một ứng dụng. Người quản trị CSDL truy cập Server trực tiếp để thực hiện các chức
năng cấu hình, quản trị và thực hiện các tác vụ bảo trì CSDL. Ngoài ra, SQL Server là một CSDL
có khả năng mở rộng (chúng có thể lưu một lượng lớn dữ liệu và hỗ trợ tính năng cho phép nhiều
người dùng truy nhập dữ liệu đồng thời)
SQL Server 2005 là một hệ thống quản lý cơ sở dữ liệu (Relational Database Management
System (RDBMS) ) sử dụng Transact-SQL để trao đổi dữ liệu giữa Client computer và SQL Server
computer. Một RDBMS bao gồm databases, database engine và các ứng dụng dùng để quản lý dữ
liệu và các bộ phận khác nhau trong RDBMS.
SQL Server 2005 được tối ưu để có thể chạy trên môi trường cơ sở dữ liệu rất lớn (Very
Large Database Environment) lên đến Tera-Byte và có thể phục vụ cùng lúc cho hàng ngàn user.
SQL Server 2000 có thể kết hợp "ăn ý" với các server khác như Microsoft Internet Information
Server (IIS), E-Commerce Server, Proxy Server....
6.2 Ngôn ngữ định nghĩa dữ liệu
Ngôn ngữ DLL được dùng để định nghĩa, thay đổi hoặc xóa cấu trúc của các đối tượng
CSDL, chẳng hạn như: Database, Table, View, Trigger,..Với mỗi đối tượng đó chúng ta thường
dùng câu lệnh CREATE, ALTER, DROP để tạo, thay đổi và xóa cấu trúc đối tượng. Cú pháp của
ngôn ngữ định nghĩa dữ liệu như dưới đây:
• Create object_Name
• Alter object_Name
• Drop object_Name
Trong đó object_Name có thể là Database, Table, Wiew, Stored procedure, …
Ngôn ngữ vấn tin có cấu trúc(SQL) là một ngôn ngữ rất phổ dụng trong lĩnh vực cơ sở dữ
liệu. Microsoft xây dựng Transact-SQL dựa trên ngôn ngữ vấn tin có cấu trúc chuẩn (ANSI-SQL:
là ngôn ngữ vấn tin có cấu trúc do học viện quốc gia Hoa Kỳ đưa ra), ANSI-SQL thường được gọi
là SQL, ngôn ngữ này là cách thức chuẩn để giao tiếp với cơ sở dữ liệu.
T-SQL cung cấp một ngôn ngữ bao hàm toàn diện để định nghĩa bảng, chèn, xóa, thay đổi
và truy cập dữ liệu trong bảng.

-- 48 of 96 --

49
Transact-SQL là một ngôn ngữ mạnh, nó hỗ trợ các tính năng khác như: kiểu dữ liệu, đối tượng
tạm thời, thủ tục lưu trữ và thủ tục hệ thống.
T-SQL cho phép chúng ta định nghĩa đối tượng con trỏ, khai báo biến, cấu trúc rẽ nhánh,
vòng lặp, bẫy lỗi.
6.2.1 Cú pháp của T- SQL
* Identifiers (định danh)
Tên của tất cả các đối tượng đều được gọi là định danh. Mọi thứ trong SQL Server đều có
một định danh, trong đó bao gồm Servers, Databases, và các đối tượng (Object) của CSDL như
bảng, Views, cột, chỉ mục, ràng buộc,….
Ví dụ:
CREATE TABLE LopHoc
(MaLop INT PRIMARY KEY, TenLop VARCHAR(30))
Qui tắc định danh:
- Tối đa 128 ký tự.
- Bắt đầu là một ký tự thông thường A -> Z
- Bặt đầu là một ký hiệu (@, #) sẽ có một ý nghĩa khác.
- Những định danh nào có khoảng trắng ở giữa thì phải kẹp trong dấu [ ] hoặc “ “
- Đặt các định danh sao cho ngắn gọn, đầu đủ ý nghĩa, phân biệt giữa các đối tượng với nhau,
không trùng lắp, không trùng với từ khóa của T-SQL.
* Lệnh USE
Dùng thay đổi ngữ cảnh CSDL để chỉ định CSDL hiện hành mà các câu lệnh tiếp theo sẽ
có tác dụng trên đó (khai báo rằng ta sẽ dùng CSDL nào cho các câu lệnh phía sau nó)
Cú pháp:
USE <database_name>,
Trong đó <database_name>: Là tên của CSDL.
* Các kiểu dữ liệu
Kiểu dữ liệu là thuộc tính định nghĩa loại dữ liệu mà đối tượng có thể chứa. Các đối tượng
dưới đây sử dụng kiểu dữ liệu:
• Cột trong bảng
• Tham số trong thủ tục lưu trữ
• Biến

-- 49 of 96 --

50
• Hàm trả về giá trị
• Thủ tục lưu trữ trả về giá trị
Bảng dưới đây liệt kê tất cả các kiểu dữ liệu hỗ trợ trong SQL SERVER
Loại dữ
liệu
Kiểu dữ liệu cơ
sở
Kích cỡ Vùng giá trị Mô tả
Character
(Non
Unicode)
Char 1..8000 ký tự Ký tự hoặc chuỗi
Varchar 1..8000 ký tự Ký tự hoặc chuỗi
Text 2^31-1 ký tự
(2147483647)
Ký tự hoặc chuỗi
Character
(Unicode)
Nchar 4000 ký tự Ký tự hoặc chuỗi
Nvarchar 4000 ký tự Ký tự hoặc chuỗi
Ntext 2^30-1 ký tự Ký tự hoặc chuỗi
Date and
Time
Datetime 8 bytes 01/01/1753-
>31/12/9999
Chuỗi biểu diễn
ngày giờ
Smalldatetime 4 bytes 1/1/1900 ->
6/6/2079
Chuỗi biểu diễn
ngày giờ
Decimal
Decimal 17 bytes -10^38-1 ->
10^38-1
Số thực
Numeric 17 bytes -10^38-1 ->
10^38-1
Số thực
Foating
point
Float 8 bytes -1.79E+308 ->
1.79E+308
Số thực
Real 4 bytes -3.40E+38 -
>3.40E+38
Số thực
Integer
Bigint 8 bytes -2^63 -> 2^63 Số nguyên
Int 4 bytes -2^31(-
2,147,483,648) -
> 2^31-1
(2,147,483,647)
Số nguyên

-- 50 of 96 --

51
Smallint 2 bytes -2^15 (32,768)->
2^15-1 (32,767)
Số nguyên
Tinyint 1 bytes 0..255 Số nguyên
Monetary
Money 8 bytes -2^63 -> 2^63-1 Dữ liệu tiền tệ
Smalmoney 4 bytes -214748.3648 ->
214748.3648
Dữ liệu tiền tệ
Bit
Bit 1 bytes 0 hoặc 1 Dữ liệu có một
trong hai trạng thái
0,1
Binary
Binary 8 KB “0”…”9”,
“a”..”f”,
“A”..”F”
Chứa các bit thông
tin
Varbinary 8 KB “0”…”9”,
“a”..”f”,
“A”..”F”
Image 2^31 -1
bytes
2^31 –1 bytes Dữ liệu hình ảnh
* Một số hàm của T-SQL
Hàm là tập lệnh của Transact-SQL để thực hiện công việc nào đó. Hàm được sử dụng trong
câu lệnh truy vấn hoặc bất kỳ đâu trong biểu thưc. Transact-SQL có các loại hàm sau:
• Các hàm tập hợp
• Hàm ký tự
• Hàm ngày tháng
• Hàm toán học
• Hàm chuyển đổi kiểu dữ liệu
• Các hàm hệ thống
• Hàm xếp hạng
a) Các hàm tập hợp
Transact –SQL hỗ trợ các hàm tập hợp để thống kê dữ liệu.
Tên hàm Giá trị trả
về Ví dụ

-- 51 of 96 --

52
SUM(col_name)
Hàm tính
tổng, trả về
tổng giá trị
của
col_name
SELECT SUM(SoLuong)
AS TongSL FROM
HangHoa
AVG(col_name) Trả tính giá
trị trung bình
SELECT AVG(DonGia)
AS TBDonGia FROM
HangHoa
COUNT(*)
Đếm số bản
ghi trong
bảng
SELECT COUNT(*)
FROM HangHoa
WHERE SoLuong=100
COUNT(col_name)
Đếm số các
giá trị trong
col_name trừ
giá trị NULL
SELECT
COUNT(TenHang)
FROM HangHoa
WHERE SoLuong=100
MAX(col_name) Trả về giá trị
lớn nhất
SELECT MAX(SoLuong)
FROM HangHoa
MIN(col_name) Trả về giá trị
nhỏ nhất
SELECT MIN(SoLuong)
FROM HangHoa
b) Các hàm về xâu ký tự
Tên hàm Ví dụ Miêu tả
ASCII SELECT ASCII(‘ABC’) Trả về 65, là mã ASCII
của ‘A’
CHAR SELECT CHAR(65) Trả về ‘A’.
CHARINDEX SELECT
CHARINDEX(‘E’,’HELLO’)
Trả về 2
DIFFRENCE SELECT
DIFFERENCE(‘HELLO’,’HELL’
)
Trả về 4. Giá trị 4 là có độ
tương tự cao nhất (0 -> 4)
LEFT SELECT LEFT(‘RICHARD’,4) Trả lại ‘RICH’

-- 52 of 96 --

53
LEN SELECT LEN(‘RICHARD’) Trả lại 7
LOWER SELECT LOWER(‘RICHARD’) Trả lại ‘richard’, bao gồm
toán chữ thường
LTRIM SELECT
LTRIM(‘ RICHARD’)
Trả lại ‘RICHARD’, bỏ
đi các ký tự trống bên trái
PATINDEX SELECT
PATINDEX(‘%BOX%,
‘ACTION BOX’)
Trả lại 7, vị trí xuất hiện
đầu tiên.
REVERSE SELECT
REVERSE(‘ACTION’)
Trả lại ‘NOTICA’, đảo
ngược của ‘ACTION’
RIGHT SELECT
RIGHT(‘RICHARD’, 4)
Trả về ‘HARD’
RTRIM SELECT
RTRIM(‘RICHARD ’)
RTRIM trả về
‘RICHARD’ (sau khi đã
xóa bỏ các ký tự trống
bên phải)
SPACE SELECT
‘RICHARD’ + SPACE(2) +
‘HILL’
Trả về ‘RICHARD
HILL’
SUBSTRING SELECT
SUBSTRING(‘weather’,2,2)
Trả về ‘EA’
UPPER SELECT UPPER(‘Richard’) Trả về RICHARD, mọi
ký tự ở dạng chữ hoa
STUFF SELECT
STUFF(‘Weather,2,3,’i’)
Xóa 3 ký tự từ vị trí thứ
2, sau đó thêm vào ký tự
i tại vị trí xóa.
Kết quả thu được là
‘Wiher’
c) Các hàm ngày tháng

-- 53 of 96 --

54
Hàm ngày tháng dùng để tính toán dựa trên giá trị ngày tháng. Hàm ngày tháng cho phép
lấy một phần của giá trị ngày tháng như: lấy ngày, tháng hoặc năm.
DATEPART là tham số biểu diễn một phần giá trị ngày tháng, được sử dụng kết hợp trong
một số hàm ngày tháng để lấy một phần nào đó của giá trị ngày tháng. Bảng dưới đây liệt kê tất cả
các tùy chọn của DATEPART được hỗ trợ trong T-SQL
Datepart Abbreviations Value
Year yy, yyyy 1753-9999
Quarter qq, q 1-4
Month mm, m 1-12
Day of year dy, y 1-366
Day dd, d 1-31
Week wk, ww 1-53
Weekday Dw 1-7
Hour Hh 0-23
Minute mi, n 0-59
Second ss, s 0-59
Millisecond Ms 0-999
Bảng dưới đây liệt kê các hàm ngày tháng trong T-SQL:
Hàm Giá trị trả về Ví dụ
GETDATE() Trả về ngày hiện tại
của hệ thống SELECT GETDATE()
DATEADD(da
tepart,number,d
ate)
Cộng vào thêm
number giá trị vào
datepart của date
SELECT DATEADD(mm,4,’01/01/99’) -
returns 05/01/99 in the current date format
DATEDIFF(datepar
t,date1,date2)
So sánh sự hơn kèm
về datepart giữa hai
giá trị ngày tháng
SELECT
DATEDIFF(mm,’01/01/99’,’05/01/9
9’) - returns 4
DATENAME(
datepart,date)
Trả về giá trị
datepart dưới dạng
chuỗi
SELECT DATENAME(dw,’01/01/2000’)
- returns Saturday
d) Các hàm số học

-- 54 of 96 --

55
6.2.2 Lệnh tạo cơ sở dữ liệu – Create Database
Khi tạo một cơ sở dữ liệu, một không gian cơ sở dữ liệu cũng tự động được tạo ra và các
đối tượng dữ liệu được đặt trong không gian cơ sở dữ liệu này.
Cú pháp:
CREATE DATABASE <database_name >
ON [ PRIMARY ]
( NAME = <logical_file_name> ,
FILENAME = <'os_file_name'>
[ , SIZE = <size> ]
Hàm
Các giá trị trả về Ví dụ
ABS(num_expr) Trả về giá trị tuyệt đối SELECT ABS(-43)
return 43
CEILING(num_expr) Trả về giá trị nhỏ nhất lớn
hơn hoặc bằng num_expr
SELECT CEILING(43.5)
returns 44
FLOOR(num_expr) Trả về giá trị lớn nhất nhỏ
hơn hoặc bằng num_expr
SELECT FLOOR(43.5)
returns 43
POWER(num_expr,y) Hàm lũy thừa SELECT POWER(5,2)
returns 25
ROUND(num_expr,leng
th) Hàm làm tròn
SELECT
ROUND(43.543,1) returns
43.500
SIGN(num_expr)
Trả về +1 nếu num_expr là
số dương, -1 nếu
num_expr là số âm, 0 nếu
num_expr bằng 0
SELECT SIGN(-43)
returns -1
SQRT(float_expr) Hàm căn bậc hai SELECT SQRT(9)
returns 3

-- 55 of 96 --

56
[ , MAXSIZE = <max_size> ]
[ , FILEGROWTH = <growth_increment> ] ) [ ,...n ]
LOG ON
( NAME = <logical_file_name> ,
FILENAME = <'os_file_name'>
[ , SIZE = <size> ]
[ , MAXSIZE = < max_size >]
[ , FILEGROWTH = <growth_increment> ] ) [ ,...n ]
Trong đó:
• Database_name: tên CSDL
• Logical_file_name:Là tên file logic mà các câu lệnh T-SQL khi được thực hiện tham chiếu
đến.
• Os_file_name:đường dẫn thực đến file CSDL
• Size: kích thước ban đầu của file CSDL
• Max_size:kích thước tối đa của file CSDL
• Growth_incremen: mức độ tăng trưởng dung lượng file dữ liệu mỗi khi cần nới rộng file
CSDL (ngầm định là MB)
Chú ý:Có thể tạo CSDL bằng lệnh Create Database sau: (khi đó các thông số sẽ được chọn mặc
định)
Create Database <database_name>
Ví dụ tạo một cơ sở dữ liệu sử dụng lệnh đơn giản
Create Database QLyBanHang
Ví dụ tạo một cơ sở dữ liệu với các mô tả chi tiết:
CREATE DATABASE QLyThuVien
ON
( NAME = ThuVien_dat, --Tên file logic
FILENAME='D:\ThuViendat.mdf', --Tên file vật lý lưu trữ trên đĩa
SIZE = 10,--Kích thước khởi tạo ban đầu là 10 MB
MAXSIZE = 1024,--Kích thước tối đa là 1024 MB
FILEGROWTH = 5 –Kích thước tăng trưởng của File là 5MB)
LOG ON
( NAME = 'ThuVien_log',
FILENAME = 'D:\ThuVienlog.ldf',
SIZE = 5MB, MAXSIZE = 25MB, FILEGROWTH = 5MB )
6.2.3 Lệnh tạo cấu trúc bảng cơ sở dữ liệu – Create Table
a) Cú pháp

-- 56 of 96 --

57
CREATE TABLE <Tên_bảng>
( < Tên_cột_1> <Kiểu_dữ_liệu> [ràng_buộc_cột],
< Tên_cột _2> <Kiểu_dữ_liệu> [ràng_buộc_cột],
………………………
,< Tên_cột _n> <Kiểu_dữ_liệu> [ràng_buộc_cột]
[ < Ràng_buộc_bảng >] )
Trong đó:
+ Tên_bảng, Tên_cột: Do người sử dụng tự định đặt (phải tuân theo quy tắc đặt tên)
+ Kiểu_dữ_liệu: Chọn một kiểu dữ liệu sao cho phù hợp nhất với dữ liệu người dùng sẽ nhập vào
+ ràng_buộc_cột: Là một số các ràng buộc về khóa, ràng buộc mặc định, hoặc các quy định về
khuôn dạng dữ liệu
• Null: Dữ liệu giá trị tại cột này có thể nhận giá trị rỗng
• Not Null: Bắt buộc phải nhập giá trị cho cột này
• Unique: giá trị nhập vào cột phải duy nhất
• Ràng buộc khóa chính: Primary key
• Ràng buộc khóa ngoài: Foreign Key References
<Tên_bảng_tham_chiếu>(Tên_cột_tham_chiếu).
• Ràng buộc mặc định: Default <giá trị mặc định>, dùng để quy định giá trị mặc định cho
một cột. Giá trị này sẽ tự động được gán cho cột khi người sử dụng bổ sung một bản ghi
mà không chỉ định giá trị cho cột (trên mỗi cột chỉ có tối đa một ràng buộc mặc định)
• Ràng buộc kiểm tra: CHECK (Biểu_thức_logíc )
+ Ràng_buộc_bảng
• Ràng buộc khóa chính: Giá trị dùng để xác định duy nhất một đối tượng nên giá trị của
chúng phải duy nhất, không chấp nhận giá trị Null. Để khai báo ràng buộc khóa chính ta
sử dụng cú pháp:
CONSTRAINT <Tên_ràng_buộc> PRIMARY KEY (<Danh_sach_thuộc_tính_khóa >)
• Ràng buộc khóa ngoài: dùng để kiểm tra giá trị của cột có phù hợp với cột trong bảng khác
quan hệ với bảng hiện có cột ràng buộc hay không. Để khai báo một ràng buộc khóa ngoài
ta dùng cú pháp sau:
CONSTRAINT <Tên_ràng_buộc> FOREIGN KEY (Tên_thuộc_tính_khóa_ngoài )
REFERENCES <Tên_bảng_liên_kết> ( Tên_thuộc_tính_liên_kết ).
• Ràng buộc Check: Dùng để chỉ định các giá trị hay khuôn dạng dữ liệu có thể được chấp
nhận đối với một cột. Trên một cột có thể sử dụng nhiều ràng buộc CHECK. Để khai báo
một ràng buộc CHECK đối với một cột nào đó ta sử dụng cú pháp sau:
CONSTRAINT <Tên_ràng_buộc> CHECK ( Biểu_thức_logíc ) , trong đó Biểu_thức_logic
quy định giá trị hay khuôn dạng của dữ liệu. Khi đó, chỉ những giá trị dữ liệu nào làm cho biểu
thức logíc nhận giá trị đúng mới được chấp nhận.

-- 57 of 96 --

58
Ví dụ: Cho cơ sở dữ liệu quản lý Quản lý bán hàng gồm 4 bảng dữ liệu sau:
Yêu cầu: Hãy tạo cấu trúc cơ sở dữ liệu trên?
CREATE DATABASE QLBH
Go
USE QLBH
Go
CREATE TABLE Hang
(MaH Char(5) Primary Key,
TenH VarChar(50) NOT NULL,
DVT Char(6) Not Null,
SoLuong Int Not Null)
Go
CREATE TABLE Khach
(MaK Char(5) Primary Key,
TenK VarChar(100) Not Null,
DiaChi VarChar(100),
SoDT Char(10))
Go

-- 58 of 96 --

59
CREATE TABLE HoaDon
(SoHD Char(6) Primary Key,
Ngay SmallDatetimeNot Null,
MaK Char(5),
Constraint MaK_FK Foreign Key(Mak) References Khach(MaK))
go
CREATE TABLE ChiTietHoaDon
(SoHD Char(6) ,
MaH Char(5) ,
SoLuong Int Not Null,
DonGia Int Not Null,
Constraint MaH_SoHD_FK Primary Key(SoHD,MaH),
Constraint MaH_FK Foreign Key(MaH) References Hang(MaH),
Constraint SoHD_FK Foreign Key(SoHD) References HoaDon(SoHD))
b) Tạo cấu trúc bảng có cột định danh
Khi bạn muốn tạo bảng có cột giá trị tự động tăng, ta phải sử dụng IDENTITY cụ thể như
sau:
CREATE TABLE Tên_bảng
(
Tên_cột1 Kiểu_dữ_liệu_số
IDENTITY [(seed , increment)] ,
Tên_cột2 Kiểu_dữ_liệu [Ràng_buộc_cột], [, ...]
)
• Kiểu dữ liệu số: dạng số nguyên (int, smallint, tinyint, numeric và decimal), với Với
numeric và decimal thì phải chỉ định không lấy số lẻ.
• Seed: Số bắt đầu SQL Server sử dụng để cấp phát cho mẩu tin đầu tiên. Mặc định là 1.
• Increment: Chỉ số tăng nghĩa là số cộng lên để cấp phát cho những mẩu tin kế tiếp. Mặc
định là 1.
• Một bảng chỉ có duy nhất một cột kiểu Identity.
Ví dụ: Tạo bảng DeTai có cột MaDT nhận giá trị tăng tự động
Create table DeTai(

-- 59 of 96 --

60
MaDT TinyInt IDENTITY(1,1),
TenDT Varchar(100) Not Null,
GVHD Varchar(30) Not Null)
c) Tạo cấu trúc bảng có cột tính toán - Cột ảo (Trường ảo):
Khi khai báo cột có thuộc tính Computed ta không cần không gian đĩa để lưu trữ dữ liệu cho cột
đó, giá trị của chúng chính là sự kết hợp dữ liệu từ nhiều cột khác, cú pháp cụ thể như sau:
CREATE TABLE Tên_bảng
(
Tên_cột1 Kiểu_dữ_liệu [Ràng_buộc_cột],
Tên_cột2 Kiểu_dữ_liệu [Ràng_buộc_cột],
Tên_cột_ảo Biểu_thức_số_hoc [, ...]
)
6.2.4 Lệnh sửa cấu trúc bảng cơ sở dữ liệu - ALTER TABLE
Lệnh ALTER TABLE dùng để thay đổi cấu trúc bảng. Sử dụng ALTER TABLE để thêm,
sửa hoặc xóa cột trong bảng cũng như các ràng buộc.
+ Thêm cột mới trong bảng
ALTER TABLE Tên_bảng
ADD Tên_cột Kiểu_dữ_liệu [, ...]
• Tên cột: tên của cột mới được thêm vào bảng.
• Kiểu dữ liệu: kiểu dữ liệu tương ứng của cột mới.
Ví dụ: Thêm vào bảng SinhVien cột số điện thoại
ALTER TABLE SinhVien
ADD SoDT Char(11)
+ Thêm ràng buộc khóa chính
ALTER TABLE Tên_bảng
ADD CONSTRAINT Tên_ràng_buộc PRIMARY KEY (Danh_sách_thuộc_tính_khóa)
+ Thêm ràng buộc khóa ngoài
ALTER TABLE Tên_bảng
ADD CONSTRAINT Tên_ràng_buộc FOREIGN KEY (Tên_thuộc_tính_khóa_ngoài )
REFERENCES Tên_bảng_liên_kết ( Tên_thuộc_tính_liên_kết ).
+ Sửa đổi kiểu dữ liệu của cột
ALTER TABLE Tên_bảng
ALTER COLUMN Tên_cột Kiểu_dữ_liệu_mới
Ví dụ: Sửa lại kiểu dữ liệu của thuộc tính HoTenSV thành Nvarchar(30)
ALTER TABLE SinhVien

-- 60 of 96 --

61
ALTER COLUMN HoTenSV NVarchar(30)
+ Xóa cột hiện có trong bảng
ALTER TABLE <table_name>
DROP COLUMN Tên_cột [,…]
+ Xóa ràng buộc bảng
ALTER TABLE <table_name>
DROP CONSTRAINT Tên_ràng_buộc […,]
6.2.5 Lệnh xóa cấu trúc cơ sở dữ liệu - DROP DATABASE
Lệnh DROP DATABASE dùng để xóa cơ sở dữ liệu, khi xóa cơ sở dữ liệu; tất cả các đối
tượng thuộc: Table, View, Store procedure, trigger, ràng buộc, và quyền chỉ định cho cơ sở dữ liệu
đó đều bị xóa
Cú pháp: DROP DATABASE <database_name>
Với, <database_Name> là tên cơ sở dữ liệu sẽ bị xóa
6.2.6 Lệnh xóa cấu trúc bảng cơ sở dữ liệu - DROP TABLE
Lệnh DROP TABLE dùng để xóa bảng khỏi cơ sở dữ liệu, khi xóa bảng; tất cả các đối
tượng thuộc bảng như: chỉ mục, trigger, ràng buộc, và quyền chỉ định cho bảng đó đều bị xóa
Cú pháp: DROP TABLE <Table_Name>
Với, <Table_Name> là tên bảng dữ liệu sẽ bị xóa
Ví dụ: Hãy xóa bảng SV_DeTai trong cơ sở dữ liệu ThựcTập
USE ThucTap
go
DROP TABLE SV_DeTai
6.3 Ngôn ngữ thao tác dữ liệu
Ngôn ngữ thao tác dữ liệu cung cấp cho người sử dụng khả năng tiến hành các thao tác
truy xuất, bổ sung, cập nhật và xóa dữ liệu. Ngôn ngữ thao tác dữ liệu bao gồm các câu lệnh sau:
• Câu lệnh SELECT
• Câu lệnh INSERT
• Câu lệnh UPDATE
• Câu lệnh DELETE
6.3.1 Lệnh truy vấn dữ liệu
Câu lệnh SELECT dùng để rút trích (truy vấn) dữ liệu từ cơ sở dữ liệu, lệnh này cho phép
chúng ta rút trích một hàng hoặc nhiều hàng, một hoặc nhiều cột.
Câu lệnh SELECt có phạm vi ứng dụng rất rộng, có thể truy cập dữ liệu từ một table, hay
từ nhiều table

-- 61 of 96 --

62
Các từ khóa SELECT, FROM, WHERE được sử dụng để tạo nên một câu lệnh SELECT
đơn giản nhất
Cú pháp tổng quát có dạng sau:
SELECT [ ALL | DISTINCT ] <danh_sách_chọn>
FROM <danh_sách_bảng>
[ WHERE <điều_kiện >]
[ GROUP BY <danh_sách_cột> ]
[ HAVING <điều_kiện> ]
[ ORDER BY <tên_cột> [ ASC | DESC ] [,..n]]
a) Mệnh đề FROM
Mệnh đề FROM nhằm chỉ định các bảng dữ liệu có liên quan đến việc truy xuất dữ liệu.
Sau FROM là danh sách tên của các bảng và khung nhìn sẽ tham gia vào truy vấn dữ liệu. Tên của
các bảng và các khung nhìn được phân cách nhau bởi dấu phẩy.
Ví dụ: Câu lệnh dưới đây hiển thị danh sách các mặt hàng
SELECT MaH,TenH,DVT,SoLuong
FROM Hang
Chú ý: Ta có thể sử dụng các bí danh cho các bảng hay khung nhìn bằng cú pháp sau: <Tên_bảng>
<Tên_bí_danh>
Ví dụ: Câu lệnh sau gán bí danh là HD cho bảng HoaDon
SELECT * FROM HoaDon HD
b) Mệnh đề SELECT
Danh_sách_chọn trong mệnh đề SELECT dùng để chỉ định các trường các biểu thức được
hiển thị trong bảng kết quả của câu truy vấn. Sử dụng <danh_sách_chọn> trong câu lệnh SELECT
bao gồm các trường hợp sau:
b.1 Chọn tất cả các cột trong bảng
Khi cần liệt kê tất cả các cột trong bảng, sử dụng dấu *. Trong trường hợp này, các cột
được hiển thị trong kết quả truy vấn sẽ tuân thủ theo thứ tự mà chúng đã được tạo ra khi bảng được
định nghĩa.
Ví dụ: Câu lệnh dùng để liệt kê danh sách các mặt hàng
SELECT * FROM Hang
b.2 Liệt kê tên cột trong danh sách chọn

-- 62 of 96 --

63
Trong trường hợp cần chỉ định cụ thể các cột cần hiển thị trong kết quả truy vấn, ta chỉ
định danh sách các tên cột trong danh sách chọn. Thứ tự của các cột trong kết quả truy vấn tuân
theo thứ tự của các trường trong danh sách chọn.
Ví dụ: Liệt kê danh sách các mặt hàng gồm các thuộc tính sau: MaH, TenH, DVT
SELECT MaH, TenH, DVT
FROM Hang
Chú ý: Nếu truy vấn được thực hiện trên nhiều bảng và các bảng có các trường trùng tên thì tên
của những trường này nếu xuất hiện trong danh sách chọn phải được viết dưới dạng:
<Tên_bảng>.<Tên_trường>
Ví dụ: Liệt kê danh sách các khách hàng đã mua ít nhất một mặt hàng
SELECT Khach.MaK, TenK, DiaChi
FROM Khach , HoaDon HD
WHERE Khach.MaK=HD.MaK
Hoặc ta có thể viết như sau:
SELECT Khach.*
FROM Khach , HoaDon HD
WHERE Khach.MaK=HD.MaK
b.3 Thay đổi tiêu đề các cột
Trong kết quả truy vấn, tiêu đề của các cột mặc định sẽ là tên của các trường tương ứng
trong bảng. Tuy nhiên, để tiêu đề trở thành thân thiện hơn, ta có thể đổi lại tên tiêu đề của các cột.
Để đặt tiêu đề cho một cột nào đó, ta sử dụng cách viết:
<tên_trường > AS <tiêu_đề_cột>
Ví dụ: Cho biết mã và tên của các mặt hàng.
SELECT MaH As MaHang, TenH AS TenHang
FROM Hang
b.4 Hằng và biểu thức trong danh sách chọn
Ngoài danh sách trường, trong danh sách chọn của câu lệnh SELECT còn có thể sử dụng
các biểu thức. Mỗi biểu thức trong danh sách chọn trở thành một cột trong kết quả truy vấn.
Ví dụ: Câu lệnh dưới đây cho biết Số hóa đơn, mã hàng, số lượng, đơn giá và thành tiền của từng
mặt hàng đã được bán trong mỗi hóa đơn.
SELECT SoHD, MaH, SoLuong, DonGia, SoLuong*DonGia AS ThanhTien
FROM ChiTietHoaDon
b.5 Loại bỏ các bản ghi trùng nhau trong kết quả truy vấn

-- 63 of 96 --

64
Trong kết quả của truy vấn có thể xuất hiện các dòng dữ liệu trùng nhau. Để loại bớt các
dòng này, ta chỉ định thêm từ khoá DISTINCT ngay sau từ khoá SELECT.
Ví dụ: Cho biết thông tin về mã của từng loại mặt hàng đã được cung cấp.
SELECT DISTINCT DiaChi FROM Khach
c) Mệnh đề điều kiện WHERE
Mệnh đề WHERE trong câu lệnh SELECT được sử dụng nhằm xác định các điều kiện đối
với việc truy xuất dữ liệu. Sau mệnh đề WHERE là một biểu thức logíc và chỉ những dòng dữ liệu
nào thoả mãn điều kiện được chỉ định mới được hiển thị trong kết quả truy vấn.
Ví dụ: Câu lệnh dưới đây hiển thị mã số của các khách hàng đã mua mặt hàng có mã là H2
SELECT MaK
FROM HoaDon
WHERE MaH='H2'
Trong mệnh đề WHERE thường sử dụng:
• Các toán tử kết hợp điều kiện (AND, OR)
• Các toán tử so sánh.
• Toán tử phạm vi và toán tử tập hợp
• Các giá trị NULL
c.1 Các toán tử so sánh
Toán tử Ý nghĩa
= (Equals) Ngang bằng
> (Greater Than) Lớn hơn
< (Less Than) Nhỏ hơn
>= (Greater Than or Equal To) Lớn hơn hoặc bằng
<= (Less Than or Equal To) Nhỏ hơn hoặc bằng
<> (Not Equal To) Không bằng
!= (Not Equal To) Không bằng
!< (Not Less Than) Không nhỏ hơn
!> (Not Greater Than) Không lớn hơn
c.2 Toán tử phạm vi (Range Operator): [NOT] BETWEEN a AND b

-- 64 of 96 --

65
Để kiểm tra xem giá trị dữ liệu nằm trong (ngoài) một khoảng nào đó, ta sử dụng toán tử
[NOT] BETWEEN như sau:
Cách sử dụng Ý nghĩa
giá_tri BETWEEN a AND b a ≤ giá_trị ≤ b
giá_tri NOT BETWEEN a AND b (giá_trị < a) AND (giá_trị) > b
Ví dụ: Cho cơ sở dữ liệu quản lý điểm gồm các bảng sau:
+ LopHoc(MaLop, TenLop)
+ SinhVien(MaSV, HoDem, Ten, NgaySinh, GioiTinh, DiaChi, MaLop)
+ MonHoc(MaMon, TenMon, SoDvht)
+ Diem(MaSV, MaMon, DiemThi)
Câu lệnh dưới đây cho biết danh sách các môn học có số đơn vị học trình nằm trong khoảng từ 4
đến 5
SELECT *
FROM MonHoc
WHERE SoDvht Between 4 And 5
Câu lệnh dưới đây cho biết danh sách các môn học có số đơn vị học trình không nằm trong khoảng
từ 4 đến 5
SELECT *
FROM MonHoc
WHERE SoDvht NOT Between 4 And 5
c.3 Toán tử tập hợp (IN và NOT IN)
Toán tử IN được sử dụng khi ta cần chỉ định điều kiện tìm kiếm dữ liệu cho câu SELECT
là một danh sách các giá trị. Sau IN (hoặc NOT IN) có thể là một danh sách các giá trị hoặc là một
câu lệnh SELECT khác.
Ví dụ: Để biết danh sách các môn học có số đơn vị học trình là 3, 4 hoặc 5 thay vì sử dụng câu
lệnh
SELECT * FROM MonHoc
WHERE SoDvht =3 OR SoDvht = 4 OR SoDvht = 5
Ta có thể sử dụng câu lệnh
SELECT * FROM MonHoc
WHERE SoDvht IN (3,4,5)
c.4 Toán tử LIKE và các ký tự đại diện

-- 65 of 96 --

66
Toán tử LIKE (hoặc NOT LIKE ) sử dụng trong câu lệnh SELECT nhằm mô tả khuôn dạng
của cần tìm kiếm. Chùng thường kết hợp với các ký tự đại diện sau đây:
Dấu phần trăm (%): Chỉ một chuỗi các ký tự bất kỳ.
Dấu gạch dưới (_): Chỉ một ký tự đơn bất kỳ
Ví dụ: Cho biết họ và tên của các sinh viên có họ đệm là Dương
SELECT HoDem, Ten FROM SinhVien
WHERE HoDem LIKE 'Dương%'
c.5 Giá trị NULL
Trong mệnh đề WHERE, để kiểm tra giá trị của một cột có giá trị NULL hay không ta sử
dụng cách viết:
WHERE tên_cột IS NULL hoặc WHERE tên_cột IS NOT NULL
c.6 Toán tử SOME, ANY, ALL
+ Toán tử SOME, ANY: Chúng được sử dụng kết hợp thêm với các phép toán so sánh căn
bản như: =, >, >=, <, <=, !=, !>, !<... Trả về TRUE nếu một vài biểu thức thỏa mãn
+ Toán tử ALL: Chúng được sử dụng kết hợp thêm với các phép toán so sánh căn bản như:
=, >, >=, <, <=, !=, !>, !<... Trả về TRUE nếu tất cả các biểu thức đều thỏa mãn
d) Sắp xếp kết quả truy vấn
Mặc định các dòng dữ liệu trong kết quả của câu truuy vấn tuân theo thứ tự của chúng trong
bảng dữ liệu hoặc được sắp xếp theo chỉ mục (nếu trên bảng có chỉ mục). Trong trường hợp muốn
dữ liệu được sắp xếp theo chiều tăng hoặc giảm của giá trị của một hoặc nhiều trường, ta sử dụng
thêm mệnh đề ORDER BY trong câu lệnh SELECT.
Sau ORDER BY là danh sách các cột cần sắp xếp (tối đa là 16 cột). Dữ liệu được sắp xếp
có thể theo chiều tăng (ASC) hoặc giảm (DESC), mặc định là sắp xếp theo chiều tăng.
Ví dụ: Câu lệnh dưới đây hiển thị danh sách các môn học và sắp xếp theo chiều giảm dần của số
đơn vị học trình
SELECT * FROM MonHoc
ORDER BY SoDvht DESC
Chú ý: Nếu sau ORDER BY có nhiều cột thì việc sắp xếp dữ liệu sẽ được ưu tiên theo chiều từ
trái qua phải.
Ví dụ: Liệt kê danh sách sinh viên và sắp xếp theo tên sinh viên theo Alphaber, nếu trùng tên thì
sắp theo giới tính
SELECT * FROM SinhVien
ORDER BY Ten, GioiTinh
e) Phép kết nối

-- 66 of 96 --

67
Khi cần thực hiện một yêu cầu truy vấn dữ liệu từ hai hay nhiều bảng, ta phải sử dụng đến
phép kết nối
Để thực hiện được một phép nối, cần phải xác định được những yếu tố sau:
• Những cột nào cần hiển thị trong kết quả truy vấn.
• Những bảng nào có tham gia vào truy vấn.
• Điều kiện để thực hiện phép nối giữa các bảng dữ liệu là gì?
Trong các yếu tố kể trên, việc xác định chính xác điều kiện để thực hiện phép nối giữa các
bảng đóng vai trò quan trọng nhất. Trong đa số các trường hợp, điều kiện của phép nối được xác
định nhờ vào mối quan hệ giữa các bảng cần phải truy xuất dữ liệu. Thông thường, đó là điều kiện
bằng nhau giữa khoá chính và khoá ngoài của hai bảng có quan hệ với nhau.
Ví dụ: Câu lệnh dưới đây hiển thị danh sách các sinh viên với các thông tin: Mã sinh viên, họ đệm
và tên, mã lớp và tên lớp
SELECT MaSV, HoDem, Ten, Lop.MaLop, TenLop
FROM SinhVien , Lop
WHERE SinhVien.MaLop = Lop.MaLop
Trong câu lệnh trên, các bảng tham gia vào truy vấn bao gồm: SinhVien và Lop. Điều kiện
để thực hiện phép kết nối giữa hai bảng là điều kiện sau:
SinhVien.MaLop = Lop.MaLop
Chú ý:
• Tên của một số cột nào đó trong các bảng có tham gia vào truy vấn. Nếu tên cột trong các
bảng trùng tên nhau thì tên cột phải được viết dưới dạng: Tên_bảng.tên_cột
• Dấu sao (*) được sử dụng trong danh sách chọn khi cần hiển thị tất cả các cột của các bảng
tham gia truy vấn.
• Trong trường hợp cần hiển thị tất cả các cột của một bảng nào đó, ta sử dụng cách viết:
tên_bảng.*
Ví dụ: Liệt kê danh sách cac sinh viên tham gia học môn 'Cơ sở dữ liệu'
SELECT SinhVien.MaSV, HoDem, Ten, MaLop, NgaySinh, GioiTinh, DiaChi
FROM SinhVien , MonHoc , Diem
WHERE SinhVien.MaMon = Diem.MaMon AND MonHoc.MaMon=Diem.MaMon
AND TenMon='Cơ sở dữ liệu'
hoặc viết dưới dạng ngắn gọn hơn:
SELECT SinhVien.*
FROM SinhVien , MonHoc , Diem
WHERE SinhVien.MaMon = Diem.MaMon AND MonHoc.MaMon=Diem.MaMon
AND TenMon='Cơ sở dữ liệu'

-- 67 of 96 --

68
f) Thống kê dữ liệu với GROUP BY
Mệnh đề GROUP BY sử dụng trong câu lệnh SELECT nhằm phân hoạch các dòng dữ liệu
trong bảng thành các nhóm dữ liệu và trên mỗi nhóm dữ liệu thực hiện tính toán các giá trị thống
kê như tính tổng, tính giá trị trung bình…
Các hàm nhóm được sử dụng để tính giá trị thống kê cho toàn bảng hoặc trên mỗi nhóm
dữ liệu. Chúng có thể được sử dụng như là các cột trong danh sách chọn của câu lệnh SELECT
hoặc xuất hiện trong mệnh đề HAVING, nhưng không được phép xuất hiện trong mệnh đề
WHERE
SQL cung cấp các hàm nhóm dưới đây:
Hàm nhóm Chức năng
SUM(biểu_thức) Tính tổng các giá trị
AVG(biểu_thức) Tính trung bình của các giá trị
COUNT(biểu_thức) Đếm số các giá trị trong biểu thức
COUNT(*) Đếm số các dòng được chọn
MAX(biểu_thức) Tính giá trị lớn nhất
MIN(biểu_thức) Tính giá trị nhỏ nhất
Trong đó:
• Hàm SUM, AVG chỉ làm việc với các biểu thức số
• Hàm SUM, AVG, COUNT, MIN và MAX bỏ qua các giá trị NULL khi tính toán.
• Hàm COUNT(*) không bỏ qua các giá trị NULL
f.1 Thống kê trên toàn bộ dữ liệu
Khi cần tính toán giá trị thống kê trên toàn bộ dữ liệu, ta sử dụng các hàm nhóm trong danh
sách chọn của câu lệnh SELECT. Trong trường hợp này, trong danh sách chọn không được sử
dụng bẩt kỳ một tên cột hay biểu thức nào ngoài các hàm gộp.
Ví dụ: Để thống kê trung bình điểm thi của tất cả các môn học ta sử dụng câu lệnh như sau:
SELECT AVG(DiemThi) FROM Diem
f.2 Thống kê dữ liệu trên các nhóm
Trong trường hợp cần thực hiện tính toán các giá trị thống kê trên các nhóm dữ liệu, ta sử
dụng mệnh đề GROUP BY để phân hoạch dữ liệu vào trong các nhóm. Các hàm nhóm được sử
dụng sẽ thực hiện thao tác tính toán trên mỗi nhóm và cho biết giá trị thống kê theo các nhóm dữ
liệu.
Ví dụ: Câu lệnh dưới đây cho biết sĩ số sinh viên của mỗi lớp
SELECT Lop.MaLop, TenLop, COUNT(MaSV) AS SiSo
FROM Lop, SinhVien
WHERE Lop.MaLop = SinhVien. MaLop

-- 68 of 96 --

69
GROUP BY Lop.MaLop, TenLop
Chú ý:
• Biểu thức nào điều khiển việc phân nhóm dữ liệu thì các biểu thức đó phải được liệt kê
sau mện đề GROUP BY.
• Trong trường hợp danh sách chọn của câu lệnh SELECT có các hàm nhóm và những biểu
thức không phải là đối số của các hàm nhóm thì những biểu thức này phải được liệt kê đầy
đủ trong mệnh đề GROUP BY, nếu không câu lệnh sẽ không hợp lệ
• Ví dụ: Dưới đây là một câu lệnh sai do thiếu trường TenLop sau mệnh đề GROUP BY
SELECT Lop.MaLop, TenLop, COUNT(MaSV) AS SiSo
FROM Lop, SinhVien
WHERE Lop.MaLop = SinhVien. MaLop
GROUP BY Lop.MaLop
g) Mệnh đề điều kiện đối với hàm nhóm - HAVING
Mệnh đề HAVING là mệnh đề đặt điều kiện lên các nhóm dữ liệu. Mệnh đề HAVING
thường không thực sự có nghĩa nếu như không sử dụng kết hợp với mệnh đề GROUP BY. Một
điểm khác biệt giữa HAVING và WHERE là trong điều kiện của WHERE không được có các hàm
nhóm trong khi HAVING lại cho phép sử dụng các hàm nhóm trong điều kiện của mình.
Ví dụ: Đưa ra danh sách sinh viên có trung bình điểm thi lớn hơn hoặc bằng 5.
SELECT SinhVien.MaSV, HoDem, Ten, SUM(DiemThi*SoDvht)/SUM(SoDvht)
FROM SinhVien , MonHoc , Diem
WHERE SinhVien.MaMon = Diem.MaMon AND
MonHoc.MaMon=Diem.MaMon
GROUP BY SinhVien.MaSV, HoDem, Ten
HAVING SUM(DiemThi*SoDvht)/SUM(SoDvht) >=5
6.3.2 Lệnh truy vấn lồng nhau
Truy vấn con là một câu lệnh SELECT được lồng vào bên trong một câu lệnh SELECT,
INSERT, UPDATE, DELETE hoặc bên trong một truy vấn con khác. Loại truy vấn này được sử
dụng để biểu diễn cho những truy vấn trong đó điều kiện truy vấn dữ liệu cần phải sử dụng đến
kết quả của một truy vấn khác.
+ Tìm tên các công ty đã cung cấp mặt hàng H2
SELECT TenCongTy
FROM CongTy, CungCap
WHERE (CongTy.MaCongTy = CungCap.MaCongTy)

-- 69 of 96 --

70
AND (MaHang = 'H2')
Hoặc có thể viết như sau:
SELECT TenCongTy
FROM CongTy
WHERE MaCongTy IN (SELECT MaCongTy
FROM CungCap
WHERE MaHang = 'H2')
Ví du: Câu lệnh sau liệt kê tên các công ty chưa từng cung cấp mặt hàng nào
SELECT TenCongTy
FROM CongTy
WHERE MaCongTy NOT IN (SELECT MaCongTy
FROM CungCap)
Hoặc có thể viết như sau:
SELECT *
FROM CongTy
WHERE MaCongTy <> ALL (SELECT MaCongTy FROM CungCap)
+ Tìm những công ty cung cấp ít nhất một mặt hàng màu đỏ
SELECT TenCongTy
FROM CongTy
WHERE MaCongTy IN (SELECT MaCongTy
FROM CungCap
WHERE MaHang IN (SELECT MaHang
FROM HangHoa
WHERE màu = “ đỏ”))
+ Câu lệnh sau liệt kê tên các công ty chưa từng cấp mặt hàng có mã là H1.
SELECT TenCongTy

-- 70 of 96 --

71
FROM CongTy
WHERE EXISTS (SELECT MaCongTy
FROM CungCap CC
WHERE CC.MaCongTy=CongTy.MaCongTy
AND MaHang <> 'H1')
6.3.3 Lệnh nhập dữ liệu - INSERT
Lệnh INSERT INTO cho phép thêm mới một hoặc nhiều dòng dữ liệu vào bảng.
a) Thêm mới một dòng dữ liệu vào bảng
Lệnh INSERT INTO cho phép thêm mới một dòng dữ liệu vào bảng, có cú pháp sau:
INSERT INTO <tên_bảng>[(<danh_ sách_cột>)]
VALUES (<danh_sách_các_ giá_ trị>)
Giải thích:
• Tên_bảng : tên bảng được thêm mới dòng dữ liệu.
• Danh_sách_cột : danh sách tên các cột có trong bảng. Bạn có thể không cần chỉ định ra tên của
các cột, tuy nhiên khi đó danh sách các giá trị mà bạn đưa vào phải theo đúng thứ tự vật lý của các
cột bên trong bảng khi tạo cấu trúc bảng trước đó.
Ví dụ: Để thêm một vật tư mới vào bảng Hang, ta sử dụng lệnh INSERT INTO như sau :
USE QL_BanHang
Go
INSERT INTO Hang(MaH,TenH,DVT,SoLuong)
VALUES('H01','Máy tính laptop Lenovo y450 ','Bộ',20)
Hoặc bạn cũng có thể thực hiện nhanh lệnh như sau :
USE QLBH
Go
INSERT INTO Hang
VALUES('H02','Máy in cannon','Bộ',20)
Nhận xét: Lệnh thứ hai chỉ đúng khi thứ tự của các cột trong bảng Hang phài là: MaH,
TenH,DVT,Soluong

-- 71 of 96 --

72
b) Thêm mới nhiều dòng dữ liệu vào bảng
Một cách sử dụng khác của câu lệnh INSERT được sử dụng để bổ sung nhiều dòng dữ liệu
vào một bảng, các dòng dữ liệu này được lấy từ một bảng khác trong CSDL bằng câu lệnh
SELECT.
Cú pháp của câu lệnh có dạng như sau:
INSERT INTO <tên_bảng>[(<danh_ sách_tên_cột>)]
<Câu_lệnh_SELECT>
Giải thích:
• Tên_bảng : tên bảng được thêm mới dòng dữ liệu.
• Câu_lệnh_SELECT:Dùng để xác định tập các bản ghi dữ liệu
Ví dụ: Giả sử ta có bảng HangLuu để lưu các mặt hàng có số lượng =0
INSERT INTO HangLuu
SELECT MaH,TenH,DVT,SoLuong
FROM Hang
WHERE SoLuong=0
Ghi chú: Kết quả của câu lệnh SELECT phải có số cột bằng với số cột được chỉ định trong bảng
đích và phải tương thích về cả kiểu dữ liệu.
6.3.4 Lệnh cập nhật dữ liệu - UPDATE
Câu lệnh UPDATE trong SQL được sử dụng để cập nhật dữ liệu đã có trong bảng. Câu
lệnh này có cú pháp như sau:
UPDATE <tên_bảng>
SET <tên_cột>=<giá_trị_mới> [, ….n]
[WHERE <điều_kiện>]
Sau UPDATE là tên của bảng cần cập nhật dữ liệu. Một câu lệnh UPDATE có thể cập nhật
dữ liệu cho nhiều cột bằng cách chỉ định danh sách tên cột và biểu thức tương ứng sau từ khoá
SET. Mệnh đề WHERE trong câu lệnh UPDATE thường được sử dụng đề chỉ định các dòng dữ
liệu chịu tác động của câu lệnh (nêu không chỉ định, phạm vi tác động của câu lệnh là toàn bộ các
dòng trong bảng)
Ví dụ: Cập nhật lại địa chỉ của khách hàng có mã khách là ‘K01’

-- 72 of 96 --

73
UPDATE Hang
SET DiaChi = 'Thái nguyên'
WHERE MaK ='K01'
6.3.5 Lệnh xóa dữ liệu - DELETE
Để xoá dữ liệu trong một bảng, ta sử dụng câu lệnh DELETE . Cú pháp của câu lệnh như
sau:
DELETE FROM <tên_bảng>
[WHERE <điều_kiện>]
Trong đó, tên của bảng có dữ liệu cần xoá được chỉ định sau từ khóa DELETE FROM.
Mệnh đề WHERE trong câu lệnh được sử dụng để chỉ định điều kiện đối với các dòng dữ liệu cần
xoá. Nếu câu lệnh DELETE không có mệnh đề WHERE thì toàn bộ các dòng dữ liệu trong bảng
đều bị xoá.
Ví dụ: Câu lệnh sau sẽ xoá khỏi bảng Khach những khách hàng có địa chỉ ở ‘Hà nội’
DELETE FROM Khach
WHERE DiaChi = 'Hà nội'
Ví dụ: Xoá khỏi bảng Khach danh sách các khách hàng đã mua hàng trong ngày 2/9/2010.
DELETE FROM Khach
WHERE MaK In (SELECT DISTINCT MaK
FROM HoaDon
WHERE SoHD='2/9/2010')
+ Xoá khỏi bảng Hang những khách hàng chưa từng được khách hàng nào mua.
DELETE FROM Hang
WHERE MaH NOT IN (SELECT DISTINCT MaH
FROM ChiTietHoaDon)
+ Xoá tất cả các thông tin trong bảng Hang
DELETE FROM Hang

-- 73 of 96 --

74
BÀI 7: RÀNG BUỘC VÀ TOÀN VẸN DỮ LIỆU
7.1 Ràng buộc (Constraint)
Là các quy tắc được áp dụng trên các cột dữ liệu của một bảng. Chúng được sử dụng để kiểm tra
tính hợp lệ của dữ liệu đầu vào, đảm bảo tính chính xác, độ tin cậy và tính toàn vẹn của dữ liệu
trong database.
Các constraint này có thể áp dụng trên một cột hay một table mà có mức độ ảnh hưởng khác
nhau. Nếu chỉ áp dụng trên một cột thì cột đó bắt buộc phải đảm bảo thoả mãn các điều kiện
được đinh nghĩa trong constraint, trong khi áp dụng ở mức table thì tất cả các cột phải thoả mãn.
7.2 Các loại ràng buộc phổ biến
Dưới đây là một số các ràng buộc phổ biến nhất được sử dụng trong SQL.
Ràng buộc Ý nghĩa
NOT NULL Đảm bảo giá trị của cột không được nhận giá trị NULL.
DEFAULT Cung cấp một giá trị mặc định khi dữ liệu của một cột NULL.
UNIQUE
Đảm bảo rằng dữ liệu của cột là duy nhất, tất cả các giá trị trong một
cột là khác nhau không trùng lặp.
PRIMARY
Key
Dùng để thiết lập khóa chính trên bảng, giá trị của cột làm khóa
chính phải là duy nhất, không được trùng lặp. Việc khai báo ràng
buộc khóa chính yêu cầu các cột phải NOT NULL.

-- 74 of 96 --

75
FOREIGN
Key
Dùng để thiết lập khóa ngoại trên bảng, tham chiếu đến bảng khác
thông qua giá trị của cột được liên kết. Giá trị của cột được liên kết
phải là duy nhất trong bảng kia.
CHECK Đảm bảo tất cả các giá trị trong một cột thỏa mãn một số điều kiện.
INDEX Dùng để tạo và lấy dữ liệu từ cơ sở dữ liệu một cách nhanh chóng.
Các ràng buộc có thể được chỉ định khi bạn tạo bảng với câu lệnh CREATE TABLE hoặc sau khi
tạo bảng với câu lệnh ALTER TABLE.
7.2.1 Not Null
Nếu chúng ta chỉ định một trường của một table phải Not Null. Thì dữ liệu của sẽ đảm bảo không
bao giờ trả về null khi chúng ta truy vấn. Hơn nữa, bạn sẽ không được phép để trống giá trị của
trường này khi thêm hay cập nhật dữ liệu.
Ví dụ, mã SQL bên dưới sẽ tạo một bảng Student với trường ID và NAME Not Null.
CREATE TABLE Student
(
ID int(6) NOT NULL,
NAME varchar(10) NOT NULL,
ADDRESS varchar(20)
);
7.2.2 UNIQUE
UNIQUE là ràng buộc trên giá trị duy nhất trên các cột, có nghĩa là các dòng dữ liệu không được
có giá trị trùng nhau ở những cột đó đó. Ràng buộc này giống như khóa chính vậy, vì bản chất nó
cũng là một khóa.
Ví dụ trong bảng SINHVIEN sẽ có MASINHVIEN là khóa chính, và cột CMND sẽ là UNIQUE.
Thực ra bạn cũng có thể lấy CMND là khoa chính nhưng như vậy sẽ không hay lắm.
Cách này bạn sẽ đặt từ khóa UNIQUE ở cuối column muốn nó có giá trị không trùng lặp.
CREATE TABLE hr.persons(

-- 75 of 96 --

76
person_id INT IDENTITY PRIMARY KEY,
first_name VARCHAR(255) NOT NULL,
last_name VARCHAR(255) NOT NULL,
email VARCHAR(255) UNIQUE
);
Trường hợp này bạn đặt UNIQUE (column_list) ở cuối lệnh Create Table, nếu có nhiều cột thì
cách nhau bởi dấu phẩy.
CREATE TABLE hr.persons(
person_id INT IDENTITY PRIMARY KEY,
first_name VARCHAR(255) NOT NULL,
last_name VARCHAR(255) NOT NULL,
email VARCHAR(255),
UNIQUE(email)
);
7.2.3 PRIMARY KEY
Primary key được dùng để đinh nghĩa các khoá chính trong một bảng. Khóa chính là một trường
hoặc kết hợp nhiều trường và được xác định là một bản ghi duy nhất. Không trường nào trong
khóa chính được chứa giá trị NULL. Một bảng chỉ có duy nhất một khóa chính. Khóa chính có thể
được định nghĩa bằng lệnh CREATE TABLE hoặc lệnh ALTER TABLE.
CREATE TABLE Student
(
ID int(6) NOT NULL UNIQUE,
NAME varchar(10),
ADDRESS varchar(20),
PRIMARY KEY(ID)
);
7.2.4 FOREIGN KEY
Dùng để thiết lập một khoá ngoại cho một bảng, những giá trị này phải đảm bảo tham chiếu đến
một khoá chính trong một bảng khác.
CREATE TABLE Orders
(

-- 76 of 96 --

77
O_ID int NOT NULL,
ORDER_NO int NOT NULL,
C_ID int,
PRIMARY KEY (O_ID),
FOREIGN KEY (C_ID) REFERENCES Customers(C_ID)
)
7.2.5 CHECK
Sử dụng Check Constraint chúng ta có thể chỉ định một điều kiện cho một trường cụ thể.
Ví dụ tạo một constraint cho trường AGE bắt buộc Not Null và phải có giá trị trên 18
CREATE TABLE Student
(
ID int(6) NOT NULL,
NAME varchar(10) NOT NULL,
AGE int NOT NULL CHECK (AGE >= 18)
);
7.2.6 DEFAULT
Constraint này được sử dụng để cung cấp giá trị mặc định cho một trường dữ liệu kho nó không
được cung cấp tại thời điểm thêm hay cập nhật.
Ví dụ tạo constraint đảm bảo giá trị của AGE sẽ luôn là 18 khi nó không được cung cấp.
CREATE TABLE Student
(
ID int(6) NOT NULL,
NAME varchar(10) NOT NULL,
AGE int DEFAULT 18
);
7.2.7 Xóa bỏ ràng buộc (Drop Constraint)
Bất kỳ ràng buộc nào đã định nghĩa đều có thể bị xóa bỏ bằng cách sử dụng lệnh ALTER TABLE
với tùy chọn DROP CONSTRAINT.
Ví dụ, để xoá constraint khóa chính trong bảng EMPLOYEES, bạn có thể sử dụng lệnh sau đây.

-- 77 of 96 --

78
ALTER TABLE EMPLOYEES DROP CONSTRAINT EMPLOYEES_PK;
Một số cơ sở dữ liệu có thể cung cấp các phím tắt để xoá các ràng buộc nhất một cách ngắn gọn
hơn. Ví dụ, để loại bỏ ràng buộc khóa chính cho một bảng trong Oracle, bạn có thể sử dụng lệnh
sau đây.
ALTER TABLE EMPLOYEES DROP PRIMARY KEY;
Ngoài ra có một số cơ sở dữ liệu cho phép vô hiệu hoá một constraint thay vì xoá chúng vĩnh viễn.
Sẽ rất thích hợp khi bạn chỉ muốn ngắt nó đi tạm thời và sau đó lại kích hoạt nó hoạt động trở lại.
7.3 Trigger
Trigger là một loại stored procedure đặc biệt được thực thi (execute) một cách tự động khi có một
sự kiện thay đổi dữ liệu (data modification) xảy ra như Update, Insert hoặc Delete. Trigger được
dùng để đảm bảo tính toàn vẹn dữ liệu (Data Integrity) hoặc thực hiện các quy tắc nghiệp vụ
(business rules) nào đó.
7.3.1 Khi nào cần sử dụng Trigger:
Ta chỉ sử dụng trigger khi mà các biện pháp bảo đảm data intergrity khác như Constraints không
thể thỏa mãn yêu cầu của ứng dụng. Nên nhớ Constraint thuộc loại Declarative Data Integrity cho
nên sẽ kiểm tra dữ liệu trước khi cho phép nhập vào bảng trong khi Trigger thuộc loại Procedural
Data Integrity nên việc insert, update, delete đã xảy ra rồi mới kích hoạt trigger. Chính vì vậy mà
ta cần cân nhắc trước khi quyết định dùng loại nào trong việc đảm bảo Data Integrity.
Khi một database được denormalized (ngược lại quá trình normalization, là một quá trình thiết kế
database schema sao cho database chứa data không thừa không thiếu) sẽ có một số data thừa
(redundant ) được chứa trong nhiều tables. Nghĩa là sẽ có một số data được chứa cùng một lúc ở
hai hay nhiều nơi khác nhau. Khi đó để đảm bảo tính chính xác thì khi data được update ở một
table này thì cũng phải được update một cách tự động ở các table còn lại bằng cách dùng Trigger.
Ví dụ: ta có table Item trong đó có field Barcode dùng để xác định một mặt hàng nào đó. Item
table có vai trò như một cuốn catalog chứa những thông tin cần thiết mô tả từng mặt hàng. Ta có
một table khác là Stock dùng để phản ánh món hàng có thực trong kho như được nhập về này nào
được cung cấp bởi đại lý nào, số lượng bao nhiêu (tức là những thông tin về món hàng mà không
thể chứa trong Item table được) table này cũng có field Barcode để xác định món hàng trong kho.
Như vậy thông tin về Barcode được chứa ở hai nơi khác nhau do đó ta cần dùng trigger để đảm
bảo là Barcode ở hai nơi luôn được synchonize (đồng bộ).
Ðôi khi ta có nhu cầu thay đổi dây chuyền (cascade) ta có thể dùng Trigger để bảo đảm chuyện
đó. Nghĩa là khi có sự thay đổi nào đó ở table này thì một số table khác cũng được thay đổi theo
để đảm bảo tính chính xác. Ví dụ như khi một món hàng được bán đi thì số lượng hàng trong table
Item giảm đi một món đồng thời tổng số hàng trong kho (Stock table) cũng phải giảm theo một
cách tự động. Như vậy ta có thể tạo một trigger trên Item table để mỗi khi một món được bán đi
thì trigger sẽ được kích hoạt và giảm tổng số hàng trong Stock table.
7.3.2 Ðặc điểm của Trigger:

-- 78 of 96 --

79
Một trigger có thể làm nhiều công việc (actions) khác nhau và có thể được kích hoạt bởi nhiều hơn
một event. Ví dụ ta có thể viết một trigger được kích hoạt bởi bất kỳ event nào như Update, Insert
hay Delete và bên trong trigger ta sẽ viết code để giải quyết cho từng trường hợp.
Trigger không thể được tạo ra trên temporary hay system table.
Trigger chỉ có thể được kích hoạt một cách tự động bởi một trong các event Insert, Update, Delete
mà không thể chạy manually được.
Có thể áp dụng trigger cho View.
Khi một trigger được kích hoạt thì data mới vừa được insert hay mới vừa được thay đổi sẽ được
chứa trong Inserted table còn data mới vừa được delete được chứa trong Deleted table. Ðây là 2
table tạm chỉ chứa trên memory và chỉ có giá trị bên trong trigger mà thôi (nghĩa là chỉ nhìn thấy
và được query trong trigger mà thôi). Ta có thể dùng thông tin trong 2 table này để so sánh data
cũ và mới hoặc kiểm tra xem data mới vừa thay đổi có hợp lệ trước khi commit hay roll back.
(Xem thêm ví dụ bên dưới)
Có 2 loại triggers (class) : INSTEAD OF và AFTER. Loại INSTEAD OF sẽ bỏ qua (bybass) action
đã kích hoạt trigger mà thay vào đó sẽ thực hiện các dòng lệnh SQL bên trong Trigger. Ví dụ ta
có một Update trigger trên một table với câu INSTEAD OF thì khi table được update thay vì update
SQL Server sẽ thực hiện các lệnh đã được viết sẵn bên trong trigger. Ngược lại loại AFTER (loại
default tương đương với keyword FOR) sẽ thực hiện các câu lệnh bên trong trigger sau khi các
action tạo nên trigger đã xảy ra rồi.
7.3.3 Cách tạo một Trigger
Cú pháp căn bản để tạo ra một trigger có dạng như sau:
CREATE TRIGGER tên_trigger
ON tên_table hoặc tên_view
FOR trigger_class and trigger_type(s)
AS các câu lệnh Transact-SQL
Ví dụ:
Ta có table Orders trong PracticeDB. Ðể audit các hoạt động diễn ra trên table này ta tạo ra một
audit table với tên Aud_Orders với các column giống y hệt với Orders table. Ngoài ra ta thêm vào
2 columns :
Audit_Type : với các giá trị có thể là ‘I’,’U’,’D’ để ghi nhận record được Insert, Update hay
Delete
Date_Time_Stamp : Data Type thuộc loại DateTime dùng để ghi nhận thời điểm xảy ra sự thay
đổi, có vai trò như một con dấu.
(Nếu trong môi trường nhiều user thì ta thêm một column UserID để ghi nhận user nào thay đổi).

-- 79 of 96 --

80
Sau đó ta sẽ tạo ra 3 trigger dùng cho việc audit như sau:
--Trigger Insert
CREATE TRIGGER [AuditInsertOrders]
ON [dbo].[Orders]
FOR Insert
AS
insert into aud_orders select *,'I',getdate() From inserted
--Trigger Update
CREATE TRIGGER [AuditUpdateOrders]
ON [dbo].[Orders]
for UPDATE
AS
insert into aud_orders select *,'U',Getdate() from deleted
--Trigger Delete
CREATE TRIGGER [AuditDeleteOrders]
ON [dbo].[Orders]
FOR DELETE
AS
insert into aud_orders select *,'D',getdate() From deleted
Ðể tạo ra hay xem một trigger bằng Enterprise Manager bạn làm như sau: Right-Click lên table
mà bạn muốn tạo trigger->All Tasks-> Manage Triggers.
7.4 Giao dịch SQL
Một khái niệm quan trọng là khái niệm giao dịch (Transaction). Các tính chất một giao dịch phải
có để đảm bảo một HQTCSDL, được xây dựng trên HCSDL tương ứng, trong suốt quá trình hoạt

-- 80 of 96 --

81
động sẽ luôn cho một CSDL tin cậy (dữ liệu luôn nhất quán). Quản trị giao dịch nhằm đảm bảo
mọi giao dịch trong hệ thống có các tính chất mà một giao dịch phải có. Một điều cần chú ý là
trong các tính chất của một giao dịch, tính chất nhất quán trước hết phải được đảm bảo bởi người
lập trình- người viết ra giao dịch.
7.4.1 Giao dịch và các tính chất của giao dịch
Một giao dịch (transaction) là một hoặc một chuỗi nhiều câu lệnh SQL được kết hợp lại với nhau
thành một khối công việc. Các câu lệnh SQL xuất hiện trong giao dịch thường có mối quan hệ
tương đối mật thiết với nhau và thực hiện các thao tác độc lập. Việc kết hợp các câu lệnh lại với
nhau trong một giao dịch nhằm đảm bảo tính toàn vẹn dữ liệu và khả năng phục hồi dữ liệu. Trong
một giao dịch, các câu lệnh có thể độc lập với nhau nhưng tất cả các câu lệnh trong một giao dịch
đòi hỏi hoặc phải thực thi trọn vẹn hoặc không một câu lệnh nào được thực thi.
Các cơ sở dữ liệu sử dụng nhật ký giao dịch (transaction log) để ghi lại các thay đổi mà giao dịch
tạo ra trên cơ sở dữ liệu và thông qua đó có thể phục hồi dữ liệu trong trường hợp gặp lỗi hay hệ
thống có sự cố.
Một giao dịch đòi hỏi phải có được bồn tính chất sau đây:
Tính nguyên tử (Atomicity): Mọi thay đổi về mặt dữ liệu hoặc phải được thực hiện trọn vẹn khi
giao dịch thực hiện thành công hoặc không có bất kỳ sự thay đổi nào về dữ liệu xảy ra nếu giao
dịch không thực hiện được trọn vẹn. Nói cách khác, tác dụng của các câu lệnh trong một giao dịch
phải như là một câu lệnh đơn.
Tính nhất quán (Consistency):Tính nhất quan đòi hỏi sau khi giao dịch kết thúc, cho dù là thành
công hay bị lỗi, tất cả dữ liệu phải ở trạng thái nhất quán (tức là sự toàn vẹn dữ liệu phải luôn được
bảo toàn).
Tính độc lập (Isolation):Tính độc lập của giao dịch có nghĩa là tác dụng của mỗi một giao dịch
phải giống như khi chỉ mình nó được thực hiện trên chính hệ thống đó. Nói cách khác, một giao
dịch khi được thực thi đồng thời với những giao dịch khác trên cùng hệ thống không chịu bất kỳ
sự ảnh hưởng nào của các giao dịch đó.
Tính bền vững (Durability):Sau khi một giao dịch đã thực hiện thành công, mọi tác dụng mà nó
đã tạo ra phải tồn tại bền vững trong cơ sở dữ liệu, chodù là hệ thống có bị lỗi đi chăng nữa.
7.4.2 Mô hình giao dịch trong SQL
Giao dịch SQL được định nghĩa dựa trên các câu lệnh xử lý giao dịch sau đây:
BEGIN TRANSACTION
: Bắt đầu một giao dịch
SAVE TRANSACTION
: Đánh dấu một vị trí trong giao dịch (gọi là điểm đánh dấu).

-- 81 of 96 --

82
ROLLBACK TRANSACTION
: Quay lui trở lại đầu giao dịch hoặc một điểm đánh dấu trước đó trong giao dịch.
COMMIT TRANSACTION
: Đánh dấu điểm kết thúc một giao dịch. Khi câu lệnh này thực thi cũng có nghĩa là giao dịch đã
thực hiện thành công.
ROLLBACK [WORK]
: Quay lui trở lại đầu giao dịch.
COMMIT [WORK]
: Đánh dấu kết thúc giao dịch.
Một giao dịch trong SQL được bắt đấu bởi câu lệnh
BEGIN TRANSACTION
. Câu lệnh này đánh dấu điểm bắt đầu của một giao dịch và có cú pháp như sau:
BEGIN TRANSACTION [tên_giao_tác]
Một giao dịch sẽ kết thúc trong các trường hợp sau
Câu lệnh
COMMIT TRANSACTION
(hoặc
COMMIT WORK
) được thực thi. Câu lệnh này báo hiệu sự kết thúc thành công của một giao dịch. Sau câu lệnh này,
một giao dịch mới sẽ được bắt đầu.
Khi câu lệnh
ROLLBACK TRANSACTION
(hoặc
ROLLBACK WORK
) được thực thi để huỷ bỏ một giao dịch và đưa cơ sở dữ liệu về trạng thái như trước khi giao dịch
bắt đầu. Một giao dịch mới sẽ bắt đầu sau khi câu lệnh
ROLLBACK
được thực thi.

-- 82 of 96 --

83
Một giao dịch cũng sẽ kết thúc nếu trong quá trình thực hiện gặp lỗi (chẩng hạn hệ thống gặp lỗi,
kết nối mạng bị “đứt”,...). Trong trường hợp này, hệ thống sẽ tự động phục hồi lại trạng thái cơ sở
dữ liệu như trước khi giao dịch bắt đầu (tương tự như khi câu lệnh
ROLLBACK
được thực thi để huỷ bỏ một giao dịch). Tuy nhiên, trong trường hợp này sẽ không có giao dịch
mới được bắt đầu.
Giao dịch dưới đây kết thúc do lệnh
ROLLBACK TRANSACTION
và mọi thay đổi vể mặt dữ liệu mà giao dịch đã thực hiện (
UPDATE
) đều không có tác dụng.
BEGIN TRANSACTION giaotac1
UPDATE monhoc SET sodvht=4 WHERE sodvht=3
UPDATE diemthi SET diemlan2=0 WHERE diemlan2 IS NULL
ROLLBACK TRANSACTION giaotac1
còn giao dịch dưới đây kết thúc bởi lệnh
COMMIT
và thực hiện thành công việc cập nhật dữ liệu trên các bảng MONHOC và DIEMTHI.
BEGIN TRANSACTION giaotac2
UPDATE monhoc SET sodvht=4 WHERE sodvht=3
UPDATE diemthi SET diemlan2=0 WHERE diemlan2 IS NULL
COMMIT TRANSACTION giaotac2
Câu lệnh:
SAVE TRANSACTION tên_điểm_dánh_dấu
được sử dụng để đánh dấu một vị trí trong giao dịch. Khi câu lệnh này được thực thi, trạng thái
của cơ sở dữ liệu tại thời điểm đó sẽ được ghi lại trong nhật ký giao dịch.

-- 83 of 96 --

84
Trong quá trình thực thi giao dịch có thể quay trở lại một điểm đánh dấu bằng cách sử dụng câu
lệnh:
ROLLBACK TRANSACTION tên_điểm_đánh_dấu
Trong trường hợp này, những thay đổi về mặt dữ liệu mà giao dịch đã thực hiện từ điểm đánh dấu
đến trước khi câu lệnh
ROLLBACK
được triệu gọi sẽ bị huỷ bỏ. Giao dịch sẽ được tiếp tục với trạng thái cơ sở dữ liệu có được tại điểm
đánh dấu . Hình dưới mô tả cho ta thấy hoạt động của một giao dịch có sử dụng các điểm đánh
dấu:

-- 84 of 96 --

85
Hoạt động của 1 giao dịch
Sau khi câu lệnh
ROLLBACK TRANSACTION
được sử dụng để quay lui lại một điểm đánh dấu trong giao dịch, giao dịch vẫn được tiếp tục với
các câu lệnh sau đó. Nhưng nếu câu lệnh này được sử dụng để quay lui lại đầu giao dịch (tức là
huỷ bỏ giao dịch), giao dịch sẽ kết thúc và do đó câu lệnh
COMMIT TRANSACTION
trong trường hợp này sẽ gặp lỗi.
Câu lệnh

-- 85 of 96 --

86
COMMIT TRANSACTION
trong giao dịch dưới đây kết thúc thành công một giao dịch
BEGIN TRANSACTION giaotac3
UPDATE diemthi SET diemlan2=0 WHERE diemlan2 IS NULL
SAVE TRANSACTION a
UPDATE monhoc SET sodvht=4 WHERE sodvht=3
ROLLBACK TRANSACTION a
UPDATE monhoc SET sodvht=2 WHERE sodvht=3
COMMIT TRANSACTION giaotac3
và trong ví dụ dưới đây, câu lệnh
COMMIT TRANSACTION
gặp lỗi:
BEGIN TRANSACTION giaotac4
UPDATE diemthi SET diemlan2=0 WHERE diemlan2 IS NULL
SAVE TRANSACTION a
UPDATE monhoc SET sodvht=4 WHERE sodvht=3
ROLLBACK TRANSACTION giaotac4
UPDATE monhoc SET sodvht=2 WHERE sodvht=3
COMMIT TRANSACTION giaotac4
7.4.3 Giao dịch lồng nhau
Các giao dịch trong SQL có thể được lồng vào nhau theo từng cấp. Điều này thường gặp đối với
các giao dịch trong các thủ tục lưu trữ được gọi hoặc từ một tiến trình trong một giao dịch khác.
Ví dụ dưới đây minh hoạ cho ta trường hợp các giao dịch lồng nhau.
Ta định nghĩa bảng T như sau:
CREATE TABLE T

-- 86 of 96 --

87
(
A INT PRIMARY KEY,
B INT
)
và thủ tục sp_TransEx:
CREATE PROC sp_TranEx(@a INT,@b INT)
AS
BEGIN
END
BEGIN
TRANSACTION
T1
IF NOT EXISTS (SELECT * FROM T WHERE A=@A )
INSERT INTO T VALUES(@A,@B)>
IF NOT EXISTS (SELECT * FROM T WHERE A=@A+1)
INSERT INTO T VALUES(@A+1,@B+1)
COMMIT TRANSACTION T1
Lời gọi đến thủ tục
sp_TransEx
được thực hiện trong một giao dịch khác như sau:
BEGIN TRANSACTION T3
Trong giao dịch trên, câu lệnh
ROLLBACK TRANSACTION T3
huỷ bỏ giao dịch và do đó tác dụng của lời gọi thủ tục trong giao dịch không còn tác dụng, tức là
không có dòng dữ liệu nào mới được bổ sung vào bảng T (cho dù giao dịch T1 trong thủ
tục sp_tranex đã thực hiện thành công với lệnh

-- 87 of 96 --

88
COMMIT TRANSACTION T1
).
Ta xét tiếp một trường hợp của một giao dịch khác trong đó có lời gọi đến thủ tục sp_tranex như
sau :
BEGIN TRANSACTION EXECUTE sp_tranex 20,40
SAVE TRANSACTION a
EXECUTE sp_tranex 30,60
ROLLBACK TRANSACTION a
EXECUTE sp_tranex 40,80
COMMIT TRANSACTION
sau khi giao dịch trên thực hiện xong, dữ liệu trong bảng T sẽ là:
A B
20 40
21 41
40 80
41 81
Như vậy, tác dụng của lời gọi thủ tục sp_tranex 30,60 trong giao dịch đã bị huỷ bỏ bởi câu lệnh
ROLLBACK TRANSACTION
trong giao dịch.
Như đã thấy trong ví dụ trên, khi các giao dịch SQL được lồng vào nhau, giao dịch ngoài cùng
nhất là giao dịch có vai trò quyết định. Nếu giao dịch ngoài cùng nhất được uỷ thác (commit) thì
các giao dịch được lồng bên trong cũng đồng thời uỷ thác.
Và nếu giao dịch ngoài cùng nhất thực hiện lệnh ROLLBACK thì những giao dịch lồng bên trong
cũng chịu tác động của câu lệnh này (cho dù những giao dịch lồng bên trong đã thực hiện lệnh
COMMIT TRANSACTION
).

-- 88 of 96 --

89
BÀI 8: AN TOÀN DỮ LIỆU
8.1 An toàn dữ liệu
Thuât ngữ “an toàn” để nói đến sự bảo vệ dữ liệu trong cơ sở dữ liệu chống lại sự truy nhập, sửa
đổi hay phá hủy bất hợp pháp.
Người sử dụng có thể được cấp một số quyền như sau:
Quyền truy nhập:
Quyền đọc dữ liệu;
Quyền cập nhật dữ liệu;
Quyền bổ sung dữ liệu;
Quyền xóa dữ liệu.
Quyền sửa đổi sơ đồ CSDL:
Quyền tạo thêm quan hệ mới;
Quyền thay đổi: thêm bớt thuộc tính;
Quyền loại bỏ quan hệ.
8.2 Khung nhìn VIEW trong SQL
Trong SQL, một khung nhìn VIEW là một bảng ảo trong cơ sở dữ liệu có nội dung được định
nghĩa thông qua một câu lệnh SQL nào đó. Một VIEW bao gồm các hàng và cột giống như một
bảng thực. Các trường trong một khung nhìn là các trường từ một hoặc nhiều bảng thực trong
Database.
Điểm khác biệt giữa khung nhìn VIEW và bảng là VIEW không được xem là một cấu trúc lưu trữ
dữ liệu tồn tại trong cơ sở dữ liệu. Thực chất dữ liệu quan sát được trong VIEW được lấy từ các
bảng thông qua câu lệnh truy vấn dữ liệu và được sử dụng để hạn chế truy cập cơ sở dữ liệu hoặc
để ẩn dữ liệu phức tạp.
8.2.1 Tạo VIEW trong SQL
VIEW được tạo ra bởi câu lệnh CREATE VIEW. Các VIEW có thể được tạo từ một bảng đơn,
nhiều bảng hoặc từ VIEW khác.
Cú pháp cơ bản của lệnh CREATE VIEW trong SQL như sau:
CREATE VIEW ten_view AS
SELECT cot1, cot2.....
FROM ten_bang
WHERE [dieu_kien];

-- 89 of 96 --

90
Bạn có thể thêm nhiều bảng trong câu lệnh SELECT tương tự như cách sử dụng chúng trong một
truy vấn SQL SELECT bình thường.
8.2.2 Ví dụ về VIEW trong SQL
Giả sử bảng NHANVIEN có các bản ghi như sau:
+----+----------+-----+-----------+----------+
| ID | TEN |TUOI | DIACHI | LUONG |
+----+----------+-----+-----------+----------+
| 1 | Thanh | 32 | Haiphong | 2000.00 |
| 2 | Loan | 25 | Hanoi | 1500.00 |
| 3 | Nga | 23 | Hanam | 2000.00 |
| 4 | Manh | 25 | Hue | 6500.00 |
| 5 | Huy | 27 | Hatinh | 8500.00 |
| 6 | Cao | 22 | HCM | 4500.00 |
| 7 | Lam | 24 | Hanoi | 10000.00 |
+----+----------+-----+-----------+----------+
Sau đây là một ví dụ để tạo một VIEW từ bảng NHANVIEN. VIEW này được sử dụng để lấy tên
và tuổi từ bảng NHANVIEN.
SQL > CREATE VIEW NHANVIEN_VIEW AS
SELECT ten, tuoi
FROM NHANVIEN;
Bây giờ, bạn có thể truy vấn NHANVIEN_VIEW theo cách tương tự như bạn truy vấn bảng thực
tế, ví dụ:
SQL > SELECT * FROM NHANVIEN_VIEW;
Lệnh trên trả về kết quả:
+----------+-----+
| ten | tuoi|
+----------+-----+
| Thanh | 32 |
| Loan | 25 |
| Nga | 23 |

-- 90 of 96 --

91
| Manh | 25 |
| Huy | 27 |
| Cao | 22 |
| Lam | 24 |
+----------+-----+
8.2.3 Tùy chọn WITH CHECK OPTION trong SQL
WITH CHECK OPTION là một tùy chọn của lệnh CREATE VIEW. Mục đích của WITH CHECK
OPTION là bảo đảm rằng tất cả UPDATE và INSERT thỏa mãn các điều kiện trong định nghĩa
VIEW.
Nếu chúng không thỏa mãn các điều kiện, UPDATE và INSERT sẽ trả về một lỗi.
Ví dụ sau tạo ra view NHANVIEN_VIEW với tùy chọn WITH CHECK OPTION.
CREATE VIEW NHANVIEN_VIEW AS
SELECT ten, tuoi
FROM NHANVIEN
WHERE tuoi IS NOT NULL
WITH CHECK OPTION;
Trong trường hợp này, nếu bạn cố gắng UPDATE hoặc INSERT NHANVIEN_VIEW với giá
trị tuoi = null thì sẽ xảy ra lỗi, còn nếu tuoi khác NULL thì UPDATE hoặc INSERT sẽ thành công.
8.2.4 UPDATE một VIEW trong SQL
Một VIEW có thể được cập nhật dưới các điều kiện cụ thể sau:
Mệnh đề SELECT không được chứa từ khoá DISTINCT.
Mệnh đề SELECT không được chứa các hàm tổng.
Mệnh đề SELECT không được chứa các hàm tập hợp.
Mệnh đề SELECT không được chứa các biểu thức tính toán.
Mệnh đề SELECT không được chứa mệnh đề ORDER BY.
Mệnh đề FROM không được chứa nhiều bảng.
Mệnh đề WHERE không được chứa các truy vấn con.
Truy vấn không chứa GROUP BY hoặc HAVING.
Các cột được ước lượng không thể được update.

-- 91 of 96 --

92
Tất cả các cột NOT NULL từ bảng ban đầu phải được select trong VIEW để truy vấn INSERT
hoạt động.
Vì vậy, nếu một VIEW thỏa mãn tất cả các quy tắc trên thì bạn có thể sử dụng câu lệnh
UPDATE cho VIEW đó. Ví dụ sau cập nhật tuoi cho nhân viên có tên là Thanh.
SQL > UPDATE NHANVIEN_VIEW
SET AGE = 35
WHERE ten = 'Thanh';
Cuối cùng, bảng NHANVIEN ban đầu được update và theo đó VIEW được cập nhật. Bây giờ, thử
truy vấn bảng ban đầu và lệnh SELECT sẽ cho kết quả:
+----+----------+-----+-----------+----------+
| ID | TEN |TUOI | DIACHI | LUONG |
+----+----------+-----+-----------+----------+
| 1 | Thanh | 35 | Haiphong | 2000.00 |
| 2 | Loan | 25 | Hanoi | 1500.00 |
| 3 | Nga | 23 | Hanam | 2000.00 |
| 4 | Manh | 25 | Hue | 6500.00 |
| 5 | Huy | 27 | Hatinh | 8500.00 |
| 6 | Cao | 22 | HCM | 4500.00 |
| 7 | Lam | 24 | Hanoi | 10000.00 |
+----+----------+-----+-----------+----------+
8.2.5 Chèn hàng vào VIEW trong SQL
Các hàng dữ liệu có thể được chèn vào trong một VIEW. Các quy tắc tương tự UPDATE cũng áp
dụng cho lệnh INSERT.
Ở đây không thể chèn hàng vào trong NHANVIEN_VIEW bởi ta không select tất cả các cột NOT
NULL từ bảng ban đầu vào trong VIEW. Chúng ta chèn các hàng vào trong một VIEW theo cách
tương tự khi bạn chèn chúng vào trong một bảng.
8.2.6 Xóa hàng từ VIEW trong SQL
Các hàng dữ liệu có thể bị xóa khỏi một VIEW. Các quy tắc tương tự UPDATE và INSERT cũng
áp dụng cho lệnh DELETE trong SQL.
Ví dụ sau sẽ xóa một hàng có TUOI = 22:
SQL > DELETE FROM NHANVIEN_VIEW
WHERE tuoi = 22;

-- 92 of 96 --

93
Kết quả một hàng trong bảng NHANVIEN ban đầu sẽ bị xóa và kết quả tương tự với chính VIEW
đó. Bây giờ, thử truy vấn bảng ban đầu, và lệnh SELECT sẽ cho kết quả:
+----+----------+-----+-----------+----------+
| ID | TEN |TUOI | DIACHI | LUONG |
+----+----------+-----+-----------+----------+
| 1 | Thanh | 32 | Haiphong | 2000.00 |
| 2 | Loan | 25 | Hanoi | 1500.00 |
| 3 | Nga | 23 | Hanam | 2000.00 |
| 4 | Manh | 25 | Hue | 6500.00 |
| 5 | Huy | 27 | Hatinh | 8500.00 |
| 7 | Lam | 24 | Hanoi | 10000.00 |
+----+----------+-----+-----------+----------+
8.2.7 Xóa VIEW trong SQL
Bạn có thể xóa VIEW nếu nó không còn cần thiết. Cú pháp như sau:
DROP VIEW ten_view;
Ví dụ xóa view NHANVIEN_VIEW từ bảng ban đầu:
DROP VIEW NHANVIEN_VIEW;
8.3 Cấp và thu hồi quyền trong SQL Server
Bạn có thể cấp, trao, phân quyền hoặc thu hồi trên nhiều đối tượng trong cơ sở dữ liệu của SQL
Server. Bài viết này sẽ hướng dẫn cách phân quyền và thu hồi quyền với bảng.
8.3.1 Phân quyền trên bảng
Có thể phân quyền cho người dùng trên bảng với quyền được trao có thể
gồm SELECT, INSERT, UPDATE, DELETE, REFERENCES, ALTER hoặc ALL.
Cú pháp:
GRANT quyen ON doi_tuong TO nguoi_dung;
Quyền:
Quyền được chỉ định cho người dùng. Có thể là:

-- 93 of 96 --

94
Quyền Mô tả
SELECT Khả năng thực hiện lệnh SELECT trên bảng
INSERT Khả năng thực hiện lệnh INSERT trên bảng
UPDATE Khả năng thực hiện lệnh UPDATE trên bảng
DELETE Khả năng thực hiện lệnh DELETE trên bảng
REFERENCES Khả năng tạo ràng buộc tham chiếu tới bảng
ALTER Khả năng thực hiện lệnh ALTER TABLE trên bảng để thay đổi
định nghĩa bảng.
ALL
ALL không trao tất cả quyền trên bảng mà trao các quyền theo
chuẩn ANSI-92, gồm SELECT, INSERT, UPDATE, DELETE và
REFERENCES.
Đối tượng:
Tên của đối tượng cơ sở dữ liệu mà bạn muốn trao quyền. Trong trường hợp trao quyền trên bảng
thì đó là tên bảng.
Người dùng:
Tên người dùng sẽ được trao quyền.
Ví dụ:
Nếu muốn trao quyền SELECT, INSERT, UPDATE và DELETE trên bảng nhanvien cho người
dùng là smithj, chạy lệnh GRANT dưới đây.
GRANT SELECT, INSERT, UPDATE, DELETE ON nhanvien TO smithj;
Có thể dùng từ khóa ALL để cho biết là bạn muốn trao tất cả quyền theo ANSI-92 cho người dùng
smithj.
GRANT ALL ON nhanvien TO smithj;
Nếu chỉ muốn trao quyền SELECT trên bảng nhanvien cho tất cả người dùng, hãy trao cho nhóm
quyền công cộng (PUBLIC).
GRANT SELECT ON nhanvien TO PUBLIC;
8.3.2 Thu hồi quyền trên bảng

-- 94 of 96 --

95
Sau khi trao quyền, có thể bạn muốn thu hồi quyền đã trao bằng lệnh REVOKE, rút về các quyền
SELECT, INSERT, UPDATE, DELETE, REFERENCES, ALTER hoặc ALL.
Cú pháp:
REVOKE quyen ON doi_tuong FROM nguoi_dung;
Quyền:
Quyền sẽ được thu hồi, có thể là:
Quyền Mô tả
SELECT Khả năng thực hiện lệnh SELECT trên bảng
INSERT Khả năng thực hiện lệnh INSERT trên bảng
UPDATE Khả năng thực hiện lệnh UPDATE trên bảng
DELETE Khả năng thực hiện lệnh DELETE trên bảng
REFERENCES Khả năng tạo ràng buộc tham chiếu tới bảng
ALTER Khả năng thực hiện lệnh ALTER TABLE trên bảng để thay đổi
định nghĩa bảng.
ALL
ALL không trao tất cả quyền trên bảng mà trao các quyền theo
chuẩn ANSI-92, gồm SELECT, INSERT, UPDATE, DELETE và
REFERENCES.
Đối tượng:
Tên của đối tượng cơ sở dữ liệu mà bạn muốn thu hồi quyền. Trong trường hợp trao quyền trên
bảng thì đó là tên bảng.
Người dùng:
Tên người dùng sẽ bị thu hồi quyền.
Ví dụ:
Nếu muốn thu hồi quyền DELETE trên bảng nhanvien của người dùng anderson, chạy lệnh
REVOKE dưới đây.
REVOKE DELETE ON nhanvien FROM anderson;
Nếu muốn thu hồi các quyền theo ANSI-92 trên bảng nhanvien cho người dùng là andersonj, dùng
từ khóa ALL, chạy lệnh GRANT dưới đây.

-- 95 of 96 --

96
REVOKE ALL ON nhanvien FROM anderson;
Nếu đã trao quyền SELECT cho nhóm người dùng công cộng (tất cả người dùng) trên bảng
nhanvien và muốn thu hồi quyền này, dùng lệnh REVOKE dưới đây.
REVOKE SELECT ON nhanvien FROM PUBLIC;

-- 96 of 96 --
