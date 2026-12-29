---
tags: [eTNU, 08 - Tập hợp và Đại số mệnh đề [11614]]
---

# BÃI 5. NHá»®NG KHÃI NIá»M CÆ  Báº¢N Cá»¦A LÃ THUYáº¾T Äá» THá»

BÀI 5
NHỮNG KHÁI NIỆM CƠ BẢN CỦA
LÝ THUYẾT ĐỒ THỊ
TOÁN RỜI RẠC 1

-- 1 of 60 --

TÌNH HUỐNG DẪN NHẬP
TOÁN RỜI RẠC 2
Nội dung bài toán như sau: “Thành phố Konigberg được chia thành bốn vùng
bởi các nhánh sông Pregel. Người ta xây 7 cây cầu nối các vùng này với
nhau để làm một công viên như hình vẽ:
Câu hỏi đặt ra là, có thể xuất phát tại một nơi nào đó trong thành phố, đi
qua tất cả các cầu, mỗi cầu đúng một lần rồi lại trở về điểm xuất phát được
không?

-- 2 of 60 --

MỤC TIÊU
TOÁN RỜI RẠC 3
Sau khi học bài này, các bạn có thể:
• Nắm được các định nghĩa và cho được các ví dụ về đồ thị.
• Phân biệt được các loại đồ thị: đồ thị vô hướng, đồ thị có hướng, đơn đồ thị,
đa đồ thị, đồ thị có trọng số.
• Trình bày được một số khái niệm và kể tên được một số thuật ngữ về đồ thị
như: kề, bậc của đỉnh, đường đi, chu trình, liên thông, …
• Biết cách biểu diễn đồ thị trên máy tính.
• Minh họa một số khái niệm, kết quả và ứng dụng của lý thuyết đồ thị qua
việc nghiên cứu một số đồ thị đặc biệt.

-- 3 of 60 --

NỘI DUNG
TOÁN RỜI RẠC 4
• Các định nghĩa và ví dụ về đồ thị
• Một số khái niệm và thuật ngữ
• Biểu diễn đồ thị trên máy tính
• Một số đồ thị đặc biệt

-- 4 of 60 --

1. CÁC ĐỊNH NGHĨA
TOÁN RỜI RẠC 5

-- 5 of 60 --

1. CÁC ĐỊNH NGHĨA
TOÁN RỜI RẠC 6
Định nghĩa: Đồ thị (graph) là một mô hình xây dựng trên một tập hữu hạn các đối
tượng và những mối quan hệ hai ngôi trên chúng.
Một đồ thị G xem như một hệ thống gồm hai tập hợp (hữu hạn) mà ta ký hiệu cho
gọn là G = (V, E),
• Các phần tử của V được gọi là đỉnh (vertex) và
• Các phần tử của E được gọi là cạnh (edge).
• Mỗi cạnh e của đồ thị được xem như
• Hình thành bởi việc liên kết hai đỉnh u và v của đồ thị, và thường viết e = (u, v).
• Các đỉnh u, v được gọi là các đỉnh mút của e và e được gọi là cạnh nối u với v.

-- 6 of 60 --

TOÁN RỜI RẠC 7
Đồ thị vô hướng và đồ thị có hướng: Một đồ thị mà tất cả các cạnh của nó
đều vô hướng được gọi là đồ thị vô hướng, trái lại đồ thị được gọi là có
hướng.
1. CÁC ĐỊNH NGHĨA
1.1. ĐỒ THỊ VÔ HƯỚNG VÀ ĐỒ THỊ CÓ HƯỚNG

-- 7 of 60 --

Đơn đồ thị và đa đồ thị: Một đồ thị không có khuyên và giữa hai đỉnh chỉ có
nhiều nhất là một cạnh nối được gọi là một đơn đồ thị. Các đồ thị có khuyên
hay có nhiều cạnh nối giữa hai đỉnh được gọi chung là các đa đồ thị.
TOÁN RỜI RẠC 8
1. CÁC ĐỊNH NGHĨA
1.2. ĐƠN ĐỒ THỊ VÀ ĐA ĐỒ THỊ

-- 8 of 60 --

TOÁN RỜI RẠC 9
Mạng giao thông: Một mạng giao
thông (đường bộ, đường thủy,
đường sắt, đường không) là
những Ví dụ điển hình về đồ thị,
trong đó mỗi nút giao thông là
một đỉnh, đường nối từ nút này
đến nút kia là một cạnh.
1. CÁC ĐỊNH NGHĨA
1.3. MẠNG GIAO THÔNG

-- 9 of 60 --

TOÁN RỜI RẠC 10
Mạng máy tính: Một mạng máy tính
bao gồm nhiều trung tâm máy tính nối
lại với nhau để trao đổi thông tin và
chia sẻ dữ liệu. Mỗi trung tâm như
một đỉnh, đường nối từ trung tâm này
đến trung tâm kia (gọi là kênh thoại)
là một cạnh.
1. CÁC ĐỊNH NGHĨA
1.4. MẠNG MÁY TÍNH

-- 10 of 60 --

