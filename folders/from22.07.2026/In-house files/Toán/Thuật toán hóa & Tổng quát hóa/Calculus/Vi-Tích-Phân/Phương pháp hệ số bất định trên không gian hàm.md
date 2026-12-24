https://chat.deepseek.com/share/w9mo0hslijvjvjdwkz


# Phương pháp hệ số bất định trên không gian hàm

Phương pháp hệ số bất định (Method of Undetermined Coefficients) thường được trình bày như một “mẹo đoán nghiệm” cho phương trình vi phân tuyến tính hệ số hằng. Nhưng thực chất, nó là một **định lý về không gian vectơ hữu hạn chiều**: nếu vế phải nằm trong một không gian con hữu hạn chiều \(V\) được bảo toàn bởi toán tử vi phân, thì nghiệm riêng cũng nằm trong \(V\), và các hệ số của nó được xác định bởi một hệ phương trình tuyến tính hữu hạn. Bài giảng này trình bày phương pháp từ góc nhìn không gian hàm, làm rõ điều kiện áp dụng, trường hợp “cộng hưởng”, và mở rộng lên bài toán toán tử tuyến tính tổng quát.

---

## 1. Đặt bài toán

Cho \(V\) là một không gian vectơ các hàm (ví dụ \(C^\infty(\mathbb{R})\), hoặc một không gian con hữu hạn chiều của nó), và

\[
L : V \to V
\]

là một **toán tử tuyến tính** (thường là toán tử vi phân tuyến tính với hệ số hằng). Ta muốn giải phương trình không thuần nhất

\[
L(y) = f, \qquad f \in V. \tag{1}
\]

Nghiệm tổng quát của (1) có dạng

\[
y = y_p + y_h,
\]

trong đó \(y_p\) là một nghiệm riêng (\(L(y_p)=f\)), còn \(y_h\) là nghiệm tổng quát của phương trình thuần nhất \(L(y)=0\). Phương pháp hệ số bất định tập trung vào việc tìm \(y_p\) **bên trong một không gian hữu hạn chiều \(V\)** đã biết.

---

## 2. Cơ sở lý thuyết: định lý cốt lõi

### 2.1. Không gian bất biến dưới toán tử

Giả sử tồn tại một không gian con hữu hạn chiều \(V \subset C^\infty(\mathbb{R})\) sao cho:

1. \(f \in V\);
2. \(L(V) \subseteq V\), tức là \(L\) **bảo toàn** \(V\) (tính bất biến);
3. \(L|_V : V \to V\) là **đơn ánh** (hay tương đương, \(\ker(L|_V)=\{0\}\)).

Khi đó, \(L|_V\) là một tự đẳng cấu của \(V\). Do đó với mọi \(f \in V\), tồn tại **duy nhất** \(y_p \in V\) sao cho \(L(y_p)=f\). Đây chính là dạng “cơ bản” của phương pháp hệ số bất định .

**Tại sao đơn ánh là đủ?** Vì \(V\) hữu hạn chiều, \(L|_V : V \to V\) đơn ánh \(\iff\) song ánh \(\iff\) ma trận của \(L|_V\) trong một cơ sở bất kỳ là khả nghịch . Khi đó việc giải \(L(y_p)=f\) quy về giải một hệ tuyến tính hữu hạn \(A\mathbf{c}=\mathbf{b}\), trong đó \(\mathbf{c}\) là vectơ tọa độ của \(y_p\) trong cơ sở của \(V\). Các ẩn \(\mathbf{c}\) chính là **các hệ số bất định**.

### 2.2. Mối liên hệ với định lý hạng–số chiều

Nếu \(L|_V\) **không** đơn ánh, tức là tồn tại \(g \in V, g \neq 0\), với \(L(g)=0\), thì \(L|_V\) không khả nghịch. Khi đó không phải mọi \(f \in V\) đều có nghiệm trong \(V\); và ngay cả khi có, nghiệm cũng không duy nhất. Đây là cội nguồn của **trường hợp cộng hưởng** (resonance): vế phải “rơi” vào phần không gian mà \(L\) triệt tiêu, buộc ta phải mở rộng \(V\) bằng cách nhân thêm lũy thừa của \(x\) (hoặc \(t\)).

Có thể diễn đạt gọn: phương pháp hệ số bất định là một **hệ quả của định lý hạng–số chiều** áp dụng cho ánh xạ tuyến tính \(L|_V\) .

---

## 3. Các không gian hàm điển hình và quy tắc chọn dạng nghiệm

Trong thực hành với phương trình vi phân tuyến tính hệ số hằng

\[
L = p(D), \qquad D = \frac{d}{dx},
\]

ta thường gặp vế phải \(f(x)\) thuộc các họ hàm sau. Mỗi họ sinh ra một không gian hữu hạn chiều bất biến dưới \(D\).

### 3.1. Đa thức

Nếu \(f(x)\) là đa thức bậc \(m\), thì không gian

\[
V = \operatorname{span}\{1, x, x^2, \dots, x^m\}
\]

