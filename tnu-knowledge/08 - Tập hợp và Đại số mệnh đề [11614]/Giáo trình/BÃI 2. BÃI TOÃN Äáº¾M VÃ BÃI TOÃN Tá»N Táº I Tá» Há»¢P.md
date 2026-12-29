---
tags: [eTNU, 08 - Tập hợp và Đại số mệnh đề [11614]]
---

# BÃI 2. BÃI TOÃN Äáº¾M VÃ BÃI TOÃN Tá»N Táº I Tá» Há»¢P

BÀI 2
BÀI TOÁN ĐẾM VÀ BÀI TOÁN TỒN TẠI TỔ HỢP
1
TOÁN RỜI RẠC

-- 1 of 43 --

TÌNH HUỐNG DẪN NHẬP
Lý thuyết tổ hợp được xem hình thành như một ngành toán học, vào quãng thế
kỷ 17 bằng một loạt các công trình nổi tiếng của các nhà toán học xuất sắc như
Pascal, Fermart, Leibnitz, Euler, ... và được phát triển mạnh mẽ, đặc biệt sau khi
máy tính điện tử ra đời.
Lý thuyết tổ hợp nghiên cứu các luật phân bố phần tử của một tập hợp theo
những điều kiện nào đấy. Kết quả của những luật này là hình thành nên những
nhóm phần tử khác nhau mà ta gọi chung là những cấu hình tổ hợp. Do sự
phong phú của các luật phân bố được áp dụng trên nhiều đối tượng nên cấu hình
tổ hợp rất đa dạng mà ta có thể thấy trong nhiều lĩnh vực hoạt động của con
người: một thế cờ, một nhóm quân bài, một cách xếp hình, một lịch làm việc, một
mạch điện, một công thức hóa học, một mạng máy tính, một phương án sản xuất,
...
Câu hỏi đặt ra là, bạn biết những cầu hình tổ hợp nào?
2
TOÁN RỜI RẠC

-- 2 of 43 --

MỤC TIÊU
Sau khi học bài này, các bạn có thể:
• Nắm được một số cấu hình cơ bản và các bài toán của lý thuyết tổ hợp.
• Sử dụng các nguyên lý cơ bản và các kỹ thuật đếm cơ bản trong việc giải quyết
bài toán đếm.
• Sử dụng các nguyên lý cơ bản và các phương pháp trong việc giải quyết bài toán
tồn tại.
• Biết cách sử dụng lập trình trong việc giải quyết bài toán đếm và bài toán tồn tại.
3
TOÁN RỜI RẠC

-- 3 of 43 --

NỘI DUNG
• Lý thuyết tổ hợp
• Bài toán đếm
• Bài toán tồn tại
4
TOÁN RỜI RẠC

-- 4 of 43 --

TOÁN RỜI RẠC 5
1. LÝ THUYẾT TỔ HỢP

-- 5 of 43 --

1. LÝ THUYẾT TỔ HỢP
6
𝐴𝑛
𝑘 = 𝑛!
𝑛 − 𝑘 ! 𝐶(𝑛, 𝑘) = 𝑛!
𝑘! 𝑛 − 𝑘 !
TOÁN RỜI RẠC

-- 6 of 43 --

7
1. LÝ THUYẾT TỔ HỢP
1.1. MỘT SỐ CẤU HÌNH CƠ BẢN
Chỉnh hợp
• Khái niệm: Xét một tập hợp gồm n phần tử, từ tập này, ta xây dựng những bộ
có thứ tự gồm m thành phần, trong đó mỗi thành phần là một phần tử nào đó của
tập đang xét sao cho các phần tử không được chọn lặp lại. Mỗi bộ như thế được
gọi là một chỉnh hợp chập m của n phần tử.
• Ví dụ: Ta có 12 chỉnh hợp chập 2 của 4 giá trị {1, 2, 3, 4} là (1, 2), (1, 3), (1, 4),
(2, 1), (2, 3), (2, 4), (3, 1), (3, 2), (3, 4), (4, 1), (4, 2), (4, 3).
TOÁN RỜI RẠC

-- 7 of 43 --

8
1. LÝ THUYẾT TỔ HỢP
1.1. MỘT SỐ CẤU HÌNH CƠ BẢN
Hoán vị
• Khái niệm: Ta gọi một hoán vị của n phần tử là một cách xếp thứ tự của n
phần tử đó.
• Ví dụ: Với 3 phần tử {1, 2, 3} ta có 6 hoán vị sau: (1, 2, 3), (1, 3, 2), (2, 1, 3),
(2, 3, 1), (3, 1, 2), (3, 2, 1).
TOÁN RỜI RẠC

-- 8 of 43 --

Tổ hợp
• Khái niệm: Ta gọi một tổ hợp chập m của n phần tử là một cách lấy ra m phần tử
không kể thứ tự từ một tập n phần tử, nói khác đi, nó là một tập con m phần tử của
một tập n phần tử (vì thế m ≤ n).
• Ví du: Ta có 6 tổ hợp chập 2 của 4 giá trị {1, 2, 3, 4} là: (1, 2), (1, 3), (1, 4),
(2, 3), (2, 4), (3, 4).
9
1. LÝ THUYẾT TỔ HỢP
1.1. MỘT SỐ CẤU HÌNH CƠ BẢN
TOÁN RỜI RẠC