TOÁN RỜI RẠC 11
Đồ thị cạnh tranh: Trong sinh vật, người
ta quan tâm đến mối quan hệ cạnh tranh
về nguồn thức ăn giữa các loài. Mối
quan hệ này có thể mô tả bẳng một đơn
đồ thị vô hướng, trong đó mỗi đỉnh là
một loài vật, hai loài vật nào có cạnh
tranh về nguồn thức ăn được nối với
nhau bằng một cạnh.
1. CÁC ĐỊNH NGHĨA
1.5. ĐỒ THỊ CẠNH TRANH

-- 11 of 60 --

TOÁN RỜI RẠC 12
Đồ thị ảnh hưởng: Đồ thị ảnh hưởng là
một đơn đồ thị có hướng, mô tả mối
quan hệ ảnh hưởng lẫn nhau giữa các
đối tượng. Mỗi đối tượng được mô tả
bằng một đỉnh, đỉnh u được nối một
cạnh có hướng đến đỉnh v nếu u ảnh
hưởng đến v.
1. CÁC ĐỊNH NGHĨA
1.6. ĐỒ THỊ ẢNH HƯỞNG

-- 12 of 60 --

TOÁN RỜI RẠC 13
Sơ đồ chức năng: Là sơ đồ mô tả mối
quan hệ giữa các chức năng của một tổ
chức (nhà nước, tập đoàn, đảng phái, ...)
hoặc của một phần mềm ứng dụng trên
máy tính (soạn thảo văn bản, bảng tính,
chỉnh sửa ảnh, ...). Mỗi chức năng được
biểu diễn như một đỉnh và quan hệ giữa
hai chức năng được biểu diễn như một
cạnh.
1. CÁC ĐỊNH NGHĨA
1.7. SƠ ĐỒ CÁC CHỨC NĂNG

-- 13 of 60 --

TOÁN RỜI RẠC
14
Sơ đồ liên kết: Trên internet, mỗi trang web
cung cấp một số thông tin cho người dùng,
ngoài ra nó còn cho phép kết nối đến một số
trang web nào đó. Trên các trang web hình
thành một mối liên kết, trong đó từ một trang
web, ta có thể đi đến những trang web khác.
Một sơ đồ liên kết giữa các trang web như
vậy có thể biểu diễn bằng một đồ thị có
hướng, trong đó mỗi đỉnh là một trang web,
còn mỗi cạnh hướng từ đỉnh A đến đỉnh B mô
tả từ trang A ta đến được trang B.
1. CÁC ĐỊNH NGHĨA
1.8. SƠ ĐỒ LIÊN KẾT

-- 14 of 60 --

TOÁN RỜI RẠC 15
Bản đồ gia phả. Một bản đồ gia phả (phả
hệ) cho thấy mối quan hệ huyết thống
(trực hệ) trong một dòng họ, nó có thể
được biểu diễn như một đơn đồ thị có
hướng, trong đó mỗi thành viên trong họ
(là đàn ông) được biểu diễn bằng một
đỉnh. Đỉnh A có cạnh nối tới đỉnh B nếu A
là bố của B.
1. CÁC ĐỊNH NGHĨA
1.9. BẢN ĐỒ GIA PHẢ

-- 15 of 60 --

TOÁN RỜI RẠC 16
Đồ thị con của một đồ thị G là một đồ thị nhận được từ G bằng cách bỏ đi một
số cạnh và một số đỉnh (cùng với các cạnh liên quan đến những đỉnh này). Nói
cách khác G’ = (V’, E’) là đồ thị con của G = (V, E) nếu V′ ⊆ V,E′ ⊆ E
1. CÁC ĐỊNH NGHĨA
1.10. ĐỒ THỊ CON, HỢP ĐỒ THỊ

-- 16 of 60 --

Hợp hai đồ thị: Hợp của hai đơn đồ thị G1 = (V1, E1) và G2 = (V2, E2) là một
đơn đồ thị có tập đỉnh là V1 ∪ V2 và tập cạnh là E1 ∪ E2. Hợp của hai đồ thị G1
và G2 được ký hiệu giống như hợp của hai tập hợp là G1 ∪ G2 .
TOÁN RỜI RẠC 17
1. CÁC ĐỊNH NGHĨA
1.10. ĐỒ THỊ CON, HỢP ĐỒ THỊ

-- 17 of 60 --

2. KHÁI NIỆM VÀ THUẬT NGỮ
TOÁN RỜI RẠC 18

-- 18 of 60 --

• Kề
• Liên thuộc
• Bậc của đỉnh
• Đường đi
• Chu trình
• Liên thông
• Đẳng cấu
2. KHÁI NIỆM VÀ THUẬT NGỮ
TOÁN RỜI RẠC 19

-- 19 of 60 --

TOÁN RỜI RẠC 20
Kề: Đỉnh v được gọi là kề với đỉnh u nếu có cạnh hướng từ u đến v. Như vậy
định nghĩa này bao gồm cả hướng. Trong trường hợp không xét hướng, hai
đỉnh u, v được gọi là kề nhau.
2. KHÁI NIỆM VÀ THUẬT NGỮ
2.1. KỀ

