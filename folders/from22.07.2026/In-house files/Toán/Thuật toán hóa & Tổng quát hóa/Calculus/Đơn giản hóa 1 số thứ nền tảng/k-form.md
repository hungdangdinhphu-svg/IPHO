https://chat.deepseek.com/share/qi67w9pao1lbo4cayp

# Giải thích k-form trong $\mathbb{R}^3$ từ con số 0

Mình sẽ đi chậm, định nghĩa **mọi** thuật ngữ, kèm ví dụ số cụ thể. Bạn đọc tuần tự từ trên xuống, đừng nhảy cóc — vì mỗi phần dùng đúng những thứ đã định nghĩa ở phần trước.

---

## 0. Bức tranh lớn: "form" là cái gì?

Trước hết, hãy quên chữ "form" đi. Nó chỉ là **một loại ánh xạ** mà:

- **Nhận vào $k$ vector** (trong $\mathbb{R}^3$),
- **Trả về một số thực**,
- **Tuyến tính** theo từng vector (định nghĩa ở §2),
- **Phản đối xứng** (đổi chỗ hai vector thì đổi dấu — định nghĩa ở §5).

$k$ chính là **số lượng vector đầu vào**. Đó là toàn bộ ý nghĩa của chữ "$k$-form". $1$-form nhận 1 vector, $2$-form nhận 2 vector, $3$-form nhận 3 vector. Trong $\mathbb{R}^3$ chỉ có $k = 0,1,2,3$ vì không thể nhận 4 vector độc lập trong không gian 3 chiều (sẽ giải thích ở §7).

Ý nghĩa hình học (rất quan trọng, nhớ kỹ):

| Loại | Nhận vào | Trả về | Đo cái gì |
|---|---|---|---|
| $0$-form | không có gì (chỉ 1 điểm) | số | giá trị hàm số tại điểm đó |
| $1$-form | 1 vector | số | "hình chiếu có hướng" của vector |
| $2$-form | 2 vector | số | "diện tích có hướng" của hình bình hành |
| $3$-form | 3 vector | số | "thể tích có hướng" của hình hộp |

---

## 1. Nền tảng: vector, cơ sở, tọa độ trong $\mathbb{R}^3$

### 1.1. Vector

Một **vector** trong $\mathbb{R}^3$ là một bộ ba số thực $(v_1, v_2, v_3)$. Ví dụ: $v = (1, 2, -3)$.

Có hai thao tác trên vector:
- **Cộng**: $(1,2,3) + (4,5,6) = (5,7,9)$.
- **Nhân vô hướng** (vô hướng = số thực): $2 \cdot (1,2,3) = (2,4,6)$.

Tổ hợp hai thao tác trên gọi là **tổ hợp tuyến tính**: $a u + b v$ với $a, b \in \mathbb{R}$.

### 1.2. Cơ sở chuẩn (standard basis)

Ký hiệu:
$$
e_1 = (1,0,0), \quad e_2 = (0,1,0), \quad e_3 = (0,0,1).
$$
Mọi vector $v = (v_1, v_2, v_3)$ viết được duy nhất thành
$$
v = v_1 e_1 + v_2 e_2 + v_3 e_3.
$$
Ba số $v_1, v_2, v_3$ gọi là **tọa độ** của $v$ theo cơ sở $(e_1, e_2, e_3)$. Bộ $(e_1, e_2, e_3)$ gọi là **cơ sở** vì: (i) mọi vector biểu diễn được, (ii) biểu diễn là duy nhất.

Đôi khi mình viết tắt $e_1 = \partial_x$, $e_2 = \partial_y$, $e_3 = \partial_z$ — cùng một thứ, chỉ là ký hiệu hay dùng trong hình học vi phân (nó gợi ý "đạo hàm theo hướng $x$"). Đừng bối rối: $e_1$ và $\partial_x$ là **một**.

---

## 2. Ánh xạ tuyến tính và phiếm hàm tuyến tính (linear functional / covector)

### 2.1. Ánh xạ tuyến tính là gì?

Một **ánh xạ tuyến tính** $L: \mathbb{R}^3 \to \mathbb{R}$ là một quy tắc gán mỗi vector $v$ một số $L(v)$, thỏa **hai điều kiện**:

1. **Cộng tính**: $L(u + v) = L(u) + L(v)$ với mọi $u, v$.
2. **Thuần nhất**: $L(a v) = a L(v)$ với mọi $a \in \mathbb{R}$.

Gộp lại: $L(a u + b v) = a L(u) + b L(v)$. Gọi tắt là **tuyến tính**.

Một ánh xạ tuyến tính từ $\mathbb{R}^3$ vào $\mathbb{R}$ còn gọi là **phiếm hàm tuyến tính** (linear functional), hoặc **covector** (đối vector), hoặc **$1$-tensor phản biến** — ba tên, cùng một thứ.

### 2.2. Ví dụ cụ thể

Cho $L(v) = 2v_1 - 3v_2 + 5v_3$. Kiểm tra:
- $L((1,1,1)) = 2 - 3 + 5 = 4$.
- $L((0,1,0)) = -3$.
- $L(2\cdot(1,0,0)) = L((2,0,0)) = 4 = 2 \cdot 2 = 2 L((1,0,0))$. ✓

---