-- 9 of 43 --

• Bài toán đếm: Đây là các bài toán nhằm trả lời câu hỏi “có bao nhiêu cấu hình
thỏa mãn điều kiện đã nêu?”.
• Bài toán tồn tại: Nếu trong bài toán đếm sự tồn tại của các cấu hình là hiển nhiên
thì trong bài toán này, vấn đề “có hay không có” cấu hình là điều cần giải quyết.
• Bài toán liệt kê: Bài toán này quan tâm đến tất cả các cấu hình có thể có, vì thế
lời giải của nó cần được biểu diễn dưới dạng thuật toán “vét cạn” tất cả các cấu
hình.
• Bài toán tối ưu: Khác với bài toán liệt kê, bài toán tối ưu chỉ quan tâm đến một cấu
hình “tốt nhất” theo một nghĩa nào đấy.
10
1. LÝ THUYẾT TỔ HỢP
1.2. CÁC BÀI TOÁN CỦA LÝ THUYẾT TỔ HỢP
TOÁN RỜI RẠC

-- 10 of 43 --

TOÁN RỜI RẠC 11
2. BÀI TOÁN ĐẾM

-- 11 of 43 --

2. BÀI TOÁN ĐẾM
• Nguyên lý cộng
• Nguyên lý nhân
• Đếm các cấu hình cơ bản
• Nguyên lý bù trừ
• Kỹ thuật quy nạp
• Đếm bằng lập trình
12
TOÁN RỜI RẠC

-- 12 of 43 --

13
2. BÀI TOÁN ĐẾM
2.1. NGUYÊN LÝ CỘNG
Nguyên lý cộng: Giả sử A, B là hai tập hợp thỏa mãn điều kiện rời nhau (nghĩa là
giao của chúng là tập rỗng). Khi đó ta có
𝑁 𝐴 ∪ 𝐵 = 𝑁 𝐴 + 𝑁 𝐵
Công thức trên được gọi là nguyên lý cộng.
Nguyên lý cộng được mở rộng một cách tự nhiên cho nhiều tập hợp như sau:
Giả sử {A1, A2, ..., Am} là một phân hoạch trên tập X. Khi đó ta có:
𝑁 𝑋 = 𝑁 𝐴1 + 𝑁 𝐴2 + ⋯ + 𝑁 𝐴𝑚
TOÁN RỜI RẠC

-- 13 of 43 --

14
2. BÀI TOÁN ĐẾM
2.1. NGUYÊN LÝ CỘNG
Ví dụ: cần đếm số các số nguyên trong khoảng từ 1 đến 10000 có tính chất chia
hết cho 7, ta chia tập được xét theo thứ tự tăng dần thành từng nhóm 7 phần tử
{1, 2, ..., 7}, {8, 9, ..., 14}, ...và nhận xét rằng trong mỗi nhóm, trừ nhóm cuối cùng
không đủ 7 phần tử, đều có đúng một phần tử chia hết cho 7, từ đó nhận được số
cần đếm là 10000/7 = 1428 (lấy thương nguyên).
Giả sử A là một tập con khác rỗng của X, khi đó X được phân hoạch thành 2 lớp
𝐴, ҧ	 𝐴 trong đó ҧ	 𝐴 là phần bù của A trong X, từ đó nhận được:
𝑁 𝑋 = 𝑁 𝐴 + 𝑁 ҧ	 𝐴 ℎ𝑎𝑦 𝑁 𝐴 = 𝑁 𝑋 − 𝑁 ҧ	 𝐴
Nghĩa là có thể đếm 𝑁 ҧ	 𝐴 thay cho 𝑁 𝐴 trong trường hợp đếm 𝑁 ҧ	 𝐴 thuận tiện
hơn
TOÁN RỜI RẠC

-- 14 of 43 --

15
2. BÀI TOÁN ĐẾM
2.2. NGUYÊN LÝ NHÂN
Giả sử A, B là hai tập hợp nào đấy. Ghép chúng với nhau để được tập tích . Khi đó
ta có:
𝑁 𝐴 𝑥 𝐵 = 𝑁 𝐴 . 𝑁 𝐵
Công thức trên được gọi là nguyên lý nhân.
Nguyên lý nhân được mở rộng một cách tự nhiên cho nhiều tập hợp như sau:
Giả sử 𝐴1,𝐴2, … , 𝐴𝑚 là những tập hợp nào đấy. Khi đó ta có:
𝑁 𝐴1,𝐴2, … , 𝐴𝑚 = 𝑁 𝐴1 . 𝑁 𝐴2 … 𝑁 𝐴𝑚
Nói riêng:
𝑁 𝐴𝑥𝐴𝑥 … 𝑥𝐴 = 𝑁 𝐴𝑚 = 𝑁(𝐴)𝑚
TOÁN RỜI RẠC