-- 20 of 60 --

TOÁN RỜI RẠC 21
Liên thuộc: Đỉnh u được gọi là liên thuộc với cạnh x nếu u là một đỉnh nút
của x. Định nghĩa này không kể hướng của x là đi vào hay ra khỏi u, vì thế
thường nói gọn là đỉnh u và cạnh x là liên thuộc nhau.
2. KHÁI NIỆM VÀ THUẬT NGỮ
2.2. LIÊN THUỘC

-- 21 of 60 --

TOÁN RỜI RẠC 22
Bậc của đỉnh trong đồ thị vô hướng. Ta gọi bậc của đỉnh u là số cạnh liên
thuộc với nó. Bậc của u được ký hiệu là deg(u).
2. KHÁI NIỆM VÀ THUẬT NGỮ
2.3. BẬC CỦA ĐỈNH
Bậc của các đỉnh trong đồ thị trên được điền trong bảng dưới đây
Đỉnh A B C D E F
Bậc 2 4 1 3 2 0
Trong đó C là đỉnh tren còn F là đỉnh cô lập

-- 22 of 60 --

TOÁN RỜI RẠC
23
Bậc của đỉnh trong đồ thị vô hướng:
Định lý. Trong một đồ thị vô hướng, tổng bậc của tất cả các đỉnh bằng hai lần
số cạnh của nó.
 Hệ quả 1. Trong một đồ thị vô hướng, tổng bậc của tất cả các đỉnh bao giờ
cũng là số chẵn.
 Hệ quả 2. Trong một đồ thị vô hướng, số các đỉnh bậc lẻ, bao giờ cũng là số
chẵn (hoặc không tồn tại một đồ thị vô hướng nào mà số đỉnh bậc lẻ của nó là
một số lẻ).
2. KHÁI NIỆM VÀ THUẬT NGỮ
2.3. BẬC CỦA ĐỈNH
Ví dụ trong đồ thị trên, các bận vào và ra của các đỉnh, được điền trong
bảng dưới đây
Đỉnh A B C D E F
Nửa bậc vào 2 3 2 3 2 1
Nửa bậc ra 2 2 2 1 4 2

-- 23 of 60 --

TOÁN RỜI RẠC 24
Bậc của đỉnh trong đồ thị có hướng.
Trong đồ thị có hướng, khi tính bậc, người ta muốn phân biệt các cạnh vào,
ra tại một đỉnh, vì thế khái niệm bậc được thay bằng khái niệm nửa bậc
như định nghĩa dưới đây.
• Ta gọi nửa bậc vào của đỉnh u, ký hiệu deg+(u), là số cạnh từ ngoài đi vào u, và
nửa bậc ra của u, ký hiệu deg−(u), là số cạnh từ u đi ra.
Định lý. Trong một đồ thị có hướng, tổng nửa bậc vào của tất cả các đỉnh bằng tổng
nửa bậc ra của tất cả các đỉnh và bằng số cạnh của nó.
2. KHÁI NIỆM VÀ THUẬT NGỮ
2.3. BẬC CỦA ĐỈNH

-- 24 of 60 --

TOÁN RỜI RẠC 25
• Ta gọi một đường đi từ đỉnh s đến đỉnh t là một dãy các cạnh kề nhau (cạnh sau
kề cạnh trước), xuất phát từ s và kết thúc tại t.
• Đỉnh s được gọi là đỉnh đầu và đỉnh t được gọi là đỉnh cuối của đường đi.
• Số cạnh trên đường đi, được gọi là độ dài của đường đi.
2. KHÁI NIỆM VÀ THUẬT NGỮ
2.4. ĐƯỜNG ĐI

-- 25 of 60 --

TOÁN RỜI RẠC 26
• Một đường đi, không có cạnh lặp, có đỉnh đầu trùng với đỉnh cuối được gọi là
một chu trình.
• Một chu trình không có đỉnh lặp (trừ đỉnh đầu, đỉnh cuối trùng nhau) được gọi là
một chu trình đơn.
Ví dụ: trên, đồ thị có các chu trình ABCA, ADEA là các chu trình đơn, chu
trình ABCADEA không phải là chu trình đơn.
2. KHÁI NIỆM VÀ THUẬT NGỮ
2.5. CHU TRÌNH

-- 26 of 60 --

TOÁN RỜI RẠC 27
Liên thông trên đồ thị vô hướng: Một đồ thị vô hướng được gọi là liên
thông nếu giữa hai đỉnh bất kỳ của nó đều có đường đi (nghĩa là từ một
đỉnh bất kỳ, ta có thể đến một đỉnh bất kỳ khác bằng một đường đi nào
đó).
2. KHÁI NIỆM VÀ THUẬT NGỮ
2.6. LIÊN THÔNG

-- 27 of 60 --

