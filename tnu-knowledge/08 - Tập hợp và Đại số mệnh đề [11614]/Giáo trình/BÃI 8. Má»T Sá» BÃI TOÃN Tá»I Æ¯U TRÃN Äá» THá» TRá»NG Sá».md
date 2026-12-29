---
tags: [eTNU, 08 - Tập hợp và Đại số mệnh đề [11614]]
---

# BÃI 8. Má»T Sá» BÃI TOÃN Tá»I Æ¯U TRÃN Äá» THá» TRá»NG Sá»

BÀI 8
MỘT SỐ BÀI TOÁN TỐI ƯU TRÊN
ĐỒ THỊ TRỌNG SỐ
TOÁN RỜI RẠC 1

-- 1 of 30 --

TÌNH HUỐNG DẪN NHẬP
TOÁN RỜI RẠC 2
Một mạng hàng không gồm 6 sân bay đặt tại 6 thành phố A, B, C, D, E, F và
một số tuyến bay giữa các sân bay cùng với giá vé tương ứng:
Một hành khách muốn đi từ thành phố F đến thành phố C.
Câu hỏi đặt ra là, Hãy giúp vị hành khách đó chọn hành trình có tổng chi phí(chỉ tính
giá vé) là nhỏ nhất?

-- 2 of 30 --

MỤC TIÊU
TOÁN RỜI RẠC 3
Sau khi học bài này, các bạn có thể:
• Hiểu rõ thế nào là đồ thị có trọng số.
• Biểu diễn được đồ thị có trọng số trên máy tính.
• Sử dụng được thuật toán Kruskal, thuật toán Prim để tìm cây khung nhỏ nhất.
• Sử dụng được thuật toán Dijkstra để tìm đường đi ngắn nhất.

-- 3 of 30 --

NỘI DUNG
TOÁN RỜI RẠC 4
• Định nghĩa đồ thị có trọng số
• Bài toán tìm cây khung nhỏ nhất
• Bài toán tìm đường đi ngắn nhất

-- 4 of 30 --

1. ĐỒ THỊ CÓ TRỌNG SỐ
TOÁN RỜI RẠC 5

-- 5 of 30 --

1. ĐỒ THỊ CÓ TRỌNG SỐ
TOÁN RỜI RẠC 6
Bài toán tối ưu trên mô hình đồ thị thường được phát biểu một cách hình thức như
sau:
Tìm cấu hình X (gồm một số cạnh của đồ thị thỏa mãn những điều kiện nào đó)
sao cho trọng số của X, ký hiệu W(X), đạt được nhỏ nhất (bài toán tìm min) nếu
trọng số mang ý nghĩa chi phí, hoặc lớn nhất (bài toán tìm max) nếu trọng số mang
ý nghĩa lợi nhuận.

-- 6 of 30 --

TOÁN RỜI RẠC 7
• Định nghĩa: Đồ thị G = (V,E) gọi là đồ thị có trọng số (hay chiều dài, trọng lượng)
nếu mỗi cạnh(cung) e được gán với một số thực w(e).Ta gọi w(e) là trọng lượng
của e.
• Một cách hình thức, đồ thị có trọng số G được xem như một bộ ba (V, E, W), trong
đó V là tập đỉnh, E là tập cạnh và W là trọng số.
1. ĐỒ THỊ CÓ TRỌNG SỐ
1.1. ĐỊNH NGHĨA ĐỒ THỊ CÓ TRỌNG SỐ

-- 7 of 30 --

TOÁN RỜI RẠC 8
Ma trận trọng số:
Cho G = (V, E), V = {v1,v2,…,vn} là đồ thị có trọng số. Ma trận trọng số của G là
ma trận W= (wij) xác định như sau:
ijw = 0
W(𝑣𝑖, 𝑣𝑗) 𝑘ℎ𝑖(𝑣𝑖, 𝑣𝑗) ∊ 𝐸
𝑘ℎ𝑖(𝑣𝑖, 𝑣𝑗) ∉ 𝐸
1. ĐỒ THỊ CÓ TRỌNG SỐ
1.2. CÁCH BIỂU DIỄN TRÊN MÁY TÍNH

