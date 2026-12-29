---
tags: [eTNU, 06 - Cơ sở dữ liệu [11514]]
---

# BÃ i 5. NGÃN NGá»® Äáº I Sá» QUAN Há»  Má» Rá»NG

NGÔN NGỮ ĐẠI SỐ QUAN HỆ
MỞ RỘNG
Cơ sở dữ liệu 1
BÀI 5

-- 1 of 23 --

Trong tập hợp, các phần tử chỉ xuất hiện 1 lần. Do đó đại số quan hệ trên 1 tập
hợp chỉ thao tác với các bộ không xuất hiện lặp lại. Tuy nhiên, trong các hệ cơ
sở dữ liệu thương mại, đôi khi các bộ dữ liệu được phép lặp lại còn được gọi là
túi. Khi đó, người ta cũng xét các thao tác quan hệ trên túi.
TẬP
HỢP
2
1 3 5
4 b
a c
d
TÚI
1 2 1
2 c 4
3 b
4 a b c
Các bộ dữ liệu
lặp lại
1.Tại sao phải sử dụng túi?
2.Các thao tác đại số quan hệ trên bộ có áp dụng cho túi
không?
3.Có những thao tác quan hệ nào với túi?

Cơ sở dữ liệu 2
TÌNH HUỐNG DẪN NHẬP

-- 2 of 23 --

Trình bày quan hệ kiểu túi;
Trình bày các phép toán mở rộng cho đại số quan hệ mà thường
dùng trong thực tế;
Cơ sở dữ liệu 3
MỤC TIÊU

-- 3 of 23 --

Các thao tác quan hệ với túi;
Các thao tác đại số quan hệ mở rộng.	2
1
Cơ sở dữ liệu 4
NỘI DUNG

-- 4 of 23 --

Cơ sở dữ liệu 5
1. GIỚI THIỆU

-- 5 of 23 --

• 1.1. Khái niệm túi và lý do sử dụng túi;
• 1.2. Các thao tác tập hợp;
• 1.3. Phép chiếu;
• 1.4. Phép chọn;
• 1.5. Tích Descartes;
• 1.6. Phép nối.
Cơ sở dữ liệu 6
1. GIỚI THIỆU

-- 6 of 23 --

A B C
1 2 5
3 4 6
1 2 7
1 2 8
A B C
1 2 5
3 4 6
1 2 7
1 2 8
• Túi (bag) là một quan hệ cho phép 1 phần tử xuất hiện nhiều lần.
Chú ý: Trên tập hợp (set): Một quan hệ không cho phép các bộ được lặp lại.
Trên túi (bag hoặc multiset): Một quan hệ cho phép các bộ được lặp lại.
• Lý do sử dụng túi:
➢ Quan hệ trên túi làm tăng tốc các thao tác trên đó.
Ví dụ như phép hợp: Nếu quan hệ trên tập hợp sẽ cần kiểm tra phần tử đó đã tồn tại
chưa còn trên túi thì chỉ cần sao chép các phần tử.
➢ Việc loại trừ trùng lặp không cần thiết.
• Ví dụ: Cho túi như hình bên. Nếu chấp nhận phép chiếu có kết quả là túi thì
trung bình giá trị của A là 1.5.
• Nếu phép chiếu có kết quả
là tập hợp thì giá trị trung bình của A là 2. A B
1 2
3 4
A B
1 2
3 4
1 2
1 2
AVG =1.5 AVG=2
Cơ sở dữ liệu 7
1.1. KHÁI NIỆM TÚI VÀ LÝ DO SỬ DỤNG TÚI

-- 7 of 23 --

• Phép hợp: R là túi với bộ t xuất hiện m lần, S là túi với bộ t xuất hiện n lần thì
phép hợp túi R và S là túi RS với bộ t xuất hiện m+n lần.
Chú ý: m và n có thể nhận giá trị 0.
• Phép giao: R là túi với bộ t xuất hiện m lần, S là túi với bộ t xuất hiện n lần thì
phép giao túi R và S là túi R  S với bộ t xuất hiện min(m, n) lần.
Chú ý: m và n có thể nhận giá trị 0.
Cơ sở dữ liệu 8
1.2. CÁC THAO TÁC TẬP HỢP
• Phép trừ: R là túi với bộ t xuất hiện m lần, S là túi với bộ t xuất hiện n lần thì
phép trừ túi R và S là túi R-S với bộ t xuất hiện max(0, m-n) lần:
➢ Nếu bộ t xuất hiện trong R nhiều hơn trong S thì trong R-S, bộ t xuất hiện m-
n lần;
➢ Nếu bộ t xuất hiện trong R bằng số lần xuất hiện trong S thì trong R-S, bộ t
không xuất hiện.

