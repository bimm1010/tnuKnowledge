---
tags: [eTNU, 06 - Cơ sở dữ liệu [11514]]
---

# BÃ i 4. CHUáº¨N HÃA LÆ¯á»¢C Äá» QUAN Há»

CHUẨN HÓA LƯỢC ĐỒ QUAN HỆ
Cơ sở dữ liệu 1
BÀI 4

-- 1 of 41 --

• Do việc cập nhật dữ liệu (thêm, loại bỏ, thay đổi dữ liệu) gây nên những bất
thường cho cơ sở dữ liệu: dư thừa dữ liệu, dữ liệu không thống nhất nên
các quan hệ phải được biến đổi thành các dạng phù hợp được gọi là quá
trình chuẩn hóa.
• Quá trình chuẩn hóa làm cho lược đồ quan hệ loại bỏ khả năng xuất hiện
các bất thường trong CSDL ở mức cao nhất.
1. Vậy có những dị thường nào khi thiết kết 1 CSDL?
2. Các khái niệm nào dùng để đánh giá lược đồ quan hệ?
3. Làm thế nào để thiết kế một cơ sở dữ liệu tốt?
Cơ sở dữ liệu 2
TÌNH HUỐNG DẪN NHẬP

-- 2 of 41 --

Cung cấp lý thuyết chuẩn hóa lược đồ quan hệ;
Trình bày khái niệm phụ thuộc hàm;
Trình bày các dạng chuẩn;
Trình bày phương pháp chuẩn hóa lược đồ quan hệ.
Cơ sở dữ liệu 3
MỤC TIÊU

-- 3 of 41 --

Giới thiệu;
Phụ thuộc hàm;
Khóa của 1 lược đồ quan hệ;
Phép tách lược đồ;
Chuẩn hóa lược đồ quan hệ (bình thường hóa);
Phụ thuộc đa trị.
2
1
5
3
4
6
Cơ sở dữ liệu 4
NỘI DUNG

-- 4 of 41 --

Cơ sở dữ liệu 5
1. GIỚI THIỆU

-- 5 of 41 --

• 1.1. Các bất thường trong CSDL;
• 1.2. Nguyên nhân và hướng khắc phục.
Cơ sở dữ liệu 6
1. GIỚI THIỆU

-- 6 of 41 --

• Dư thừa dữ liệu
• Không nhất quán dữ liệu
• Dị thường khi thêm bộ dữ liệu
• Dị thường khi xóa bộ dữ liệu
Cơ sở dữ liệu 7
1.1. CÁC BẤT THƯỜNG TRONG CSDL

-- 7 of 41 --

• Nguyên nhân: Do thiết kế sơ đồ quan hệ chưa tốt nên các ràng buộc gây
nên sự dư thừa dữ liệu và các dị thường khi thực hiện thao tác cập nhật.
• Hướng khắc phục: Thiết kế các sơ đồ ở dạng chuẩn thích hợp dựa trên các
phụ thuộc dữ liệu (các mối ràng buộc có thể giữa các tập thuộc tính của
các sơ đồ).
Cơ sở dữ liệu 8
1.2. NGUYÊN NHÂN VÀ HƯỚNG KHẮC PHỤC

-- 8 of 41 --

Cơ sở dữ liệu 9
2. PHỤ THUỘC HÀM

-- 9 of 41 --

• 2.1. Định nghĩa;
• 2.2. Các tính chất của phụ thuộc hàm;
• 2.3. Phân loại phụ thuộc hàm.
Cơ sở dữ liệu 10
2. PHỤ THUỘC HÀM

-- 10 of 41 --