Đây là một ví dụ minh họa **phiếm hàm tuyến tính** (linear functional) trên $\mathbb{R}^3$ — nói nôm na là một ánh xạ tuyến tính nhận vector 3 thành phần và trả về một số vô hướng:

$$L(v) = 2v_1 - 3v_2 + 5v_3, \quad v = (v_1, v_2, v_3) \in \mathbb{R}^3$$

Ba dòng kiểm tra chỉ đang thay số vào thôi:

* $L(1, 1, 1) = 2(1) - 3(1) + 5(1) = 4$
* $L(0, 1, 0) = 2(0) - 3(1) + 5(0) = -3$
* $L(2 \cdot (1,0,0)) = L(2,0,0) = 4 = 2 \cdot 2 = 2L(1,0,0)$ (minh họa tính thuần nhất bậc 1: $L(c v) = c L(v)$)

### Những chỗ hơi "cấn" về mặt ký hiệu / trình bày

* **Không phân biệt kiểu trả về:** Đề viết $L(v)$ như một hàm số thực, nhưng nếu nhìn theo góc độ hình học/đại số đa tuyến thì đây là một **1-form** (đối vector) trên $\mathbb{R}^3$:

$$\omega = 2\,dx^1 - 3\,dx^2 + 5\,dx^3$$



Khi ghép với vector cơ sở chuẩn $(e_1, e_2, e_3)$, kết quả là vô hướng; viết gọn kiểu "ví dụ cụ thể" thì chấp nhận được, nhưng hơi thiếu ngữ cảnh miền giá trị.
* **Dòng cuối hơi rườm rà:** $L(2\cdot(1,0,0)) = \dots = 2\cdot 2 = 2L(1,0,0)$ đúng về mặt số học, nhưng đáng lẽ nên tách rõ hai vế của tính tuyến tính (cộng tính + thuần nhất) thay vì nhét mỗi phép nhân vô hướng kèm dấu tick.
* **Thiếu chú thích không gian:** Không nói rõ trường vô hướng là $\mathbb{R}$ hay $\mathbb{C}$ (dù nhìn số thì ngầm hiểu là $\mathbb{R}$).

Tóm lại: không có lỗi tính toán nghiêm trọng, chỉ là một đoạn slide/ghi chú nhập môn đại số tuyến tính viết hơi cụt và thiếu khung hình thức. Bạn đang đọc nó trong mục nào (đại số tuyến tính hay phần mở đầu sang dạng vi phân)?

---

### 2.3. Điều kỳ diệu: phiếm hàm tuyến tính được xác định bởi giá trị trên cơ sở

Vì $v = v_1 e_1 + v_2 e_2 + v_3 e_3$ và $L$ tuyến tính:
$$
L(v) = v_1 L(e_1) + v_2 L(e_2) + v_3 L(e_3).
$$
Nghĩa là: **chỉ cần biết ba số $L(e_1), L(e_2), L(e_3)$ là biết toàn bộ $L$**. Ba số đó gọi là **thành phần** của $L$ theo cơ sở.

Ví dụ trên: $L(e_1)=2$, $L(e_2)=-3$, $L(e_3)=5$.

---

Nói thẳng ra thì đây là định lý **ánh xạ tuyến tính được xác định hoàn toàn bởi giá trị trên cơ sở**, viết lại dưới dạng "kỳ diệu" cho phiếm hàm tuyến tính (tiếp nối đúng ví dụ $L(v) = 2v_1 - 3v_2 + 5v_3$ ở ảnh trước).

Ý cốt lõi rất đơn giản:

* Mọi vector $v \in V$ đều phân tích được theo cơ sở $\{e_1, e_2, e_3\}$:

$$v = v_1 e_1 + v_2 e_2 + v_3 e_3$$


* Vì $L$ tuyến tính (bảo toàn cộng và nhân vô hướng), bạn không cần phải "dò" $L(v)$ cho vô số vector nữa; chỉ cần áp dụng tính tuyến tính một lần là bung ra ngay:

$$L(v) = v_1 L(e_1) + v_2 L(e_2) + v_3 L(e_3)$$


* Nên nếu biết 3 con số $a_i = L(e_i)$, bạn biết công thức của $L$ trên **toàn bộ** không gian.



### Vì sao nó "cấn" khi đọc (nhất là nếu bạn đang nhìn từ góc đối ngẫu / 1-form)

* **Không có gì "kỳ diệu" cả, đây là hệ quả trực tiếp của định nghĩa tuyến tính:** Trong không gian hữu hạn chiều, mọi ánh xạ tuyến tính đều bị chốt bởi ảnh của cơ sở. Gọi nó là "điều kỳ diệu" chủ yếu là văn phong diễn giải nhập môn.
* **Ngầm giả định $\{e_1, e_2, e_3\}$ là cơ sở của không gian:** Đoạn này không nhắc lại giả thiết đó; nếu chỉ là tập sinh chưa độc lập tuyến tính thì biểu diễn tọa độ không duy nhất, còn nếu là cơ sở chuẩn tắc thì $L(e_1), L(e_2), L(e_3)$ trùng khớp với các hệ số $(2, -3, 5)$ ở ảnh trước.


* **Góc nhìn đối ngẫu (dual space) bị làm mờ:** Nếu viết theo cơ sở đối ngẫu $\{e^1, e^2, e^3\}$ (với $e^i(e_j) = \delta^i_j$), thì:

$$L = L(e_1)\,e^1 + L(e_2)\,e^2 + L(e_3)\,e^3$$



Khi đó $(L(e_1), L(e_2), L(e_3))$ mới thực sự hiện rõ là **tọa độ của $L$ trong không gian đối ngẫu $V^*$**, chứ không chỉ là "3 số lẻ loi gắn với cơ sở gốc".

Tóm lại: nội dung toán học đúng, chỉ là kiểu viết "hype" cho một mệnh đề cơ bản của đại số tuyến tính. Bạn có thấy chỗ nào trong phần định nghĩa "thành phần của $L$" này còn mập mờ khi chuyển sang ma trận hàng/1-form không?

Bổ sung thêm tý:

Cái máy $L$ này chỉ biết "ăn" vector và "nhả" ra 1 con số, mà tính kiểu cộng/nhân thẳng thừng.

Giả sử bạn có 3 cục gạch mẫu: $e_1, e_2, e_3$. Bất kỳ vector $v$ nào cũng chỉ là đem 3 cục gạch đó trộn lại theo tỷ lệ $(v_1, v_2, v_3)$.

Thay vì bắt máy $L$ thử từng đống trộn một, bạn chỉ cần hỏi nó đúng 3 câu:

* $e_1$ ra mấy? $\rightarrow 2$
* $e_2$ ra mấy? $\rightarrow -3$
* $e_3$ ra mấy? $\rightarrow 5$

Xong. Từ giờ có đưa vector nào thì cứ lấy tỷ lệ nhân với 3 số đó rồi cộng lại là ra kết quả. Không cần hỏi thêm gì nữa.

---

### 2.4. Không gian đối ngẫu $(\mathbb{R}^3)^*$

Tập hợp **tất cả** các phiếm hàm tuyến tính trên $\mathbb{R}^3$ được ký hiệu là $(\mathbb{R}^3)^*$, gọi là **không gian đối ngẫu** (dual space). Nó cũng là không gian vector 3 chiều: cộng hai phiếm hàm, nhân vô hướng một phiếm hàm đều ra phiếm hàm.

### 2.5. Cơ sở đối ngẫu: $dx, dy, dz$

Định nghĩa ba phiếm hàm đặc biệt:

$$
dx(e_1) = 1,\quad dx(e_2) = 0,\quad dx(e_3) = 0;
$$
$$
dy(e_1) = 0,\quad dy(e_2) = 1,\quad dy(e_3) = 0;
$$
$$
dz(e_1) = 0,\quad dz(e_2) = 0,\quad dz(e_3) = 1.
$$

Nói ngắn: **$dx$ "rút" tọa độ thứ nhất ra**: $dx(v_1, v_2, v_3) = v_1$. Tương tự $dy$ rút $v_2$, $dz$ rút $v_3$.

Ba phiếm hàm này lập thành **cơ sở đối ngẫu** (dual basis) của $(\mathbb{R}^3)^*$: mọi phiếm hàm tuyến tính $L$ viết duy nhất thành
$$
L = L(e_1)\, dx + L(e_2)\, dy + L(e_3)\, dz.
$$

---

Nó đang định nghĩa **cơ sở đối ngẫu** $\{dx, dy, dz\}$ — thực chất chỉ là 3 cái **hàm lấy tọa độ** (coordinate projection functionals):

* $dx$ nhận vector $v = (v_1, v_2, v_3)$ và trả về đúng số thứ nhất: $dx(v) = v_1$.
* $dy$ trả về đúng số thứ hai: $dy(v) = v_2$.
* $dz$ trả về đúng số thứ ba: $dz(v) = v_3$.



Mấy dòng $dx(e_1) = 1, dx(e_2) = 0, dx(e_3) = 0$ chỉ là áp dụng quy tắc đó vào 3 vector cơ sở chuẩn $e_1 = (1,0,0)$, $e_2 = (0,1,0)$, $e_3 = (0,0,1)$. Viết gọn theo ký hiệu Kronecker delta là $dx^i(e_j) = \delta^i_j$.

**Mục đích của nó** (nối thẳng về ví dụ $L(v) = 2v_1 - 3v_2 + 5v_3$ ở ảnh đầu):
Vì $v_1 = dx(v)$, $v_2 = dy(v)$, $v_3 = dz(v)$, nên cái hàm $L$ ban đầu có thể viết lại thành tổ hợp tuyến tính của 3 hàm $dx, dy, dz$:


$$L = 2\,dx - 3\,dy + 5\,dz$$


Thế nên $\{dx, dy, dz\}$ đóng vai trò là **cơ sở** của không gian các phiếm hàm tuyến tính (không gian đối ngẫu $V^*$). Mọi 1-form / phiếm hàm tuyến tính đều chỉ là cộng trừ nhân số mấy cái $dx, dy, dz$ này lại với nhau.

---

⚠️ **Cảnh báo cực quan trọng**: Ký hiệu $dx$ ở đây **không phải** "một lượng vô cùng bé". Nó là **một phiếm hàm tuyến tính** cụ thể. Sách giáo khoa hay dùng $dx$ cho cả hai nghĩa; hãy nhớ: trong ngữ cảnh form, $dx$ = phiếm hàm "lấy tọa độ $x$".