-- 15 of 43 --

Ví dụ: Mọi con đường đi từ A đến C đều phải đi qua cây cầu B. Số con đường
đi từ A đến cầu B là 3, số con đường đi từ cầu B đến C là 2. Hỏi từ A đến C có
mấy con đường?
Giải: một con đường đi từ A đến C có thể xem như được ghép từ 2 con đường: từ
Ađến cầu B, từ cầu B đến C. Từ đó, theo nguyên lý nhân, số con đường từ A đến C
là 3x2 = 6.
16
2. BÀI TOÁN ĐẾM
2.2. NGUYÊN LÝ NHÂN
TOÁN RỜI RẠC

-- 16 of 43 --

17
2. BÀI TOÁN ĐẾM
2.3. ĐẾM CÁC CẤU HÌNH CƠ BẢN
Đếm các chỉnh hợp
Cho A là một tập gồm n phần tử. Mỗi bộ gồm k phần tử (1<= k <= n) sắp thứ tự của
tập A được gọi là một chỉnh hợp chập k của n phần tử.
Số các chỉnh hợp chập k của n phần tử được ký hiệu là: 𝐴𝑛
𝑘
Công thức: 𝐴𝑛
𝑘 = 𝑛!
𝑛−𝑘 !
• Ví dụ, một lớp sinh viên cần phải hoàn thành việc thi 4 môn trong 6 ngày, trong đó
mỗi ngày không được thi quá một môn. Hỏi có bao nhiêu cách xếp lịch thi?
• Giải: biểu diễn mỗi lịch thi như là một bộ có thứ tự gồm 4 thành phần, thành phần
thứ i ghi nhận ngày thi môn i (i = 1, 2, 3, 4). Do không có ngày nào thi quá một môn
nên các thành phần này phải nhận các giá trị khác nhau. Từ đó ta nhận được mỗi lịch
thi là một chỉnh hợp chập 4 của 6 giá trị và số lịch thi bằng
𝐴6
4 = 6!
6 − 4 ! = 6𝑥5𝑥4𝑥3 = 360
TOÁN RỜI RẠC

-- 17 of 43 --

18
2. BÀI TOÁN ĐẾM
2.3. ĐẾM CÁC CẤU HÌNH CƠ BẢN
Đếm các hoán vị
Cho A là một tập gồm n phần tử. Mỗi cách sắp đặt có thứ tự của n phần tử của tập
A được gọi là một hoán vị của n phần tử.
Số các hoán vị của n phần tử được ký hiệu là:
Công thức: Pn = n! = n. n − 1 … 1
Quy ước 0! = 1
Ví dụ:
Cho tập A={a, b, c} khi đó các hoán vị của tập A là: abc; acb; bac; bca; cab; cba
Số các hoán vị của tập A là 3! = 6
TOÁN RỜI RẠC

-- 18 of 43 --

19
2. BÀI TOÁN ĐẾM
2.3. ĐẾM CÁC CẤU HÌNH CƠ BẢN
Đếm các hoán vị
Ví dụ: Có bao nhiêu cách xếp 5 người thành một hàng ngang sao cho A không đứng
cạnh B (A và B là hai người nào đó trong 5 người)?
Giải: Mỗi cách xếp 5 người là một hoán vị của 5 phần tử. Dựa vào vị trí của A và B, ta
có tất cả
4 trường hợp:
a) giữa A và B có 1 người
b) giữa A và B có 2 người
c) giữa A và B có 3 người
d) A và B cạnh nhau
Như thế, số cách xếp cần đếm thuộc về 3 trường hợp đầu và phần còn lại thuộc về
trường hợp cuối. Với tình huống này, ta nên đếm số cách xếp thuộc trường hợp cuối
rồi lấy tổng số trừ đi. Đây là một cách dùng nguyên ý cộng.
Tổng số cách xếp 5 vị trí là 5! = 120. Để đếm số cách xếp A cạnh B, ta đồng nhất vị trí
của A và B làm một và bài toán đưa về cách xếp 4 vị trí. Chú ý có 2 cách đồng nhất A
và B (A bên trái B và A bên phải B) vì vậy số cách xếp A đứng cạnh B là 4!2 = 48. Từ
đó nhận được số cách xếp A không cạnh B là 120 − 48 = 72.
TOÁN RỜI RẠC

-- 19 of 43 --

20
2. BÀI TOÁN ĐẾM
2.3. ĐẾM CÁC CẤU HÌNH CƠ BẢN
Đếm các tổ hợp
Cho A là một tập gồm n phần tử. Mỗi tập con gồm k phần tử (1<= k <= n) của tập A
được gọi là một tổ hợp chập k của n phần tử.
Số các tổ hợp chập k của n phần tử được ký hiệu là: 𝐶𝑛
𝑘
Công thức: 𝐶𝑛
𝑘 = 𝑛!
𝑘! 𝑛−𝑘 !
• Tính chất
 Đối xứng: 𝐶𝑛
𝑚 = 𝐶𝑛
𝑛−𝑚
 Điều kiện đầu: 𝐶𝑛