-- 8 of 30 --

TOÁN RỜI RẠC 9
Danh sách cạnh – trọng số:
• Danh sách cạnh được mô tả mỗi phần tử là một cặp đỉnh (có thứ tự nếu
• đồ thị là có hướng).
• Bây giờ mỗi phần tử của danh sách cạnh, ta bổ sung thêm một trường thứ ba ghi
nhận trọng số cạnh tương ứng.
• Khi đó ta nhận được danh sách cạnh – trọng số của đồ thị đã cho.
• Một đồ thị có trọng số được hoàn toàn xác định khi biết danh sách cạnh- trọng số
của nó và ngược lại.
1. ĐỒ THỊ CÓ TRỌNG SỐ
1.2. CÁCH BIỂU DIỄN TRÊN MÁY TÍNH

-- 9 of 30 --

TOÁN RỜI RẠC 10
Danh sách k ề – trọng số:
• Danh sách kề của mỗi đỉnh bao gồm các đỉnh kề với đỉnh đó.
• Bây giờ ta thêm vào mỗi phần tử của danh sách này, trọng số của cạnh tương
ứng.
• Khi đó ta nhận được danh sách kề - trọng số của đỉnh đang xét.
• Tập hợp các danh sách kề-trọng số của tất cả các đỉnh của đồ thị được gọi là
danh sách kề - trọng số của đồ thị.
• Một đồ thị có trọng số được hoàn toàn xác định khi biết danh sách kề- trọng số
của nó và ngược lại.
1. ĐỒ THỊ CÓ TRỌNG SỐ
1.2. CÁCH BIỂU DIỄN TRÊN MÁY TÍNH

-- 10 of 30 --

2. TÌM CÂY KHUNG NHỎ NHẤT
TOÁN RỜI RẠC 11

-- 11 of 30 --

2. TÌM CÂY KHUNG NHỎ NHẤT
TOÁN RỜI RẠC 12

-- 12 of 30 --

TOÁN RỜI RẠC 13
• Cho một đồ thị vô hướng liên thông có trọng số:
G = (V, E, W)
trong đó V là tập đỉnh, E là tập cạnh và W là trọng số.
Với mỗi cây khung T của G, ta định nghĩa trọng số của T là W(T) xác định bởi tổng
trọng số các cạnh thuộc T:
• Bài toán đặt ra là tìm cây khung T của G sao cho W(T) là nhỏ nhất. Cây khung
tìm được, được gọi là cây khung nhỏ nhất của đồ thị đã cho.
W 𝑇 = ෍
𝑒∈𝑇
𝑊(𝑒)
2. TÌM CÂY KHUNG NHỎ NHẤT
2.1. PHÁT BIỂU BÀI TOÁN

-- 13 of 30 --

• Thuật toán do Joshep Kruskal đưa ra năm 1956.
• Kết nạp dần các cạnh vào cây khung sao cho cạnh mới kết nạp không tạo thành
một chu trình đối với những cạnh đã được nạp.
• Tại mỗi bước kết nạp, Kruskal chọn cạnh có độ đo nhỏ nhất trong những cạnh
chưa được xét.
• Quá trình kết thúc khi kết nạp được n−1 cạnh (n là số đỉnh của đồ thị).
• Mặc dù mang ý tưởng tham lam (tối ưu trong từng bước) nhưng thuật toán
Kruskal cho lời giải đúng.
TOÁN RỜI RẠC 14
2. TÌM CÂY KHUNG NHỎ NHẤT
2.2. THUẬT TOÁN KRUSKAL

-- 14 of 30 --

TOÁN RỜI RẠC 15
Ví dụ: Xét đồ thị vô hướng có trọng số:
• Sắp xếp danh sách cạnh của đồ thị theo chiều tăng dần của độ đo: AF, BD, EF,
AE, CD, BC, ED, AB, AD.
• Lần lượt chọn từng cạnh theo thứ tự đã sắp để nạp vào cây khung sao cho
cạnh được nạp không được tạo thành chu trình với những cạnh đã thuộc cây
khung.
• Khi được 5 cạnh thì ta nhận được cây khung nhỏ nhất.
• Kết quả nhận được gồm các cạnh: AF, BD, EF, (bỏ qua AE), CD, (bỏ qua BC)
và ED với độ đo tổng cộng là: 3 + 3 + 4 + 5 + 7 = 22.
2. TÌM CÂY KHUNG NHỎ NHẤT
2.2. THUẬT TOÁN KRUSKAL