Quay lại ví dụ $L(v) = 2v_1 - 3v_2 + 5v_3$, ta viết:
$$
L = 2\,dx - 3\,dy + 5\,dz.
$$

---

## 3. $1$-form: định nghĩa chính thức

### 3.1. $1$-form tại một điểm

**Một $1$-form tại điểm $p \in \mathbb{R}^3$** là **một phiếm hàm tuyến tính trên không gian các vector đặt tại $p$** (không gian này gọi là **không gian tiếp xúc** $T_p\mathbb{R}^3$, nhưng trong $\mathbb{R}^3$ nó chỉ đơn giản là bản sao của $\mathbb{R}^3$ dán nhãn bằng $p$).

Vì mọi $1$-form tại $p$ là một phiếm hàm tuyến tính, nó có dạng
$$
\omega_p = P(p)\, dx + Q(p)\, dy + R(p)\, dz
$$
với $P, Q, R$ là ba số thực phụ thuộc vào $p$.

### 3.2. $1$-form như một "trường" (differential $1$-form)

**Một $1$-form (vi phân) trên một miền $U \subset \mathbb{R}^3$** là quy tắc gán cho **mỗi điểm** $p \in U$ một $1$-form $\omega_p$ tại $p$, sao cho $P, Q, R$ là các **hàm trơn** của $p = (x,y,z)$. Ta viết gọn:
$$
\omega = P(x,y,z)\, dx + Q(x,y,z)\, dy + R(x,y,z)\, dz.
$$
Chữ "trơn" nghĩa là đủ đạo hàm để làm tính toán — bạn cứ hình dung $P, Q, R$ là các hàm bình thường như $x^2 y + \sin z$.

### 3.3. Cách dùng: "cắm" vector vào $1$-form để lấy số

Tại điểm $p$, cắm vector $v = (v_1, v_2, v_3)$ vào $\omega_p$:
$$
\omega_p(v) = P(p)\, v_1 + Q(p)\, v_2 + R(p)\, v_3.
$$

**Ví dụ số**: cho $\omega = x\, dx + 2y\, dy - z\, dz$ tại $p = (1, 2, 3)$, và $v = (1, 0, -1)$.
- $P = x = 1$, $Q = 2y = 4$, $R = -z = -3$.
- $\omega_p(v) = 1 \cdot 1 + 4 \cdot 0 + (-3)\cdot(-1) = 1 + 0 + 3 = 4$.

### 3.4. Ý nghĩa hình học của $1$-form

$1$-form $\omega = P\,dx + Q\,dy + R\,dz$ tại $p$ có thể xem như **một vector** $F = (P, Q, R)$ mà phép cắm vào $v$ chính là **tích vô hướng** $F \cdot v$. Vậy $1$-form đo "hình chiếu của $v$ lên hướng $F$". Trong vật lý, $1$-form kiểu này xuất hiện như **công vi phân** $\vec F \cdot d\vec r$ — đúng tinh thần đó.

### 3.5. Ví dụ quan trọng nhất: vi phân của hàm số $f$

Cho hàm $f: \mathbb{R}^3 \to \mathbb{R}$ trơn. **Vi phân** của $f$ là $1$-form:
$$
df = \frac{\partial f}{\partial x}\, dx + \frac{\partial f}{\partial y}\, dy + \frac{\partial f}{\partial z}\, dz.
$$
Cắm $v$ vào $df$: $df_p(v) = \nabla f(p) \cdot v$ — **đạo hàm theo hướng** của $f$ theo $v$. Đây là lý do $1$-form xuất hiện khắp nơi: nó là "tốc độ thay đổi của một đại lượng theo hướng".

### 3.6. Tích phân $1$-form dọc đường cong