0 = 𝐶𝑛
𝑛 = 1
 Đệ quy: 𝐶𝑛
𝑚 = 𝐶𝑛−1
𝑚−1 + 𝐶𝑛−1
𝑚
TOÁN RỜI RẠC

-- 20 of 43 --

21
2. BÀI TOÁN ĐẾM
2.3. ĐẾM CÁC CẤU HÌNH CƠ BẢN
Đếm các tổ hợp
• Ví dụ: Trong vòng đấu bảng của một giải bóng đá gồm 32 đội tham gia, người
ta chia làm 8 bảng (mỗi bảng 4 đội) và thi đấu vòng tròn (1 lượt) trong mỗi bảng,
hỏi ban điều hành phải lo tổ chức bao nhiêu trận?
• Giải: luật thi đấu vòng tròn đảm bảo 2 đội cùng bảng được gặp nhau đúng
một trận. Việc lấy ra 2 đội từ 4 đội để tổ chức một trận đấu, là một tổ hợp chập 2
của 4, từ đó nhận được số trận đấu của một bảng là C4
2 = 4.3
2 = 6, và số trận đấu
của vòng bảng là 6.8 = 48.
TOÁN RỜI RẠC

-- 21 of 43 --

22
2. BÀI TOÁN ĐẾM
2.4. NGUYÊN LÝ BÙ TRỪ
Ta xét cho hai tập hợp hữu hạn A, B. Khi đó dễ dàng nhận được công thức
N A ∪ B = N A + N B − N(A ∩ B)
TOÁN RỜI RẠC

-- 22 of 43 --