-- 15 of 30 --

TOÁN RỜI RẠC 16
• Thuật toán được đưa ra bởi Joshep Prim vào năm 1957.
• Kết nạp dần các cạnh vào cây khung, cạnh được nạp là cạnh phải có một đỉnh
nào đó đã thuộc cây khung còn đỉnh kia thì không phải và là cạnh có độ đo nhỏ
nhất trong những cạnh thỏa mãn điều kiện này.
• Điều kiện của cạnh được nạp trong thuật toán Prim đảm bảo cạnh này không
tạo thành chu trình với bất cứ những cạnh nào đã nạp.
• Để cài đặt thuật toán Prim, người ta dùng kỹ thuật gán nhãn cho mỗi đỉnh. Nhãn
của mỗi đỉnh u gồm hai thành phần, ký hiệu là a(u) và b(u), trong đó a(u) ghi
nhận đỉnh sẽ nối với u để tạo thành cạnh còn b(u) ghi nhận độ đo của ạnh này.
2. TÌM CÂY KHUNG NHỎ NHẤT
2.3. THUẬT TOÁN PRIM

-- 16 of 30 --

TOÁN RỜI RẠC 17
Khi đó, các bước của thuật toán Prim có thể phát biểu cụ thể như sau:
• Bước 1. Khởi tạo: chọn đỉnh xuất phát s (tùy ý), gán nhãn cho mọi đỉnh u theo
công thức: a(u) := s; b(u) := W(s, u). Cây khung T lúc ban đầu chưa có cạnh nào.
Tập đỉnh còn lại U bao gồm mọi đỉnh ngoại trừ s (s là đỉnh đầu tiên vào cây
khung).
• Bước 2. Kiểm tra điều kiện dừng: Nếu U rỗng (tất cả các đỉnh đã vào cây khung)
thì kết thúc, T là cây khung nhỏ nhất cần tìm. Trái lại sang bước 3.
• Bước 3. Kết nạp: chọn u* trong U sao cho b(u*) đạt nhỏ nhất trong tập {b(u), u
thuộc U}, sau đó kết nạp cạnh (a(u*), u* ) vào T và loại u* ra khỏi U (u* đã vào cây
khung).
• Bước 4. Sửa nhãn: với mọi đỉnh u thuộc U, thực hiện quy tắc sửa nhãn sau đây:
nếu u thỏa mãn b(u) > W(u*, u) thì sửa nhãn u theo công thức: a(u) := u*, b(u) :=
W(u*, u). Sau đó quay về bước 2 để thực hiện lần lặp mới.
2. TÌM CÂY KHUNG NHỎ NHẤT
2.3. THUẬT TOÁN PRIM

-- 17 of 30 --

TOÁN RỜI RẠC 18
Ví dụ: Xét đồ thị vô hướng cho bởi ma trận trọng số W:
Trong đó W đã được bổ sung đầy đủ (ký hiệu ∞ chỉ giá trị cực lớn). Tìm cây khung
ngắn nhất với thuật toán PRIM?
2. TÌM CÂY KHUNG NHỎ NHẤT
2.3. THUẬT TOÁN PRIM

-- 18 of 30 --

TOÁN RỜI RẠC 19
• Chọn đỉnh đầu tiên vào cây khung là A.
• Kết quả tính toán theo từng bước của thuật toán được ghi vào bảng sau (mỗi
cột của bảng ứng với một đỉnh được xét, mỗi dòng của bảng ứng với các nhãn
của đỉnh trong từng bước tính, đỉnh nào được chọn có dấu *, đỉnh nào bị loại
(không tham gia xét tiếp) các dòng sau bỏ trắng)
• Kết quả nhận được cây khung nhỏ nhất gồm các cạnh AF, FE, ED, DC và DB
với độ đo bằng 3 + 4 + 7 + 3 + 5 = 22.
2. TÌM CÂY KHUNG NHỎ NHẤT
2.3. THUẬT TOÁN PRIM