TOÁN RỜI RẠC 28
2. KHÁI NIỆM VÀ THUẬT NGỮ
2.6. LIÊN THÔNG
• Trên tập đỉnh V của một đồ thị vô hướng bất kỳ G, ta xác định một quan hệ
hai ngôi R bằng định nghĩa uRv (đỉnh u có quan hệ R với đỉnh v) khi và chỉ
khi có đường đi nối hai đỉnh này. Dễ dàng thử lại R là quan hệ tương
đương:
 R có tính phản xạ: đường đi rỗng là đường đi nối một đỉnh với chính nó.
 R có tính đối xứng: vì vô hướng nên vai trò của u và v trên đường đi nối
chúng là như nhau.
 R có tính bắc cầu: nếu có đường đi nối u với v và có đường đi nối v với
w thì đường đi ghép hai đường này tại đỉnh v là đường đi nối u với w.
• Như vậy R sẽ phân hoạch V thành từng lớp, trong đó hai đỉnh thuộc cùng
một lớp là đi được đến nhau còn hai đỉnh thuộc hai lớp khác nhau là không
đi được đến nhau. Mỗi lớp như vậy xác định một đồ thị con liên thông của
G và được gọi là một thành phần liên thông của G.

-- 28 of 60 --

TOÁN RỜI RẠC 29
• Đỉnh khớp:
 Một đỉnh mà khi xóa nó cùng với những cạnh liên thuộc ra khỏi đồ thị,
ta nhận được số thành phần liên thông của đồ thị tăng lên, được gọi
là đỉnh khớp.
• Cầu:
 Một cạnh mà khi xóa nó ra khỏi đồ thị (chú ý không xóa đỉnh) làm cho
số thành phần liên thông của đồ thị tăng lên, được gọi là cầu.
2. KHÁI NIỆM VÀ THUẬT NGỮ
2.6. LIÊN THÔNG

-- 29 of 60 --

TOÁN RỜI RẠC 30
• Liên thông trên đồ thị có hướng. Với đồ thị có hướng, định nghĩa liên
thông được chia thành hai mức: liên thông yếu và liên thông mạnh.
 Liên thông yếu nếu nó liên thông theo nghĩa vô hướng (nghĩa là bỏ hướng
đi ta được một đồ thị vô hướng liên thông),
 Liên thông mạnh nếu nó liên thông theo nghĩa có hướng (nghĩa là phải đi
theo các đường đi có hướng). Rõ ràng một đồ thị liên thông mạnh phải
thỏa mãn điều kiện liên thông yếu.
2. KHÁI NIỆM VÀ THUẬT NGỮ
2.6. LIÊN THÔNG

-- 30 of 60 --

TOÁN RỜI RẠC 31
• Định nghĩa. Hai đơn đồ thị G = (V, E) và G’ = (V’, E’) được gọi là đẳng cấu
với nhau nếu tồn tại tương ứng 1−1 giữa V và V’ sao cho tương ứng này
bảo toàn các cạnh, nghĩa là cặp đỉnh (u, v), u, v thuộc V, là một cạnh của G
khi và chỉ khi cặp đỉnh tương ứng (u’, v’), u’, v’ thuộc V’, là một cạnh của
G’.
• Từ định nghĩa suy ra mọi tính chất của G đều được bảo toàn khi qua một
phép đẳng cấu, chúng được gọi là các bất biến. Dưới đây là một số bất
biến đơn giản, được dùng làm điều kiện cần cho hai đồ thị là đẳng cấu:
 Số đỉnh và số cạnh của đồ thị này phải bằng số đỉnh và số cạnh của đồ
thị kia
 Số đỉnh bậc k của đồ thị này phải bằng số đỉnh bậc k của đồ thị kia
 Số cầu của đồ thị này phải bằng số cầu của đồ thị kia
 Số đường đi đơn (chu trình đơn) độ dài k của đồ thị này phải bằng số
đường đi đơn (chu trình đơn) độ dài k của đồ thị kia…
2. KHÁI NIỆM VÀ THUẬT NGỮ
2.7. ĐẲNG CẤU

-- 31 of 60 --

TOÁN RỜI RẠC 32
Ví dụ 1: Xét hai đồ thị dưới đây xem chúng có đẳng cấu không?
Giải: Hai đồ thị đã cho là không đẳng cấu vì trong G’ có đỉnh A bậc 1 còn
trong G không có đỉnh nào bậc 1.
2. KHÁI NIỆM VÀ THUẬT NGỮ
2.7. ĐẲNG CẤU

-- 32 of 60 --

TOÁN RỜI RẠC 33
Ví dụ 2: Xét hai đồ thị dưới đây xem
chúng có đẳng cấu không?
2. KHÁI NIỆM VÀ THUẬT NGỮ
2.7. ĐẲNG CẤU

-- 33 of 60 --