-- 8 of 23 --

A B
1 2
3 4
1 2
1 2
R A B
1 2
3 4
3 4
5 6
S
A B
1 2
3 4
1 2
1 2
1 2
3 4
3 4
5 6
RS R-S A B
1 2
1 2
S-R A B
3 4
5 6
A B
1 2
3 4
RS
Cơ sở dữ liệu 9
1.2. CÁC THAO TÁC TẬP HỢP

-- 9 of 23 --

A B C
1 2 5
3 4 6
1 2 7
1 2 8
R
Phép chiếu: πA, B (R)
A B
1 2
3 4
1 2
1 2
πA, B (R)
Cơ sở dữ liệu 10
1.3. PHÉP CHIẾU

-- 10 of 23 --

A B C
1 2 5
3 4 6
1 2 7
1 2 7
R
Phép chọn C>=6 (R)
A B C
3 4 6
1 2 7
1 2 7
C>=6 (R)
Cơ sở dữ liệu 11
1.4. PHÉP CHỌN

-- 11 of 23 --

A B
1 2
1 2
R
Tích Descartes R x S
B C
2 3
4 5
4 5
S
A R.B S.B C
1 2 2 3
1 2 2 3
1 2 4 5
1 2 4 5
1 2 4 5
Cơ sở dữ liệu 12
1.5. TÍCH DESCARTES

-- 12 of 23 --

A B
1 2
1 2
B C
2 3
4 5
4 5
R
Phép nối tự nhiên R S
S
A B C
1 2 3
1 2 3
Phép nối có điều kiện R S A R.B S.B C
1 2 4 5
1 2 4 5
1 2 4 5
1 2 4 5
R.B <
S.B
Cơ sở dữ liệu 13
1.6. PHÉP NỐI
⋈
⋈

-- 13 of 23 --

Cơ sở dữ liệu 14
2. CÁC THAO TÁC ĐẠI SỐ QUAN HỆ MỞ RỘNG

-- 14 of 23 --

• 2.1. Loại bỏ trùng lặp;
• 2.2. Các phép tổng hợp;
• 2.3. Phép gộp nhóm;
• 2.4. Phép sắp xếp;
• 2.5. Phép chiếu mở rộng;
• 2.6. Các phép nối ngoài.
Cơ sở dữ liệu 15
2. CÁC THAO TÁC ĐẠI SỐ QUAN HỆ MỞ RỘNG

-- 15 of 23 --

A B
1 2
3 4
1 2
1 2
A B
1 2
3 4
Loại bỏ trùng lặp (Duplicate Elimination - thao tác ). Chuyển từ túi sang tập hợp:
R (R)
Cơ sở dữ liệu 16
2.1. LOẠI BỎ TRÙNG LẶP

-- 16 of 23 --

• Phép tổng hợp lấy tập hợp các giá trị và trả về 1 giá trị duy nhất làm kết quả
• Các phép toán tổng hợp:
➢ Average: Tính trung bình cộng;
➢ Max: Tính giá trị lớn nhất;
➢ Min: Tính giá trị nhỏ nhất;
➢ Sum: Tính tổng;
➢ Count: Đếm các bộ giá trị.
• Kết quả của phép tổng hợp không có tên nên ta có thể đặt lại tên
cho kết quả.
Quan hệ r: A B C
  7
  7
  3
  10
g sum(c) (r): sum(C )
27
Cơ sở dữ liệu 17
2.2. CÁC PHÉP TỔNG HỢP

-- 17 of 23 --