-- 19 of 30 --

TOÁN RỜI RẠC 20
• Cây khung nhỏ nhất được tìm là không duy nhất ngay cả khi dùng Kruskal hay
Prim vì có nhiều khả năng chọn cạnh (hay đỉnh) được kết nạp.
• Khi dùng Kruskal hay Prim, không cần kiểm tra trước tính liên thông của đồ thị
(để đảm bảo sự tồn tại của cây khung). Nếu duyệt hết danh sách cạnh mà
không kết nạp đủ n−1 cạnh (Kruskal) hay phải kết nạp cạnh có độ đo ∞ (Prim)
vào cây khung thì đồ thị đang xét là không liên thông.
• Không có giả thiết gì về dấu của trọng số, vì thế thuật toán Kruskal hay Prim
cũng được dùng để tìm cây khung lớn nhất (bằng cách đổi dấu lại trọng số).
2. TÌM CÂY KHUNG NHỎ NHẤT
2.4. CÁC CHÚ Ý

-- 20 of 30 --

3. TÌM ĐƯỜNG ĐI NGẮN NHẤT
TOÁN RỜI RẠC 21

-- 21 of 30 --

3. TÌM ĐƯỜNG ĐI NGẮN NHẤT
TOÁN RỜI RẠC 22

-- 22 of 30 --

TOÁN RỜI RẠC 23
• Cho một đồ thị (có hướng hoặc vô hướng), có trọng số:
G = (V, E, W)
trong đó V là tập đỉnh, E là tập cạnh và W là trọng số.
Trọng số của đường đi P từ đỉnh s đến đỉnh t, ký hiệu W(P), được định nghĩa là tổng
trọng số các cạnh thuộc P:
W(P) = ∑ W(e)
• Đường đi P được gọi là đường đi ngắn nhất từ đỉnh s đến đỉnh t nếu tổng trọng
số của nó là nhỏ nhất.
3. TÌM ĐƯỜNG ĐI NGẮN NHẤT
3.1. PHÁT BIỂU BÀI TOÁN

-- 23 of 30 --

TOÁN RỜI RẠC 24
• Một thuật toán nổi tiếng của nhà toán học người Hà lan E.Dijkstra đề xuất
năm 1959 giải bài toán đường đi ngắn nhất trong trường hợp trọng số không
âm (phù hợp với ý nghĩa của trọng số là chi phí).
• Để cài đặt thuật toán Dijkstra, người ta dùng kỹ thuật gán nhãn cho mỗi đỉnh.
Nhãn này gồm hai thành phần a(u) và b(u), trong đó a(u) ghi nhận đỉnh trước
u trên đường đi và b(u) ghi nhận độ dài của đường đi này.
3. TÌM ĐƯỜNG ĐI NGẮN NHẤT
3.2. THUẬT TOÁN DIJKSTRA

-- 24 of 30 --

TOÁN RỜI RẠC 25
Nội dung chi tiết của thuật toán Dijkstra được phát biểu như sau:
• Bước 1. Khởi tạo: xuất phát từ đỉnh s, gán nhãn cho mọi đỉnh u theo công thức:
 a(u) := s;
 b(u) := W(s, u).Tập U các đỉnh có nhãn tạm thời bằng toàn bộ tập đỉnh trừ đỉnh
s.
Đỉnh s là đỉnh cố định đầu tiên và được ghi nhận bằng phép gán p:= s.
• Bước 2. Kiểm tra điều kiện dừng: nếu U rỗng thì kết thúc, tất cả các đường đi
ngắn nhất từ s đều được tìm xong. Trái lại sang bước 3.
3. TÌM ĐƯỜNG ĐI NGẮN NHẤT
3.2. THUẬT TOÁN DIJKSTRA

-- 25 of 30 --