• Phụ thuộc hàm (Functional dependencies) là một khái niệm có tầm quan
trọng hết sức lớn với việc thiết kế CSDL quan hệ. Khái niệm này sẽ được
trình bày một cách hình thức.
• Định nghĩa: Cho R(U) là một sơ đồ quan hệ với tập thuộc tính U=(A1, A2,…,
An ), X và Y là 2 tập thuộc tính con của U (X, Y  U).
Ta nói: Y được gọi là phụ thuộc hàm vào X hoặc X xác định hàm Y nếu với
mọi quan hệ r xác định trên R(U) và với hai bộ t1, t2 bất kỳ mà:
t1[X] = t2[X] thì t1[Y] = t2[Y]
Ký hiệu: X → Y.
Cơ sở dữ liệu 11
2.1. ĐỊNH NGHĨA PHỤ THUỘC HÀM

-- 11 of 41 --

• Cho R(U) là một sơ đồ quan hệ với tập thuộc tính U = (A1, A2,…, An ), X, Y, Z
là các tập thuộc tính con của U (X, Y, Z  U). Kí hiệu XY= X  Y.
• Hệ tiên đề Amstrong:
➢ A1: Phản xạ (reflexivity): Nếu Y  X  U thì X → Y
➢ A2: Tăng trưởng (augmentation): Nếu X → Y, Z  U thì XZ → YZ
➢ A3: Bắc cầu (transitivity): Nếu X →Y, Y → Z thì X → Z
• Hệ quả: Cho X, Y, Z, W  U. Kí hiệu XY=X  
➢ Luật hợp (union): Nếu X → Y, X → Z thì X → YZ;
➢ Luật tựa bắc cầu (pseudotransitivity): Nếu X → Y, WY → Z thì XW → Z.
➢ Luật tách (decomposition): Nếu X → Y, Z  Y thì X → Z.
Cơ sở dữ liệu 12
2.2. CÁC TÍNH CHẤT CỦA PHỤ THUỘC HÀM

-- 12 of 41 --

• Phụ thuộc hàm hiển nhiên: X → Y là một phụ thuộc hàm hiển nhiên nếu Y  X.
• Phụ thuộc hàm đầy đủ: Cho tập phụ thuộc hàm F và 1 phụ thuộc hàm X → Y
 F. Ta nói X → Y là 1 phụ thuộc hàm đầy đủ trong F nếu:
X’ X sao cho: F  (F – (X → Y)  (X’ → Y))
Khi đó Y được gọi là phụ thuộc đầy đủ vào X.
• Phụ thuộc hàm bắc cầu: A phụ thuộc bắc cầu vào X nếu có 4 điều kiện sau:
➢ X → Y  F+;(i)
➢ X → A  F+;
➢ Y → X  F+;
➢ A  (XY).
Cơ sở dữ liệu 13
2.3. PHÂN LOẠI CỦA PHỤ THUỘC HÀM

-- 13 of 41 --

Cơ sở dữ liệu 14
3. KHÓA CỦA 1 LƯỢC ĐỒ QUAN HỆ

-- 14 of 41 --

• 3.1. Định nghĩa;
• 3.2. Tính chất của khóa;
• 3.3. Các phương pháp tìm khóa.
Cơ sở dữ liệu 15
3. KHÓA CỦA 1 LƯỢC ĐỒ QUAN HỆ

-- 15 of 41 --

• Cho R(U) là một sơ đồ quan hệ với tập thuộc tính U=(A1, A2,…, An ), F là tập
các phụ thuộc hàm trên R và X  U. Ta nói X là khóa tối thiểu của R nếu:
➢ X → U thuộc F+;
➢ Với mọi tập con thực sự X’ của X thì X’ → U không thuộc F+.
• Có nhiều hơn 1 khóa tối thiểu đối với 1 sơ đồ quan hệ. Ta chỉ định 1 trong
các khóa tối thiểu này làm khóa chính.
• Cho R(U) và F là 1 tập phụ thuộc hàm. Cho K  U, K là một khoá của R nếu
thỏa mãn 2 điều kiện:
➢ (i) KF
+ = U;
➢ (ii) K’  K, K → U  F.
Cơ sở dữ liệu 16
3.1. ĐỊNH NGHĨA KHÓA CỦA 1 LƯỢC ĐỒ QUAN HỆ

