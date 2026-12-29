---
tags: [eTNU, 08 - Tập hợp và Đại số mệnh đề [11614]]
---

# BÃI 6. CÃC THUáº¬T TOÃN TÃM KIáº¾M TRÃN Äá» THá» VÃ Má»T Sá» á»¨NG Dá»¤NG

CÁC THUẬT TOÁN TÌM KIẾM TRÊN ĐỒ THỊ VÀ
MỘT SỐ ỨNG DỤNG
BÀI 6
TOÁN RỜI RẠC 1

-- 1 of 24 --

TÌNH HUỐNG DẪN NHẬP
TOÁN RỜI RẠC 2
Một lớp gồm N học viên, mỗi học viên cho biết những bạn mà học viên đó có thể liên
lạc được (chú ý liên lạc này là liên lạc một chiều, ví dụ : Bạn An có thể gửi tin tới Bạn
Vinh nhưng Bạn Vinh thì chưa chắc đã có thể gửi tin tới Bạn An).
Thầy chủ nhiệm đang có một thông tin rất quan trọng cần thông báo tới tất cả các học
viên của lớp (tin này phải được truyền trực tiếp). Để tiết kiệm thời gian, thầy chỉ nhắn
tin tới 1 số học viên rồi sau đó nhờ các học viên này nhắn lại cho tất cả các bạn mà
các học viên đó có thể liên lạc được, và cứ lần lượt như thế làm sao cho tất cả các
học viên trong lớp đều nhận được tin .
Câu hỏi đặt ra là, có phương án nào giúp thầy chủ nhiệm với một số ít nhất các học
viên mà thầy chủ nhiệm cần nhắn?

-- 2 of 24 --

MỤC TIÊU
TOÁN RỜI RẠC 3
Sau khi học bài này, các bạn có thể:
• Hiểu thế nào là bài toán tìm kiếm trên đồ thị.
• Sử dụng các thuật toán:
 Tìm kiếm theo chiều rộng
 Tìm kiếm theo chiều sâu
• Giải quyết bài toán tìm kiếm trên đồ thị.
• Minh họa một số kết quả và ứng dụng của bài toán tìm kiếm trên đồ thị qua việc
nghiên cứu một số ứng dụng cụ thể

-- 3 of 24 --

NỘI DUNG
TOÁN RỜI RẠC 4
• Giới thiệu bài toán tìm kiếm trên đồ thị
• Thuật toàn tìm kiếm theo chiều rộng
• Thuật toán tìm kiếm theo chiều sâu
• Một số ứng dụng

-- 4 of 24 --

TOÁN RỜI RẠC 5
1. BÀI TOÁN TÌM KIẾM TRÊN ĐỒ THỊ

-- 5 of 24 --

1. BÀI TOÁN TÌM KIẾM TRÊN ĐỒ THỊ
TOÁN RỜI RẠC 6
• Cho trước một đồ thị và một đỉnh s, cần duyệt tất cả các đỉnh, có đường đi từ s đến
nó, sao cho mỗi đỉnh được duyệt đúng một lần. Thao tác vừa nói, được gọi là thao
tác tìm kiếm các đỉnh trên đồ thị bắt đầu từ đỉnh s.
• Thao tác tìm kiếm các đỉnh trên đồ thị bắt đầu từ đỉnh s còn được gọi là thao tác
duyệt các đỉnh hay đi thăm các đỉnh bắt đầu từ đỉnh s.
• Các đỉnh được tìm kiếm được gọi là các đỉnh được duyệt hay được thăm từ đỉnh s.
• Có hai thuật toán cơ bản thực hiện việc tìm kiếm các đỉnh trên đồ thị bắt đầu từ một
đỉnh là:
 Tìm kiếm theo chiều rộng
 Tìm kiếm theo chiều sâu

-- 6 of 24 --

TOÁN RỜI RẠC 7
2. TÌM KIẾM THEO CHIỀU RỘNG (BFS)

-- 7 of 24 --

2. TÌM KIẾM THEO CHIỀU RỘNG (BFS)
TOÁN RỜI RẠC 8
• Việc tìm kiếm theo chiều rộng bắt đầu từ đỉnh s, được tiến hành đồng thời theo
mọi hướng và phát triển theo từng mức:
 “gần” s thăm trước,
 “xa” s thăm sau.