23
2. BÀI TOÁN ĐẾM
2.4. NGUYÊN LÝ BÙ TRỪ
• Ta mở rộng được cho ba tập hợp A, B, C:
𝑁 𝐴 ∪ 𝐵 ∪ 𝐶
= 𝑁 𝐴 + 𝑁 𝐵 + 𝑁 𝐶 − (𝑁 𝐴 ∩ 𝐵 + 𝑁 𝐴 ∩ 𝐶 + 𝑁 𝐵 ∩ 𝐶 + 𝑁(𝐴 ∩ 𝐵 ∩ 𝐶)
Bằng cách đưa vào các ký hiệu
𝑁1 = 𝑁 𝐴 + 𝑁 𝐵 + 𝑁 𝐶
𝑁2 = 𝑁 𝐴 ∩ 𝐵 + 𝑁 𝐴 ∩ 𝐶 + 𝑁 𝐵 ∩ 𝐶
𝑁3 = 𝑁(𝐴 ∩ 𝐵 ∩ 𝐶)
Ta có thể mở rộng cho các tập hợp 𝐴1,𝐴2, … , 𝐴𝑚 nhờ quy nạp như sau:
𝑁(𝐴1 ∪ 𝐴2 ∪ ⋯ ∪ 𝐴𝑚 = 𝑁1 − 𝑁2 + ⋯ + (−1)𝑚−1𝑁𝑚
, trong đó các 𝑁𝑘 𝑘 = 1,2, … , 𝑚 được xác định từ các công thức 𝑁𝑘 = ∑𝑁(𝐴𝑖1 ∩
𝐴𝑖2 ∩ ⋯ ∩ 𝐴𝑖𝑘) với tổng được lấy theo các tổ hợp (𝑖1, 𝑖2, … , 𝑖𝑘) của tập m chỉ số {1, 2,
...,m}
TOÁN RỜI RẠC

-- 23 of 43 --

24
2. BÀI TOÁN ĐẾM
2.4. NGUYÊN LÝ BÙ TRỪ
• Ví dụ. Đếm xem có bao nhiêu có bao nhiêu số nguyên từ 1 đến 10000 thỏa mãn tính chất không
chia hết cho bất cứ số nào trong các số 3, 4 và 7.
• Giải. Gọi X là tập các số nguyên từ 1 đến 10000, số lượng của nó là N(X) = 10000. Trên X, xét
các tính chất: A1 − chia hết cho 3, A2 − chia hết cho 4 và A3 − chia hết cho 7. Bài toán được đưa về
việc xác định số của nguyên lý bù trừ với 3 tính chất A1, A2, A3 cho trên X, ta được:
ഥ	𝑁 = 𝑁 − 𝑁1 + 𝑁2 − 𝑁3
trong đó: 𝑁1 = 𝑁 𝐴1 + 𝑁 𝐴2 + 𝑁 𝐴3 , 𝑁2 = 𝑁 𝐴1 ∩ 𝐴2 + 𝑁 𝐴1 ∩ 𝐴3 + 𝑁 𝐴2 ∩ 𝐴3 ,
𝑁3 = 𝑁 𝐴1 ∩ 𝐴2 ∩ 𝐴3
Nhận xét rằng N(A1) là số các số nguyên từ 1 đến 10000 chia hết cho 3, ta được giá trị này bằng
10000/3 = 3333 (lấy thương nguyên), tương tự N(A2) = 10000/4 = 2500, N(A3) = 10000/7 = 1428 và
nhận được N1 = 3333 + 2500 + 1428 = 7261.
𝑁 𝐴1 ∩ 𝐴2 là số các số nguyên từ 1 đến 10000 vừa chia hết cho 3, vừa chia hết cho 4, nghĩa là chia
hết cho 12, được tính bằng 10000/12 = 833. Cũng vậy 𝑁 𝐴2 ∩ 𝐴3 là số các số nguyên từ 1 đến 10000
chia hết cho 3.7 = 21 được tính bằng 10000/21 = 476 và 𝑁 𝐴1 ∩ 𝐴3 là số các số nguyên từ 1 đến
10000 chia hết cho 4.7 = 28 được tính bằng 10000/28 = 357. Ta được N2 = 833 + 476 + 357 = 1666.
Tương tự 𝑁3 = 𝑁 𝐴1 ∩ 𝐴2 ∩ 𝐴3 là số các số nguyên từ 1 đến 10000 chia hết cho 3.4.7 = 84 được tính
bằng 10000/84 = 119.
Cuối cùng ta nhận được ഥ	𝑁 = 𝑁 − 𝑁1 + 𝑁2 − 𝑁3 = 10000 − 7261 + 1666 − 119 = 4286
TOÁN RỜI RẠC

-- 24 of 43 --

25
2. BÀI TOÁN ĐẾM
2.5. KỸ THUẬT QUY NẠP
• Ví dụ 1: Trên mặt phẳng kẻ n đường thẳng sao cho
không có hai đường nào song song và không có ba
đường nào đồng quy. Đếm số phần mặt phẳng được
chia.
• Giải.
Lúc ban đầu, khi không có đường thẳng nào, mặt
phẳng gồm 1 phần,
Khi kẻ một đường thẳng, số phần mặt phẳng là 2,
Khi kẻ thêm đường thẳng thứ hai, số phần mặt
phẳng là 4,
Khi vẽ thêm đường thẳng thứ ba, cắt tất cả hai
đường thẳng cũ và không đi qua các giao điểm cũ,
số phần mặt phẳng là 7, ...
Bằng cách đếm trực tiếp số phần mặt phẳng được
chia trong các trường hợp n = 1, 2, 3, ... ta khó nhận
diện được môt quy luật nào để có một lập luận khả dĩ
dẫn đến một công thức tường minh.
TOÁN RỜI RẠC

-- 25 of 43 --

26
2. BÀI TOÁN ĐẾM
2.5. KỸ THUẬT QUY NẠP
• Giải (tiếp theo)
Ký hiệu Sn-1 là số phần mặt phẳng được chia khi kẻ n − 1 đường thẳng Bây giờ
ta kẻ thêm đường thẳng thứ n sao cho đường thẳng này cắt tất cả các đường
thẳng cũ và không đi qua các giao điểm cũ. Khi đó số phần mặt phẳng được
chia là Sn. Nhận xét rằng, đường thẳng mới vẽ cắt tất cả n − 1 đường thẳng cũ
tại những giao điểm riêng biệt, từ đó nhận được số giao điểm mới là n − 1 và
điều này kéo theo số phần mặt phẳng được thêm là n. Như vậy giữa giá trị Sn
và Sn-1 có mối liên hệ đơn giản sau:
𝑆𝑛 = 𝑆𝑛−1 + 𝑛 𝑛 = 1,2, …
Công thức trên là công thức truy hồi, nó là mối liên hệ cho phép xác định 𝑆𝑛 từ
𝑆𝑛−1
TOÁN RỜI RẠC

-- 26 of 43 --

• Như đã thấy trong các mục trước, bên cạnh những bài toán đếm đơn giản, có
những bài toán đếm mà việc tìm một công thức cho nó (ngay cả truy hồi) là rất khó
khăn, thậm chí lâm vào bế tắc vì còn chưa biết có tồn tại một công thức như thế hay
không.
• Trong những trường hợp như vậy, thay vì phải đi tìm công thức, người ta xây
dựng một thuật toán cho phép “vét cạn” các cấu hình cần đếm. Việc liệt kê các cấu
hình cần phải đảm bảo không bỏ sót và không trùng lặp.
• Mỗi lần đưa ra được một cấu hình ta lại đếm chúng. Như vậy, kết quả đếm sẽ
được tìm thấy khi việc liệt kê kết thúc. Công việc “nhàm chán” này được giao cho
máy tính thi hành bằng việc cài đặt một chương trình thực hiện thuật toán liệt kê đã
xây dựng
27
2. BÀI TOÁN ĐẾM
2.6. ĐẾM BẰNG LẬP TRÌNH
TOÁN RỜI RẠC

-- 27 of 43 --

28
2. BÀI TOÁN ĐẾM
2.6. ĐẾM BẰNG LẬP TRÌNH
• Để làm ví dụ, ta giải lại bài toán cho trong ví dụ 1 của mục 2.4 (nguyên lý bù trừ): “đếm
số các số nguyên từ 1 đến 10000 thỏa mãn điều kiện không chia hết cho các số 3, 4 và 7”.
Thuật toán đếm đơn giản như sau:
• Duyệt các số nguyên i từ 1 đến 10000
• Với mỗi số nguyên i được duyệt, kiểm tra tính chia hết của i cho các số 3, 4 và 7, nếu
cả ba phép chia này có dư thì đếm i
• Khi kết thúc duyệt, ta nhận được giá trị đếm
TOÁN RỜI RẠC
Viết cụ thể chương trình trên Pascal:
Begin
dem:=0;
for i:=1 to 10000 do
if (i mod 3 <>0) and (i mod 4 <>0) and (i mod 7 <>0) then
inc (dem);
End;

-- 28 of 43 --

TOÁN RỜI RẠC 29
3. BÀI TOÁN TỒN TẠI

-- 29 of 43 --

3. BÀI TOÁN TỒN TẠI
• Phương pháp phản chứng
• Nguyên lý Dirichlet
• Hệ đại diện phân biệt
• Giải bài toán tồn tại bằng lập trình
• Bài toán 36 sỹ quan và bài toán 4 màu
30
TOÁN RỜI RẠC

-- 30 of 43 --

31
3. BÀI TOÁN TỒN TẠI
3.1. PHƯƠNG PHÁP PHẢN CHỨNG
• Phương pháp phản chứng cho ta một cách gián tiếp chỉ ra sự tồn tại cấu hình mà không
cần xây dựng cụ thể cấu hình đó. Theo cách này, từ nội dung bài toán, ta cố gắng thiết lập
một mệnh đề sao cho việc chứng minh mệnh đề này đúng kéo theo sự tồn tại của cấu hình
và sau đó dùng phản chứng để chứng minh mệnh đề này đúng.
• Để minh họa, ta xét ví dụ dưới đây.
• Ví dụ 1: Cho 7 đoạn thẳng mà độ dài của chúng nằm trong khoảng từ 10 đến 100 (tính
theo đơn vị độ dài nào đấy). Chứng minh rằng luôn tìm được 3 đoạn để có thể ghép thành
một tam giác.
• Giải.
 Để 3 đoạn thẳng ghép được thành tam giác, cần và đủ là độ dài của đoạn dài nhất phải
nhỏ hơn tổng độ dài của hai đoạn kia.
 Ta sắp lại 7 đoạn này theo chiều tăng dần của độ dài và gọi a1, a2,..., a7 là dãy dộ dài
sau khi được sắp. Khi đó, theo giả thiết ta có dãy bất đẳng thức 10 ≤ a1 ≤ a2 ≤ ... ≤ a7 ≤
100. TOÁN RỜI RẠC

-- 31 of 43 --

Giải (tiếp theo)
 Việc tìm được 3 đoạn thỏa mãn điều kiện đã nêu được suy ra từ giá trị đúng của
mệnh đề:
 Bây giờ ta chứng minh mệnh đề này đúng bằng cách dùng phản chứng. Giả sử
ngược lại, ta có mệnh đề phủ định của nó là đúng: Khi đó, ta nhận được các bất
đẳng thức sau:
a3 ≥ a1 + a2 ≥ 20
a4 ≥ a2 + a3 ≥ 30
a5 ≥ a3 + a4 ≥ 50
a6 ≥ a4 + a5 ≥ 80
a7 ≥ a5 + a6 ≥ 130
 Bất đẳng thức cuối cùng a7 ≥ 130 mâu thuẫn với giả thiết a7 ≤ 100 , ta được điều
cần chứng minh.
32
3. BÀI TOÁN TỒN TẠI
3.1. PHƯƠNG PHÁP PHẢN CHỨNG
TOÁN RỜI RẠC

-- 32 of 43 --

• Ví dụ 2: Chứng minh rằng không có mạng máy tính nào gồm 31 máy thỏa mãn
điều kiện mỗi máy của mạng được nối với đúng với 5 máy khác.
• Giải: Giả sử mạng đó là tồn tại. Đếm tất cả kênh nối của mạng này bằng nhận
xét khi đếm các kênh nối với từng máy rồi cộng lại, mỗi kênh sẽ được tính 2 lần, ta
được số kênh nối là 31 × 5/2. Kết quả thu được không phải là số nguyên và đấy là
điều vô lý.
33
3. BÀI TOÁN TỒN TẠI
3.1. PHƯƠNG PHÁP PHẢN CHỨNG
TOÁN RỜI RẠC

-- 33 of 43 --

34
3. BÀI TOÁN TỒN TẠI
3.2. NGUYÊN LÝ DRICHLET
• Định lý. Nếu ta chia một tập hợp n phần tử thành nhiều lắm là k lớp thì chắc
chắn tìm được một lớp có số phần tử ít nhất là n/k.
• Việc chứng minh bằng phản chứng là đơn giản: giả sử mọi lớp đều có số
phần tử nhỏ hơn n/k thì tất cả các lớp cộng lại có số phần tử nhỏ hơn n.
• Nguyên lý trên hay được dùng trong trường hợp riêng với phát biểu: “nếu nhốt
n con chim bồ câu vào ít hơn n lồng thì chắc chắn có lồng chứa từ 2 con trở lên”.
Vì thế nguyên lý này còn có tên gọi là nguyên lý lồng chim bồ câu.
• Hiện nay, định lý vừa phát biểu được mang tên nguyên lý Dirichlet, tên nhà
toán học Đức vào thế kỷ 19, để kỷ niệm nhiều công trình xuất sắc của ông, trong
đó có nhiều chứng minh, ông đã vận dụng một cách khéo léo nguyên lý này.
TOÁN RỜI RẠC

-- 34 of 43 --

Dưới đây là một số ví dụ minh họa cho việc dùng nguyên lý Dirichlet.
• Ví dụ 1: có cùng sinh nhật
 Giải: Thật vậy, một năm dương lịch có nhiều nhất 366 ngày (kể cả năm
nhuận). Số này được phân bổ cho 367 người vì vậy có ít nhất một ngày chung
cho hai người trở lên.
• Ví dụ 2: Một lớp mẫu giáo gồm 33 cháu tập tô mầu một bức tranh gồm 5 đồ vật
bằng bút chì xanh/đỏ (mỗi đồ vật tô thuần nhất một mầu). Chứng minh rằng luôn tìm
được ít nhất hai cháu tô mầu giống hệt nhau.
 Giải: Một cách tô mầu 5 đồ vật bằng bút chì xanh/đỏ là một chỉnh hợp lặp
chập 5 của 2, vì thế số cách tô mầu bằng 25 = 32. Có 32 cách tô mầu cho 33
cháu, vậy ít nhất có hai cháu có cùng cách tô.
35
3. BÀI TOÁN TỒN TẠI
3.2. NGUYÊN LÝ DRICHLET
TOÁN RỜI RẠC

-- 35 of 43 --

Xét một họ tập {S1, S2, ..., Sm} nào đấy (các Si không nhất thiết khác nhau). Ta
gọi một bộ có thứ tự (a1, a2, ..., am) là một hệ đại diện phân biệt của họ tập đã
cho nếu ai thuộc Si và ai ≠ aj (i ≠ j). Thành phần ai của hệ được gọi là đại diện cho
tập Si.
 Ví dụ:Cho họ S1 = {2, 5}, S2 = {2, 5}, S3 = {1, 2, 3, 4}, S4 = {1, 2, 5}.
Khi đó có thể thấy (2, 5, 3, 1) là một hệ đại diện phân biệt của họ đã cho. Cũng có
thể thấy một hệ đại diện phân biệt khác là (5, 2, 4, 1). Thay trong họ trên, tập S4 =
{2, 5} (giữ nguyên các tập khác), ta được một họ không có hệ đại diện phân biệt
nào vì không đủ 3 đại diện khác nhau cho 3 tập S1 = S2 = S3 = {2, 5}.
36
3. BÀI TOÁN TỒN TẠI
3.3. HỆ ĐẠI DIỆN PHÂN BIỆT
TOÁN RỜI RẠC

-- 36 of 43 --

37
3. BÀI TOÁN TỒN TẠI
3.3. HỆ ĐẠI DIỆN PHÂN BIỆT
Định lý Hall: Để họ tập {S1, S2, ..., Sm} có hệ đại diện phân biệt, cần và đủ là các
bất đẳng thức sau được thỏa mãn:
𝑁 𝑆𝑖1 ∪ 𝑆𝑖2 ∪ ⋯ ∪ 𝑆𝑖𝑘 ≥ 𝑘
trong đó (i1, i2, ..., ik) là một tổ hợp chập k của tập chỉ số {1, 2, ..., m}, 1 ≤ k ≤ m.
Điều kiện là cần được chứng minh tương đối hiển nhiên: nếu có một bất đẳng thức
ngược lại
𝑁 𝑆𝑖1 ∪ 𝑆𝑖2 ∪ ⋯ ∪ 𝑆𝑖𝑘 < 𝑘
với một nhóm tập nào đó thì không thể tìm được k đại diện khác nhau cho các tập
này.
TOÁN RỜI RẠC

-- 37 of 43 --

Một số cấu hình đã biết có thể đưa về dạng hệ đại diện phân biệt như chỉ ra dưới
đây:
• Một chỉnh hợp chập k của S = {1, 2, ..., n} (k ≤ n), là một hệ đại diện phân biệt
của họ S1 = S2 = ... = Sk (= S). Nói riêng, một hoán vị của S là một hệ đại diện
phân biệt của họ S1 = S2 = ... = Sn (= S).
• Một mất thứ tự của S = {1, 2, ..., n}, tức là một hoán vị a1, a2, ..., an của S thỏa
mãn ai ≠ i với mọi i (xem bài toán bỏ thư), là một hệ đại diện phân biệt của họ S1 =
S − {1}, S2 = S − {2}, ..., Sn = S − {n}.
• Một phân bố của S = {1, 2, ..., n}, tức là một song ánh F từ S vào chính nó thỏa
mãn F(i) ≠ i và F(i) ≠ i + 1 (xem bài toán xếp khách của Lucas), là một hệ đại diện
phân biệt của họ S1 = S − {1, 2}, S2 = S − {2, 3}, ..., Sn = S − {n, 1}.
38
3. BÀI TOÁN TỒN TẠI
3.3. HỆ ĐẠI DIỆN PHÂN BIỆT
TOÁN RỜI RẠC

-- 38 of 43 --

Bài toán này do Euler đề xuất dưới dạng một bài toán đố vui: ”Có 6 trung đoàn, mỗi
trung đoàn cử 6 sỹ quan mang 6 cấp bậc khác nhau: thiếu úy, trung úy, đại úy,
thiếu tá, trung tá, đại tá, về dự duyệt binh. Hỏi có thể xếp 36 sỹ quan này vào một
đội hình hình vuông 6 hàng, 6 cột sao cho nhìn theo bất cứ một hàng nào cũng
như nhìn theo bất cứ một cột nào ta đều thấy 6 người thuộc 6 trung đoàn khác
nhau và mang 6 cấp bậc khác nhau”.
Euler dùng 6 chữ cái lớn đầu tiên A, B, C, D, E, F để chỉ trung đoàn và 6 chữ cái
nhỏ tương ứng a, b, c, d, e, f để chỉ cấp bậc. Như thế mỗi sỹ quan được biểu diễn
bằng một cặp chữ cái, một lớn chỉ trung đoàn và một nhỏ chỉ cấp bậc, chẳng hạn
các sỹ quan Ab, Ed, ... và bài toán xếp sỹ quan trở thành bài toán xếp chữ. Cũng
vì cách biểu diễn này mà bài toán còn có tên gọi là bài toán về hình vuông la tinh
trực giao.
39
3. BÀI TOÁN TỒN TẠI
3.4. BÀI TOÁN 36 SỸ QUAN
TOÁN RỜI RẠC

-- 39 of 43 --

Cấp 6 trong bài toán vừa phát biểu không phải là ngẫu nhiên. Với cấp 2, ta dễ
dàng duyệt tất cả các cách xếp và kết quả là không có một cách xếp nào thỏa
mãn yêu cầu. Ba hình dưới đây cho các cách xếp tương ứng với các cấp 3, 4
và 5:
Euler đã mất rất nhiều công sức để xếp cho trường hợp cấp 6 nhưng không thành
công vì thế ông đã đưa ra giả thuyết là cách xếp này không tồn tại . 40
3. BÀI TOÁN TỒN TẠI
3.4. BÀI TOÁN 36 SỸ QUAN
TOÁN RỜI RẠC

-- 40 of 43 --

• Một nguyên tắc được dùng cho việc tô mầu bản đồ là hai nước cạnh nhau phải tô
mầu khác nhau. Vấn đề đặt ra là với số mầu ít nhất là bao nhiêu để có thể tô được
mọi bản đồ?
• Sau khi bài toán được phát biểu, người ta đã chứng minh được rằng với 5 mầu là
đủ tô mọi bản đồ, ngoài ra người ta cũng chỉ ra được một ví dụ mà với 3 mầu thì
không đủ tô như hình vẽ dưới đây:
• Từ đó, bài toán 4 mầu được phát biểu như sau: “với 4 mầu có đủ tô mọi bản đồ hay
không?” 41
3. BÀI TOÁN TỒN TẠI
3.5. BÀI TOÁN 4 MẦU
3
1	4
2
TOÁN RỜI RẠC

-- 41 of 43 --

Kenneth Appel và Wolfgang Haken, hai nhà toán học Mỹ, hoàn thành việc chứng
minh của mình vào năm 1976, trong đó khẳng định rằng mọi bản đồ đều được tô
với ít nhất 4 mầu. Hai ông đã chứng tỏ rằng nếu có một phản ví dụ về một bản đồ
mà 4 mầu không đủ tô thì nó phải thuộc về khoảng gần 2000 loại khác nhau và
bằng sự hỗ trợ của máy tính, họ đã chỉ ra rằng không có loại nào dẫn đến phản ví
dụ cả. Trong chứng minh của mình, hai ông đã dùng hơn 1000 giờ máy.
42
3. BÀI TOÁN TỒN TẠI
3.5. BÀI TOÁN 4 MẦU
TOÁN RỜI RẠC

-- 42 of 43 --

TÓM LƯỢC CUỐI BÀI
Các bạn cần ghi nhớ các vấn đề sau :
• Một số cấu hình cơ bản của lý thuyết tổ hợp
• Bài toán đếm và bài toán tồn tại
• Sử dụng những nguyên lý đếm cơ bản: nguyên lý cộng, nguyên lý nhân và
nguyên lý bù trừ trong việc đếm các cấu hình cơ bản.
• Hiểu phương pháp và cách giải quyết bài toán đếm bằng kỹ thuật quy nạp.
• Sử dụng phương pháp phản chứng, nguyên lý Dirichlet và lý thuyết về hệ đại
diện phân biệt trong việc giải quyết bài toán tồn tại.
• Giải bài toán đếm và toán tồn tại bằng lập trình
43
TOÁN RỜI RẠC

-- 43 of 43 --