-- 16 of 41 --

• Mỗi một giá trị của khóa xác định duy nhất giá trị của các thuộc tính không
khóa. Nếu loại bỏ một phần thông tin của khóa thì các thuộc tính còn lại
không xác định được.
• Khóa là tập các thuộc tính sao cho bao đóng của nó nhỏ nhất.
• Giá trị các thành phần của khóa không thể nhận giá trị null hay các giá trị
không xác định.
Cơ sở dữ liệu 17
3.2. TÍNH CHẤT CỦA KHÓA

-- 17 of 41 --

• Thuật toán tìm khóa:
➢ Input: Tập phụ thuộc hàm F trên lược đồ R(U);
➢ Output: Khóa K của R.
• Phương pháp:
➢ Bước 1: K= U = {A1,….,An}; i=1;
➢ Bước 2:
▪ Nếu U  (K-{A}i)F+ thì K= K\{Ai}; i = i+1;
▪ Nếu i > n thì sang Bước 3. Ngược lại, tiếp tục Bước 2.
➢ Bước 3: Xuất K.
Cơ sở dữ liệu 18
3.3. CÁC PHƯƠNG PHÁP TÌM KHÓA

-- 18 of 41 --

Cơ sở dữ liệu 19
4. PHÉP TÁCH LƯỢC ĐỒ

-- 19 of 41 --

• 4.1. Định nghĩa;
• 4.2. Phép tách nối không mất thông tin;
• 4.3. Phương pháp kiểm tra phép tách nối không mất thông tin.
Cơ sở dữ liệu 20
4. PHÉP TÁCH LƯỢC ĐỒ

-- 20 of 41 --

Phép tách 1 sơ đồ quan hệ R={A1,A2,….,An} là thay thế nó bởi một tập các sơ
đồ con ρ = {R1, R2, …., Rk} với Ri, i=1, …, k là các tập con của R và R= R1
 R2  …  Rk.
Cơ sở dữ liệu 21
4.1. ĐỊNH NGHĨA PHÉP TÁCH LƯỢC ĐỒ

-- 21 of 41 --

• Giả sử sơ đồ quan hệ R được tách thành các sơ đồ con R1,R2,….,Rk và F là
tập các phụ thuộc hàm trên R. Ta nói phép tách này là không mất thông tin đối
với F nếu với mọi quan hệ r trên R mà thỏa mãn F thì:
r=. R1(r) ⋈ R2(r) ⋈ ... ⋈ Rk(r)
nghĩa là quan hệ r là kết nối tự nhiên của những quan hệ là phép chiếu của nó
trên mỗi Ri.
• Điều kiện để phép tách không mất thông tin: Gọi mρ là ánh xạ được định
nghĩa như sau:
mρ(r)= ⋈𝑖=1
𝐾 Ri(r)
tức là mρ (r) là kết nối tự nhiên của những quan hệ là phép chiếu của nó
trên các sơ đồ con trong ρ. Vì vậy điều kiện để một phép tách không mất
mát thông tin là r= mρ. Cơ sở dữ liệu 22
4.2. PHÉP TÁCH NỐI KHÔNG MẤT THÔNG TIN

-- 22 of 41 --