• Để đo độ gần, xa của các đỉnh được thăm so với s, ta đánh “mức” của các đỉnh
như sau:
 Đỉnh s là đỉnh có mức 0 (đỉnh xuất phát).
 Những đỉnh kề với s được đánh mức 1.
 Những đỉnh kề với đỉnh mức 1 mà chưa được xét mức được đánh mức 2, ...
• Cũng chính vì vậy, tên gọi của thuật toán này là tìm kiếm theo chiều rộng và nó
cũng có một tên gọi khác là vết dầu loang.

-- 8 of 24 --

TOÁN RỜI RẠC 9
• Quá trình tìm kiếm theo chiều rộng xuất phát từ đỉnh s, nhờ hàng đợi Q, có thể mô tả
qua sơ đồ khối sau:
2. TÌM KIẾM THEO CHIỀU RỘNG (BFS)

-- 9 of 24 --

TOÁN RỜI RẠC 10
• Để cài đặt, hàng đợi Q có thể tổ chức như một mảng (đánh số từ 1) với số phần tử tối
đa là số đỉnh và giá trị khởi động là Q1 = s.
• Để kiểm soát các vị trí đầu, cuối của Q, có thể dùng hai biến nguyên
• dau, cuoi với giá trị khởi động là 1.
• Phần tử u được lấy ra là Qdau và mỗi khi lấy ra cần tăng biến dau lên một đơn vị.
• Mỗi khi nạp v vào Q cần tăng biến cuoi lên một đơn vị và gán Qcuoi bằng v.
• Để kiểm soát một đỉnh đã được xét thăm hay chưa, cần tổ chức một mảng lôgic B có
các chỉ số chạy trên tập đỉnh.
 Ban đầu B được khởi gán Bu := TRUE với mọi đỉnh u, trừ Bs := FALSE (đỉnh xuất
phát được thăm đầu tiên, các đỉnh còn lại chưa được thăm).
 Điều kiện nạp v vào Q khi đó sẽ là v kề với u và Bv.
 Mỗi khi nạp v vào Q cần gán lại Bv := FALSE (đỉnh v đã được xét thăm) để đảm bảo
không xét lại v lần thứ hai.
• Dấu hiệu Q rỗng (cũng là dấu hiệu kết thúc vòng lặp) là các biến dau, cuoi lần đầu tiên
thỏa mãn bất đẳng thức dau > cuoi. Khi kết thúc, các đỉnh được thăm từ s theo thứ tự
sẽ là Q1, Q2, ..., Qcuoi.
2. TÌM KIẾM THEO CHIỀU RỘNG (BFS)

-- 10 of 24 --

TOÁN RỜI RẠC 11
Ví dụ: Cho đồ thị (có hướng) dưới đây:
Giải: Bảng dưới đây cho biết trạng thái của hàng đợi Q, đỉnh lấy ra, đỉnh đưa vào trong
từng bước theo thuật toán đã nêu:
2. TÌM KIẾM THEO CHIỀU RỘNG (BFS)
HÀNG ĐỢI Q ĐỈNH LẤY RA ĐỈNH ĐƯA VÀO
A A B,C
B,C B
C C D,E
D,E D F
E,F E
⊢ ⊢
RỔNG

-- 11 of 24 --

TOÁN RỜI RẠC 12
2. TÌM KIẾM THEO CHIỀU RỘNG (BFS)
Chú ý:
• Các đỉnh được thăm theo thứ tự mức: mức thấp thăm trước, mức cao thăm sau.
• Các đỉnh cùng mức được thăm theo thứ tự nào cũng được. Như vậy, việc thăm
theo chiều rộng chỉ xác định thứ tự theo mức các đỉnh, còn thứ tự theo các đỉnh
cùng mức là không duy nhất, tùy theo từng cài đặt xử lý thứ tự này.
• Mức cao nhất đạt được là độ dài của đường đi ngắn nhất (tính theo số cạnh) từ
đỉnh xuất phát đến đỉnh “xa” nó nhất (những đỉnh “xa” đỉnh xuất phát nhất là
những đỉnh đạt được mức cao nhất này).

-- 12 of 24 --