TOÁN RỜI RẠC 34
Giải:
Hai đồ thị G, G’ đều có 6 đỉnh, 7 cạnh, số các đỉnh cùng bậc là như nhau
(gồm 4 đỉnh bậc 2 tương ứng là B, D, E, F và A’, F’, C’, D’, 2 đỉnh bậc 3
tương ứng là A, C và B’, E’). Các đỉnh bậc 3 của hai đồ thị đều nối với các
đỉnh bậc 2. Các chu trình đơn đều được bảo toàn (2 chu trình đơn độ dài
5 và 1 chu trình đơn độ dài 4).
Kết hợp các bất biến này, ta xác định dần các tương ứng. Trước hết 2 đỉnh
bậc 3 phải tương ứng với nhau và 2 đỉnh bậc 2 trên chu trình đơn độ dài 4
phải tương ứng với nhau, ta được: A↔B’, C↔E’, B↔A’, D↔F’. Sau đó là
2 đỉnh bậc 2 còn lại tương ứng với nhau: E↔C’, F↔D’. Cuối cùng là việc
thử lại các tương ứng này bảo toàn các cạnh bằng cách xét tất cả các cặp
đỉnh của G và các tương ứng của chúng trong G’.
Trong Ví dụ này số các cặp đỉnh được thử là 15 cặp và trạng thái của
những cặp đỉnh tương ứng này (là cạnh/không phải là cạnh) là như nhau
trên hai đồ thị. Vậy hai đồ thị đã cho là đẳng cấu.
2. KHÁI NIỆM VÀ THUẬT NGỮ
2.7. ĐẲNG CẤU

-- 34 of 60 --

3. BIỂU DIỄN ĐỒ THỊ TRÊN MÁY TÍNH
TOÁN RỜI RẠC 35

-- 35 of 60 --

3. BIỂU DIỄN ĐỒ THỊ TRÊN MÁY TÍNH
TOÁN RỜI RẠC 36
• Ma trận kề
• Danh sách kề
• Danh sách liên kết

-- 36 of 60 --

TOÁN RỜI RẠC 37
• Giả sử các đỉnh của đồ thị G được đánh số thứ tự từ 1 đến n. Lập ma
trận vuông A n dòng, n cột theo quy tắc sau: phần tử dòng i, cột j của ma
trận A bằng 1 nếu đỉnh j kề với đỉnh i (nghĩa là có cạnh nối i với j) và
bằng 0 nếu trái lại.
• Ma trận A được gọi là ma trận kề của đồ thị G. Các phần tử của A chỉ
nhận hai giá trị 0, 1 (người ta gọi các ma trận như thế là ma trận 0/1 hay
ma trận Boole).
3. BIỂU DIỄN ĐỒ THỊ TRÊN MÁY TÍNH
3.1. MA TRẬN KỀ

-- 37 of 60 --

TOÁN RỜI RẠC 38
Ví dụ: Xét đơn đồ thị G1 vô hướng và đơn đồ thị G2 có hướng dưới đây (các
đỉnh của nó được gán tên A, B, C, ... thay vì đánh số):
Các ma trận kề của chúng được cho tương ứng bởi các bảng dưới đây:
3. BIỂU DIỄN ĐỒ THỊ TRÊN MÁY TÍNH
3.1. MA TRẬN KỀ

-- 38 of 60 --

TOÁN RỜI RẠC 39
Một số chú ý
• Các phần tử trên đường chéo chính của ma trận kề đều bẳng không vì đồ
thị không có khuyên.
• Ma trận kề của đồ thị vô hướng là ma trận đối xứng, vì cạnh của nó không
phụ thuộc thứ tự đỉnh, vì thế với đồ thị vô hướng người ta chỉ cần lưu trữ
một nửa của ma trận kề (chẳng hạn phía trên đường chéo chính), điều
này là không đúng cho trường hợp đồ thị có hướng.
3. BIỂU DIỄN ĐỒ THỊ TRÊN MÁY TÍNH
3.1. MA TRẬN KỀ

-- 39 of 60 --

TOÁN RỜI RẠC 40
Tập hợp tất cả các cạnh của đơn đồ thị G, mỗi cạnh được biểu diễn như một cặp đỉnh,
xếp theo một thứ tự nào đấy, được gọi là danh sách cạnh của G.
Ví dụ: Với hai đơn đồ thị G1 và G2, các danh sách cạnh của chúng là:
Đồ thị G1: {AB, AC, BC, BD, CD, CE, DE, DF, EF} (9 cạnh vô hướng).
Đồ thị G2: {AB, AC, BC, CD, ED, EF, FE} (7 cạnh có hướng).
Chú ý: Cách biểu diễn đồ thị bằng danh sách cạnh thường được dùng trong các bài toán
mà việc xử lý chủ yếu trên các đối tượng cạnh.
3. BIỂU DIỄN ĐỒ THỊ TRÊN MÁY TÍNH
3.2. DANH SÁCH CẠNH

-- 40 of 60 --

TOÁN RỜI RẠC
41
Với mỗi đỉnh u của đơn đồ thị G, ta xác định các đỉnh kề với nó. Danh sách này được gọi
là danh sách kề của đỉnh u. Tập hợp các danh sách này với mọi đỉnh u của G, được gọi
là danh sách kề của G.
Ví dụ: Với đồ thị G1, các danh sách kề của chúng là:
Danh sách kề của đồ thị G1 bao gồm:
Danh sách kề đỉnh A: {B, C} Danh sách kề đỉnh D: {B, C, E, F}
Danh sách kề đỉnh B: {A, C, D} Danh sách kề đỉnh E: {C, D, F}
Danh sách kề đỉnh C: {A, B, D, E} Danh sách kề đỉnh F: {D, E}
3. BIỂU DIỄN ĐỒ THỊ TRÊN MÁY TÍNH
3.3. DANH SÁCH KỀ

