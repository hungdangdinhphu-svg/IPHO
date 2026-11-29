https://chat.deepseek.com/share/1z54u7083oc9zn6u4r

# Giảng đầy đủ: Định lý tồn tại–duy nhất Picard–Lindelöf

## 0. Câu định nghĩa mở đầu (theo đúng quy ước của bạn)

> *"Gọi $y = y(t)$ là hàm số mô tả giá trị của đại lượng $y$ theo biến độc lập $t$ (thường là thời gian), và $f$ là hàm hai biến đã cho. Ta cần tìm hàm $y(t)$ sao cho đạo hàm của nó theo $t$ bằng $f$ đánh giá tại điểm $(t, y(t))$."*

Toàn bộ bài giảng dưới đây sẽ chỉ dùng **ký hiệu Leibniz** ($dy(t)/dt$, không dùng $y'$), **không dùng tham số**, chỉ dùng **biến độc lập $t$** và **hàm số**.

---

## 1. Bài toán giá trị ban đầu (IVP — Initial Value Problem)

### 1.1. Phát biểu

Cho trước:

- Một **hàm hai biến** $f: D \to \mathbb{R}$, với $D \subseteq \mathbb{R}^2$ là miền xác định.
- Một **điểm ban đầu** $(t_0, y_0) \in D$.

**Tìm** một hàm $y = y(t)$ xác định trên một khoảng $I$ chứa $t_0$, sao cho:

$$
\begin{cases}
\dfrac{dy(t)}{dt} = f\big(t, y(t)\big) & \forall t \in I, \\[6pt]
y(t_0) = y_0. &
\end{cases}
\tag{IVP}
$$

### 1.2. Ý nghĩa từng dòng

- **Dòng 1** nói: tại **mỗi thời điểm $t$**, tốc độ biến thiên tức thời của $y$ (tức $dy(t)/dt$) phải bằng giá trị của $f$ khi ta "nạp" $t$ vào ô thứ nhất và $y(t)$ vào ô thứ hai.
- **Dòng 2** nói: tại thời điểm xuất phát $t_0$, hàm $y$ phải nhận giá trị $y_0$. Đây là "điều kiện ban đầu" — không có nó, phương trình vi phân có vô số nghiệm.

---

## 2. Giải thích mọi ký hiệu

| Ký hiệu | Ý nghĩa |
|---|---|
| $\mathbb{R}$ | Tập hợp các số thực. |
| $\mathbb{R}^2$ | Mặt phẳng thực — tập hợp các cặp số có thứ tự $(s, u)$ với $s, u \in \mathbb{R}$. |
| $D \subseteq \mathbb{R}^2$ | $D$ là **tập con** của $\mathbb{R}^2$ — tức là một vùng nào đó trên mặt phẳng. |
| $f: D \to \mathbb{R}$ | $f$ là hàm nhận đầu vào là một điểm $(s, u) \in D$ và trả về một số thực. |
| $(s, u) \in D$ | Điểm $(s, u)$ **thuộc** vùng $D$. (Tôi dùng $s, u$ làm tên hai ô đầu vào của $f$ để tránh nhầm với $t$ và $y(t)$.) |
| $(t_0, y_0)$ | **Điểm ban đầu**: hoành độ $t_0$ (thời điểm xuất phát), tung độ $y_0$ (giá trị ban đầu của $y$). |
| $I$ | Một **khoảng** (interval) — tập con liên tục của $\mathbb{R}$, chứa $t_0$. |
| $t$ | **Biến độc lập** (independent variable) — input gốc, thường là thời gian. |
| $y(t)$ | **Biến phụ thuộc** (dependent variable) — giá trị của hàm $y$ tại thời điểm $t$. |
| $dy(t)/dt$ | **Đạo hàm** của $y$ theo $t$ tại điểm $t$ — ký hiệu Leibniz. |
| $\forall$ | "Với mọi" (for all). |
| $\exists$ | "Tồn tại" (there exists). |
| $\in$ | "Thuộc" (belongs to). |
| $\le$, $<$ | Nhỏ hơn hoặc bằng, nhỏ hơn. |
| $\lvert \cdot \rvert$ | Giá trị tuyệt đối. |
| $L$ | **Hằng số Lipschitz** — một số thực dương. |
| $\displaystyle\int_{t_0}^{t} \cdots ds$ | Tích phân từ $t_0$ đến $t$ theo biến giả $s$. |
| $s$ | **Biến giả** (dummy variable) của tích phân — chỉ dùng để lấy tích phân, không phải tham số. |
| $\partial f / \partial u$ | Đạo hàm riêng của $f$ theo ô thứ hai. |
| $\sup$ | Supremum — cận trên nhỏ nhất. |
| $\max$ | Giá trị lớn nhất (đạt được). |
| $\lVert \cdot \rVert_\infty$ | Chuẩn sup — sẽ định nghĩa ở §5. |
| $C(I)$ | Tập hợp các hàm liên tục trên khoảng $I$. |

---

## 3. Giải thích mọi thuật ngữ

### 3.1. Hàm hai biến (multivariable function)

Là hàm nhận **hai input độc lập**. Ở đây $f$ nhận cặp $(s, u)$. Khi ta viết $f(t, y(t))$, ta đang **thế** $t$ vào ô thứ nhất và **thế giá trị** $y(t)$ vào ô thứ hai; kết quả là một **hàm một biến theo $t$**.

> **Lưu ý quan trọng (theo đúng quy ước của bạn):** $f$ **không phải** là hàm có tham số. $f$ là hàm hai biến thực sự. Khi hợp thành với $y(t)$, nó trở thành hàm một biến $t \mapsto f(t, y(t))$. Đừng nhầm $f(t, y(t))$ với $f(t)$ — chúng khác nhau.

### 3.2. Miền xác định (domain)

$D$ là tập hợp tất cả các điểm $(s, u)$ mà tại đó $f$ được định nghĩa. Ta giả sử $D$ là **tập mở** chứa $(t_0, y_0)$.

### 3.3. Liên tục (continuous)

$f$ **liên tục** trên $D$ nghĩa là: với mọi $(s_0, u_0) \in D$ và mọi $\varepsilon > 0$, tồn tại $\delta > 0$ sao cho nếu $(s, u) \in D$ và $\lVert (s,u) - (s_0,u_0) \rVert < \delta$ thì $\lvert f(s,u) - f(s_0,u_0) \rvert < \varepsilon$. Nói nôm na: $f$ không "nhảy vọt" ở đâu cả.

### 3.4. Liên tục Lipschitz theo biến thứ hai

$f$ **thỏa mãn điều kiện Lipschitz theo biến $u$** trên $D$ nếu **tồn tại** hằng số $L > 0$ sao cho:

$$
\lvert f(s, u_1) - f(s, u_2) \rvert \le L \, \lvert u_1 - u_2 \rvert \qquad \forall (s, u_1), (s, u_2) \in D.
\tag{L}
$$

Nói nôm na: khi ta **cố định** ô thứ nhất ($s$), hàm $u \mapsto f(s, u)$ không được "dốc" quá $L$ ở bất cứ đâu. Đây là điều kiện **mạnh hơn** liên tục nhưng **yếu hơn** khả vi liên tục.

> **Mẹo nhớ:** Nếu $f$ có đạo hàm riêng theo $u$ bị chặn bởi $L$, tức $\lvert \partial f/\partial u \rvert \le L$, thì $f$ Lipschitz với hằng số $L$ (theo định lý giá trị trung bình). Đặc biệt, nếu $f$ là $C^1$ (khả vi liên tục) thì nó **Lipschitz địa phương** — tức là Lipschitz trên mọi hình chữ nhật con nằm gọn trong $D$.

### 3.5. Khoảng (interval)

Tập con của $\mathbb{R}$ có dạng $(a,b)$, $[a,b]$, $[a,b)$, $(a,b]$, $(-\infty,b)$, v.v. Trong định lý, $I$ là khoảng chứa $t_0$.

### 3.6. Nghiệm (solution) của IVP

Là một hàm $y = y(t)$ xác định trên $I$ sao cho:
1. $(t, y(t)) \in D$ với mọi $t \in I$ (để $f$ được phép đánh giá),
2. $y$ khả vi trên $I$ và $dy(t)/dt = f(t, y(t))$ với mọi $t \in I$,
3. $y(t_0) = y_0$.

### 3.7. Tồn tại (existence) và duy nhất (uniqueness)

- **Tồn tại:** có ít nhất một nghiệm.
- **Duy nhất:** có nhiều nhất một nghiệm. Kết hợp lại: có **đúng một** nghiệm.

### 3.8. Địa phương (local) và toàn cục (global)

- **Địa phương:** nghiệm chỉ tồn tại trên **một khoảng nhỏ** quanh $t_0$ (có thể rất bé).
- **Toàn cục:** nghiệm tồn tại trên **toàn bộ** khoảng $I$ cho trước (có thể là toàn $\mathbb{R}$).

Định lý Picard–Lindelöf chuẩn là **địa phương**. Muốn nâng lên toàn cục cần thêm giả thiết (xem §9).

### 3.9. Ánh xạ co (contraction mapping)

Cho không gian metric $(X, d)$. Ánh xạ $T: X \to X$ là **ánh xạ co** nếu tồn tại $0 \le k < 1$ sao cho:

$$
d\big(T(x_1), T(x_2)\big) \le k \, d(x_1, x_2) \qquad \forall x_1, x_2 \in X.
$$

Nói nôm na: $T$ **luôn kéo mọi cặp điểm lại gần nhau** với hệ số $k < 1$.

### 3.10. Điểm bất động (fixed point)

$x^* \in X$ là **điểm bất động** của $T$ nếu $T(x^*) = x^*$.

### 3.11. Định lý điểm bất động Banach (Banach fixed-point theorem)

> Nếu $(X, d)$ là **không gian metric đầy đủ** và $T: X \to X$ là ánh xạ co, thì $T$ có **đúng một** điểm bất động $x^* \in X$. Hơn nữa, với mọi $x_0 \in X$, dãy $x_{n+1} = T(x_n)$ hội tụ về $x^*$.

Đây là **công cụ chính** để chứng minh Picard–Lindelöf.

### 3.12. Không gian metric đầy đủ (complete metric space)

Là không gian metric mà mọi dãy Cauchy đều hội tụ về một điểm **trong không gian đó**. Ví dụ: $\mathbb{R}$ với metric thông thường là đầy đủ; $\mathbb{Q}$ thì không.

### 3.13. Chuẩn sup (sup norm)

Với hàm $g: I \to \mathbb{R}$ bị chặn, **chuẩn sup** là:

$$
\lVert g \rVert_\infty = \sup_{t \in I} \lvert g(t) \rvert.
$$

Nó đo "độ lớn nhất" của $g$ trên $I$. Không gian $C(I)$ các hàm liên tục trên khoảng **đóng, bị chặn** $I$, trang bị chuẩn sup, là **không gian Banach** (đầy đủ).

### 3.14. Phương trình tích phân (integral equation)

Là phương trình mà ẩn hàm nằm **trong dấu tích phân**. Sẽ gặp ở §5.1.

### 3.15. Định lý cơ bản của giải tích (Fundamental Theorem of Calculus, FTC)

> Nếu $g$ liên tục trên $I$ và $a \in I$, thì hàm $G(t) = \displaystyle\int_a^t g(s)\,ds$ khả vi trên $I$ và $dG(t)/dt = g(t)$.

Đây là cầu nối giữa **đạo hàm** và **tích phân**, cho phép chuyển IVP thành phương trình tích phân.

### 3.16. Dãy Picard (Picard sequence) / Xấp xỉ liên tiếp (successive approximations)

Là dãy hàm $y_0(t), y_1(t), y_2(t), \ldots$ được xây dựng lần lượt (xem §6), hội tụ về nghiệm.

---

## 4. Phát biểu định lý Picard–Lindelöf

> **Định lý (Picard–Lindelöf, dạng địa phương).**
>
> Cho $D \subseteq \mathbb{R}^2$ là tập mở chứa $(t_0, y_0)$, và $f: D \to \mathbb{R}$. Giả sử:
>
> **(H1)** $f$ **liên tục** trên $D$;
>
> **(H2)** $f$ **thỏa mãn điều kiện Lipschitz theo biến thứ hai** trên $D$: tồn tại $L > 0$ sao cho
> $$\lvert f(s, u_1) - f(s, u_2) \rvert \le L \lvert u_1 - u_2 \rvert \quad \forall (s, u_1), (s, u_2) \in D.$$
>
> Khi đó **tồn tại** một khoảng mở $I$ chứa $t_0$ và **duy nhất** một hàm $y = y(t)$ xác định trên $I$ thỏa mãn IVP:
> $$\frac{dy(t)}{dt} = f\big(t, y(t)\big), \qquad y(t_0) = y_0.$$

**Tên gọi khác:** Định lý Cauchy–Lipschitz, định lý tồn tại Picard, phương pháp xấp xỉ liên tiếp. Đặt theo tên Émile Picard và Ernst Lindelöf (và Cauchy, Lipschitz).

**Điểm mấu chốt cần nhớ:**
- **Liên tục (H1)** cho **tồn tại** (nhưng chưa đủ cho duy nhất — xem §8).
- **Lipschitz (H2)** cho **duy nhất**.
- Kết luận là **địa phương**: nghiệm chỉ sống trên một khoảng $I$ nào đó quanh $t_0$, không nhất thiết toàn $\mathbb{R}$.

---

## 5. Chứng minh đầy đủ

### 5.1. Bước 1 — Chuyển IVP thành phương trình tích phân

**Nhận xét:** Nếu $y = y(t)$ là nghiệm của IVP trên $I$, thì với mọi $t \in I$:

$$
y(t) - y(t_0) = \int_{t_0}^{t} \frac{dy(s)}{ds}\,ds = \int_{t_0}^{t} f\big(s, y(s)\big)\,ds.
$$

Vì $y(t_0) = y_0$, ta được:

$$
y(t) = y_0 + \int_{t_0}^{t} f\big(s, y(s)\big)\,ds. \tag{IE}
$$

Ngược lại, nếu $y$ liên tục và thỏa (IE), thì vế phải khả vi theo $t$ (vì $f(s, y(s))$ liên tục theo $s$ — do $f$ liên tục và $y$ liên tục), nên theo FTC:

$$
\frac{dy(t)}{dt} = f\big(t, y(t)\big),
$$

và tại $t = t_0$, tích phân bằng $0$, nên $y(t_0) = y_0$. Vậy:

> **IVP $\iff$ (IE)** (với giả thiết $y$ liên tục và $f$ liên tục).

Đây là **bước ngoặt**: ta không cần tìm hàm khả vi nữa, mà chỉ cần tìm **hàm liên tục** thỏa (IE). Bài toán trở nên "dễ thở" hơn vì không gian hàm liên tục có cấu trúc metric tốt.

### 5.2. Bước 2 — Định nghĩa toán tử Picard

Chọn hình chữ nhật đóng:

$$
R = [t_0 - a,\, t_0 + a] \times [y_0 - b,\, y_0 + b] \subseteq D,
$$

với $a, b > 0$ đủ nhỏ để $R$ nằm gọn trong $D$. Đặt:

$$
M = \max_{(s, u) \in R} \lvert f(s, u) \rvert \quad (\text{hữu hạn vì } f \text{ liên tục trên } R \text{ compact}).
$$

Chọn độ dài khoảng:

$$
h = \min\!\left(a,\ \frac{b}{M},\ \frac{1}{2L}\right), \qquad I = [t_0 - h,\, t_0 + h].
$$

> **Tại sao lại là $b/M$?** Để đảm bảo nghiệm không "văng" ra khỏi dải $[y_0 - b, y_0 + b]$. Nếu $|t - t_0| \le h \le b/M$, thì $\lvert y(t) - y_0 \rvert \le M \lvert t - t_0 \rvert \le Mh \le b$. ✓
>
> **Tại sao lại là $1/(2L)$?** Để hệ số co $Lh \le 1/2 < 1$. ✓

Xét không gian:

$$
X = C\big(I,\, [y_0 - b,\, y_0 + b]\big) = \big\{ y: I \to [y_0 - b, y_0 + b] \;\big|\; y \text{ liên tục} \big\},
$$

trang bị chuẩn sup $\lVert y \rVert_\infty = \sup_{t \in I} \lvert y(t) \rvert$. Đây là **không gian metric đầy đủ** (vì nó là tập con đóng của không gian Banach $C(I)$).

Định nghĩa **toán tử Picard** $T: X \to X$ bởi:

$$
(Ty)(t) = y_0 + \int_{t_0}^{t} f\big(s, y(s)\big)\,ds, \qquad t \in I.
\tag{T}
$$

> **Kiểm tra $T$ ánh xạ $X$ vào $X$:** Với $y \in X$,
> $$\lvert (Ty)(t) - y_0 \rvert \le \left| \int_{t_0}^{t} \lvert f(s, y(s)) \rvert\,ds \right| \le M \lvert t - t_0 \rvert \le Mh \le b.$$
> Vậy $(Ty)(t) \in [y_0 - b, y_0 + b]$. Tính liên tục của $Ty$ suy ra từ FTC. ✓

**Quan sát then chốt:** Nghiệm của (IE) **chính là điểm bất động của $T$**:

$$
y = Ty \quad\Longleftrightarrow\quad y(t) = y_0 + \int_{t_0}^{t} f\big(s, y(s)\big)\,ds.
$$

Vậy bài toán trở thành: **tìm điểm bất động của $T$**.

### 5.3. Bước 3 — $T$ là ánh xạ co

Lấy $y_1, y_2 \in X$ tùy ý. Với mọi $t \in I$:

$$
\begin{aligned}
\lvert (Ty_1)(t) - (Ty_2)(t) \rvert
&= \left| \int_{t_0}^{t} \Big[ f\big(s, y_1(s)\big) - f\big(s, y_2(s)\big) \Big]\,ds \right| \\[4pt]
&\le \left| \int_{t_0}^{t} \big\lvert f\big(s, y_1(s)\big) - f\big(s, y_2(s)\big) \big\rvert\,ds \right| \\[4pt]
&\overset{(L)}{\le} \left| \int_{t_0}^{t} L \, \lvert y_1(s) - y_2(s) \rvert\,ds \right| \\[4pt]
&\le L \left| \int_{t_0}^{t} \lVert y_1 - y_2 \rVert_\infty\,ds \right| \\[4pt]
&= L \, \lVert y_1 - y_2 \rVert_\infty \, \lvert t - t_0 \rvert \\[4pt]
&\le L h \, \lVert y_1 - y_2 \rVert_\infty \\[4pt]
&\le \tfrac{1}{2} \, \lVert y_1 - y_2 \rVert_\infty.
\end{aligned}
$$

Lấy sup theo $t \in I$:

$$
\lVert Ty_1 - Ty_2 \rVert_\infty \le \tfrac{1}{2} \, \lVert y_1 - y_2 \rVert_\infty.
$$

Vậy $T$ là **ánh xạ co** với hệ số $k = 1/2 < 1$. $\blacksquare$

### 5.4. Bước 4 — Áp dụng định lý điểm bất động Banach

Không gian $(X, \lVert \cdot \rVert_\infty)$ là **đầy đủ**, $T: X \to X$ là **ánh xạ co**. Theo **định lý Banach**, $T$ có **đúng một** điểm bất động $y^* \in X$.

### 5.5. Bước 5 — Kết luận

Điểm bất động $y^*$ thỏa:

$$
y^*(t) = y_0 + \int_{t_0}^{t} f\big(s, y^*(s)\big)\,ds \qquad \forall t \in I.
$$

Theo §5.1, $y^*$ là nghiệm của IVP trên $I$. Tính duy nhất của điểm bất động cho tính duy nhất của nghiệm. $\blacksquare$

> **Ghi chú về tính duy nhất:** Nếu $y_1, y_2$ là hai nghiệm của IVP trên $I$, thì cả hai đều là điểm bất động của $T$, nên $y_1 = y_2$. Đây chính là **duy nhất nghiệm**.

---

## 6. Dãy Picard (xấp xỉ liên tiếp)

Định lý Banach không chỉ cho sự tồn tại mà còn cho **cách xây dựng nghiệm**. Định nghĩa dãy:

$$
\begin{aligned}
y_0(t) &= y_0 \quad (\text{hàm hằng}), \\[2pt]
y_1(t) &= y_0 + \int_{t_0}^{t} f\big(s, y_0(s)\big)\,ds, \\[2pt]
y_2(t) &= y_0 + \int_{t_0}^{t} f\big(s, y_1(s)\big)\,ds, \\[2pt]
&\ \ \vdots \\[2pt]
y_{n+1}(t) &= y_0 + \int_{t_0}^{t} f\big(s, y_n(s)\big)\,ds.
\end{aligned}
$$

Theo định lý Banach, $y_n \to y^*$ **đều** trên $I$, và ta có **đánh giá sai số**:

$$
\lVert y_n - y^* \rVert_\infty \le \frac{(1/2)^n}{1 - 1/2} \, \lVert y_1 - y_0 \rVert_\infty = 2^{-n+1} \, \lVert y_1 - y_0 \rVert_\infty.
$$

Nghĩa là mỗi bước lặp **giảm sai số ít nhất một nửa**. Đây là cơ sở của **phương pháp xấp xỉ liên tiếp Picard** — có thể dùng để **tính số** nghiệm gần đúng.

---

## 7. Ví dụ minh họa

### Ví dụ 1: Nghiệm duy nhất toàn cục

$$
\frac{dy(t)}{dt} = y(t), \qquad y(0) = 1.
$$

Ở đây $f(s, u) = u$. Ta có:
- $f$ liên tục trên $\mathbb{R}^2$. ✓
- $\lvert f(s, u_1) - f(s, u_2) \rvert = \lvert u_1 - u_2 \rvert$, nên $L = 1$. ✓

Định lý cho nghiệm địa phương duy nhất. Thực tế nghiệm là $y(t) = e^t$ trên toàn $\mathbb{R}$ (vì $f$ Lipschitz toàn cục — xem §9).

**Dãy Picard:**
$$
y_0(t) = 1,\quad
y_1(t) = 1 + \int_0^t 1\,ds = 1 + t,\quad
y_2(t) = 1 + \int_0^t (1+s)\,ds = 1 + t + \frac{t^2}{2},
$$
$\ldots$ — chính là chuỗi Taylor của $e^t$. ✓

### Ví dụ 2: Nghiệm địa phương, không toàn cục

$$
\frac{dy(t)}{dt} = y(t)^2, \qquad y(0) = 1.
$$

$f(s, u) = u^2$ liên tục và Lipschitz địa phương (đạo hàm riêng $\partial f/\partial u = 2u$ bị chặn trên mọi hình chữ nhật bị chặn). Định lý cho nghiệm địa phương duy nhất. Nghiệm thực tế:

$$
y(t) = \frac{1}{1 - t},
$$

chỉ xác định trên $(-\infty, 1)$ — **blow-up** tại $t = 1$. Định lý **không hứa** nghiệm sống toàn $\mathbb{R}$.

---

## 8. Phản ví dụ: tại sao cần điều kiện Lipschitz?

Xét:

$$
\frac{dy(t)}{dt} = \sqrt{\lvert y(t) \rvert}, \qquad y(0) = 0.
$$

$f(s, u) = \sqrt{\lvert u \rvert}$ **liên tục** nhưng **không Lipschitz** tại $u = 0$ (vì $\lvert \sqrt{u_1} - \sqrt{u_2} \rvert / \lvert u_1 - u_2 \rvert \to \infty$ khi $u_1, u_2 \to 0$).

**Có ít nhất hai nghiệm:**
- $y_1(t) \equiv 0$ (nghiệm tầm thường),
- $y_2(t) = \begin{cases} 0 & t \le 0, \\ t^2/4 & t > 0. \end{cases}$

Thực ra có **vô số** nghiệm: với mọi $c \ge 0$,
$$
y_c(t) = \begin{cases} 0 & t \le c, \\ (t-c)^2/4 & t > c. \end{cases}
$$

**Kết luận:** Liên tục **không đủ** cho duy nhất. Điều kiện Lipschitz là **thiết yếu**.

> **Định lý Peano:** Nếu chỉ có $f$ liên tục, ta vẫn có **tồn tại** nghiệm địa phương (nhưng không đảm bảo duy nhất). Vậy Lipschitz là điều kiện **đủ** cho duy nhất, không phải điều kiện **cần** — có những hàm không Lipschitz mà vẫn cho nghiệm duy nhất.

---

## 9. Ý nghĩa và mở rộng

### 9.1. Tại sao định lý quan trọng?

- **Nền tảng của lý thuyết phương trình vi phân:** mọi kết quả về nghiệm (tính trơn, tính phụ thuộc liên tục vào điều kiện ban đầu, v.v.) đều dựa trên sự tồn tại + duy nhất.
- **Cơ sở của Vật lý:** định luật Newton $m \, a(t) = F(t)$ là một IVP; định lý đảm bảo rằng với điều kiện ban đầu cho trước, quỹ đạo là **duy nhất** — nền tảng triết học của **determinism** (tất định luận).
- **Cơ sở của giải số:** phương pháp Euler, Runge–Kutta đều dựa trên giả thiết nghiệm tồn tại và duy nhất.

### 9.2. Mở rộng toàn cục

Nếu $f$ **Lipschitz toàn cục** theo $u$ trên $I \times \mathbb{R}$ (với $I$ là khoảng cho trước), thì nghiệm tồn tại và duy nhất trên **toàn bộ** $I$. Ví dụ $f(s,u) = u$ (Ví dụ 1) cho nghiệm toàn $\mathbb{R}$.

Nếu $f$ chỉ Lipschitz địa phương, nghiệm tồn tại **cực đại** (maximal solution): nó sống trên một khoảng mở **cực đại** $(\alpha, \beta) \ni t_0$, và khi $t \to \beta^-$ (hoặc $t \to \alpha^+$), nghiệm hoặc **blow-up** (như Ví dụ 2), hoặc **tiến đến biên của $D$**.

### 9.3. Mở rộng: $f$ là $C^1$

Nếu $f$ là $C^1$ (khả vi liên tục) theo $u$, thì $f$ Lipschitz địa phương (do $\partial f/\partial u$ liên tục nên bị chặn địa phương). Khi đó định lý áp dụng được. Đây là trường hợp phổ biến trong Vật lý.

### 9.4. Mở rộng: hệ phương trình

Định lý mở rộng cho **hệ** $n$ phương trình: $d\mathbf{y}(t)/dt = \mathbf{f}(t, \mathbf{y}(t))$, với $\mathbf{y} \in \mathbb{R}^n$, $\mathbf{f}: D \subseteq \mathbb{R}^{n+1} \to \mathbb{R}^n$. Điều kiện Lipschitz thay bằng chuẩn: $\lVert \mathbf{f}(s, \mathbf{u}_1) - \mathbf{f}(s, \mathbf{u}_2) \rVert \le L \lVert \mathbf{u}_1 - \mathbf{u}_2 \rVert$. Chứng minh **y hệt**, chỉ thay giá trị tuyệt đối bằng chuẩn vector.

### 9.5. Ghi chú về Non-standard Analysis (NSA)

Nếu bạn làm việc trong khung **Hyperreal $\mathbb{R}^*$**, định lý vẫn đúng — do **nguyên lý chuyển giao** (transfer principle). Thực ra, trong NSA, đạo hàm được định nghĩa qua **vi phân thực sự** $dy(t) = f(t, y(t))\,dt$ với $dt$ vô cùng nhỏ (infinitesimal), và nghiệm Picard–Lindelöf vẫn được xây dựng tương tự. Tuy nhiên, bản chất **địa phương** của định lý không thay đổi: dù trong $\mathbb{R}$ hay $\mathbb{R}^*$, nghiệm chỉ được đảm bảo trên một khoảng $I$ **hữu hạn** quanh $t_0$.

---

## 10. Ghi chú về quy ước ký hiệu của bạn (tóm tắt)

Toàn bộ bài giảng trên đã tuân thủ:

1. ✅ **Chỉ dùng ký hiệu Leibniz:** $dy(t)/dt$, không dùng $y'$.
2. ✅ **Không dùng tham số:** $f$ là hàm hai biến $(s, u)$, không phải hàm có tham số.
3. ✅ **Chỉ dùng biến độc lập $t$ và hàm $y(t)$:** $y = y(t)$ là hàm của biến độc lập $t$; $s$ trong tích phân là biến giả.
4. ✅ **Câu định nghĩa mở đầu:** "Gọi $y = y(t)$ là hàm số mô tả..."
5. ✅ **Phân biệt rõ hàm đa biến và hàm hợp:** $f(s, u)$ là hàm hai biến; $f(t, y(t))$ là hàm một biến $t$ (hợp thành); $T$ là toán tử tác động lên **không gian hàm**.

> **Lưu ý cuối:** Khi viết bài giải tự luận, hãy mở đầu bằng:
> *"Gọi $y = y(t)$ là hàm số mô tả giá trị của đại lượng $y$ theo biến độc lập $t$. Xét hàm hai biến $f: D \to \mathbb{R}$ liên tục và thỏa mãn điều kiện Lipschitz theo biến thứ hai với hằng số $L > 0$. Ta cần tìm hàm $y(t)$ thỏa mãn $dy(t)/dt = f(t, y(t))$ với $y(t_0) = y_0$."*
>
> Sau đó mới bước vào chứng minh. Điều này giúp người đọc (và người chấm) không bị "bẫy ký hiệu" — đúng như tinh thần bạn đã nêu trong file.