• Các phép tổng hợp áp dụng cho các bộ trong quan hệ. Tuy nhiên, đôi khi chúng
ta lại muốn áp dụng các phép toán tổng hợp cho các nhóm trong các bộ của quan
hệ.
• Ví dụ: Quan hệ Account như bên dưới, và chúng ta thực hiện tính tổng balance
của các branch_name trong quan hệ Account.
branch_name account_number balance
Perryridge A-102 400
Perryridge A-201 900
Brighton A-217 750
Brighton A-215 750
Redwood A-222 700
branch_name sum(balance)
Perryridge 1300
Brighton 1500
Redwood 700
• Quan hệ: Tài khoản được nhóm theo tên các chi nhánh (branch_name)
branch_name g sum(balance) (account):
Cơ sở dữ liệu 18
2.3. PHÉP GỘP NHÓM

-- 18 of 23 --

• Phép sắp xếp L1,… Ln(R) trả về danh sách các bộ trong quan hệ R được sắp
thứ tự theo các thuộc tính L1,....Ln.
Chú ý: Phép sắp xếp trả về không phải là một quan hệ.
• Ví dụ: Quan hệ R
B(R)= [(5,2),(1,3),(3,4)].
A B
1 3
3 4
5 2
Cơ sở dữ liệu 19
2.4. PHÉP SẮP XẾP

-- 19 of 23 --

• Phép chiếu mở rộng: Là phép chiếu thông thường nhưng cho phép các phép
tính toán số học trên danh sách chiếu:
Với E là lược đồ quan hệ, còn Fi là các phép toán với hằng số và thuộc tính
của lược đồ quan hệ E.
• Ví dụ: Cho quan hệ credit_info(customer_name, limit, credit_balance). Hỏi mỗi
người còn được sử dụng bao nhiêu tiền?
customer_name, limit – credit_balance (credit_info)=?
1 2 n
F F F
 , ,..., (E)
Cust_name Limit Credit_bal
Curry 2000 1750
Hayes 1500 1500
Jones 6000 700
Smith 2000 400
Cust_name Credit_available
Curry 250
Hayes 0
Jones 5300
Smith 1600
Cơ sở dữ liệu 20
2.5. PHÉP CHIẾU MỞ RỘNG

-- 20 of 23 --

Quan hệ loan Quan hệ borrower
customer_name loan_number
Jones
Smith
Hayes
L-170
L-230
L-155
loan_number branch_name amount
L-170 Downtown 3000
L-230 Redwood 4000
L-260 Perryridge 1700
Cơ sở dữ liệu 21
2.6. CÁC PHÉP TOÁN NỐI NGÔI

-- 21 of 23 --

loan_number branch_name amount customer_name
L-170 Downtown 3000 Jones
L-230 Redwood 4000 Smith
loan_number branch_name amount customer_name
L-170 Downtown 3000 Jones
L-230 Redwood 4000 Smith
L-260 Perryridge 1700 null
loan_number branch_name amount customer_name
L-170 Downtown 3000 Jones
L-230 Redwood 4000 Smith
L-155 null null Hayes
loan_number branch_name amount customer_name
L-170 Downtown 3000 Jones
L-230 Redwood 4000 Smith
L-260 Perryridge 1700 null
L-155 null null Hayes
Kết nối trong:
loan Borrower
Kết nối ngoài trái:
loan Borrower
Kết nối ngoài phải:
loan borrower
Kết nối ngoài đầy đủ:
loan borrower
Cơ sở dữ liệu 22
2.6. CÁC PHÉP TOÁN NỐI NGÔI

-- 22 of 23 --

Bài học trình bày ngôn ngữ đại số quan hệ mở rộng:
• Các thao tác quan hệ với túi:
➢ Khái niệm túi và lý do sử dụng túi;
➢ Các thao tác tập hợp;
➢ Phép chiếu;
➢ Phép chọn;
➢ Tích Descartes;
➢ Phép nối.
• Các thao tác đại số quan hệ mở rộng:
➢ Loại bỏ trùng lặp;
➢ Các phép tổng hợp;
➢ Phép gộp nhóm;
➢ Phép sắp xếp;
➢ Phép chiếu mở rộng;
➢ Các phép nối ngôi.
Cơ sở dữ liệu 23
TÓM LƯỢC CUỐI BÀI

-- 23 of 23 --