Thuật toán kiểm tra:
➢ Input (đầu vào): Sơ đồ quan hệ {A1, A2,..., An}, tập phụ thuộc hàm F trên R và một
phép tách ρ = (R1,R2,….,Rk) trên R.
➢ Output (đầu ra): Khẳng định phép tách có mất mát thông tin không?
• Phương pháp:
➢ Bước 1: Xây dựng bảng n cột, k hàng với cột j tương ứng với thuộc tính Aj và hàng
i tương ứng với sơ đồ Ri. Tại hàng i, cột j, nếu Aj thuộc Ri thì ta điền aj và ngược lại
ta điền bij.
➢ Bước 2: Xét lần lượt các phụ thuộc hàm trong F và áp dụng cho bảng vừa được
xây dựng. Giả sử xét phụ thuộc hàm X → Y. Nếu tồn tại hai hàng mà tất cả các cột
tương ứng với các thuộc tính của X có giá trị như nhau thì ta làm cho các cột ứng
với các thuộc tính của Y cũng có giá trị như nhau trong 2 hàng đó theo nguyên tắc:
▪ Nếu có 1 ký hiệu aj trong các cột ứng với các thuộc tính Y thì đồng nhất các kí
hiệu là aj;
▪ Nếu không thì đồng nhất bằng 1 trong các kí hiệu bịj.
Cơ sở dữ liệu 23
4.3. PHƯƠNG PHÁP KIỂM TRA PHÉP TÁCH NỐI
KHÔNG MẤT THÔNG TIN

-- 23 of 41 --