TOÁN RỜI RẠC 13
3. TÌM KIẾM THEO CHIỀU SÂU

-- 13 of 24 --

3. TÌM KIẾM THEO CHIỀU SÂU
TOÁN RỜI RẠC 14
• Quá trình tìm kiếm theo chiều sâu được tiến hành theo một hướng:
 Từ đỉnh xuất phát s (xem như đã thăm), chọn một đỉnh u bất kỳ kề với s để thăm u,
 Từ đỉnh u, chọn một đỉnh v bất kỳ kề với u và chưa được thăm để thăm v, ...
 Quá trình đi thăm được phát triển theo một hướng như vậy cho đến khi không phát
triển được nữa (chú ý không thăm đỉnh đã thăm rồi), khi đó cần lùi lại đỉnh trước để
phát triển theo hướng khác.
• Chính vì việc tìm kiếm chỉ phát triển theo một hướng cho đến tận cùng như vậy, nên
thuật toán này có tên gọi là tìm kiếm theo chiều sâu.

-- 14 of 24 --

TOÁN RỜI RẠC 15
3. TÌM KIẾM THEO CHIỀU SÂU
• Giả sử các đỉnh của đồ thị được đánh số bằng các số nguyên. Việc tìm kiếm
theo chiều sâu có thể thực hiện nhờ thủ tục đệ quy (mô phỏng Pascal) dưới đây:
PROCEDURE VISIT (u: INTEGER);
{đi thăm các đỉnh theo chiều sâu bắt đầu từ đỉnh u}
VAR v: INTEGER;
BEGIN
(đánh dấu đã thăm u);
FOR (v kề với u và v chưa được thăm) DO VISIT(v);
END;

-- 15 of 24 --

TOÁN RỜI RẠC 16
• Với đỉnh xuất phát là A (xem A như số nguyên). Lời gọi VISIT(A) sẽ đánh dấu thăm A và
duyệt các đỉnh kề với A và chưa được thăm, sau đó chọn một trong các đỉnh này để thăm
tiếp.
• Để xác định, giả sử vòng FOR duyệt các đỉnh theo thứ tự từ điển, khi đó VISIT(B) được
gọi, ...
• Cứ như vậy, các lời gọi đệ quy tiếp theo sẽ là VISIT(C), VISIT(D), VISIT(F).
• Đến đây, không có đỉnh nào thỏa mãn điều kiện được thăm, lời gọi VISIT(F) kết thúc và
quá trình lùi lại cho đến VISIT(C) và trong thủ tục này VISIT(E) được gọi, sau đó quá trình
lùi dần ra đến VISIT(A) và kết thúc.
• Cuối cùng ta nhân được kết quả đi thăm theo thứ tự là A, B, C, D, F, E.
3. TÌM KIẾM THEO CHIỀU SÂU

-- 16 of 24 --

TOÁN RỜI RẠC 17
4. MỘT SỐ ỨNG DỤNG CỦA THUẬT TOÁN TÌM KIẾM

-- 17 of 24 --

4. MỘT SỐ ỨNG DỤNG CỦA THUẬT TOÁN TÌM KIẾM
TOÁN RỜI RẠC 18
• Xác định tính liên thông của đồ thị
• Tìm đường đi

-- 18 of 24 --

TOÁN RỜI RẠC 19
• Xác định tính liên thông của một đồ thị vô hướng với nội dung cụ thể như sau: “cho
trước một đồ thị vô hướng, hỏi rằng nó có liên thông hay không?”.
• Để trả lời bài toán, xuất phát từ một đỉnh tùy ý, ta bắt đầu thao tác tìm kiếm từ đỉnh này
(có thể chọn một trong hai thuật toán tìm kiếm đã nêu).
• Khi kết thúc tìm kiếm, xảy ra hai tình huống:
 Nếu tất cả các đỉnh của đồ thị đều được thăm thì đồ thị đã cho là liên thông,
 Nếu có một đỉnh nào đó không được thăm thì đồ thị đã cho là không liên thông.
• Như vậy, câu trả lời của bài toán xem như một hệ quả trực tiếp của thao tác tìm kiếm.
4. MỘT SỐ ỨNG DỤNG CỦA THUẬT TOÁN TÌM KIẾM
4.1. XÁC ĐỊNH TÍNH LIÊN THÔNG CỦA ĐỒ THỊ