Cho đường cong $\gamma: [a,b] \to \mathbb{R}^3$. Ký hiệu $\gamma'(t) = (x'(t), y'(t), z'(t))$ là **vector vận tốc** (đạo hàm theo $t$). **Tích phân của $1$-form $\omega$ dọc $\gamma$** là
$$
\int_\gamma \omega := \int_a^b \omega_{\gamma(t)}(\gamma'(t))\, dt.
$$
Với $\omega = P\,dx + Q\,dy + R\,dz$, công thức này chính là
$$
\int_a^b \big(P\, x' + Q\, y' + R\, z'\big)\, dt,
$$
tức công thức tích phân đường quen thuộc. Ký hiệu "$P\,dx$" trong tích phân đường **chính là** $P \cdot x'(t)\, dt$ — đó là lý do $dx$ xuất hiện.

---

## 4. Tích ngoài (wedge product)

Đây là **phép toán mới** duy nhất bạn phải học. Nó là "phép nhân" hai dạng với nhau, ký hiệu $\wedge$ (đọc "wedge").

### 4.1. Định nghĩa cho hai $1$-form

Cho $\alpha, \beta$ là hai $1$-form. **Tích ngoài** $\alpha \wedge \beta$ là một **$2$-form** được định nghĩa bởi: với mọi cặp vector $u, v$,
$$
(\alpha \wedge \beta)(u, v) := \alpha(u)\,\beta(v) - \alpha(v)\,\beta(u).
$$

Đọc chậm: "lấy $\alpha$ ăn $u$ nhân $\beta$ ăn $v$, trừ đi $\alpha$ ăn $v$ nhân $\beta$ ăn $u$".

### 4.2. Ba tính chất phải nhớ

**(a) Phản đối xứng** (alternating): đổi chỗ hai đối số thì đổi dấu:
$$
(\alpha \wedge \beta)(v, u) = -(\alpha \wedge \beta)(u, v).
$$
Chứng minh: $(\alpha\wedge\beta)(v,u) = \alpha(v)\beta(u) - \alpha(u)\beta(v) = -[\alpha(u)\beta(v) - \alpha(v)\beta(u)]$. ✓

**(b) Tự cắm vào chính mình thì bằng 0**:
$$
(\alpha \wedge \alpha)(u, v) = \alpha(u)\alpha(v) - \alpha(v)\alpha(u) = 0.
$$
Suy ra $dx \wedge dx = 0$, $dy \wedge dy = 0$, $dz \wedge dz = 0$.

**(c) Đổi thứ tự hai nhân tử thì đổi dấu**:
$$
\alpha \wedge \beta = - \beta \wedge \alpha.
$$
Chứng minh: $(\beta\wedge\alpha)(u,v) = \beta(u)\alpha(v) - \beta(v)\alpha(u) = -[\alpha(u)\beta(v) - \alpha(v)\beta(u)]$. ✓

Suy ra $dx \wedge dy = -dy \wedge dx$, $dy \wedge dz = -dz \wedge dy$, $dz \wedge dx = -dx \wedge dz$.

### 4.3. Ví dụ số cụ thể

Lấy $\omega = dx \wedge dy$. Cắm $u = e_1 = (1,0,0)$ và $v = e_2 = (0,1,0)$:
$$
(dx \wedge dy)(e_1, e_2) = dx(e_1)\,dy(e_2) - dx(e_2)\,dy(e_1) = 1\cdot 1 - 0 \cdot 0 = 1.
$$
Đổi chỗ:
$$
(dx \wedge dy)(e_2, e_1) = dx(e_2)\,dy(e_1) - dx(e_1)\,dy(e_2) = 0 - 1 = -1.
$$
Cắm cặp "lệch":
$$
(dx \wedge dy)(e_1, e_3) = 1 \cdot 0 - 0 \cdot 0 = 0.
$$
$$
(dx \wedge dy)(e_2, e_3) = 0 \cdot 0 - 0 \cdot 1 = 0.
$$

### 4.4. Ý nghĩa hình học của $dx \wedge dy$

Với hai vector $u = (u_1, u_2, u_3)$, $v = (v_1, v_2, v_3)$:
$$
(dx \wedge dy)(u, v) = u_1 v_2 - v_1 u_2 = \det\begin{pmatrix} u_1 & v_1 \\ u_2 & v_2 \end{pmatrix}.
$$
Đây chính là **diện tích có hướng** của hình bình hành tạo bởi $u, v$ **sau khi chiếu xuống mặt phẳng $xy$**. "Có hướng" vì nếu $u,v$ xoay ngược chiều kim đồng hồ thì dương, cùng chiều kim đồng hồ thì âm.

Đây là lý do **tại sao phải phản đối xứng**: diện tích có hướng phải đổi dấu khi đổi thứ tự hai cạnh. Nếu bạn định nghĩa một cái "đo diện tích" mà không đổi dấu, nó không còn là diện tích có hướng nữa.

---

## 5. $2$-form: định nghĩa chính thức

### 5.1. Định nghĩa

**Một $2$-form tại điểm $p$** là ánh xạ $\omega_p: T_p\mathbb{R}^3 \times T_p\mathbb{R}^3 \to \mathbb{R}$ thỏa:

1. **Song tuyến tính**: tuyến tính theo từng đối số:
$$
\omega(a u + b u', v) = a\,\omega(u,v) + b\,\omega(u',v),
$$
và tương tự theo $v$.

2. **Phản đối xứng** (alternating): $\omega(v, u) = -\omega(u, v)$, và do đó $\omega(v,v) = 0$.

**Một $2$-form trên miền $U$** là quy tắc gán mỗi $p \in U$ một $2$-form $\omega_p$, các hệ số phụ thuộc trơn vào $p$.

### 5.2. Cơ sở của không gian $2$-form trong $\mathbb{R}^3$

Từ §4, các tích ngoài của các cơ sở $1$-form cho ta các $2$-form cơ bản. Có $3 \cdot 3 = 9$ tích có thể, nhưng nhờ $dx \wedge dx = 0$ và phản đối xứng, chỉ còn **3 tích độc lập**:

$$
dx \wedge dy,\qquad dy \wedge dz,\qquad dz \wedge dx.
$$

(Các cặp còn lại như $dy \wedge dx$, $dz \wedge dy$, $dx \wedge dz$ chỉ là bội $-1$ của ba cái trên; các cặp tự cắm bằng 0.)

**Định lý**: mọi $2$-form trong $\mathbb{R}^3$ viết duy nhất thành
$$
\omega = P\, dx \wedge dy + Q\, dy \wedge dz + R\, dz \wedge dx,
$$
với $P, Q, R$ là các hàm của $(x,y,z)$.

Đây là lý do không gian $2$-form trong $\mathbb{R}^3$ **cũng có chiều 3**, giống không gian $1$-form — nhưng vai trò hình học thì khác hẳn.

### 5.3. Ví dụ số

Cho $\omega = 3\, dx \wedge dy - dx \wedge dz$ tại điểm bất kỳ (hệ số hằng cho dễ). Viết lại cho đúng chuẩn $dz \wedge dx$: $-dx \wedge dz = dz \wedge dx$. Vậy
$$
\omega = 3\, dx \wedge dy + 1\, dz \wedge dx.
$$

Cắm $u = (1, 1, 0)$, $v = (2, 0, -1)$:

- $dx \wedge dy(u,v) = u_1 v_2 - v_1 u_2 = 1 \cdot 0 - 2 \cdot 1 = -2$.
- $dz \wedge dx(u,v) = u_3 v_1 - v_3 u_1 = 0 \cdot 2 - (-1)\cdot 1 = 1$.

Vậy
$$
\omega(u, v) = 3 \cdot (-2) + 1 \cdot 1 = -5.
$$

Thử đổi chỗ $v, u$:
- $dx \wedge dy(v,u) = 2 \cdot 1 - 1 \cdot 0 = 2$ (đổi dấu so với $-2$ ✓).
- $dz \wedge dx(v,u) = (-1)\cdot 1 - 0 \cdot 2 = -1$ (đổi dấu so với $1$ ✓).

Vậy $\omega(v,u) = 3\cdot 2 + 1\cdot(-1) = 5 = -\omega(u,v)$. ✓

### 5.4. Ý nghĩa hình học

Tổng quát: $\omega = P\,dx\wedge dy + Q\,dy\wedge dz + R\,dz\wedge dx$ tại $p$ là **một "vector" $G = (P, Q, R)$** mà phép cắm vào $(u,v)$ chính là **thông lượng của $G$ qua hình bình hành tạo bởi $u,v$**:
$$
\omega_p(u,v) = G(p) \cdot (u \times v),
$$
với $\times$ là tích có hướng. Kiểm tra: nếu $G = (P, Q, R)$ và $u \times v = (u_2 v_3 - u_3 v_2,\ u_3 v_1 - u_1 v_3,\ u_1 v_2 - u_2 v_1)$, thì
$$
G \cdot (u \times v) = P(u_1 v_2 - u_2 v_1) + Q(u_2 v_3 - u_3 v_2) + R(u_3 v_1 - u_1 v_3).
$$
Đúng bằng $\omega(u,v)$ với chú ý $u_1 v_2 - u_2 v_1 = (dx\wedge dy)(u,v)$ và tương tự. ✓

Vậy: **$2$-form đo thông lượng (flux) qua một mẩu mặt**. Đây là lý do $2$-form xuất hiện trong định lý Stokes, định lý Gauss.

### 5.5. Tích phân $2$-form trên mặt

Cho mặt tham số $S: \Sigma \to \mathbb{R}^3$, $\Sigma \subset \mathbb{R}^2$ với tọa độ $(s,t)$. Ký hiệu $S_s = \partial S/\partial s$, $S_t = \partial S/\partial t$. **Tích phân của $2$-form $\omega$ trên $S$** là
$$
\int_S \omega := \iint_\Sigma \omega_{S(s,t)}\big(S_s(s,t),\, S_t(s,t)\big)\, ds\, dt.
$$
Với $\omega = P\,dx\wedge dy + Q\,dy\wedge dz + R\,dz\wedge dx$ và $G = (P,Q,R)$, tích phân này bằng $\iint_\Sigma G \cdot (S_s \times S_t)\, ds\,dt$ — chính công thức **thông lượng** quen thuộc.

---

## 6. $3$-form

### 6.1. Định nghĩa

**Một $3$-form tại điểm $p$** là ánh xạ $\omega_p: (T_p\mathbb{R}^3)^3 \to \mathbb{R}$ thỏa:

1. **Tam tuyến tính** (tuyến tính theo từng đối số trong 3 đối số).
2. **Phản đối xứng**: đổi chỗ hai đối số bất kỳ thì đổi dấu.

### 6.2. Cơ sở duy nhất

Tích ngoài ba $1$-form cơ sở. Nhờ phản đối xứng, mọi hoán vị của $(dx, dy, dz)$ chỉ cho cùng một dạng sai khác dấu, và mọi cặp trùng nhau cho $0$. Vậy chỉ có **một** $3$-form cơ sở:
$$
dx \wedge dy \wedge dz.
$$
Mọi $3$-form trong $\mathbb{R}^3$ có dạng
$$
\omega = f(x,y,z)\, dx \wedge dy \wedge dz,
$$
chỉ với **một** hàm hệ số $f$. Không gian $3$-form trong $\mathbb{R}^3$ có **chiều 1**.

### 6.3. Cách cắm ba vector

Với $u, v, w \in \mathbb{R}^3$:
$$
(dx \wedge dy \wedge dz)(u, v, w) = \det \begin{pmatrix} u_1 & v_1 & w_1 \\ u_2 & v_2 & w_2 \\ u_3 & v_3 & w_3 \end{pmatrix}.
$$
Đây chính là **thể tích có hướng** của hình hộp tạo bởi $u, v, w$. Đổi thứ tự hai vector → đổi dấu định thức ✓ (khớp với phản đối xứng). Ba vector phụ thuộc tuyến tính (nằm trên một mặt phẳng) → thể tích $0$ ✓ (khớp với $\omega(u,v,w)=0$ nếu trùng).

Với $\omega = f\, dx\wedge dy\wedge dz$, cắm vào $(u,v,w)$:
$$
\omega(u,v,w) = f \cdot \det(u, v, w).
$$

### 6.4. Tích phân $3$-form trên miền thể tích

Cho miền $V \subset \mathbb{R}^3$. **Tích phân của $3$-form $\omega = f\, dx\wedge dy\wedge dz$ trên $V$** là
$$
\int_V \omega = \iiint_V f(x,y,z)\, dx\, dy\, dz.
$$
Đây chính là tích phân bội ba thông thường. Ký hiệu $dx\,dy\,dz$ trong tích phân bội **chính là** thể tích của $dx \wedge dy \wedge dz$.

---

## 7. $k$-form tổng quát (và vì sao $k \le 3$ trong $\mathbb{R}^3$)

### 7.1. Định nghĩa tổng quát

**Một $k$-form tại $p$** là ánh xạ $\omega_p: (T_p\mathbb{R}^3)^k \to \mathbb{R}$ thỏa:

1. **Đa tuyến tính** (tuyến tính theo từng đối số).
2. **Phản đối xứng**: đổi chỗ hai đối số bất kỳ thì đổi dấu.

**$0$-form** đặc biệt: ánh xạ từ tập 0 vector (chỉ có một phần tử, "bộ rỗng") vào $\mathbb{R}$ — tức là **một số**. Trên một miền, $0$-form là **một hàm số** $f(x,y,z)$.

### 7.2. Tích ngoài tổng quát

Nếu $\alpha$ là $k$-form và $\beta$ là $\ell$-form, tích ngoài $\alpha \wedge \beta$ là $(k+\ell)$-form. Với các vector $v_1, \dots, v_{k+\ell}$:
$$
(\alpha \wedge \beta)(v_1,\dots,v_{k+\ell}) = \frac{1}{k!\,\ell!} \sum_{\sigma \in S_{k+\ell}} \mathrm{sgn}(\sigma)\, \alpha(v_{\sigma(1)},\dots,v_{\sigma(k)})\, \beta(v_{\sigma(k+1)},\dots,v_{\sigma(k+\ell)}).
$$
Ở đây $S_{k+\ell}$ là tập mọi hoán vị của $k+\ell$ chỉ số, $\mathrm{sgn}(\sigma) = \pm 1$ là dấu của hoán vị (+1 nếu chẵn, -1 nếu lẻ).

Khi $k = \ell = 1$: tổng có $2! = 2$ hoán vị, hệ số $\frac{1}{1!\,1!} = 1$:
$$
(\alpha \wedge \beta)(v_1, v_2) = \alpha(v_1)\beta(v_2) - \alpha(v_2)\beta(v_1),
$$
đúng như §4.1. ✓

**Tính chất then chốt**:
$$
\alpha \wedge \beta = (-1)^{k\ell}\, \beta \wedge \alpha.
$$
- $k = \ell = 1$: $(-1)^1 = -1$ → hai $1$-form **phản giao hoán**.
- $k = \ell = 2$: $(-1)^4 = +1$ → hai $2$-form **giao hoán**.
- $k=0$: $(-1)^0 = 1$ → hàm số giao hoán với mọi thứ.

Hệ quả: **$k$-form lặp lại đối số luôn bằng $0$** nếu $k$ lẻ (vì $\omega = -\omega$), nhưng có thể khác $0$ nếu $k$ chẵn. Đây là lý do $dx \wedge dx \wedge dy = 0$ (vì 2 lần $dx$, số lẻ lần lặp).

### 7.3. Chiều không gian $\Omega^k(\mathbb{R}^3)$

Số cơ sở của không gian $k$-form trong $\mathbb{R}^n$ là $\binom{n}{k}$ (chọn $k$ phần tử từ $n$ cơ sở $1$-form, thứ tự đã bị cố định bởi phản đối xứng, chỉ còn dấu). Với $n = 3$:

| $k$ | Cơ sở | Số chiều $\binom{3}{k}$ |
|---|---|---|
| $0$ | $1$ | $1$ |
| $1$ | $dx,\ dy,\ dz$ | $3$ |
| $2$ | $dx\wedge dy,\ dy\wedge dz,\ dz\wedge dx$ | $3$ |
| $3$ | $dx\wedge dy\wedge dz$ | $1$ |
| $k > 3$ | (không có) | $0$ |

Vì $\binom{3}{k} = 0$ với $k > 3$, trong $\mathbb{R}^3$ **không có $k$-form nào với $k \ge 4$** (mọi tích ngoài của $\ge 4$ phần tử trong 3 biến đều bằng $0$ vì phải lặp ít nhất một $dx$, $dy$, hoặc $dz$).

---

## 8. Vi phân ngoài (exterior derivative) $d$

Phép toán cuối cùng cần biết: **vi phân ngoài** $d$ nâng bậc của form lên 1:
$$
d: \Omega^k \to \Omega^{k+1}.
$$

### 8.1. Công thức

Trên **$0$-form** (hàm $f$):
$$
df = \frac{\partial f}{\partial x}\, dx + \frac{\partial f}{\partial y}\, dy + \frac{\partial f}{\partial z}\, dz.
$$

Trên **$1$-form** $\omega = P\,dx + Q\,dy + R\,dz$:
$$
d\omega = \left(\frac{\partial R}{\partial y} - \frac{\partial Q}{\partial z}\right) dy \wedge dz + \left(\frac{\partial P}{\partial z} - \frac{\partial R}{\partial x}\right) dz \wedge dx + \left(\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}\right) dx \wedge dy.
$$

Trên **$2$-form** $\omega = A\, dy\wedge dz + B\, dz\wedge dx + C\, dx\wedge dy$:
$$
d\omega = \left(\frac{\partial A}{\partial x} + \frac{\partial B}{\partial y} + \frac{\partial C}{\partial z}\right) dx \wedge dy \wedge dz.
$$

Trên **$3$-form**: $d\omega = 0$ (vì không có $4$-form).

### 8.2. Tính chất vàng: $d^2 = 0$

Với mọi form $\omega$, $d(d\omega) = 0$. Ví dụ với $f$: $d(df) = 0$ tương đương $\partial^2 f/\partial x \partial y = \partial^2 f/\partial y \partial x$ (định lý Schwarz) cộng với phản đối xứng của $\wedge$. Đây là lý do các đẳng thức như $\mathrm{div}(\mathrm{curl}\, F) = 0$, $\mathrm{curl}(\nabla f) = 0$ xuất hiện.

### 8.3. Liên hệ với giải tích vector $\mathbb{R}^3$

Đây là bảng "phiên dịch" cực hữu ích. Đồng nhất:
- $0$-form $f$ ↔ **trường vô hướng** $f$;
- $1$-form $P\,dx + Q\,dy + R\,dz$ ↔ **trường vector** $F = (P, Q, R)$;
- $2$-form $P\,dy\wedge dz + Q\,dz\wedge dx + R\,dx\wedge dy$ ↔ **trường vector** $G = (P, Q, R)$ (cùng bộ hệ số);
- $3$-form $f\,dx\wedge dy\wedge dz$ ↔ **trường vô hướng** $f$.

Khi đó:

| Phép toán form | Phép toán vector tương ứng |
|---|---|
| $d$ trên $0$-form | $\nabla f$ (gradient) |
| $d$ trên $1$-form | $\nabla \times F$ (curl) |
| $d$ trên $2$-form | $\nabla \cdot G$ (divergence) |
| $d^2 = 0$ | $\nabla \times (\nabla f) = 0$, $\nabla \cdot (\nabla \times F) = 0$ |
| Định lý Stokes cho $1$-form trên đường | $\int_\gamma F \cdot dr$ |
| Định lý Stokes cho $2$-form trên mặt | $\iint_S (\nabla\times F)\cdot dS$ |
| Định lý Gauss | $\iiint_V (\nabla\cdot G)\, dV = \iint_{\partial V} G \cdot dS$ |

---

## 9. Tóm tắt một trang

- **$k$-form** = ánh xạ nhận $k$ vector, trả về số, đa tuyến tính, phản đối xứng.
- Trong $\mathbb{R}^3$: $k = 0, 1, 2, 3$.
- Cơ sở:
  - $k=0$: $1$ (hàm số).
  - $k=1$: $dx, dy, dz$. Form tổng quát $P\,dx + Q\,dy + R\,dz$.
  - $k=2$: $dx\wedge dy,\ dy\wedge dz,\ dz\wedge dx$. Form tổng quát $P\,dx\wedge dy + Q\,dy\wedge dz + R\,dz\wedge dx$.
  - $k=3$: $dx\wedge dy\wedge dz$. Form tổng quát $f\,dx\wedge dy\wedge dz$.
- **Tích ngoài** $\wedge$: $(\alpha\wedge\beta)(u,v) = \alpha(u)\beta(v) - \alpha(v)\beta(u)$ cho hai $1$-form. Có tính phản đối xứng và $\alpha\wedge\alpha = 0$ khi $\alpha$ bậc lẻ.
- **Ý nghĩa hình học**: $1$-form đo hình chiếu, $2$-form đo diện tích/thông lượng có hướng, $3$-form đo thể tích có hướng.
- **$dx, dy, dz$** là các **phiếm hàm tuyến tính** cụ thể (cơ sở đối ngẫu), **không phải** lượng vô cùng bé.
- **Vi phân ngoài** $d$ nâng bậc, thỏa $d^2 = 0$, mã hóa gradient / curl / divergence trong một ngôn ngữ thống nhất.

---

## 10. Lời khuyên khi đọc sách

Sách hay "nhảy cóc" vì tác giả coi $dx$ là hiển nhiên, coi "phản đối xứng" là rõ, coi "song tuyến tính" là ai cũng biết. Khi gặp một câu khó hiểu, bạn hãy tự hỏi ba câu:

1. **Đối tượng đang nói là form bậc mấy?** (Nó nhận bao nhiêu vector?)
2. **Cắm vào vector cụ thể nào?** (Thử $e_1, e_2, e_3$ — mọi thứ sẽ sáng tỏ.)
3. **Kết quả là số gì?** (Ví dụ $(dx\wedge dy)(e_1,e_2) = 1$.)

Chỉ cần bạn luôn "cắm thử vector vào" là mọi định nghĩa trừu tượng sẽ có nghĩa. Chúc bạn học tốt — form thực ra rất đẹp, chỉ cần vượt qua đoạn nhập môn này.