➢ Bước 3: Tiếp tục áp dụng các phụ thuộc hàm cho bảng (kể cả việc lặp lại các
phụ thuộc hàm đã áp dụng) cho tới khi không thể thay đổi được giá trị nào
trong bảng;
➢ Bước 4: Nếu trong bảng có 1 hàng gồm các kí hiệu a1, a2, …., an thì phép tách
là không mất mát thông tin. Ngược lại thì phép tách không bảo toàn thông tin.
• Ví dụ: Lược đồ quan hệ SUPPLIERS (S#,Sname,Add,Item,Price) (và kí hiệu
ngắn gọn các thuộc tính như sau: S thay cho S#, tương tự với N, A, I, P kí hiệu
thay cho lần lượt Sname, Add, Item, Price. Trên quan hệ có các phụ thuộc hàm S
→ NA và SI→ P.
Xét phép tách SNAIP bao gồm 2 sơ đồ con là SNA và SIP.
Theo thuật toán có bảng sau:
S N A I P
a1 a2 a3 b14 b15
a1 b22 b23 a4 a5
Cơ sở dữ liệu
24
4.3. PHƯƠNG PHÁP KIỂM TRA PHÉP TÁCH NỐI
KHÔNG MẤT THÔNG TIN

-- 24 of 41 --

Từ bảng kết quả trên, có một hàng bao gồm các kí hiệu a nên phép tách là
không mất mát thông tin.
S N A I P
a1 a2 a3 b14 b15
a1 a2 a3 a4 a5
Do S→ NA và 2 hàng bằng nhau trên S, Ta có thể làm bằng nhau các kí hiệu
đối với các thuộc tính N và A, cụ thể là b22 thành a2 và b23 thành a3.
Ta được kết quả:
Cơ sở dữ liệu 25
4.3. PHƯƠNG PHÁP KIỂM TRA PHÉP TÁCH NỐI
KHÔNG MẤT THÔNG TIN

-- 25 of 41 --

Cơ sở dữ liệu 26
5. CHUẨN HÓA LƯỢC ĐỒ QUAN HỆ
(BÌNH THƯỜNG HÓA)

-- 26 of 41 --

• 5.1. Dạng chuẩn 1 (First Normal Form-1NF);
• 5.2. Dạng chuẩn 2 (2NF);
• 5.3. Dạng chuẩn 3 (3NF);
• 5.4. Dạng chuẩn Boyce-Codd (BCNF).
Cơ sở dữ liệu 27
5. CHUẨN HÓA LƯỢC ĐỒ QUAN HỆ
(BÌNH THƯỜNG HÓA)

-- 27 of 41 --

DPT_NO MG_NO EMP_NO EMP_NM
D101 12345 20000 Carl Sagan
D101 12345 20001 Mag James
D101 12345 20002 Larry Bird
D102 13456 30000 Jim Carter
D102 13456 30001 Paul Simon
• Một sơ đồ quan hệ R được gọi là ở dạng chuẩn một (1NF) nếu và chỉ nếu
toàn bộ các miền giá trị của các thuộc tính trong R đều chỉ chứa các giá trị
nguyên tố (atomic) (tức là những giá trị không phân chia được nữa);
• Một quan hệ xác định trên sơ đồ quan hệ ở dạng chuẩn một được nói là quan
hệ ở dạng chuẩn một.
• Ví dụ:
Không là dạng chuẩn 1NF: Dạng chuẩn 1NF
DPT_NO MG_NO EMP_NO EMP_NM
D101 12345 20000 Carl Sagan
20001 Mag James
20002 Larry Bird
D102 13456 30000 Jim Carter
30001 Paul Simon
Cơ sở dữ liệu 28
5.1. DẠNG CHUẨN 1 (1NF)

-- 28 of 41 --

• Một sơ đồ quan hệ R được gọi là ở dạng chuẩn hai (2NF) nếu nó đã ở
dạng chuẩn một và mọi thuộc tính không khóa của R đều phụ thuộc hàm
đầy đủ vào khóa chính;
• Một quan hệ xác định trên sơ đồ quan hệ ở dạng chuẩn hai được nói là
quan hệ ở dạng chuẩn hai.
Cơ sở dữ liệu 29
5.2. DẠNG CHUẨN 2 (2NF)

-- 29 of 41 --

• Giả sử quan hệ Inventory có 2 phụ thuộc hàm:
➢ SupplierName -> SupplierAddress;
➢ (SupplierName)(Description) -> Cost.
• Xác định được khóa chính là tổ hợp hai thuộc tính Description và SupplierName.
• Như vậy:
➢ Thuộc tính SupplierName, Description là thuộc tính khóa;
➢ Thuộc tính Cost, SupplierAddress là thuộc tính không khóa.
• Do thuộc tính SupplierAddress không phụ thuộc hàm đầy đủ vào khóa chính mà chỉ phụ
thuộc vào tập con của khóa chính (ở đây là phụ thuộc hàm vào thuộc tính
SupplierName) nên quan hệ này chưa ở dạng chuẩn 2.
Inventory
Description SupplierNam
e
Cost Supplier
Address
Description SupplierNam
e
Cost Supplier
Address
Kẹo mềm Hải Hà 100 Hà Nội
Kẹo cứng Hải Hà 150 Hà Nội
Bánh Hải Hà 200 Hà Nội
Kẹo Kinh Đô 120 Hồ Chí Minh
Bánh Kinh Đô 150 Hồ Chí Minh
Cơ sở dữ liệu 30
5.2. DẠNG CHUẨN 2 (2NF)
VÍ DỤ

-- 30 of 41 --

Inventory
Description SupplierName Cost
Supplier
SupplierName Supplier Address
• Tách quan hệ trên thành quan hệ Inventory và Supplier như sau:
➢ Quan hệ Inventory có các thuộc tính Description, SupplierName, Cost và khóa chính
là tổ hợp 2 thuộc tính Description, SupplierName;
➢ Quan hệ Supplier có các thuộc tính SupplierName, SupplierAddresss.
• Khi đó các sơ đồ quan hệ này đều là ở dạng chuẩn 2NF:
➢ Trong quan hệ Supplier: Thuộc tính không khóa SupplierAddress phụ thuộc hàm
đầy đủ vào thuộc tính khóa SupplierName;
➢ Trong quan hệ Inventory: Thuộc tính không khóa Cost phụ thuộc đầy đủ vào khóa
Description, SupplierName.
Dạng chuẩn 2NF
Cơ sở dữ liệu 31
5.2. DẠNG CHUẨN 2 (2NF)

-- 31 of 41 --

Description SupplierName Cost Supplier Address
Kẹo mềm Hải Hà 100 Hà Nội
Kẹo cứng Hải Hà 150 Hà Nội
Bánh Hải Hà 200 Hà Nội
Kẹo Kinh Đô 120 Hồ Chí Minh
Bánh Kinh Đô 150 Hồ Chí Minh
SupplierName SupplierAddress
Hải Hà Hà Nội
Kinh Đô Hồ Chí Minh
Inventory
Supplier
Cơ sở dữ liệu 32
5.2. DẠNG CHUẨN 2 (2NF)

-- 32 of 41 --

Một sơ đồ quan hệ R ở dạng chuẩn ba (3NF) nếu nó đã ở dạng chuẩn hai và mọi thuộc
tính không khóa của R đều không phụ thuộc bắc cầu vào khóa chính.
• Sử dụng dạng chuẩn 3 đối với:
➢ Sơ đồ có phụ thuộc bắc cầu X->Y, Y->A;
➢ Vì khi sơ đồ quan hệ có phụ thuộc bắc cầu trên dẫn đến dị thường thêm và xóa.
• Ví dụ:
➢ Không thể thêm một kết hợp X đến Y nếu không có một kết hợp Y đến A.
➢ Xóa một giá trị A được kết hợp với 1 bộ giá trị trên Y sẽ làm mất dấu vết của 1 kết
hợp X đến Y. Cơ sở dữ liệu 33
5.3. DẠNG CHUẨN 3 (3NF)

-- 33 of 41 --

• Một sơ đồ quan hệ R với tập phụ thuộc hàm F được gọi là ở dạng chuẩn
Boye-Codd nếu với mọi X → A  F+ và A  X thì X chứa 1 khóa của R. Nói
cách khác, sơ đồ quan hệ R chỉ có các phụ thuộc hàm không tầm thường là
những phụ thuộc hàm trong đó 1 khóa xác định một hay nhiều thuộc tính khác.
• Mọi sơ đồ quan hệ R với tập phụ thuộc hàm F ở dạng chuẩn Boye-Codd thì
cũng ở dạng chuẩn 3.
• So sánh giữa dạng chuẩn Boye-Codd và chuẩn 3NF: Lược đồ quan hệ
R=<U,F> với U là tập thuộc tính, F là tập phụ thuộc hàm.
Xét phụ thuộc hàm A->B:
➢ Chuẩn 3NF: cho phép B là thuộc tính khóa chính còn A không là thuộc tính
khóa dự tuyển. Chuẩn 3NF loại trừ các thuộc tính không khóa phụ thuộc vào
các thuộc tính có bao đóng khác U.
➢ Chuẩn Boye-Codd: A phải là khóa dự tuyển. Chuẩn Boye-Codd loại trừ tất
cả các thuộc tính phụ thuộc vào các thuộc tính có bao đóng khác U.
Cơ sở dữ liệu 34
5.4. DẠNG CHUẨN BOYCE-CODD (BCNF)

-- 34 of 41 --

ClientNo interviewDate interviewTime staffNo
CR76 13-May-02 10.30 SG5
CR76 13-May-02 12.00 SG5
CR74 13-May-02 12.00 SG37
CR56 1-Jul-02 10.30 SG5
staffNo interviewDate roomNo
SG5 13-May-02 G101
SG37 13-May-02 G102
SG5 1-Jul-02 G102
Cơ sở dữ liệu 35
5.4. DẠNG CHUẨN BOYCE-CODD (BCNF)

-- 35 of 41 --

Cơ sở dữ liệu 36
6. PHỤ THUỘC ĐA TRỊ

-- 36 of 41 --

• 6.1. Định nghĩa;
• 6.2. Các tính chất của phụ thuộc đa trị;
• 6.3. Dạng chuẩn 4 (4NF).
Cơ sở dữ liệu 37
6. PHỤ THUỘC ĐA TRỊ

-- 37 of 41 --

• Cho R(U) là một sơ đồ quan hệ với U={A1, A2, …..,An} là tập các thuộc tính. X,
Y là tập con của U. Ta nói X xác định đa trị Y hay Y phụ thuộc đa trị vào X và
ký hiệu X → → Y nếu với mọi quan hệ r xác định trên R(U) và với hai bộ t1 và
t2 bất kỳ mà t1[X] = t2[X] thì tồn tại bộ t3 sao cho: t3[X]= t1[X], t3[Y]= t1[Y], t3[Z]=
t2[Z] với Z=U\XY;
• Nhận xét: Do tính đối xứng của t1 , t2 dễ dàng thấy rằng trong r còn tồn tại bộ
t4 sao cho: t4[X]= t2[X], t4[Y]= t2[Y], t4[Z]= t1[Z] với Z=U\XY;
• Tập tất cả các phụ thuộc đa trị trên một sơ đồ quan hệ được kí hiệu là MVD
(MultiValued Dependencies);
• Phụ thuộc hàm là trường hợp đặc biệt của phụ thuộc đa trị.
Cơ sở dữ liệu 38
6.1. ĐỊNH NGHĨA PHỤ THUỘC ĐA TRỊ

-- 38 of 41 --

• Gọi R(U) là sơ đồ quan hệ với U={A1,…, An} là tập các thuộc tính và X, Y, Z, W  U. Kí hiệu
XY= X  Y.
➢ Luật bù đối với MVD (complementation): Nếu X → → Y thì X → → U \ XY;
➢ Tăng trưởng đối với MVD (augmentation): Nếu X → → Y và V  W thì WX→→VY;
➢ Bắc cầu đối với MVD (transitivity): X → → Y, Y → → Z thì X → → Z \ Y;
➢ Nếu X → Y thì X → → Y;
➢ Nếu X → → Y, W → Z với Z  Y và W  Y = Φ thì X → Z;
• Luật suy diễn bổ sung đối với các phụ thuộc đa trị:
➢ Luật hợp: Nếu X → → Y, X → → Z thì X → → YZ;
➢ Luật tựa bắc cầu: Nếu X → → Y, WY → →Z thì WX → → Z \ XY;
➢ Luật tựa bắc cầu hỗn hợp (mixed pseudotransitivity): Nếu X → → Y, XY → → Z thì X
→ Z \ Y;
➢ Luật tách: Nếu X → → Y, X → → Z thì X→ → Y   X→ → Y \ Z, X→ → Z \ Y.
Cơ sở dữ liệu 39
6.2. CÁC TÍNH CHẤT CỦA PHỤ THUỘC ĐA TRỊ

-- 39 of 41 --

• Sự tổng quát hóa của dạng chuẩn Boye-Codd áp dụng cho các sơ đồ quan
hệ có các phụ thuộc đa trị được gọi là dạng chuẩn bốn;
• Cho sơ đồ quan hệ R, D là tập các phụ thuộc có thể áp dụng trên R. Ta nói
R ở dạng chuẩn bốn nếu có phụ thuộc đa trị X→ →Y với Y#Φ, Y không là
tập con của X và XY không chứa tất cả các thuộc tính của R thì X chứa 1
khóa của R;
Chú ý: Nếu R chỉ có các phụ thuộc hàm thì dạng chuẩn bốn chính là dạng
chuẩn Boye-Codd và X→ →Y phải có nghĩa là X→Y.
Cơ sở dữ liệu 40
6.3. DẠNG CHUẨN 4 (4NF)

-- 40 of 41 --

• Giới thiệu chuẩn hóa lược đồ quan hệ;
• Phụ thuộc hàm;
• Khóa của 1 lược đồ quan hệ;
• Phép tách lược đồ;
• Chuẩn hóa lược đồ quan hệ:
➢ Dạng chuẩn 1;
➢ Dạng chuẩn 2;
➢ Dạng chuẩn 3;
➢ Dạng chuẩn 4;
• Phụ thuộc đa trị.
Cơ sở dữ liệu 41
TÓM LƯỢC CUỐI BÀI

-- 41 of 41 --