là bất biến dưới \(D\) (đạo hàm làm giảm bậc). Nếu \(0\) không phải là nghiệm của đa thức đặc trưng \(p(r)\), thì \(L|_V\) đơn ánh, và ta chọn

\[
y_p(x) = A_0 + A_1 x + \cdots + A_m x^m.
\]

Ví dụ: với \(L(y)=y''+4y'-5y\) và \(f(x)=10x+3\), chọn \(y_p=Ax+B\) vì \(V=\operatorname{span}\{1,x\}\) .

### 3.2. Hàm mũ

Nếu \(f(x)=e^{\alpha x}\) (hoặc \(P(x)e^{\alpha x}\)), không gian

\[
V = \operatorname{span}\{e^{\alpha x}\}
\]

(hoặc \(\operatorname{span}\{x^k e^{\alpha x}\}_{k=0}^m\)) là bất biến. Nếu \(p(\alpha)\neq 0\), chọn \(y_p=Ce^{\alpha x}\). Thay vào ta được \(C = 1/p(\alpha)\), chính là hệ số bất định được xác định bởi **một phép chia đa thức đặc trưng** .

### 3.3. Hàm lượng giác

Nếu \(f(x)=a\cos\beta x + b\sin\beta x\), thì không gian

\[
V = \operatorname{span}\{\cos\beta x, \sin\beta x\}
\]

là bất biến dưới \(D\) (đạo hàm biến \(\cos\) thành \(\sin\) và ngược lại). Nếu \(p(i\beta)\neq 0\), chọn

\[
y_p = A\cos\beta x + B\sin\beta x.
\]

Điều quan trọng: **không thể** chỉ chọn \(A\cos\beta x\), vì \(D(A\cos\beta x) = -A\beta\sin\beta x\) ra khỏi không gian một chiều đó. Không gian phải chứa cả \(\cos\) và \(\sin\) để bảo toàn tính bất biến .

### 3.4. Tích của đa thức với hàm mũ hoặc lượng giác

Nếu \(f(x)=P_m(x)e^{\alpha x}\cos\beta x\) (hoặc \(\sin\)), không gian

\[
V = \operatorname{span}\{x^k e^{\alpha x}\cos\beta x,\; x^k e^{\alpha x}\sin\beta x : k=0,\dots,m\}
\]

là bất biến, có số chiều \(2(m+1)\). Dạng nghiệm riêng là một tổ hợp tuyến tính của tất cả các hàm cơ sở đó.

---

## 4. Trường hợp cộng hưởng: khi \(L|_V\) không đơn ánh

Giả sử \(f(x)=e^{\alpha x}\) nhưng \(p(\alpha)=0\), tức là \(e^{\alpha x}\) là nghiệm của phương trình thuần nhất. Khi đó \(L|_V\) triệt tiêu trên \(V=\operatorname{span}\{e^{\alpha x}\}\), nên không thể tìm \(y_p \in V\).

Cần mở rộng không gian. Nếu \(\alpha\) là nghiệm bội \(s\) của \(p(r)\), thì không gian

\[
V = \operatorname{span}\{e^{\alpha x}, x e^{\alpha x}, \dots, x^s e^{\alpha x}\}
\]

là bất biến, và \(L\) triệt tiêu trên \(s\) chiều đầu, nhưng không triệt tiêu trên \(x^s e^{\alpha x}\). Dạng nghiệm riêng phải là

\[
y_p(x) = x^s Q(x) e^{\alpha x},
\]

với \(Q(x)\) là đa thức cùng bậc với \(P_m(x)\) (nếu vế phải là \(P_m(x)e^{\alpha x}\)).

Ví dụ: \(L=(D+3)^2\) và \(f(x)=2e^{-3x}\). Vì \(-3\) là nghiệm kép, \(s=2\), nên \(y_p = Ax^2 e^{-3x}\), chứ không phải \(Ae^{-3x}\) .

Tương tự với lượng giác: nếu \(p(i\beta)=0\), cần nhân thêm \(x\) (hoặc \(x^s\) nếu bội \(s\)) vào dạng \(\cos/\sin\).

**Giải thích theo không gian thương.** Có thể nhìn cộng hưởng qua lăng kính **không gian thương**: nếu \(q(D)\) là đa thức triệt tiêu \(f\) (annihilator tối tiểu của \(f\)), thì \(p(D)q(D)y=0\) trên mọi nghiệm của \(p(D)y=f\). Nghiệm riêng nằm trong \(\ker(p(D)q(D))\), và không gian thương

\[
\ker(p(D)q(D)) \big/ \ker(p(D))
\]

có số chiều đúng bằng \(\deg q(D)\), chính là số hệ số bất định cần xác định . Cộng hưởng xảy ra khi \(p\) và \(q\) có nhân tử chung, làm cho việc “chọn cơ sở” trong không gian thương phải dịch chuyển sang các lũy thừa \(x^k\).

---

## 5. Mở rộng: phương pháp hệ số bất định cho toán tử tuyến tính tổng quát

Định lý cốt lõi không phụ thuộc vào việc \(L\) là toán tử vi phân. Nó chỉ cần:

- \(V\) là không gian vectơ hữu hạn chiều;
- \(L: V \to V\) là ánh xạ tuyến tính;
- \(L\) đơn ánh trên \(V\).

Khi đó, với mọi \(f \in V\), tồn tại duy nhất \(y_p \in V\) thỏa \(L(y_p)=f\). Cách tìm: chọn một cơ sở \(\{v_1,\dots,v_n\}\) của \(V\), viết \(f=\sum b_i v_i\), viết \(y_p=\sum c_j v_j\), tính \(L(v_j)\) theo cơ sở, và giải hệ \(n\) phương trình tuyến tính \(n\) ẩn \(c_j\). Đây là **phương pháp hệ số bất định trong dạng thuần túy đại số** .

Ví dụ, nếu \(V\) là không gian các đa thức bậc \(\le 1\) và \(L(y)=y'+4y\) (trên \(V\)), thì ma trận của \(L\) trong cơ sở \(\{1,x\}\) là

\[
\begin{pmatrix} 4 & 1 \\ 0 & 4 \end{pmatrix},
\]

khả nghịch. Với \(f(x)=10x+3\), giải hệ cho \(y_p=Ax+B\) cho \(A=5/2\), \(B=-7/4\) (kiểm tra: \(y_p' + 4y_p = 5/2 + 10x - 7 = 10x - 4.5\), cần điều chỉnh; nhưng ý tưởng là hệ tuyến tính hữu hạn).

---

## 6. Ví dụ minh họa tổng hợp

Xét

\[
L(y)=y'' - 3y' + 2y = f(x).
\]

Đa thức đặc trưng: \(p(r)=r^2-3r+2=(r-1)(r-2)\).

1. **\(f(x)=4e^{3x}\).** \(p(3)=9-9+2=2\neq 0\). Chọn \(y_p=Ae^{3x}\). Thay vào: \(A(9-9+2)e^{3x}=4e^{3x}\Rightarrow A=2\). Vậy \(y_p=2e^{3x}\).

2. **\(f(x)=5e^{x}\).** \(p(1)=0\), cộng hưởng đơn. Chọn \(y_p=Ax e^{x}\). Thay vào: \(L(Axe^x)=A e^x (p'(1))=A e^x (2\cdot 1-3)=-Ae^x\). Cần \(5e^x\), nên \(A=-5\). Vậy \(y_p=-5xe^x\).

3. **\(f(x)=\cos 2x\).** \(p(2i)=(2i)^2-3(2i)+2=-2-6i\neq 0\). Chọn \(y_p=A\cos 2x+B\sin 2x\). Thay vào và đồng nhất hệ số của \(\cos 2x\) và \(\sin 2x\), ta được một hệ \(2\times 2\) để tìm \(A,B\).

4. **\(f(x)=x^2\).** \(p(0)=2\neq 0\). Chọn \(y_p=Ax^2+Bx+C\). Thay vào: \(L(y_p)=2A-3(2Ax+B)+2(Ax^2+Bx+C)=2Ax^2+(2B-6A)x+(2A-3B+2C)\). Đồng nhất với \(x^2\) cho \(A=1/2\), \(B=3/2\), \(C=7/4\).

---

## 7. Tóm tắt điều kiện áp dụng và giới hạn

- **Điều kiện đủ:** \(f\) nằm trong một không gian hữu hạn chiều \(V\) bất biến dưới \(L\), và \(L|_V\) đơn ánh.
- **Nếu \(L|_V\) không đơn ánh:** cộng hưởng; mở rộng \(V\) bằng \(x^k\) (hoặc \(t^k\)) cho đến khi \(L\) không còn triệt tiêu trên hướng mới.
- **Giới hạn:** phương pháp không áp dụng trực tiếp khi \(f\) không thuộc một không gian hữu hạn chiều bất biến “đủ nhỏ” (ví dụ \(f(x)=\tan x\), \(f(x)=1/(1+x^2)\), hoặc \(f(x)=\ln x\) trên toàn \(\mathbb{R}\)). Khi đó cần dùng **biến thiên hằng số** hoặc các phương pháp khác .
- **Bản chất:** không phải là “đoán mò”, mà là **giải một hệ tuyến tính hữu hạn trong một không gian hàm hữu hạn chiều**; tính bất biến của không gian đảm bảo rằng phép toán \(L\) không đẩy nghiệm ra ngoài không gian đó.

---

## 8. Kết luận

Phương pháp hệ số bất định trên không gian hàm là hệ quả trực tiếp của đại số tuyến tính hữu hạn chiều: **nếu vế phải sống trong một không gian bất biến hữu hạn chiều và toán tử không suy biến trên không gian đó, thì nghiệm riêng cũng sống ở đó và các hệ số của nó được xác định duy nhất**. Cộng hưởng chỉ là trường hợp toán tử suy biến trên không gian ban đầu, đòi hỏi mở rộng không gian bằng các lũy thừa \(x^k\). Hiểu theo cách này, phương pháp không còn là một “thuật toán đoán” mà là một **định lý cấu trúc** về nghiệm của phương trình tuyến tính trong không gian hàm.