-- 41 of 60 --

TOÁN RỜI RẠC
42
Ví dụ: Với đồ thị G2 các danh sách kề của chúng là:
Danh sách kề của đồ thị G2 bao gồm:
Danh sách kề đỉnh A: {B, C} Danh sách kề đỉnh D: {} (rỗng)
Danh sách kề đỉnh B: {C} Danh sách kề đỉnh E: {D, F}
Danh sách kề đỉnh C: {D} Danh sách kề đỉnh F: {E}
3. BIỂU DIỄN ĐỒ THỊ TRÊN MÁY TÍNH
3.3. DANH SÁCH KỀ

-- 42 of 60 --

4. MỘT SỐ ĐỒ THỊ ĐẶC BIỆT
TOÁN RỜI RẠC 43

-- 43 of 60 --

4. MỘT SỐ ĐỒ THỊ ĐẶC BIỆT
TOÁN RỜI RẠC 44
• Đồ thị đầy đủ
• Đồ thị vòng
• Đồ thị bánh xe
• Đồ thị lập hướng
• Đồ thị hai phía
• Đồ thị phẳng
• Đồ thị euler
• Đồ thị hamilton

-- 44 of 60 --

TOÁN RỜI RẠC 45
• Một đơn đồ thị vô hướng mà tất cả các cặp đỉnh đều được nối với nhau,
được gọi là một đồ thị đầy đủ.
• Một đồ thị đầy đủ hoàn toàn được xác định khi biết số đỉnh của nó.
• Đồ thị đầy đủ n đỉnh được ký hiệu là Kn.
• Số cạnh của Kn là n(n−1)/2, mọi đỉnh đều có bậc bằng nhau và bằng n−1.
• Kn là đồ thị có nhiều cạnh nhất trong lớp các đơn đồ thị vô hướng n đỉnh.
4. MỘT SỐ ĐỒ THỊ ĐẶC BIỆT
4.1. ĐỒ THỊ ĐẦY ĐỦ

-- 45 of 60 --

TOÁN RỜI RẠC 46
• Một đơn đồ thị vô hướng có một chu trình đơn đi qua tất cả các đỉnh và các cạnh
của nó được gọi là đồ thị vòng.
• Một đồ thị vòng sẽ trùng với chính chu trình này và nó được hoàn toàn xác định
khi biết số đỉnh (không dưới 3).
• Đồ thị vòng n đỉnh được ký hiệu là Cn.
• Số cạnh của Cn bằng n, mọi đỉnh đều có bậc bằng nhau và bằng 2. Đồ thị C3
trùng với đồ thị K3.
4. MỘT SỐ ĐỒ THỊ ĐẶC BIỆT
4.2. ĐỒ THỊ VÕNG

-- 46 of 60 --

TOÁN RỜI RẠC 47
• Thêm vào đồ thị vòng Cn một đỉnh mới và nối nó với tất cả các đỉnh khác,
ta thu được một đồ thị n+1 đỉnh, gọi là đồ thị bánh xe, ký hiệu là Wn.
• Số cạnh của Wn bằng 2n. Đỉnh mới thêm (được gọi là đỉnh tâm) có bậc là
n, các đỉnh khác (gọi là các đỉnh biên) đều có bậc bằng nhau và bằng 3.
Đồ thị W3 trùng với đồ thị K4.
4. MỘT SỐ ĐỒ THỊ ĐẶC BIỆT
4.3. ĐỒ THỊ BÁNH XE

-- 47 of 60 --

TOÁN RỜI RẠC 48
• Xây dựng một đơn đồ thị vô hướng gồm 2n đỉnh, mỗi đỉnh được đặt tên bằng một
chuỗi n bit. Hai đỉnh được nối với nhau nếu và chỉ nếu tên của chúng chỉ khác nhau
đúng một bit. Đồ thị được xây dựng, được gọi là đồ thị lập phương, n được gọi là
số chiều, ký hiệu là Qn.
• Các đỉnh của Qn đều có bậc bằng nhau và bằng n, từ đó nhận được số cạnh của
Qn là n.2n/2 = n.2n-1.
• Các đồ thị Kn, Cn, Qn đều có một tính chất là bậc của các đỉnh đều bằng nhau.
Người ta gọi chung các đơn đồ thị vô hướng có tính chất như vậy là các đồ thị
chính quy .
4. MỘT SỐ ĐỒ THỊ ĐẶC BIỆT
4.4. ĐỒ THỊ LẬP PHƯƠNG

-- 48 of 60 --