-- 19 of 24 --

TOÁN RỜI RẠC 20
4. MỘT SỐ ỨNG DỤNG CỦA THUẬT TOÁN TÌM KIẾM
4.1. XÁC ĐỊNH TÍNH LIÊN THÔNG CỦA ĐỒ THỊ
• Trong trường hợp đồ thị là không liên thông, kết quả tìm kiếm sẽ xác định một thanh
phần liên thông chứa đỉnh xuất phát.
• Bằng cách lặp lại thao tác tìm kiếm với đỉnh xuất phát khác, không thuộc thành phần
liên thông vừa tìm, ta nhận được thành phần liên thông thứ hai, ..., cứ như vậy ta
giải quyết được bài toán tổng quát hơn là xác định các thành phần liên thông của
một đồ thị vô hướng bất kỳ mà trường hợp liên thông được

-- 20 of 24 --

TOÁN RỜI RẠC
21
• Ví dụ: Xác định các thành phần liên thông của đồ thị vô hướng cho bởi ma trận kề
dưới đây (chỉ ghi nửa trên vì ma trận là đối xứng):
• Giải: Xuất phát từ A, kết quả tìm kiếm được A, D, F. Xuất phát từ B, kết quả tìm kiếm
được B. Xuất phát từ C, kết quả tìm kiếm được C, E. Đến đây, tất cả các đỉnh của đồ
thị đều đã được xét. Kết quả nhận được đồ thị đã cho gồm 3 thành phần liên thông là
{A, D, F}, {B}, {C, E}.
4. MỘT SỐ ỨNG DỤNG CỦA THUẬT TOÁN TÌM KIẾM
4.1. XÁC ĐỊNH TÍNH LIÊN THÔNG CỦA ĐỒ THỊ

-- 21 of 24 --

TOÁN RỜI RẠC 22
• Xét bài toán: “Cho một đồ thị (có hướng hoặc vô hướng) và hai đỉnh s, t (s≠t). Hỏi
rằng có đường đi từ s đến t hay không? Trong trường hợp tồn tại, hãy xác định một
đường đi từ s đến t đi qua ít cạnh nhất”.
• Bài toán vừa phát biểu bao hàm hai nội dung:
 Thuộc bài toán tồn tại
 Thuộc bài toán tối ưu.
4. MỘT SỐ ỨNG DỤNG CỦA THUẬT TOÁN TÌM KIẾM
4.2. TÌM ĐƯỜNG ĐI

-- 22 of 24 --

TOÁN RỜI RẠC 23
Trong ví dụ này, tất cả các đỉnh đều được thăm và ta nhận được kết quả các đường
đi ít cạnh nhất từ A đến các đỉnh này theo kỹ thuật “lần ngược”:
Từ A đến B: B ← A (1 cạnh)
Từ A đến C: C ← A (1 cạnh)
Từ A đến D: D ← C ← A (2 cạnh)
Từ A đến E: E ← C ← A (2 cạnh)
Từ A đến F: F ← D ← C ← A (3 cạnh)
4. MỘT SỐ ỨNG DỤNG CỦA THUẬT TOÁN TÌM KIẾM
4.2. TÌM ĐƯỜNG ĐI
• Ví dụ: Tìm đường đi ít cạnh nhất từ đỉnh A đến tất cả các đỉnh được thăm trong đồ thị
dưới đây Hàng đợi Q Đỉnh lấy ra Đỉnh đưa vào
A [A] A B[A],C[A]
B, C B
C C D[C],E[C]
D,E D F[D]
E,F E
F F
RỖNG

-- 23 of 24 --

TÓM LƯỢC CUỐI BÀI
TOÁN RỜI RẠC 24
Các bạn cần ghi nhớ các vấn đề sau :
• Yêu cầu của bài toán tìm kiếm trên đồ thị.
• Các thuật toán:
 Tìm kiếm theo chiều rộng (sử dụng hàng đợi);
 Tìm kiếm theo chiều sâu (sử dụng ngăn xếp hoặc đệ quy).
• Một số ứng dụng cụ thể như: xác định tính liên thông; tìm đường đi, liệt kê các đường
đi.

-- 24 of 24 --