TOÁN RỜI RẠC
26
• Bước 3. Sửa nhãn: với mọi đỉnh u thuộc U, nếu u thỏa mãn b(u) > b(p) + W(p,
u) thì sửa nhãn u theo công thức:
 a(u) := p;
 b(u) := b(p) + W(p, u).
Đây thực chất là việc điều chỉnh đường đi: nếu đường đi đang xét từ s đến u dài
hơn độ dài đường đi (ngắn nhất) từ s đến p cộng với độ dài cạnh từ p đến u thì
phải thay đường đi cũ bằng đường đi này.
• Bước 4. Cố định nhãn: tìm p thuộc U thỏa mãn b(p) là nhỏ nhất trên tập
{b(u), u thuộc U} (p là đỉnh cố định mới) và loại p ra khỏi U. Quay lại bước 2.
Sau khi kết thúc, thông tin của các đường đi ngắn nhất từ s đều được phản ánh
trong các nhãn của các đỉnh: độ dài của đường đi ngắn nhất được cho bởi b(t),
còn các đỉnh trên đường đi này được xác định bằng cách lần ngược theo thành
phần thứ nhất của nhãn:
t ← u1 = a(t) ← u2 = a(u1) ← ... ← s = a(uk)
3. TÌM ĐƯỜNG ĐI NGẮN NHẤT
3.2. THUẬT TOÁN DIJKSTRA

-- 26 of 30 --

TOÁN RỜI RẠC 27
Ví dụ: Xét đồ thị có hướng cho bởi ma trận trọng số W:
Trong đó W đã được bổ sung đầy đủ (ký hiệu ∞ chỉ giá trị cực lớn). Tìm đường đi
ngắn nhất từ A đến mọi đỉnh của đồ thị với thuật toán DIJKSTRA?
3. TÌM ĐƯỜNG ĐI NGẮN NHẤT
3.2. THUẬT TOÁN DIJKSTRA

-- 27 of 30 --

TOÁN RỜI RẠC 28
• Kết quả tính toán theo từng bước của thuật toán được ghi vào bảng sau (mỗi
cột của bảng ứng với một đỉnh được xét, mỗi dòng của bảng ứng với các nhãn
của đỉnh trong từng bước tính, đỉnh nào được chọn có dấu *, đỉnh nào bị loại
(không tham gia xét tiếp) các dòng sau bỏ trắng)
• Kết quả nhận được các đường đi ngắn nhất từ A đến các đỉnh khác là:
Từ A đến B: B ← A
Từ A đến C: C ← D ← B ← A
Từ A đễn D: D ← B ← A
Từ A đến E: E ← F ← C ← D ← B ← A
Từ A đến F: F ← C ← D ← B ← A (độ dài 5)
(độ dài 1)
(độ dài 4)
(độ dài 3)
(độ dài 6)
3. TÌM ĐƯỜNG ĐI NGẮN NHẤT
3.2. THUẬT TOÁN DIJKSTRA

-- 28 of 30 --

TOÁN RỜI RẠC 29
3. TÌM ĐƯỜNG ĐI NGẮN NHẤT
3.3. CÁC CHÚ Ý
• Bài toán tìm đường đi ngắn nhất theo nghĩa ít cạnh nhất là trường hợp riêng
của bài toán đang xét khi đặt trọng số của mỗi cạnh là 1.
• Nếu chỉ cần tìm một đường đi ngắn nhất từ s đến t thì có thể dừng khi t được
cố định mà không cần làm hết bảng.
• Nếu đường đi ngắn nhất từ s đến t có chứa cạnh độ dài vô cùng thì đường đi
này không tồn tại.
• Thuật toán Dijkstra chỉ đúng khi các trọng số là không âm vì thế không thể
dùng nó để tìm đường đi dài nhất.

-- 29 of 30 --

TÓM LƯỢC CUỐI BÀI
TOÁN RỜI RẠC 30
Các bạn cần ghi nhớ các vấn đề sau :
• Cách biểu diễn đồ thị có trọng số trên máy tính
• Tìm cây khung nhỏ nhất bằng thuật toán Kruskal, thuật toán Prim.
• Tìm đường đi ngắn nhất bằng thuật toán Dijkstra.

-- 30 of 30 --