TOÁN RỜI RẠC 49
• Định nghĩa: Một đơn đồ thị vô hướng được gọi là hai phía nếu có thể phân
hoạch tập đỉnh thành hai lớp sao cho chỉ có các cạnh nối đỉnh của lớp này với
đỉnh của lớp kia (nghĩa là không có cạnh nối hai đỉnh của cùng một lớp).
• Ví dụ: đồ thị vòng C6 là một đồ thị hai phía. Thật vậy, đánh số các đỉnh theo thứ
tự trên chu trình v1, v2, ..., v6. Khi đó mỗi cạnh của C6 sẽ nối một đỉnh có chỉ số
lẻ với một đỉnh có chỉ số chẵn, từ đó nhận được phân hoạch tập đỉnh thành hai
lớp {v1, v3, v5}, {v2, v4, v6} thỏa mãn điều kiện hai phía.
• Hình vẽ dưới đây trình bày lại C6 dưới dạng hai phía:
4. MỘT SỐ ĐỒ THỊ ĐẶC BIỆT
4.5. ĐỒ THỊ HAI PHÍA

-- 49 of 60 --

TOÁN RỜI RẠC 50
• Định lý. Đơn đồ thị vô hướng là đồ thị hai phía khi và chỉ khi nó không chứa chu
trình độ dài lẻ.
• Một đồ thị hai phía có tập đỉnh được phân hoạch thành một lớp m đỉnh, một lớp n
đỉnh sao cho mọi cặp đỉnh khả dĩ (một đỉnh thuộc lớp này, một đỉnh thuộc lớp kia)
đều có cạnh nối, được gọi là đồ thị hai phía đầy đủ, ký hiệu là Km, n.
• Số cạnh của Km, n bằng m.n, các đỉnh thuộc lớp m đỉnh có bậc n, các đỉnh thuộc
lớp n đỉnh có bậc m.
4. MỘT SỐ ĐỒ THỊ ĐẶC BIỆT
4.5. ĐỒ THỊ HAI PHÍA

-- 50 of 60 --

51
• Định nghĩa. Một đồ thị được gọi là phẳng nếu có thể vẽ nó trên mặt phẳng sao cho
không có cạnh nào cắt nhau trừ tại đỉnh. Hình vẽ như thế được gọi là một biểu diễn
phẳng của đồ thị.
• Ví dụ: Cách vẽ K4
không phải là biểu diễn phẳng, tuy nhiên có thể vẽ lại K4 một cách phẳng như sau:
Như thế K4 là một đồ thị phẳng.
4. MỘT SỐ ĐỒ THỊ ĐẶC BIỆT
4.6. ĐỒ THỊ PHẲNG
TOÁN RỜI RẠC 51

-- 51 of 60 --

TOÁN RỜI RẠC 52
Nhà toán học người Balan, Kuratowski, đã đưa ra một định lý cho một điều
kiện cần và đủ để một đồ thị là phẳng vào năm 1930, có liên quan đến các đồ
thị K3,3 và K5. Chúng tôi không trình bày định lý này ở đây, mà chỉ nêu một số
kết quả đơn giản, dễ dùng:
• Nếu một đồ thị chứa một đồ thị con không phẳng thì nó cũng không phẳng,
nói riêng các đồ thị có chứa K3,3 hay K5 như những đồ thị con là các đồ thị
không phẳng.
• Các đồ thị đầy đủ Kn với n ≥ 5 là các đồ thị không phẳng.
• Đồ thị đầy đủ hai phía Km,n là phẳng khi và chỉ khi m ≤ 2 hoặc n ≤ 2.
4. MỘT SỐ ĐỒ THỊ ĐẶC BIỆT
4.6. ĐỒ THỊ PHẲNG

-- 52 of 60 --

TOÁN RỜI RẠC 53
• Nội dung bài toán như sau: “Thành phố Konigberg được chia thành bốn
vùng bởi các nhánh sông Pregel. Người ta xây 7 cây cầu nối các vùng này
với nhau để làm một công viên như hình vẽ:
• Hỏi có thể xuất phát tại một nơi nào đó trong thành phố đi qua tất cả các
• cầu, mỗi cầu đúng một lần rồi lại trở về điểm xuất phát được không?”
4. MỘT SỐ ĐỒ THỊ ĐẶC BIỆT
4.7. ĐỒ THỊ EULER

-- 53 of 60 --

TOÁN RỜI RẠC 54
• Định nghĩa. Một đồ thị vô hướng liên thông được gọi là Euler nếu tồn tại một chu
trình đi qua tất cả các cạnh của đồ thị, mỗi cạnh đúng một lần. Chu trình tìm được,
được gọi là chu trình Euler.
• Như thế điều kiện Euler là trường hợp riêng của điều kiện nửa Euler. Nếu không
thỏa mãn nửa Euler thì đồ thị được gọi là không Euler. Trên thực tế ta gặp cả ba tình
huống:
 Không Euler
 Nửa Euler
 Euler
4. MỘT SỐ ĐỒ THỊ ĐẶC BIỆT
4.7. ĐỒ THỊ EULER

-- 54 of 60 --

TOÁN RỜI RẠC 55
Định lý Euler: Một đồ thị vô hướng liên thông là Euler khi và chỉ khi tất cả
các đỉnh của nó đều có bậc chẵn.
• Hệ quả. Một đồ thị vô hướng liên thông là nửa Euler khi và chỉ khi nó có
không quá hai đỉnh bậc lẻ.
4. MỘT SỐ ĐỒ THỊ ĐẶC BIỆT
4.7. ĐỒ THỊ EULER
Số đỉnh bậc lẻ Tính chất Euler
0 Euler
2 Nửa Euler
Còn lại Không Euler

-- 55 of 60 --

TOÁN RỜI RẠC 56
Thuật toán Fleury: Giả sử đồ thị thỏa mãn điều kiện Euler (không có đỉnh
bậc lẻ). Để tìm chu trình Euler, xuất phát từ một đỉnh bất kỳ, đi theo các
cạnh của đồ thị theo hai quy tắc sau đây:
• Sau khi đi qua một cạnh, xóa cạnh đó ra khỏi đồ thị (quy tắc này đảm
bảo không qua cạnh nào quá một lần)
• Chỉ đi qua cầu khi không còn con đường nào khác (quy tắc này đảm
bảo đi qua tất cả các cạnh của đồ thị).
Ví dụ: trên đồ thị Euler mô tả hình phong bì
mở hai đầu, một chu trình Euler tìm được
nhờ thuật toán Fleury như sau:
4. MỘT SỐ ĐỒ THỊ ĐẶC BIỆT
4.7. ĐỒ THỊ EULER

-- 56 of 60 --

TOÁN RỜI RẠC 57
• Đồ thị với tên Hamilton xuất phát từ một bài toán vui do nhà toán học
người Anh, William Rowan Hamilton đưa ra vào năm 1857.
• Bài toán có tên gọi “vòng quanh thế giới” với nội dung như sau:” Lấy 20
thành phố nổi tiếng trên thế giới, mỗi thành phố đặt vào một đỉnh của khối
thập nhị diện đều (gồm 20 đỉnh, 12 mặt, mỗi mặt là một ngũ giác đều, xem
hình vẽ dưới). Xuất phát từ một thành phố, chỉ được phép đi theo các cạnh
của khối đa diện, có thể đi thăm tất cả các thành phố khác, mỗi thành phố
đúng một lần, rồi lại quay về nơi xuất phát được không?”
• Biều diễn khối thập nhị diện như một đồ thị phẳng 20 đỉnh, 30 cạnh:
4. MỘT SỐ ĐỒ THỊ ĐẶC BIỆT
4.8. ĐỒ THỊ HAMILTON

-- 57 of 60 --

TOÁN RỜI RẠC 58
• Định nghĩa: Một đồ thị vô hướng liên thông được gọi là Hamilton nếu tồn
tại một chu trình đi qua tất cả các đỉnh của đồ thị, mỗi đỉnh đúng một lần.
Chu trình tìm được, được gọi là chu trình Hamilton.
• Điều kiện Hamilton xem như trường hợp riêng của nửa Hamilton.
• Một đồ thị không thỏa mãn điều kiện nửa Hamilton được gọi là không
Hamilton. Cả ba tình huống Hamilton, nửa Hamilton và không Hamilton
đều có thể xảy ra như ba đồ thị hình bên.
4. MỘT SỐ ĐỒ THỊ ĐẶC BIỆT
4.8. ĐỒ THỊ HAMILTON

-- 58 of 60 --

TOÁN RỜI RẠC 59
• Định lý Dirak (1952). Đơn đồ thị vô hướng liên thông với số đỉnh n > 2,
mỗi đỉnh có bậc không nhỏ hơn n/2 là đồ thị Hamilton.
• Ví dụ: Đồ thị đầy đủ Kn (n > 2), có bậc của mỗi đỉnh bằng n−1, thỏa mãn
điều kiện Dirak, vậy nó là đồ thị Hamilton. Tuy nhiên, có nhiều đồ thị n
đỉnh, có bậc của mỗi đỉnh nhỏ hơn một cách đáng kể so với n/2, vẫn
thỏa mãn định nghĩa đồ thị Hamilton, chẳng hạn đồ thị vòng Cn với n >
4 (bậc của mỗi đỉnh bằng 2, nhỏ hơn n/2), đồ thị “vòng quanh thế giới”
(bậc của mỗi đỉnh bằng 3, nhỏ hơn 20/2 = 10), đồ thị lập phương Qn với
n > 2 (bậc của mỗi đỉnh bằng n, nhỏ hơn 2n/2 = 2n-1).
4. MỘT SỐ ĐỒ THỊ ĐẶC BIỆT
4.8. ĐỒ THỊ HAMILTON

-- 59 of 60 --

TÓM LƯỢC CUỐI BÀI
TOÁN RỜI RẠC 60
Các bạn cần ghi nhớ các vấn đề sau:
• Định nghĩa về đồ thị và các loại đồ thị
• Các thuật ngữ như: kề, bậc của đỉnh, đường đi, chu trình, liên thông, …
• Biểu diễn đồ thị trên máy tính bằng ma trận kề, danh sách cạnh hoặc
danh sách kề.
• Một số đồ thị đặc biệt.

-- 60 of 60 --
