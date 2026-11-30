https://chat.deepseek.com/share/2duq053cclq764ua7b

# Nền tảng cần có trước khi đọc "PDEs từ A→Z"

> **Đối tượng:** người đã học xong ODE (phương trình vi phân thường) năm 1–2 đại học — tức đã biết: đạo hàm, tích phân một biến, nghiệm ODE tuyến tính cấp 1–2 hệ số hằng, hệ ODE tuyến tính, định lý tồn tại–duy nhất Picard–Lindelöf.
>
> **Mục tiêu:** Lấp mọi khoảng trống kiến thức để đọc hiểu trọn vẹn tài liệu "PDEs từ A→Z", kể cả các thuật ngữ chỉ được nhắc tên mà không giải thích (hàm điều hòa liên hệ hàm giải tích phức, không gian Sobolev, định lý Lax–Milgram, chuyển động Brown, nghiệm nhớt, v.v.).
>
> **Quy ước tuân thủ xuyên suốt:** Ký hiệu Leibniz duy nhất; mọi đại lượng biến thiên đều được viết tường minh là hàm số của biến độc lập của nó (ví dụ $u(x,t)$, không viết tắt "$u$" rồi quên mất nó phụ thuộc gì); không dùng từ "tham số" cho biến phụ thuộc; mỗi phần đều mở đầu bằng một câu định nghĩa đầy đủ trước khi đi vào công thức. Khi một vế của phương trình biến thiên thì vế kia không được là hằng số trừ khi đó là lựa chọn mô hình có ý thức (ví dụ nguồn bằng 0).

---

## MỤC LỤC

1. Hàm nhiều biến độc lập và đạo hàm riêng
2. Gradient, đạo hàm có hướng, và ý nghĩa hình học
3. Divergence, Laplacian, và các định lý tích phân (Green, Gauss, Stokes)
4. Đại số tuyến tính: dạng toàn phương, ma trận đối xứng, giá trị riêng — nền tảng phân loại PDE
5. Số phức và hàm giải tích — vì sao phần thực của hàm giải tích là điều hòa
6. Chuỗi Fourier — trực giao hàm, khai triển, hội tụ
7. Biến đổi Fourier — định nghĩa, tính chất, và vì sao nó biến đạo hàm thành phép nhân
8. Cơ học Lagrange–Hamilton và phép biến đổi Legendre — nền tảng cho hệ Charpit và Hamilton–Jacobi
9. Tích phân Lebesgue và không gian $L^p$ — vì sao cần vượt qua tích phân Riemann
10. Giải tích hàm cơ bản: không gian định chuẩn, không gian Hilbert, toán tử tuyến tính, đối ngẫu
11. Định lý biểu diễn Riesz và định lý Lax–Milgram
12. Phép tính biến phân: phiếm hàm, đạo hàm biến phân, phương trình Euler–Lagrange
13. Xác suất cơ bản và chuyển động Brown — nền tảng công thức Feynman–Kac
14. Hàm đặc biệt: phương trình Bessel và phương trình Legendre
15. Tô pô cơ bản trên $\mathbb{R}^n$: tập mở, tập compact, liên thông, biên — ngôn ngữ nền của PDE
16. Bảng tra cứu thuật ngữ nhanh (glossary đối chiếu)

---

## PHẦN 1: HÀM NHIỀU BIẾN ĐỘC LẬP VÀ ĐẠO HÀM RIÊNG

### 1.1. Vì sao cần hàm nhiều biến độc lập

Trong ODE, bạn quen với hàm một biến độc lập: $y(t)$, $v(t)$. Nhưng trong PDE, đại lượng vật lý (nhiệt độ, độ cao mặt dây đàn hồi, điện thế...) phụ thuộc **đồng thời** vào vị trí $x$ (có thể nhiều tọa độ không gian $x_1,\ldots,x_n$) và thời gian $t$. Đây không phải là hàm hợp $u(x(t), t)$ — mà là hàm đa biến thực sự:

$$u = u(x,t), \qquad x \in \Omega \subset \mathbb{R}^n,\ t \in (0,\infty).$$

Gọi một câu định nghĩa đầy đủ: "Gọi $u = u(x,t)$ là hàm số nhận hai biến độc lập $x$ và $t$ làm đầu vào, với $x$ và $t$ **không** phụ thuộc lẫn nhau (không có quan hệ $x=x(t)$ nào ở đây) — $x$ là vị trí ta quan sát, $t$ là thời điểm ta quan sát, và chúng được chọn độc lập."

**Bẫy cần tránh ngay từ đầu:** $u(x,t)$ khác hoàn toàn với $u(x(t),t)$ (hàm hợp một biến $t$ duy nhất, như bạn đã học ở phần "Giải thích kỹ" về $F(x(t),t)$). Trong toàn bộ tài liệu PDE, $u(x,t)$ luôn là hàm đa biến với $x,t$ là hai (hay nhiều) biến độc lập thật sự.

### 1.2. Đạo hàm riêng (partial derivative) — định nghĩa chính xác

Cho hàm đa biến $u(x,t)$, đạo hàm riêng theo $x$ tại điểm $(x_0,t_0)$ được định nghĩa:

$$\frac{\partial u(x_0,t_0)}{\partial x} := \lim_{h \to 0} \frac{u(x_0+h,\,t_0) - u(x_0,\,t_0)}{h},$$

tức là: **giữ $t$ cố định bằng $t_0$**, chỉ cho $x$ biến thiên, rồi lấy đạo hàm một biến thông thường của hàm $x \mapsto u(x,t_0)$.

Tương tự:
$$\frac{\partial u(x_0,t_0)}{\partial t} := \lim_{h \to 0} \frac{u(x_0,\,t_0+h) - u(x_0,\,t_0)}{h},$$
giữ $x$ cố định bằng $x_0$.

**Điểm mấu chốt (khác hẳn đạo hàm toàn phần $d/dt$ bạn quen với ODE):** đạo hàm riêng $\partial u(x,t)/\partial t$ **không** tính đến việc $x$ "có thể" thay đổi theo $t$ — vì ở đây $x$ và $t$ là hai biến độc lập, không có quan hệ $x = x(t)$ nào cả. Đây chính là lý do tài liệu gốc nhấn mạnh: "$\partial u/\partial x$ và $\partial u/\partial t$ là hai phép toán khác nhau hoàn toàn".

Với hàm $n$ biến không gian $u(x_1,\ldots,x_n,t)$, đạo hàm riêng theo $x_i$ giữ **tất cả** các biến còn lại ($x_j$, $j\neq i$, và $t$) cố định.

### 1.3. Đạo hàm riêng cấp cao và định lý Schwarz (Clairaut)

Đạo hàm riêng cấp hai $\dfrac{\partial^2 u(x,t)}{\partial x \partial t}$ nghĩa là: lấy đạo hàm riêng theo $t$ trước, được hàm $\partial u(x,t)/\partial t$, rồi lấy đạo hàm riêng của **hàm mới này** theo $x$.

**Định lý Schwarz:** Nếu $u \in C^2$ (tức $u$ và tất cả đạo hàm riêng cấp 1, cấp 2 của nó liên tục) thì thứ tự lấy đạo hàm không quan trọng:
$$\frac{\partial^2 u(x,t)}{\partial x \partial t} = \frac{\partial^2 u(x,t)}{\partial t \partial x}.$$

Đây là lý do tài liệu PDE viết $u_{x_i x_j} = u_{x_j x_i}$ mà không chứng minh lại — nó là một định lý giải tích chuẩn, điều kiện duy nhất là $u \in C^2$.

**Đa chỉ số (multi-index):** Để viết gọn đạo hàm riêng cấp cao của hàm nhiều biến, người ta dùng $\alpha = (\alpha_1,\ldots,\alpha_n)$ là bộ số tự nhiên, $|\alpha| = \alpha_1+\cdots+\alpha_n$ là **tổng cấp**, và
$$D^\alpha u = \frac{\partial^{|\alpha|} u}{\partial x_1^{\alpha_1} \cdots \partial x_n^{\alpha_n}}.$$
Ví dụ $\alpha=(2,1)$ ($n=2$) cho $D^\alpha u = \partial^3 u/(\partial x_1^2 \partial x_2)$, cấp $|\alpha|=3$. Đây thuần túy là ký hiệu gọn — không có khái niệm mới, chỉ là cách đánh số các đạo hàm riêng cấp cao một cách có hệ thống khi có nhiều biến không gian.

### 1.4. Quy tắc chuỗi cho hàm đa biến (bạn đã thấy trong tài liệu gốc, đây là lý do nó đúng)

Nếu $u = u(x,t)$ là hàm hai biến độc lập, và ta xét một **đường cong** $(x(s), t(s))$ trong mặt phẳng $(x,t)$ (tham số hóa bởi $s$), thì hàm hợp $s \mapsto u(x(s), t(s))$ là hàm một biến $s$, và quy tắc chuỗi đa biến cho:
$$\frac{d}{ds} u(x(s), t(s)) = \frac{\partial u(x(s),t(s))}{\partial x} \cdot \frac{dx(s)}{ds} + \frac{\partial u(x(s),t(s))}{\partial t} \cdot \frac{dt(s)}{ds}.$$

**Đây chính xác là công thức được dùng xuyên suốt Phần 2 của tài liệu PDE (phương pháp đặc trưng).** Khi tài liệu viết "đạo hàm toàn phần của $u$ dọc đường cong", nó đang dùng công thức này: chọn $dx(s)/ds = a$ và $dt(s)/ds = b$ sao cho tổ hợp $a\, u_x + b\, u_t$ (đúng như trong PDE cấp 1) trở thành $du(x(s),t(s))/ds$ — một đạo hàm toàn phần một biến, tức là một ODE mà bạn đã biết cách giải.

---

## PHẦN 2: GRADIENT, ĐẠO HÀM CÓ HƯỚNG

### 2.1. Gradient

Gọi $u = u(x_1,\ldots,x_n)$ là hàm vô hướng (giá trị thực) của $n$ biến không gian (nếu có thêm biến $t$ thì $t$ được giữ cố định khi nói về gradient — gradient **chỉ lấy theo các biến không gian**, không bao giờ theo $t$, đúng như Bẫy số 1 trong tài liệu PDE). Gradient của $u$ tại điểm $x=(x_1,\ldots,x_n)$ là **vector** các đạo hàm riêng:
$$\nabla u(x) := \left( \frac{\partial u(x)}{\partial x_1},\ \ldots,\ \frac{\partial u(x)}{\partial x_n} \right) \in \mathbb{R}^n.$$

### 2.2. Đạo hàm có hướng — vì sao $\partial u/\partial n$ không phải đạo hàm riêng theo biến

Cho một **vector đơn vị** $v = (v_1,\ldots,v_n)$ (tức $|v|=1$, không phải một biến độc lập mới!), đạo hàm có hướng của $u$ theo hướng $v$ tại $x$ được định nghĩa:
$$D_v u(x) := \lim_{h\to 0} \frac{u(x+hv) - u(x)}{h}.$$

**Định lý (công thức tính):** nếu $u \in C^1$ thì
$$D_v u(x) = \nabla u(x) \cdot v = \sum_{i=1}^n \frac{\partial u(x)}{\partial x_i} v_i.$$

**Đây chính xác là nội dung của $\partial u/\partial n = \nabla u \cdot n$ trong điều kiện biên Neumann.** Vector pháp tuyến ngoài $n(x)$ tại điểm biên $x \in \partial\Omega$ là một vector đơn vị (thường thay đổi theo $x$ — ví dụ trên hình tròn, pháp tuyến tại mỗi điểm biên chỉ ra ngoài theo hướng bán kính, khác nhau ở mỗi điểm). Vì vậy $\partial u/\partial n$ **không phải** là đạo hàm riêng theo một biến tên là "$n$" — làm gì có biến độc lập nào tên $n$! — mà là đạo hàm có hướng, công thức hóa bằng tích vô hướng gradient với vector pháp tuyến tại từng điểm biên cụ thể.

### 2.3. Ý nghĩa hình học của gradient (giải thích trực giác, dùng trong tài liệu PDE nhiều lần)

- Gradient $\nabla u(x)$ chỉ theo hướng mà $u$ **tăng nhanh nhất**, và độ lớn $|\nabla u(x)|$ chính là tốc độ tăng theo hướng đó.
- $\nabla u(x)$ luôn **vuông góc** với "đường mức" (level set) $\{y : u(y) = u(x)\}$ đi qua $x$.
- Trong định luật Fourier về truyền nhiệt (dùng ở mục 1.2 tài liệu gốc): dòng nhiệt $q = -k\nabla u$ có nghĩa là nhiệt chảy **ngược hướng gradient**, tức từ nóng sang lạnh — dấu trừ mã hóa đúng trực giác vật lý này.

---

## PHẦN 3: DIVERGENCE, LAPLACIAN, VÀ CÁC ĐỊNH LÝ TÍCH PHÂN

### 3.1. Divergence

Gọi $F = F(x) = (F_1(x),\ldots,F_n(x))$ là một **trường vector** (mỗi điểm $x$ gán một vector $F(x) \in \mathbb{R}^n$, ví dụ $F$ có thể là dòng nhiệt $q(x)$). Divergence của $F$ là đại lượng **vô hướng**:
$$\text{div}\, F(x) := \nabla \cdot F(x) = \sum_{i=1}^n \frac{\partial F_i(x)}{\partial x_i}.$$

**Ý nghĩa vật lý:** divergence đo "mức độ phân kỳ" (nguồn phát ra hay hút vào) của trường vector tại một điểm. Nếu $F$ là dòng chảy của một chất lỏng, $\text{div}\,F(x) > 0$ nghĩa là $x$ là một "nguồn" (chất lỏng sinh ra tại đó), $\text{div}\,F(x) < 0$ nghĩa là $x$ là một "hố hút".

### 3.2. Laplacian — định nghĩa chính xác để tránh Bẫy số 1

$$\Delta u(x) := \text{div}(\nabla u(x)) = \sum_{i=1}^n \frac{\partial^2 u(x)}{\partial x_i^2}.$$

Với $n=1$: $\Delta u(x) = u''(x) = \partial^2 u(x)/\partial x^2$. Với $n=2$: $\Delta u(x,y) = u_{xx}(x,y) + u_{yy}(x,y)$.

**Nhấn mạnh lại Bẫy số 1 của tài liệu gốc bằng ngôn ngữ của bạn:** $\Delta$ là một toán tử tác động **chỉ lên các biến không gian** $x_1,\ldots,x_n$ của hàm $u(x,t)$, giữ $t$ cố định hoàn toàn trong suốt phép tính — nó không hề "biết" đến sự tồn tại của biến $t$. Vì vậy phương trình nhiệt viết đầy đủ là:
$$\frac{\partial u(x,t)}{\partial t} = \Delta u(x,t) = \sum_{i=1}^n \frac{\partial^2 u(x,t)}{\partial x_i^2},$$
và trong 1D, $\Delta u(x,t) = \partial^2 u(x,t)/\partial x^2$, nên phương trình nhiệt 1D là $u_t(x,t) = u_{xx}(x,t)$ — **một đạo hàm cấp 1 theo $t$ bằng một đạo hàm cấp 2 theo $x$, chứ tuyệt đối không phải "đạo hàm cấp 2 bằng đạo hàm cấp 2"**.

### 3.3. Nguồn gốc vật lý của Laplacian — lý do nó mã hóa "độ cong trung bình"

Xét 1D để trực giác: khai triển Taylor quanh $x$:
$$u(x+h,t) \approx u(x,t) + h\,u_x(x,t) + \frac{h^2}{2}u_{xx}(x,t), \qquad u(x-h,t) \approx u(x,t) - h\,u_x(x,t) + \frac{h^2}{2}u_{xx}(x,t).$$
Cộng hai vế:
$$u(x+h,t) + u(x-h,t) - 2u(x,t) \approx h^2 u_{xx}(x,t) \quad \Rightarrow \quad u_{xx}(x,t) \approx \frac{u(x+h,t)+u(x-h,t) - 2u(x,t)}{h^2}.$$
Vế phải là: (trung bình giá trị hai bên) trừ (giá trị tại $x$), rồi chia tỉ lệ. Vậy $u_{xx}(x,t) > 0$ đúng nghĩa là "giá trị tại $x$ thấp hơn trung bình hai lân cận" (lõm) — đây chính xác là trực giác "độ cong" mà tài liệu gốc dùng để giải thích vì sao $u_t = u_{xx}$ mô tả khuếch tán nhiệt.

### 3.4. Định lý Divergence (Gauss–Ostrogradsky) — công cụ trung tâm của toàn bộ lý thuyết PDE elliptic/parabolic

**Phát biểu:** Cho $\Omega \subset \mathbb{R}^n$ là miền bị chặn với biên $\partial\Omega$ trơn (hoặc trơn từng khúc), $n(x)$ là vector pháp tuyến **ngoài** đơn vị tại $x \in \partial\Omega$, và $F$ là trường vector $C^1$ trên $\overline{\Omega}$. Khi đó:
$$\int_\Omega \text{div}\,F(x)\, dx = \int_{\partial\Omega} F(x) \cdot n(x)\, dS(x).$$

**Ý nghĩa:** tổng lượng "nguồn sinh ra" bên trong $\Omega$ bằng tổng lượng "chảy ra" qua biên $\partial\Omega$. Đây là định luật bảo toàn dưới dạng tích phân.

**Hệ quả trực tiếp — công thức Green thứ nhất:** Áp dụng định lý trên cho $F = v\nabla u$ (với $u,v$ là hai hàm vô hướng), dùng $\text{div}(v\nabla u) = v\Delta u + \nabla v \cdot \nabla u$:
$$\int_\Omega v(x)\,\Delta u(x)\, dx = \int_{\partial\Omega} v(x)\, \frac{\partial u(x)}{\partial n}\, dS(x) - \int_\Omega \nabla v(x) \cdot \nabla u(x)\, dx.$$

Đây chính là công thức "tích phân từng phần nhiều biến" được dùng ở khắp Phần 5, 9, 10 của tài liệu PDE (nguyên lý Dirichlet, dạng yếu, Lax–Milgram). Nó là bản mở rộng nhiều chiều của công thức tích phân từng phần một biến $\int_a^b v u'' = [vu']_a^b - \int_a^b v'u'$ mà bạn đã quen từ giải tích một biến.

**Trường hợp đặc biệt quan trọng — chứng minh tính chất giá trị trung bình (mục 5.2 tài liệu gốc):** lấy $v \equiv 1$:
$$\int_\Omega \Delta u(x)\, dx = \int_{\partial\Omega} \frac{\partial u(x)}{\partial n}\, dS(x).$$
Nếu $u$ điều hòa ($\Delta u = 0$) thì vế phải bằng 0 — đây chính xác là bước được dùng khi tài liệu gốc viết "theo định lý divergence: $\int_{\partial B}\partial u/\partial n\, dS = \int_B \Delta u\, dy = 0$".

### 3.5. Trường hợp 1D và 2D — tên gọi cổ điển (Green, Stokes)

Bạn có thể gặp tên "định lý Green" (2D, liên hệ tích phân đường và tích phân miền) hay "định lý Stokes" (3D, liên hệ tích phân mặt với tích phân đường quanh biên mặt đó) trong các tài liệu khác — đây đều là trường hợp riêng/biến thể của cùng một ý tưởng "tích phân đạo hàm trên miền = tích phân hàm gốc trên biên", tổng quát hóa định lý cơ bản của giải tích $\int_a^b f'(x)\,dx = f(b)-f(a)$ mà bạn đã biết từ ODE/giải tích một biến. Với PDE, bạn chỉ cần thành thạo định lý Divergence ở trên là đủ dùng toàn bộ tài liệu.

---

## PHẦN 4: ĐẠI SỐ TUYẾN TÍNH CHO PHÂN LOẠI PDE

### 4.1. Dạng toàn phương (quadratic form) hai biến

Một **dạng toàn phương** hai biến $\xi,\eta$ là biểu thức:
$$Q(\xi,\eta) = A\xi^2 + 2B\xi\eta + C\eta^2,$$
với $A,B,C$ là các hằng số (hệ số). Đây chính là vế trái phương trình conic cổ điển mà bạn học ở phổ thông/đại cương: $A\xi^2+2B\xi\eta+C\eta^2 = $ hằng số mô tả ellipse, parabola, hoặc hyperbola tùy dấu của **định thức** (thực ra là định thức ma trận liên kết):
$$M = \begin{pmatrix} A & B \\ B & C \end{pmatrix}, \qquad \det M = AC - B^2.$$

- $\det M > 0$ (tức $B^2 - AC < 0$): ellipse — tương ứng **elliptic** trong phân loại PDE.
- $\det M = 0$ (tức $B^2-AC=0$): parabola — tương ứng **parabolic**.
- $\det M < 0$ (tức $B^2-AC>0$): hyperbola — tương ứng **hyperbolic**.

### 4.2. Vì sao PDE cấp 2 "giống" conic

Xét PDE tuyến tính cấp 2 tổng quát (hai biến độc lập $\xi,\eta$, phần cấp cao nhất):
$$A\, u_{\xi\xi} + 2B\, u_{\xi\eta} + C\, u_{\eta\eta} + (\text{cấp thấp hơn}) = 0.$$

Về mặt hình thức, nếu bạn "thay" $u_{\xi\xi} \to \xi^2$, $u_{\xi\eta}\to\xi\eta$, $u_{\eta\eta}\to\eta^2$ (đây chỉ là một phép tương tự đại số — **không phải** một phép toán thật, chỉ để ghi nhớ cấu trúc), bạn thu được đúng dạng toàn phương $Q(\xi,\eta)$ ở trên với cùng hệ số $A,B,C$. Đây là lý do thuần túy đại số (không phải trùng hợp) khiến việc phân loại PDE cấp 2 mượn đúng ngôn ngữ của phân loại conic: dấu của $B^2-AC$ quyết định cấu trúc đại số của toán tử cấp cao nhất, và cấu trúc đại số đó quyết định toán tử có "đường đặc trưng thực" hay không (các hướng $(\xi,\eta)$ mà theo đó toán tử suy biến).

### 4.3. Ma trận đối xứng, giá trị riêng, và dạng "elliptic đều" nhiều chiều

Với $n$ biến không gian, phần cấp cao nhất của một PDE cấp 2 tuyến tính tổng quát là $\sum_{i,j} a_{ij}(x)\, \partial^2 u(x)/\partial x_i \partial x_j$ với ma trận $A(x) = (a_{ij}(x))$ **có thể chọn đối xứng** (vì $u_{x_ix_j}=u_{x_jx_i}$ theo Schwarz). Toán tử gọi là **elliptic đều** (uniformly elliptic) tại $x$ nếu tồn tại $\theta>0$ sao cho mọi vector $\xi\in\mathbb{R}^n$:
$$\xi^T A(x) \xi = \sum_{i,j} a_{ij}(x)\xi_i\xi_j \ge \theta |\xi|^2,$$
tức là **mọi giá trị riêng của $A(x)$ đều dương**, và bị chặn dưới xa 0 đều theo $x$. Đây là điều kiện tổng quát hóa "$B^2-AC<0$" lên nhiều chiều, xuất hiện ở Phần 10.2 của tài liệu PDE khi nói "$A$ elliptic đều ($\xi^TA\xi\ge\theta|\xi|^2$)". Bạn chỉ cần nhớ lại khái niệm giá trị riêng (eigenvalue) của ma trận đối xứng từ đại số tuyến tính: ma trận đối xứng thực luôn chéo hóa trực giao được với giá trị riêng thực, và "mọi giá trị riêng dương" tương đương với dạng toàn phương $\xi^TA\xi$ luôn dương với $\xi \ne 0$ — đây gọi là ma trận **xác định dương** (positive definite).

---

## PHẦN 5: SỐ PHỨC VÀ HÀM GIẢI TÍCH — VÌ SAO PHẦN THỰC CỦA HÀM GIẢI TÍCH LÀ ĐIỀU HÒA

### 5.1. Nhắc lại số phức và hàm biến phức

Gọi $z = x+iy$ với $x,y\in\mathbb{R}$ là một số phức, và $f(z) = u(x,y) + i\,v(x,y)$ là một hàm biến phức, trong đó $u,v$ là hai hàm **thực** hai biến (phần thực và phần ảo của $f$).

**Định nghĩa khả vi phức:** $f$ gọi là **giải tích** (holomorphic) tại $z_0$ nếu giới hạn
$$f'(z_0) := \lim_{h\to 0,\, h\in\mathbb{C}} \frac{f(z_0+h)-f(z_0)}{h}$$
tồn tại, **với $h$ tiến về 0 theo mọi hướng trong mặt phẳng phức** (khác hẳn đạo hàm thực một biến, nơi $h$ chỉ tiến theo một trục).

### 5.2. Điều kiện Cauchy–Riemann

**Định lý:** $f=u+iv$ giải tích tại $(x,y)$ khi và chỉ khi $u,v \in C^1$ và thỏa hệ phương trình Cauchy–Riemann:
$$\frac{\partial u(x,y)}{\partial x} = \frac{\partial v(x,y)}{\partial y}, \qquad \frac{\partial u(x,y)}{\partial y} = -\frac{\partial v(x,y)}{\partial x}.$$

**Vì sao điều kiện này buộc $u$ điều hòa:** giả sử $u,v \in C^2$ (sự thực $f$ giải tích thì tự động $C^\infty$, một định lý sâu của giải tích phức mà ta chỉ cần dùng kết quả). Lấy đạo hàm phương trình thứ nhất theo $x$, phương trình thứ hai theo $y$:
$$u_{xx} = v_{yx}, \qquad u_{yy} = -v_{xy}.$$
Theo Schwarz, $v_{yx}=v_{xy}$, nên cộng hai phương trình trên:
$$u_{xx} + u_{yy} = v_{yx} - v_{xy} = 0 \quad \Rightarrow \quad \Delta u = 0.$$

Đây chính xác là khẳng định ở mục 5.1 tài liệu gốc: "$u(z) = \text{Re}(f(z))$ với $f$ giải tích phức: điều hòa". Tương tự $\Delta v = 0$. Hai hàm $u,v$ liên hệ bởi Cauchy–Riemann được gọi là **liên hợp điều hòa** (harmonic conjugate) của nhau.

### 5.3. Ví dụ cụ thể (các hàm điều hòa trong mục 5.1 tài liệu gốc)

- $f(z) = z = x+iy \Rightarrow u(x,y)=x$: điều hòa (kiểm tra: $u_{xx}=0=u_{yy}$) ✓.
- $f(z) = \log z$ (nhánh chính, $z\neq 0$) có phần thực $u(x,y) = \log|z| = \tfrac12\log(x^2+y^2)$: điều hòa trên $\mathbb{R}^2\setminus\{0\}$ — đây chính là nghiệm cơ bản 2D nhắc ở mục 5.1.
- Hàm $|x|^{2-n}$ trong $\mathbb{R}^n$ ($n\ge 3$) không đến từ hàm giải tích phức (vì không gian $n>2$ chiều không có cấu trúc phức tự nhiên như vậy), nhưng là nghiệm cơ bản tổng quát hóa — kiểm tra trực tiếp bằng đạo hàm riêng là đủ, không cần giải tích phức.

---

## PHẦN 6: CHUỖI FOURIER

### 6.1. Động cơ: "cơ sở" cho không gian hàm

Trong đại số tuyến tính hữu hạn chiều, một **cơ sở trực giao** $\{e_1,\ldots,e_n\}$ của $\mathbb{R}^n$ cho phép viết mọi vector $w = \sum_k c_k e_k$ với $c_k = w\cdot e_k$ (nếu $e_k$ là đơn vị). Ý tưởng của chuỗi Fourier là làm điều **tương tự** nhưng cho không gian hàm (vô hạn chiều): xem các hàm $\sin(k\pi x/L)$ (hay $\cos$, hay $e^{ikx}$) như một "cơ sở trực giao" của không gian hàm trên $(0,L)$, với tích vô hướng là **tích phân**:
$$\langle f, g \rangle := \int_0^L f(x) g(x)\, dx \qquad \text{(thay cho } \sum_i f_i g_i \text{ hữu hạn chiều)}.$$

### 6.2. Trực giao — chứng minh chi tiết (bạn đã thấy phép tính, đây là bối cảnh)

"Trực giao" của hai hàm $f,g$ nghĩa là $\langle f,g\rangle = 0$, hoàn toàn tương tự khái niệm hai vector vuông góc ($v\cdot w=0$) trong đại số tuyến tính. Khi tài liệu PDE chứng minh
$$\int_0^L \sin\!\left(\frac{k\pi x}{L}\right)\sin\!\left(\frac{j\pi x}{L}\right) dx = 0 \quad (k\ne j),$$
đó chính xác là phát biểu "hai hàm $\sin(k\pi x/L)$ và $\sin(j\pi x/L)$ vuông góc nhau" theo tích vô hướng tích phân ở trên.

### 6.3. Khai triển Fourier — công thức hệ số, lý do đúng

Giả sử $g(x) = \sum_{k=1}^\infty b_k \sin(k\pi x/L)$ (giả sử chuỗi hội tụ đủ tốt để lấy tích phân từng số hạng — một giả thiết kỹ thuật bạn không cần chứng minh ở trình độ này). Lấy tích vô hướng hai vế với $\sin(j\pi x/L)$:
$$\int_0^L g(x)\sin\!\left(\frac{j\pi x}{L}\right)dx = \sum_{k=1}^\infty b_k \int_0^L \sin\!\left(\frac{k\pi x}{L}\right)\sin\!\left(\frac{j\pi x}{L}\right)dx = b_j \cdot \frac{L}{2}$$
(mọi số hạng $k\ne j$ triệt tiêu do trực giao, chỉ còn số hạng $k=j$). Suy ra $b_j = \tfrac{2}{L}\int_0^L g(x)\sin(j\pi x/L)\,dx$ — đúng công thức ở mục 6.1 tài liệu gốc. Đây hoàn toàn tương tự công thức tính tọa độ của vector theo cơ sở trực giao: $c_k = \langle w, e_k\rangle / \langle e_k,e_k\rangle$.

### 6.4. Vì sao phân ly biến số + chồng chất cho nghiệm tổng quát

Phần "Bước 3 — Chồng chất" trong tài liệu gốc dùng chính xác **nguyên lý chồng chất** mà bạn đã học ở ODE tuyến tính (nghiệm tổng quát của PT tuyến tính thuần nhất = tổ hợp tuyến tính các nghiệm cơ sở). Khác biệt duy nhất: ở ODE, "cơ sở nghiệm" hữu hạn (ví dụ 2 nghiệm độc lập cho PT cấp 2); ở PDE sau phân ly biến số, "cơ sở nghiệm" là một **dãy vô hạn** $\{X_k(x)e^{-\lambda_k t}\}_{k=1}^\infty$, và tổ hợp tuyến tính trở thành **chuỗi** vô hạn thay vì tổng hữu hạn.

### 6.5. Hội tụ — một lưu ý kỹ thuật cần biết tên (không cần chứng minh)

Chuỗi Fourier của một hàm $g$ không phải lúc nào cũng hội tụ về đúng $g(x)$ tại mọi điểm $x$ theo nghĩa điểm (pointwise): nếu $g$ có điểm gián đoạn, chuỗi hội tụ về trung bình cộng hai giới hạn trái/phải tại đó (hiện tượng Gibbs gây dao động gần điểm gián đoạn). Tuy nhiên chuỗi luôn hội tụ theo nghĩa **bình phương trung bình** (tức $\int_0^L |g(x) - \sum_{k=1}^N b_k\sin(k\pi x/L)|^2 dx \to 0$ khi $N\to\infty$) với mọi $g \in L^2(0,L)$ — khái niệm $L^2$ sẽ được định nghĩa chính xác ở Phần 9. Bạn chỉ cần biết rằng có nhiều "kiểu hội tụ" khác nhau cho chuỗi hàm, và PDE thường dùng kiểu hội tụ $L^2$ chứ không phải hội tụ điểm.

---

## PHẦN 7: BIẾN ĐỔI FOURIER

### 7.1. Từ chuỗi (miền hữu hạn) đến biến đổi (miền vô hạn)

Chuỗi Fourier dùng cho hàm trên miền **hữu hạn** $(0,L)$ (hay tuần hoàn). Khi miền là toàn bộ $\mathbb{R}^n$ (không biên), tổng rời rạc $\sum_k$ "trở thành" tích phân liên tục $\int d\xi$, và biến đổi Fourier là:
$$\hat g(\xi) := \int_{\mathbb{R}^n} g(x)\, e^{-i\xi\cdot x}\, dx.$$

Bạn có thể hình dung: thay vì phân tích $g$ theo các "nốt nhạc rời rạc" $\sin(k\pi x/L)$ (tần số $k\pi/L$ chỉ nhận giá trị rời rạc $k=1,2,\ldots$), ta phân tích $g$ theo **liên tục mọi tần số** $\xi \in \mathbb{R}^n$ — đây là lý do công thức ngược dùng tích phân $\int \hat g(\xi) e^{i\xi\cdot x} d\xi/(2\pi)^n$ thay vì tổng $\sum_k b_k \sin(\ldots)$.

### 7.2. Công thức Euler — cầu nối $\sin,\cos$ và $e^{i\xi x}$

Nhắc lại công thức Euler (bạn nên đã biết từ giải tích phức hoặc ODE với nghiệm phức): $e^{i\theta} = \cos\theta + i\sin\theta$. Vì vậy $e^{i\xi\cdot x}$ chỉ là cách viết gọn, đồng thời, của cả hai "nốt nhạc" $\cos(\xi\cdot x)$ và $\sin(\xi\cdot x)$ — biến đổi Fourier dùng số phức chỉ để tránh phải viết tách riêng phần cosin và sin.

### 7.3. Tính chất "đạo hàm → nhân" — chứng minh bằng tích phân từng phần

**Đây là tính chất quan trọng nhất, biến PDE thành ODE (theo biến $\xi$) hoặc đại số.** Giả sử $g$ và các đạo hàm của nó triệt tiêu ở vô cực (giả thiết kỹ thuật thường đúng trong thực hành). Theo định nghĩa và tích phân từng phần một biến $x_j$:
$$\widehat{\partial_j g}(\xi) = \int \frac{\partial g(x)}{\partial x_j} e^{-i\xi\cdot x}\, dx = \Big[g(x)e^{-i\xi\cdot x}\Big]_{x_j=-\infty}^{x_j=\infty} - \int g(x) \cdot \left(-i\xi_j\right) e^{-i\xi\cdot x}\, dx = i\xi_j \hat g(\xi),$$
vì số hạng biên bằng 0 (do $g\to 0$ ở vô cực) và $\partial e^{-i\xi\cdot x}/\partial x_j = -i\xi_j e^{-i\xi\cdot x}$.

**Vì sao điều này mạnh:** nó biến phép toán "lấy đạo hàm" (giải tích) thành phép toán "nhân với $i\xi_j$" (đại số đơn giản). Áp dụng cho PDE $u_t(x,t) = \Delta u(x,t)$, lấy biến đổi Fourier theo $x$ (giữ $t$ nguyên), $\widehat{\Delta u}(\xi,t) = \sum_j (i\xi_j)^2 \hat u(\xi,t) = -|\xi|^2 \hat u(\xi,t)$, biến PDE thành **ODE theo $t$** với $\xi$ đóng vai trò biến "đánh dấu" (không phải lấy đạo hàm theo $\xi$): $\partial \hat u(\xi,t)/\partial t = -|\xi|^2 \hat u(\xi,t)$ — đúng là bước tính ở mục 7.2 tài liệu gốc, và đây là một ODE tuyến tính cấp 1 hệ số hằng (theo $t$, với $\xi$ cố định) mà bạn đã biết giải từ môn ODE: nghiệm là $\hat u(\xi,t) = \hat u(\xi,0) e^{-|\xi|^2 t}$.

### 7.4. Tích chập (convolution) — định nghĩa

$$(f*g)(x) := \int_{\mathbb{R}^n} f(x-y)\, g(y)\, dy.$$

**Tính chất:** $\widehat{f*g} = \hat f \cdot \hat g$ (biến đổi Fourier biến tích chập thành tích thường). Đây là lý do nghiệm phương trình nhiệt viết được dưới dạng tích chập $u(\cdot,t) = \Phi(\cdot,t) * g$: lấy biến đổi Fourier ngược của đẳng thức $\hat u(\xi,t) = \hat g(\xi)\cdot e^{-|\xi|^2 t}$, và nhận ra $e^{-|\xi|^2t}$ chính là $\hat\Phi(\xi,t)$.

---

## PHẦN 8: CƠ HỌC LAGRANGE–HAMILTON VÀ PHÉP BIẾN ĐỔI LEGENDRE

(Cần cho Phần 2.5 của tài liệu gốc — hệ Charpit và liên hệ Hamilton–Jacobi.)

### 8.1. Cơ học Lagrange (nhắc nhanh, không đi sâu)

Trong cơ học, trạng thái một hệ cơ học (ví dụ một hạt chuyển động trên đường thẳng) được mô tả bởi vị trí $q = q(t)$ và vận tốc $\dot q(t) := dq(t)/dt$. Hàm Lagrange $L(q,\dot q)$ (ví dụ $L = \tfrac12 m\dot q^2 - V(q)$, động năng trừ thế năng) sinh ra phương trình chuyển động qua phương trình Euler–Lagrange (xem Phần 12 để biết nguồn gốc):
$$\frac{d}{dt}\frac{\partial L(q(t),\dot q(t))}{\partial \dot q} - \frac{\partial L(q(t),\dot q(t))}{\partial q} = 0.$$

### 8.2. Động lượng và phép biến đổi Legendre

Định nghĩa **động lượng** (momentum) $p := \partial L(q,\dot q)/\partial \dot q$ (với $L=\tfrac12 m\dot q^2 - V(q)$ thì $p = m\dot q$, công thức động lượng quen thuộc). **Phép biến đổi Legendre** chuyển từ cặp biến $(q,\dot q)$ sang cặp biến mới $(q,p)$ bằng cách định nghĩa **hàm Hamilton**:
$$H(q,p) := p\dot q - L(q,\dot q), \qquad \text{trong đó } \dot q \text{ được giải ngược từ } p=\partial L/\partial \dot q.$$

Với ví dụ trên: $H(q,p) = p\cdot(p/m) - [\tfrac12 m(p/m)^2 - V(q)] = p^2/(2m) + V(q)$ — chính là **tổng động năng + thế năng**, tức năng lượng toàn phần, viết theo $(q,p)$ thay vì $(q,\dot q)$.

### 8.3. Phương trình Hamilton (hệ phương trình chính tắc)

$$\frac{dq(t)}{dt} = \frac{\partial H(q(t),p(t))}{\partial p}, \qquad \frac{dp(t)}{dt} = -\frac{\partial H(q(t),p(t))}{\partial q}.$$

Đây là hệ ODE cấp 1 (bạn hoàn toàn đã quen thuộc với hệ ODE cấp 1 từ môn ODE) — chỉ khác là nó có cấu trúc đặc biệt: đạo hàm của biến này bằng đạo hàm riêng của $H$ theo biến kia (với một dấu trừ). Cấu trúc đặc biệt này được gọi là cấu trúc **symplectic** (bạn chỉ cần biết tên, không cần đi sâu).

### 8.4. Vì sao hệ Charpit "chính là" phương trình Hamilton

Tài liệu PDE xét phương trình Hamilton–Jacobi $u_t(x,t) + H(x,\nabla u(x,t)) = 0$ và đặt $F = p_t + H(x,p_x)$ (với $p_t=u_t$, $p_x = \nabla u$ đóng vai trò "động lượng" của biến không gian). Hệ Charpit tổng quát cho $F(x,t,u,p,q)=0$ (với $p=u_x$, $q=u_t$ trong ký hiệu 2 biến) là:
$$\frac{dx}{ds}=F_p, \quad \frac{dt}{ds}=F_q, \quad \ldots, \quad \frac{dp}{ds} = -F_x - pF_u, \quad \frac{dq}{ds}=-F_t-qF_u.$$
Khi $F = q + H(x,p)$ (không phụ thuộc $u$ trực tiếp, tức $F_u=0$), các công thức trên rút gọn chính xác thành $dx/ds = H_p$ (từ $F_p = H_p$), $dp/ds = -H_x$ (từ $-F_x = -H_x$) — **đúng là phương trình Hamilton ở mục 8.3**, với biến $x$ đóng vai trò "vị trí" $q$ và $p=u_x$ đóng vai trò động lượng. Đây là lý do toán học chính xác (không phải chỉ là ẩn dụ) đằng sau phát biểu "đường đặc trưng là quỹ đạo cổ điển" trong tài liệu gốc.

---

## PHẦN 9: TÍCH PHÂN LEBESGUE VÀ KHÔNG GIAN $L^p$

### 9.1. Vì sao tích phân Riemann (bạn học ở giải tích) không đủ dùng cho PDE hiện đại

Tích phân Riemann (tích phân bạn học khi tính $\int_a^b f(x)dx$ bằng tổng Riemann/nguyên hàm) đòi hỏi hàm "không quá gồ ghề". Nhưng lý thuyết PDE hiện đại (Phần 9–12 tài liệu gốc) cần làm việc với các hàm rất gồ ghề (không liên tục, chỉ xác định "hầu khắp nơi"), và cần không gian hàm **đầy đủ** (complete, nghĩa là mọi dãy Cauchy đều hội tụ bên trong không gian đó — xem Phần 10) để áp dụng các định lý tồn tại nghiệm trừu tượng. Tích phân Riemann không cho một không gian hàm đầy đủ; tích phân **Lebesgue** thì có.

### 9.2. Ý tưởng trực giác của tích phân Lebesgue (không cần chứng minh, chỉ cần hiểu khác biệt)

Tích phân Riemann chia **trục hoành** ($x$) thành các khoảng nhỏ và cộng diện tích từng dải dọc. Tích phân Lebesgue chia **trục tung** (giá trị của $f$) thành các khoảng nhỏ, đo "kích thước" (độ đo) của tập $\{x : f(x) \text{ nằm trong khoảng đó}\}$, rồi cộng lại. Cách tiếp cận này xử lý được các hàm gồ ghề mà Riemann không xử lý được, và quan trọng hơn: nó cho phép định nghĩa "hầu khắp nơi" (almost everywhere, viết tắt a.e.) — nghĩa là đúng trừ ra một tập có "độ đo bằng 0" (ví dụ: tập hữu hạn điểm, hay tập đếm được điểm, luôn có độ đo 0). Khái niệm "hầu khắp nơi" là nền tảng để nói "$u \in L^p$ xác định hầu khắp nơi" ở mục 9.4 tài liệu gốc.

### 9.3. Không gian $L^p(\Omega)$

**Định nghĩa:** với $1\le p <\infty$,
$$L^p(\Omega) := \left\{ f:\Omega\to\mathbb{R} \ \Big|\ \int_\Omega |f(x)|^p\, dx < \infty \right\}, \qquad \|f\|_{L^p} := \left(\int_\Omega |f(x)|^p dx\right)^{1/p}.$$
(Hai hàm bằng nhau hầu khắp nơi được coi là **cùng một phần tử** của $L^p$ — đây là quy ước kỹ thuật cần biết để không bối rối khi tài liệu nói "$u$ xác định hầu khắp nơi".)

Trường hợp $p=2$ đặc biệt quan trọng: $L^2(\Omega)$ có thêm **tích vô hướng** $\langle f,g\rangle_{L^2} := \int_\Omega f(x)g(x)\,dx$ — chính là tích vô hướng dùng ở Phần 6 (chuỗi Fourier) và là lý do $L^2$ trở thành không gian Hilbert (Phần 10).

### 9.4. Tính đầy đủ (completeness) — vì sao đây là lý do thực sự cần Lebesgue

**Dãy Cauchy** trong không gian định chuẩn $(X,\|\cdot\|)$ là dãy $\{f_k\}$ sao cho $\|f_k-f_j\| \to 0$ khi $k,j\to\infty$ (hoàn toàn tương tự định nghĩa dãy Cauchy số thực bạn học ở giải tích). Không gian gọi là **đầy đủ** (Banach, nếu là không gian định chuẩn) nếu mọi dãy Cauchy đều hội tụ về một phần tử **nằm trong chính không gian đó**.

**Sự thật quan trọng:** không gian các hàm liên tục $C(\Omega)$ với chuẩn tích phân $\|f\|_{L^p}$ **không đầy đủ** — có những dãy hàm liên tục hội tụ (theo chuẩn tích phân) về một hàm không liên tục (ví dụ dãy hàm liên tục xấp xỉ hàm bậc thang). Không gian $L^p(\Omega)$ (xây dựng bằng Lebesgue) chính là phép "lấp đầy lỗ hổng" đó — nó là **sự hoàn chỉnh hóa** (completion) của $C(\Omega)$ dưới chuẩn $L^p$. Đây là đúng tinh thần câu "Bản chất: hoàn chỉnh hóa $C^k$ dưới chuẩn Sobolev" ở mục 9.1 tài liệu gốc — không gian Sobolev $W^{k,p}$ là một bước hoàn chỉnh hóa tương tự nhưng dùng chuẩn có cả đạo hàm.

---

## PHẦN 10: GIẢI TÍCH HÀM CƠ BẢN

### 10.1. Không gian định chuẩn và không gian Hilbert

**Không gian định chuẩn** $(X,\|\cdot\|)$: một không gian vector $X$ với một "chuẩn" $\|\cdot\|:X\to[0,\infty)$ thỏa các tiên đề quen thuộc ($\|x\|=0 \Leftrightarrow x=0$; $\|\alpha x\|=|\alpha|\|x\|$; bất đẳng thức tam giác). Đây là tổng quát hóa trực tiếp của độ dài vector $|v|$ trong $\mathbb{R}^n$ mà bạn đã quen, chỉ khác là $X$ bây giờ có thể là một không gian **hàm số** (vô hạn chiều) thay vì $\mathbb{R}^n$.

**Không gian Hilbert** $H$: một không gian định chuẩn mà chuẩn đến từ một **tích vô hướng** $\langle\cdot,\cdot\rangle$ (tức $\|x\| = \sqrt{\langle x,x\rangle}$), và đầy đủ (Banach). $L^2(\Omega)$ và $H^k(\Omega)$ (Sobolev, Phần 9 tài liệu gốc) đều là không gian Hilbert — chính vì có tích vô hướng (tích phân), bạn có thể nói đến "trực giao", "hình chiếu", "góc" giữa các hàm, hệt như vector hữu hạn chiều.

### 10.2. Toán tử tuyến tính liên tục (bị chặn)

Một **toán tử** (operator) $T: X \to Y$ giữa hai không gian định chuẩn là **tuyến tính** nếu $T(\alpha x_1+\beta x_2) = \alpha Tx_1+\beta Tx_2$ (hoàn toàn giống định nghĩa ánh xạ tuyến tính giữa các không gian vector hữu hạn chiều bạn học ở đại số tuyến tính — chỉ khác $X,Y$ bây giờ có thể vô hạn chiều, ví dụ là không gian hàm). $T$ gọi là **bị chặn** (bounded, tương đương liên tục với toán tử tuyến tính) nếu tồn tại hằng số $C$ sao cho $\|Tx\|_Y \le C\|x\|_X$ với mọi $x$.

Toán tử vi phân như $\Delta$ hay $\nabla$ **không bị chặn** trên hầu hết các không gian tự nhiên (lấy đạo hàm của một hàm có chuẩn nhỏ không đảm bảo kết quả có chuẩn nhỏ) — đây là lý do kỹ thuật thực sự tại sao phải cẩn trọng khi làm việc với chúng, và là động cơ cho toàn bộ máy móc không gian Sobolev: chọn đúng không gian để toán tử vi phân "cư xử tốt" (bị chặn, hoặc ít nhất đóng — xem định nghĩa trong các giáo trình chuyên sâu hơn nếu cần).

### 10.3. Không gian đối ngẫu $H^*$

**Không gian đối ngẫu** của một không gian định chuẩn $X$, ký hiệu $X^*$, là tập hợp tất cả các **phiếm hàm tuyến tính liên tục** $\ell: X \to \mathbb{R}$ (tức các toán tử tuyến tính bị chặn nhận giá trị **vô hướng** thay vì một không gian khác). Khi tài liệu PDE viết "$f \in H^*$" trong định lý Lax–Milgram (mục 10.2), nó đang nói: $f$ không nhất thiết là một hàm số theo nghĩa cổ điển, mà là một phiếm hàm tuyến tính liên tục trên $H$ — khái niệm này **tổng quát hơn** khái niệm hàm số, và chính là nơi lý thuyết phân bố (Phần 8 tài liệu gốc) và không gian đối ngẫu giao nhau: phân bố **chính là** một phiếm hàm tuyến tính (liên tục theo nghĩa thích hợp) trên không gian hàm thử $C_c^\infty$.

---

## PHẦN 11: ĐỊNH LÝ BIỂU DIỄN RIESZ VÀ ĐỊNH LÝ LAX–MILGRAM

### 11.1. Định lý biểu diễn Riesz

**Phát biểu:** Cho $H$ là không gian Hilbert (với tích vô hướng $\langle\cdot,\cdot\rangle$) và $\ell \in H^*$ (một phiếm hàm tuyến tính liên tục trên $H$). Khi đó tồn tại **duy nhất** một phần tử $y \in H$ sao cho
$$\ell(x) = \langle x, y\rangle \quad \text{với mọi } x \in H.$$

**Ý nghĩa trực giác:** mọi phiếm hàm tuyến tính liên tục trên không gian Hilbert đều "là" một tích vô hướng với một vector cố định nào đó — giống hệt việc trong $\mathbb{R}^n$, mọi ánh xạ tuyến tính $\ell:\mathbb{R}^n\to\mathbb{R}$ đều viết được dưới dạng $\ell(x) = x\cdot y$ cho một vector $y$ nào đó (đại số tuyến tính cơ bản: ma trận $1\times n$ chính là tích vô hướng với hàng của nó). Riesz tổng quát hóa sự thật đại số tuyến tính quen thuộc này lên không gian vô hạn chiều.

### 11.2. Định lý Lax–Milgram — tổng quát hóa Riesz cho dạng song tuyến tính không đối xứng

**Dạng song tuyến tính** $B: H\times H \to \mathbb{R}$ là ánh xạ tuyến tính theo từng biến riêng (tương tự "dạng toàn phương" ở Phần 4, nhưng tổng quát cho không gian vô hạn chiều và không nhất thiết đối xứng). Hai điều kiện kỹ thuật:
- **Bị chặn:** $|B[u,v]| \le C\|u\|\|v\|$ (tương tự toán tử bị chặn ở mục 10.2).
- **Cưỡng bức** (coercive): $B[u,u] \ge \gamma\|u\|^2$ cho một hằng số $\gamma>0$ — đây là điều kiện tổng quát hóa "ma trận xác định dương" ở mục 4.3 ($\xi^TA\xi \ge \theta|\xi|^2$) lên không gian vô hạn chiều, và chính là lý do tài liệu gốc gọi điều kiện "$\int|\nabla u|^2\ge\gamma\int|u|^2$" (bất đẳng thức Poincaré) là "cưỡng bức".

**Phát biểu định lý (Lax–Milgram):** Với $B$ bị chặn và cưỡng bức, mọi $\ell \in H^*$ đều có **duy nhất** $u\in H$ sao cho $B[u,v] = \ell(v)$ với mọi $v\in H$, và $\|u\| \le \|\ell\|/\gamma$.

**Vì sao đây là công cụ trung tâm của Phần 10 tài liệu gốc:** bài toán "giải yếu" $-\Delta u = f$ (mục 10.1) chính xác có dạng $B[u,\varphi] = \ell(\varphi)$ với $B[u,v] := \int_\Omega \nabla u\cdot\nabla v$ và $\ell(v) := \int_\Omega fv$. Lax–Milgram biến bài toán "giải một PDE" thành bài toán kiểm tra hai điều kiện đại số (bị chặn + cưỡng bức) trên một dạng song tuyến tính cụ thể — một chiến lược hoàn toàn khác với "tìm công thức nghiệm tường minh" mà bạn quen ở ODE, nhưng cho câu trả lời **tồn tại–duy nhất** chắc chắn ngay cả khi không công thức nào tồn tại.

---

## PHẦN 12: PHÉP TÍNH BIẾN PHÂN

### 12.1. Phiếm hàm (functional)

Một **phiếm hàm** là một "hàm nhận hàm số làm đầu vào, trả về một số thực". Ví dụ phiếm hàm năng lượng Dirichlet ở mục 5.5 tài liệu gốc:
$$J[w] := \frac12 \int_\Omega |\nabla w(x)|^2\, dx$$
nhận một hàm $w$ (thỏa điều kiện biên nào đó) làm đầu vào, trả về **một số** (không phải một hàm). Đây là khái niệm mới so với "hàm nhận số, trả về số" — phiếm hàm nhận **hàm**, trả về **số**.

### 12.2. Bài toán cực trị hóa phiếm hàm và phương trình Euler–Lagrange

**Bài toán:** tìm hàm $u$ (trong một lớp hàm chấp nhận được, ví dụ thỏa điều kiện biên cho trước) cực tiểu hóa $J[w]$.

**Ý tưởng chứng minh (biến phân đầu tiên):** giả sử $u$ là nghiệm cực tiểu. Với **bất kỳ** hàm "nhiễu" $\varphi$ (thỏa $\varphi=0$ trên biên, để $u+\varepsilon\varphi$ vẫn thỏa điều kiện biên như $u$) và số thực nhỏ $\varepsilon$, xét hàm một biến thực $\varepsilon \mapsto J[u+\varepsilon\varphi]$. Vì $u$ là cực tiểu trong lớp hàm chấp nhận được, hàm một biến này đạt **cực tiểu tại $\varepsilon=0$** — và đây chính là bài toán cực trị hàm một biến mà bạn đã quen từ giải tích: điều kiện cần là đạo hàm bằng 0 tại điểm cực tiểu:
$$\frac{d}{d\varepsilon}\bigg|_{\varepsilon=0} J[u+\varepsilon\varphi] = 0 \quad \text{với mọi } \varphi \text{ chấp nhận được.}$$

Tính đạo hàm này cho $J[w]=\tfrac12\int|\nabla w|^2$:
$$\frac{d}{d\varepsilon}\bigg|_{\varepsilon=0} \frac12\int_\Omega |\nabla u+\varepsilon\nabla\varphi|^2 dx = \int_\Omega \nabla u\cdot\nabla\varphi\, dx.$$
(Dùng $|\nabla u+\varepsilon\nabla\varphi|^2 = |\nabla u|^2+2\varepsilon\nabla u\cdot\nabla\varphi+\varepsilon^2|\nabla\varphi|^2$, rồi lấy đạo hàm theo $\varepsilon$ tại $\varepsilon=0$ — đây đơn thuần là đạo hàm của đa thức bậc 2 theo $\varepsilon$, hoàn toàn sơ cấp.)

Áp dụng công thức Green (Phần 3.4) với $\varphi=0$ trên biên, số hạng biên triệt tiêu:
$$\int_\Omega \nabla u\cdot\nabla\varphi\, dx = -\int_\Omega (\Delta u)\varphi\, dx.$$
Vậy điều kiện cực tiểu trở thành $\int_\Omega(\Delta u)\varphi\, dx = 0$ với **mọi** $\varphi$ thỏa điều kiện biên 0. Một bổ đề cơ bản (bổ đề biến phân cơ bản, hay bổ đề du Bois-Reymond: nếu tích phân của $f\varphi$ bằng 0 với mọi $\varphi$ "đủ nhiều" thì $f\equiv 0$) suy ra $\Delta u \equiv 0$ trong $\Omega$.

Đây chính xác là nội dung chứng minh ở mục 5.5 tài liệu gốc, và là ví dụ đơn giản nhất của **phương trình Euler–Lagrange** tổng quát trong phép tính biến phân — phương trình mà bất kỳ cực trị nào của một phiếm hàm tích phân đều phải thỏa mãn, hoàn toàn tương tự cách "điểm cực trị của hàm một biến có đạo hàm bằng 0".

---

## PHẦN 13: XÁC SUẤT CƠ BẢN VÀ CHUYỂN ĐỘNG BROWN

(Cần cho mục 4.5 tài liệu gốc — công thức Feynman–Kac.)

### 13.1. Biến ngẫu nhiên và kỳ vọng — nhắc nhanh

Một **biến ngẫu nhiên** $X$ là một đại lượng có giá trị không xác định trước, chỉ biết theo phân phối xác suất. **Kỳ vọng** $\mathbb{E}[X]$ là "giá trị trung bình có trọng số xác suất" — nếu $X$ có mật độ xác suất $p(x)$ (hàm không âm, $\int p(x)dx=1$) thì $\mathbb{E}[g(X)] = \int g(x)p(x)\,dx$ cho bất kỳ hàm $g$ nào.

### 13.2. Phân phối Gauss (chuẩn)

Biến ngẫu nhiên $X$ có phân phối Gauss với trung bình 0, phương sai $\sigma^2$ có mật độ:
$$p(x) = \frac{1}{\sqrt{2\pi\sigma^2}} \exp\left(-\frac{x^2}{2\sigma^2}\right).$$

**So sánh trực tiếp với nhân nhiệt** $\Phi(x,t) = (4\pi t)^{-1/2}e^{-x^2/(4t)}$ (1D, mục 4.1 tài liệu gốc): đây đúng là mật độ Gauss với phương sai $\sigma^2 = 2t$. Đây **không phải trùng hợp** — nó là nội dung chính xác của mục 4.5 tài liệu gốc.

### 13.3. Chuyển động Brown

**Chuyển động Brown** $B(t)$ (1 chiều, chuẩn) là một quá trình ngẫu nhiên theo thời gian $t\ge0$ với $B(0)=0$, các gia số độc lập, và $B(t)-B(s)$ (với $t>s$) có phân phối Gauss trung bình 0, phương sai $t-s$. Quá trình này mô phỏng chuyển động ngẫu nhiên của một hạt phấn hoa trong nước (hiện tượng vật lý được Einstein giải thích năm 1905) — cực kỳ nhiều bước nhảy ngẫu nhiên cực nhỏ, độc lập nhau.

**Liên hệ với nhân nhiệt:** mật độ xác suất của $B(t)$ tại thời điểm $t$ chính là $\Phi(x,t)$ (với hệ số 4 trong $4\pi t$ đến từ việc chuẩn hệ số khuếch tán bằng 1; nói chung hệ số khuếch tán $\alpha$ của phương trình nhiệt tương ứng phương sai $2\alpha t$ của chuyển động Brown).

### 13.4. Công thức Feynman–Kac — chỉ cần hiểu phát biểu

$$u(x,t) = \mathbb{E}[g(x+B(t))]$$

đọc là: "nhiệt độ tại $(x,t)$ bằng kỳ vọng của giá trị ban đầu $g$ tại vị trí ngẫu nhiên $x+B(t)$ (tức xuất phát từ $x$ rồi đi ngẫu nhiên theo chuyển động Brown trong thời gian $t$)". Vì $B(t)$ có mật độ $\Phi(\cdot,t)$, công thức này tương đương chính xác với công thức tích chập $u(\cdot,t)=\Phi(\cdot,t)*g$ đã biết, chỉ viết lại bằng ngôn ngữ xác suất. Bạn không cần chứng minh định lý Feynman–Kac tổng quát (nó vượt khỏi phạm vi của hiểu "nền tảng") — chỉ cần hiểu nó nói gì và tại sao mật độ Gauss của chuyển động Brown khớp với nhân nhiệt.

---

## PHẦN 14: HÀM ĐẶC BIỆT — BESSEL VÀ LEGENDRE

(Cần cho mục 6.4 tài liệu gốc — phân ly biến số trên hình tròn/hình cầu.)

### 14.1. Vì sao xuất hiện "phương trình mới" khi đổi hệ tọa độ

Khi phân ly biến số phương trình Laplace trên **hình chữ nhật**, các ODE cho $X(x)$ và $Y(y)$ đều là ODE tuyến tính hệ số **hằng** (nghiệm $\sin,\cos,\exp$ quen thuộc). Nhưng khi đổi sang **tọa độ cực** $(r,\theta)$ (tự nhiên hơn cho hình tròn), Laplacian có công thức khác (mục 6.4 tài liệu gốc):
$$\Delta u = \frac{\partial^2 u}{\partial r^2} + \frac{1}{r}\frac{\partial u}{\partial r} + \frac{1}{r^2}\frac{\partial^2 u}{\partial \theta^2}.$$
Vì công thức này có hệ số $1/r$ và $1/r^2$ (không hằng, phụ thuộc biến $r$), ODE cho phần bán kính $R(r)$ sau khi phân ly biến số **không còn hệ số hằng** — đây là lý do xuất hiện một họ ODE "mới", không giải được bằng $\sin,\cos,\exp$ sơ cấp.

### 14.2. Phương trình Bessel

$$r^2 R''(r) + r R'(r) + (k^2r^2 - m^2) R(r) = 0$$

là một ODE tuyến tính cấp 2, **hệ số biến thiên** (không hằng) — bạn đã biết từ môn ODE rằng với hệ số biến thiên, không có công thức nghiệm sơ cấp tổng quát; phải định nghĩa nghiệm bằng **chuỗi lũy thừa** (phương pháp Frobenius, nếu bạn đã học) hoặc đơn giản là **đặt tên** cho nghiệm. Nghiệm được đặt tên là **hàm Bessel loại một**, ký hiệu $J_m(kr)$ — về bản chất, đây chỉ là "tên gọi" cho nghiệm của một ODE cụ thể không có công thức sơ cấp, tương tự cách bạn gọi $e^x, \sin x$ là "tên" cho nghiệm của các ODE $y'=y$, $y''=-y$ (chỉ khác là $J_m$ phức tạp hơn, được định nghĩa qua chuỗi vô hạn, nhưng triết lý hoàn toàn giống nhau: **đặt tên cho nghiệm của một ODE quan trọng, lập bảng giá trị/tính chất của nó, rồi dùng như một hàm đã biết**).

### 14.3. Phương trình Legendre (chỉ cần biết tên và bối cảnh)

Tương tự, khi phân ly biến số phương trình Laplace trong tọa độ **cầu** (3D), phần góc "vĩ độ" sinh ra ODE
$$(1-x^2)y''(x) - 2xy'(x) + \ell(\ell+1)y(x) = 0,$$
gọi là **phương trình Legendre**, với nghiệm là các **đa thức Legendre** $P_\ell(x)$ (khi $\ell$ nguyên không âm, nghiệm thực sự là đa thức hữu hạn bậc $\ell$ — một trường hợp đặc biệt dễ chịu hơn Bessel). Bạn chỉ cần biết: đây là một họ hàm đặc biệt khác, xuất hiện cùng lý do (đổi hệ tọa độ phù hợp với hình học của miền làm xuất hiện ODE hệ số biến thiên mới), không cần thuộc công thức hay tính chất chi tiết để đọc hiểu tài liệu PDE ở mức tổng quan.

---

## PHẦN 15: TÔ PÔ CƠ BẢN TRÊN $\mathbb{R}^n$

(Ngôn ngữ nền dùng xuyên suốt, thường bị coi là "hiển nhiên" nhưng cần định nghĩa chính xác.)

- **Tập mở** $\Omega \subset \mathbb{R}^n$: với mỗi $x\in\Omega$, tồn tại một hình cầu nhỏ quanh $x$ nằm hoàn toàn trong $\Omega$. (Trực giác: không có "biên cứng" bên trong $\Omega$.)
- **Biên** $\partial\Omega$: tập các điểm mà mọi hình cầu quanh nó đều chứa cả điểm thuộc $\Omega$ lẫn điểm không thuộc $\Omega$.
- **Bao đóng** $\overline\Omega := \Omega \cup \partial\Omega$.
- **Tập bị chặn**: nằm trong một hình cầu bán kính hữu hạn nào đó.
- **Tập compact** (trong $\mathbb{R}^n$): đóng (chứa biên của chính nó) và bị chặn. Tính chất quan trọng nhất cần nhớ: **hàm liên tục trên tập compact luôn đạt giá trị lớn nhất/nhỏ nhất** (định lý Weierstrass, bạn đã dùng ngầm nhiều lần trong giải tích một biến khi nói "hàm liên tục trên $[a,b]$ đạt max/min") — đây là lý do kỹ thuật thực sự đằng sau các chứng minh nguyên lý cực đại (Phần 4.3, 5.2 tài liệu gốc): ta cần đảm bảo "điểm đạt cực đại" thực sự tồn tại trước khi phân tích tính chất của nó.
- **Liên thông** (connected): không thể tách $\Omega$ thành hai tập mở rời nhau không rỗng. Dùng trong định lý Liouville/nguyên lý cực đại mạnh (mục 5.2 tài liệu gốc: "nếu $u$ điều hòa, **liên thông**, đạt cực đại...").
- **Biên parabolic** $\Gamma_T = (\overline\Omega\times\{0\}) \cup (\partial\Omega\times[0,T])$ (mục 4.3 tài liệu gốc): đây không phải một khái niệm tô pô chuẩn có sẵn, mà là một **định nghĩa riêng của lý thuyết PDE parabolic** — "biên" theo nghĩa thông thường của hình trụ $\overline\Omega\times[0,T]$ sẽ bao gồm cả "nắp trên" $\overline\Omega\times\{T\}$, nhưng biên parabolic **cố ý loại bỏ nắp trên này** (vì phương trình nhiệt "chảy xuôi thời gian" — dữ liệu tại $t=T$ là **kết quả**, không phải **dữ liệu đầu vào**, nên không thuộc "biên" theo nghĩa cần áp đặt điều kiện).

---

## PHẦN 16: BẢNG TRA CỨU THUẬT NGỮ NHANH

| Thuật ngữ trong tài liệu PDE | Định nghĩa/nguồn gốc (phần tương ứng ở trên) |
|---|---|
| Đa chỉ số $\alpha$, $D^\alpha u$ | Phần 1.3 — ký hiệu gọn cho đạo hàm riêng cấp cao nhiều biến |
| $\nabla u$, $\Delta u$ | Phần 2.1, 3.2 — gradient và Laplacian, chỉ theo biến không gian |
| $\partial u/\partial n = \nabla u\cdot n$ | Phần 2.2 — đạo hàm có hướng theo vector pháp tuyến |
| $B^2-AC$ (phân loại elliptic/parabolic/hyperbolic) | Phần 4.1–4.2 — dấu định thức dạng toàn phương, tương tự phân loại conic |
| Ma trận elliptic đều, $\xi^TA\xi\ge\theta|\xi|^2$ | Phần 4.3 — ma trận đối xứng xác định dương, tổng quát hóa nhiều chiều |
| Hàm điều hòa, $u=\text{Re}(f)$ | Phần 5 — Cauchy–Riemann suy ra $\Delta u=0$ |
| Trực giao hàm, khai triển Fourier | Phần 6 — tích vô hướng $L^2$, cơ sở trực giao vô hạn chiều |
| $\hat g(\xi)$, đạo hàm → nhân $i\xi_j$ | Phần 7 — biến đổi Fourier, chứng minh bằng tích phân từng phần |
| Hệ Charpit, Hamilton–Jacobi | Phần 8 — cơ học Hamilton, biến đổi Legendre |
| $L^p(\Omega)$, hầu khắp nơi | Phần 9 — tích phân Lebesgue, hoàn chỉnh hóa không gian hàm |
| Không gian Hilbert, đối ngẫu $H^*$ | Phần 10 — giải tích hàm cơ bản |
| Định lý Riesz, Lax–Milgram | Phần 11 — tổng quát hóa "ánh xạ tuyến tính = tích vô hướng với một vector" |
| Nguyên lý Dirichlet, Euler–Lagrange | Phần 12 — cực trị hóa phiếm hàm, biến phân đầu tiên |
| Feynman–Kac, chuyển động Brown | Phần 13 — nhân nhiệt = mật độ Gauss của bước ngẫu nhiên |
| Hàm Bessel $J_m$, đa thức Legendre $P_\ell$ | Phần 14 — tên gọi nghiệm của ODE hệ số biến thiên sinh ra khi đổi hệ tọa độ |
| Biên parabolic $\Gamma_T$, tập compact, liên thông | Phần 15 — ngôn ngữ tô pô cần cho các định lý cực đại |
| Phân bố, hàm thử $C_c^\infty$, đạo hàm yếu | Đã có đầy đủ trong chính tài liệu PDE gốc (Phần 8 của nó); cần Phần 10 ở đây (khái niệm đối ngẫu) để hiểu "phân bố = phiếm hàm tuyến tính liên tục" |

---

## GHI CHÚ CUỐI: NHỮNG GÌ BẠN KHÔNG CẦN CHỨNG MINH LẠI Ở GIAI ĐOẠN NÀY

Mục tiêu của file này là cho bạn đủ **ngôn ngữ và trực giác** để đọc hiểu tài liệu PDE, không phải để bạn thành chuyên gia giải tích hàm hay xác suất. Các định lý sâu (tính đầy đủ của $L^p$, định lý Riesz, Lax–Milgram, Feynman–Kac, lý thuyết Frobenius cho Bessel) được trình bày ở mức **phát biểu + lý do tin được**, không chứng minh đầy đủ chặt chẽ — đúng mức cần thiết để bạn đọc tài liệu PDE mà không bị khựng lại ở một thuật ngữ xa lạ nào. Khi bạn quay lại học sâu hơn (ví dụ dùng Evans hay Brezis như tài liệu gốc đề xuất ở Phần 13.4), các phần này sẽ được chứng minh đầy đủ và chặt chẽ.


---

---

---

# GIẢNG TOÀN BỘ: TỪ TRIẾT LÝ KÝ HIỆU ĐẾN NỀN TẢNG PDE

Tôi sẽ giảng theo **thứ tự logic nhận thức**, không theo thứ tự file. Lý do: file 2 (triết lý ký hiệu) là "luật chơi" — phải nắm trước thì 16 phần của file 1 mới đọc ra nghĩa. Nếu đọc file 1 trước, bạn sẽ hiểu công thức nhưng không hiểu *tại sao viết như vậy*, và đúng như file 2 cảnh báo: sẽ "không ổn" về sau.

---

# PHẦN A — TRIẾT LÝ KÝ HIỆU (nền của mọi nền)

## A.1. Hàm số là gì — định nghĩa "cứng"

> **Định nghĩa:** Một hàm số là một **quy tắc** gán mỗi giá trị của một đại lượng (gọi là **biến độc lập**) cho đúng một giá trị của một đại lượng khác (gọi là **biến phụ thuộc**).

Hãy đọc kỹ: hàm số **không phải là một biểu thức**, không phải là một chữ cái. Nó là một **quy tắc gán**. Chữ "$y$" trong "$y = y(t)$" là *tên của quy tắc*, không phải "một con số".

**Biến độc lập** = input gốc, không phụ thuộc vào bất kỳ input nào khác. Đây là điểm mấu chốt. Nếu một đại lượng có thể viết được dưới dạng phụ thuộc vào cái khác, thì nó **không phải** biến độc lập — nó là hàm.

**Ví dụ chuẩn của file 2:**
- $y = y(t)$, $v = v(t)$, $x = x(t)$, $q = q(t)$ — tất cả đều là hàm của biến độc lập duy nhất $t$.
- Trong Vật lý, $t$ gần như luôn là biến độc lập duy nhất. Góc $\theta$ ư? Vẫn viết $\theta = \theta(t)$. Điện tích $q$ ư? Vẫn $q = q(t)$.

## A.2. Tại sao "ghét tham số, yêu hàm số"

Đây không phải sở thích cá nhân — đây là **kỷ luật nhận thức**. Khi bạn viết "$y' = f(y)$" (như trong file 2), bạn đang tạo ra một **lỗ hổng thông tin**: $y'$ là đạo hàm theo biến nào? $f(y)$ là hàm của $y$ — nhưng $y$ lại là hàm của $t$! Vậy $f(y)$ thực chất là $f(y(t))$, tức là một hàm của $t$. Còn $y'$ là $dy/dt$ — cũng là hàm của $t$. Mọi thứ **đều là hàm của $t$**, nhưng ký hiệu viết tắt đã che mất sự thật đó.

Viết lại theo quy ước chuẩn:
$$\frac{dy(t)}{dt} = f(y(t)).$$

Bây giờ không còn mơ hồ: vế trái là đạo hàm của hàm $y$ theo $t$, vế phải là hàm $f$ hợp với hàm $y$, cả hai đều là hàm của $t$. **Phương trình nói: hai hàm của $t$ bằng nhau với mọi $t$.** Đây mới là nghĩa đen của phương trình vi phân.

## A.3. Ký hiệu Leibniz — không dùng $y'$, không dùng $\dot y$

Chỉ dùng $\dfrac{dy(t)}{dt}$, $\dfrac{\partial u(x,t)}{\partial x}$, v.v. Lý do:
- $y'$ không cho biết đạo hàm theo biến nào (khi có nhiều biến, đây là thảm họa).
- $\dot y$ (Newton) cũng vậy, và còn mất luôn cả "của hàm nào, theo biến nào".
- $\dfrac{dy(t)}{dt}$ nói rõ: **đạo hàm của hàm $y$ (mà $y$ phụ thuộc $t$) theo biến $t$**. Không thể nhầm.

Quy ước phụ: viết $\dfrac{dy(t)}{dt}$ thay vì $\dfrac{dy}{dt}$ — tức là **luôn nhắc lại biến phụ thuộc đang là hàm của cái gì**. Đây là "liều vaccine" chống lại bẫy quên mất phụ thuộc.

## A.4. Quy tắc "vế 1 biến thiên thì vế 2 không thể là hằng"

Đây là quy tắc **vật lý học** đóng gói thành **logic ký hiệu**:

> Nếu một vế của phương trình là đại lượng biến thiên (hàm của $t$), thì vế kia **buộc phải** biến thiên theo cùng biến — không được là hằng số, trừ khi đó là lựa chọn mô hình có ý thức (ví dụ "nguồn bằng 0").

**Ví dụ file 2:** quan tâm $-k\,v_{Bx}(t)$ (vế 1, biến thiên vì $v_{Bx}$ là hàm của $t$). Vế 2 là "tích của khối lượng $m$ và gia tốc $a_{Bx}$" — nhưng chưa rõ $a_{Bx}$ là hằng hay hàm. Quy tắc phán: **vế 2 buộc phải biến thiên**, nên phải viết $a_{Bx} = a_{Bx}(t)$:
$$m\,a_{Bx}(t) = -k\,v_{Bx}(t).$$

Nếu bạn viết $m\,a_{Bx} = -k\,v_{Bx}(t)$ với $a_{Bx}$ là hằng, phương trình **vô nghĩa** vì một bên biến thiên, một bên không — trừ khi $v_{Bx}(t)$ tình cờ là hằng (nhưng khi đó cả hai đều hằng, không phải trường hợp này).

## A.5. Hàm đa biến vs hàm hợp — điểm dễ nhầm nhất

Đây là phần quan trọng nhất của file 2, và cũng là **cây cầu nối sang PDE**. Đọc kỹ:

### (a) $F(x_1,\ldots,x_n)$ — hàm đa biến thực sự

Các $x_i$ là **biến độc lập thật sự**, không phụ thuộc lẫn nhau. Ví dụ $T(x,y,z,t)$ = nhiệt độ tại điểm $(x,y,z)$ trong phòng tại thời điểm $t$. Ở đây $x,y,z,t$ là **bốn input gốc độc lập** — bạn chọn vị trí nào, thời điểm nào tùy ý. Không có quan hệ $x = x(t)$ nào cả.

Ký hiệu đạo hàm **bắt buộc** dùng $\partial$: $\dfrac{\partial T(x,y,z,t)}{\partial x}$, v.v. — vì khi lấy đạo hàm theo $x$, ta giữ $y,z,t$ cố định.

### (b) $F(x_1(t),\ldots,x_n(t))$ — hàm hợp một biến

Đây **không phải** hàm đa biến theo nghĩa (a). Nó là **hàm hợp**: đầu vào duy nhất là $t$, thông qua $n$ hàm trung gian $x_i(t)$. Nếu nhìn theo $t$: hàm một biến. Nếu nhìn theo $x_i$: hàm đa biến *trước khi hợp*. Nhưng **bản chất** là hàm một biến $t$.

### (c) $F(x(t),t)$ — "lai" — hàm đa biến có một biến phụ thuộc

Đây là ca **khó nhất**, và là ca xuất hiện khắp nơi trong PDE. Đọc kỹ:

$F$ là hàm **hai biến độc lập** $x$ và $t$ (theo nghĩa (a)). Nhưng khi ta *xét* nó dọc theo đường cong $x = x(t)$, ta thu được hàm một biến $t$: $t \mapsto F(x(t),t)$. **Hai góc nhìn này khác nhau hoàn toàn:**

- $\dfrac{\partial F(x(t),t)}{\partial x}$ — đạo hàm riêng theo **biến thứ nhất** của $F$, giữ $t$ cố định, **rồi mới** thay $x = x(t)$. Đây là một hàm của $t$ (sau khi thay).
- $\dfrac{\partial F(x(t),t)}{\partial t}$ — đạo hàm riêng theo **biến thứ hai** của $F$, giữ $x$ cố định (như một biến độc lập!), **rồi mới** thay $x = x(t)$. Cũng là hàm của $t$, nhưng **khác hoàn toàn** cái trên.
- $\dfrac{dF(x(t),t)}{dt}$ — đạo hàm **toàn phần** theo $t$ dọc đường cong. Đây là đạo hàm của hàm một biến $t \mapsto F(x(t),t)$.

Công thức liên hệ (quy tắc chuỗi đa biến):
$$\frac{dF(x(t),t)}{dt} = \frac{\partial F(x(t),t)}{\partial x}\cdot\frac{dx(t)}{dt} + \frac{\partial F(x(t),t)}{\partial t}.$$

**Trực giác "bị thừa ra ngoài":** file 2 viết rất hay — "$F(x(t),t)$ mặc dù có $x(t)$ nhưng $t$ không nằm trọn hoàn toàn trong $x(t)$ mà bị 'thừa' ra ngoài". Nghĩa là: $t$ xuất hiện **hai lần** trong $F$ — một lần gián tiếp qua $x(t)$, một lần trực tiếp. Đó là lý do có **hai số hạng** trong công thức chuỗi. Nếu chỉ có $F(x(t))$ (không có $t$ trực tiếp), chỉ còn một số hạng: $\dfrac{dF(x(t))}{dt} = \dfrac{\partial F}{\partial x}\dfrac{dx}{dt}$.

### (d) Hàm hợp sâu — $a(v(x(t)))$

Đây là chuỗi ba tầng: $t \mapsto x(t) \mapsto v(x) \mapsto a(v)$. Quy tắc chuỗi:
$$\frac{da(v(x(t)))}{dt} = \frac{da(v)}{dv}\cdot\frac{dv(x)}{dx}\cdot\frac{dx(t)}{dt}.$$

**Cảnh báo của file 2:** "$v(t)$ không phải $v(x(t))$" — tức là $v$ như hàm của $t$ (vận tốc tại thời điểm $t$) và $v$ như hàm của $x$ (vận tốc tại vị trí $x$) là **hai góc nhìn khác nhau của cùng một đại lượng vật lý**. Khi đạo hàm phải cực kỳ cẩn thận đang lấy theo biến nào.

**Hàm hợp KHÔNG PHẢI hàm đa biến** — file 2 in hoa câu này. Hàm hợp là *một biến* (qua nhiều tầng), hàm đa biến là *nhiều biến độc lập*. Nhầm hai cái này là nguồn gốc của vô số lỗi trong PDE.

## A.6. Vì sao $u(x,t)$ trong PDE khác $u(x(t),t)$

Đây là **cầu nối trực tiếp** sang file 1. Trong PDE:
- $u = u(x,t)$ — hàm **hai biến độc lập** $x$ và $t$. $x$ là vị trí quan sát, $t$ là thời điểm quan sát, **chọn độc lập**. Không có $x = x(t)$.
- $u(x(t),t)$ — hàm **một biến** $t$, nhưng có dạng "lai" (c) ở trên — $t$ xuất hiện cả gián tiếp qua $x(t)$ lẫn trực tiếp.

**Đây chính xác là Bẫy số 1 của tài liệu PDE gốc** (sẽ nói ở Phần B). Khi tài liệu viết $\dfrac{\partial u}{\partial t}$, nó giữ $x$ cố định — nghĩa là $x$ và $t$ là hai biến độc lập thật sự (nghĩa (a)). Khi tài liệu viết $\dfrac{d}{dt}u(x(t),t)$ (đạo hàm toàn phần dọc đường cong), nó dùng công thức chuỗi với **hai số hạng** — đúng như (c). Đây là toàn bộ nền tảng của **phương pháp đặc trưng**.

## A.7. Non-standard Analysis — ghi chú của file 2

File 2 có một đoạn rất thú vị về việc tác giả "tự phát minh lại" hyperreal $\mathbb{R}^*$ của Non-standard Analysis (NSA). Tôi giảng ngắn gọn vì nó liên quan đến trực giác $dx$:

- Trong giải tích chuẩn (Standard Analysis), $dx$ **không phải là một số** — nó là ký hiệu hình thức trong $\dfrac{dy}{dx}$ (đạo hàm là giới hạn, không phải thương của hai số vô cùng nhỏ).
- Trong **NSA** (Robinson, 1960s), người ta mở rộng $\mathbb{R}$ thành $\mathbb{R}^*$ có chứa các **số vô cùng nhỏ** (infinitesimal) $\varepsilon > 0$ nhỏ hơn mọi số thực dương. Khi đó $dx$ **là một số thật** trong $\mathbb{R}^*$, và $\dfrac{dy}{dx}$ là thương thật của hai số. Đây là hình thức hóa toán học chặt chẽ cho trực giác của Newton/Leibniz — thứ mà giải tích chuẩn đã "dẹp bỏ" để tránh nghịch lý.
- Tính **phi Archimedes** của $\mathbb{R}^*$: tồn tại $\varepsilon > 0$ sao cho $\varepsilon < 1/n$ với mọi số nguyên dương $n$ — tức là $\varepsilon$ nhỏ hơn mọi $1/n$. Điều này **không thể** xảy ra trong $\mathbb{R}$ (tính Archimedes: mọi số dương đều lớn hơn $1/n$ nào đó). Đây là điều tác giả "tự nêu ra" và shock khi biết nó có tên.
- **Trực giác "pixel":** file 2 so sánh tích phân với các pixel trên màn hình — mỗi pixel là một "nguyên tử" không chia nhỏ được nữa trong biểu diễn. NSA cho phép nói "khoảng cách ngắn nhất $dx$" một cách hình thức, dù rằng ngay cả $dx$ cũng "chia được" thành $dx/2$ (như tác giả than phiền — đúng, vì $\mathbb{R}^*$ vẫn là trường, nên chia được). Điểm mấu chốt: NSA không "giải quyết" nghịch lý vô hạn — nó chỉ làm cho ngôn ngữ $dx$ **đúng đắn về mặt logic**.

**Với mục tiêu đọc PDE:** bạn **không cần** NSA. Giải tích chuẩn (giới hạn, $\varepsilon$-$\delta$) là đủ và là ngôn ngữ của mọi tài liệu PDE hiện đại. Ghi chú NSA của file 2 chỉ để hiểu **tại sao ký hiệu Leibniz lại trực giác đến vậy** — vì nó xuất phát từ một thời mà $dx$ được coi là số thật, và NSA đã "hợp pháp hóa" trực giác đó.

---

# PHẦN B — 16 PHẦN NỀN TẢNG PDE (giảng chi tiết)

Bây giờ sang file 1. Tôi giảng từng phần, nhấn vào **ý tưởng cốt lõi** và **kết nối với Phần A**.

## PHẦN 1 — Hàm nhiều biến độc lập và đạo hàm riêng

### 1.1. Vì sao cần hàm nhiều biến

Trong ODE, bạn quen $y(t)$ — một biến. Trong PDE, đại lượng vật lý (nhiệt độ, độ cao màng, điện thế) phụ thuộc **đồng thời** vào vị trí $x$ và thời gian $t$. Đây là hàm đa biến **thực sự** — nghĩa (a) của Phần A.5 — **không phải** hàm hợp $u(x(t),t)$.

> **Định nghĩa đầy đủ (theo quy ước file 2):** "Gọi $u = u(x,t)$ là hàm số nhận hai biến độc lập $x$ và $t$ làm đầu vào, với $x$ và $t$ **không** phụ thuộc lẫn nhau — $x$ là vị trí ta quan sát, $t$ là thời điểm ta quan sát, chúng được chọn độc lập."

**Bẫy cần tránh ngay:** $u(x,t) \ne u(x(t),t)$. Cái đầu là hàm hai biến độc lập; cái sau là hàm một biến $t$ có dạng "lai" (Phần A.5c). Trong toàn bộ tài liệu PDE, $u(x,t)$ **luôn** là hàm đa biến thực sự.

### 1.2. Đạo hàm riêng — định nghĩa chính xác

$$\frac{\partial u(x_0,t_0)}{\partial x} := \lim_{h\to 0}\frac{u(x_0+h,t_0)-u(x_0,t_0)}{h}.$$

Nghĩa đen: **giữ $t$ cố định bằng $t_0$**, chỉ cho $x$ biến thiên, lấy đạo hàm một biến của $x\mapsto u(x,t_0)$. Tương tự cho $\partial/\partial t$ (giữ $x$ cố định).

**Điểm mấu chốt khác hẳn ODE:** $\dfrac{\partial u(x,t)}{\partial t}$ **không** tính đến việc $x$ "có thể" thay đổi theo $t$ — vì ở đây $x$ và $t$ là hai biến độc lập, **không có** $x = x(t)$. Đây chính là lý do tài liệu gốc nhấn mạnh: "$\partial u/\partial x$ và $\partial u/\partial t$ là hai phép toán khác nhau hoàn toàn".

Với $n$ biến không gian $u(x_1,\ldots,x_n,t)$: đạo hàm riêng theo $x_i$ giữ **tất cả** các biến còn lại ($x_j$, $j\ne i$, và $t$) cố định.

### 1.3. Đạo hàm cấp cao và định lý Schwarz

$\dfrac{\partial^2 u(x,t)}{\partial x\,\partial t}$: lấy $\partial/\partial t$ trước (được $\partial u/\partial t$), rồi lấy $\partial/\partial x$ của hàm mới đó.

> **Định lý Schwarz (Clairaut):** Nếu $u \in C^2$ (hàm và mọi đạo hàm riêng cấp 1, 2 liên tục), thì thứ tự lấy đạo hàm không quan trọng:
> $$\frac{\partial^2 u(x,t)}{\partial x\,\partial t} = \frac{\partial^2 u(x,t)}{\partial t\,\partial x}.$$

Đây là lý do PDE viết $u_{x_ix_j} = u_{x_jx_i}$ mà không chứng minh — nó là định lý giải tích chuẩn, điều kiện duy nhất là $u\in C^2$.

**Đa chỉ số (multi-index):** $\alpha = (\alpha_1,\ldots,\alpha_n)$, $|\alpha| = \sum\alpha_i$, và
$$D^\alpha u = \frac{\partial^{|\alpha|}u}{\partial x_1^{\alpha_1}\cdots\partial x_n^{\alpha_n}}.$$
Đây **thuần túy là ký hiệu gọn** — không có khái niệm mới. Ví dụ $\alpha=(2,1)$, $n=2$ cho $D^\alpha u = \partial^3u/(\partial x_1^2\partial x_2)$, cấp 3.

### 1.4. Quy tắc chuỗi đa biến — cầu nối sang phương pháp đặc trưng

Nếu $u=u(x,t)$ (hai biến độc lập) và xét đường cong $(x(s),t(s))$ tham số hóa bởi $s$, thì hàm hợp $s\mapsto u(x(s),t(s))$ là hàm một biến $s$:
$$\frac{d}{ds}u(x(s),t(s)) = \frac{\partial u}{\partial x}\cdot\frac{dx}{ds} + \frac{\partial u}{\partial t}\cdot\frac{dt}{ds}.$$

**Đây chính xác là công thức dùng xuyên suốt Phần 2 tài liệu PDE (phương pháp đặc trưng).** Khi tài liệu viết "đạo hàm toàn phần của $u$ dọc đường cong", nó dùng công thức này: chọn $dx/ds = a$, $dt/ds = b$ sao cho tổ hợp $a\,u_x + b\,u_t$ (đúng dạng PDE cấp 1) trở thành $du/ds$ — một **ODE** mà bạn đã biết giải.

---

## PHẦN 2 — Gradient và đạo hàm có hướng

### 2.1. Gradient

Cho $u=u(x_1,\ldots,x_n)$ vô hướng (nếu có $t$ thì $t$ **giữ cố định** khi nói gradient — gradient **chỉ theo biến không gian**):
$$\nabla u(x) := \left(\frac{\partial u}{\partial x_1},\ldots,\frac{\partial u}{\partial x_n}\right)\in\mathbb{R}^n.$$

### 2.2. Đạo hàm có hướng — vì sao $\partial u/\partial n$ không phải đạo hàm riêng

Cho vector đơn vị $v$ ($|v|=1$ — **không phải biến độc lập mới**!), đạo hàm có hướng:
$$D_v u(x) := \lim_{h\to 0}\frac{u(x+hv)-u(x)}{h}.$$

> **Định lý:** nếu $u\in C^1$ thì $D_v u(x) = \nabla u(x)\cdot v = \sum_i \dfrac{\partial u}{\partial x_i}v_i$.

**Đây chính xác là nội dung $\partial u/\partial n = \nabla u\cdot n$ trong điều kiện biên Neumann.** Vector pháp tuyến ngoài $n(x)$ tại $x\in\partial\Omega$ là vector đơn vị (thay đổi theo $x$ — trên hình tròn, pháp tuyến tại mỗi điểm chỉ ra ngoài theo bán kính). Vì vậy $\partial u/\partial n$ **không phải** đạo hàm riêng theo biến tên "$n$" — **làm gì có biến độc lập nào tên $n$!** — mà là đạo hàm có hướng, tính bằng tích vô hướng gradient với pháp tuyến tại từng điểm biên.

### 2.3. Ý nghĩa hình học gradient

- $\nabla u(x)$ chỉ hướng $u$ **tăng nhanh nhất**; $|\nabla u(x)|$ là tốc độ tăng theo hướng đó.
- $\nabla u(x)$ **vuông góc** với đường mức $\{y: u(y)=u(x)\}$.
- **Định luật Fourier:** dòng nhiệt $q = -k\nabla u$ — nhiệt chảy **ngược gradient**, tức từ nóng sang lạnh. Dấu trừ mã hóa trực giác vật lý.

---

## PHẦN 3 — Divergence, Laplacian, định lý tích phân

### 3.1. Divergence

Cho trường vector $F(x)=(F_1(x),\ldots,F_n(x))$ (mỗi điểm gán một vector):
$$\text{div}\,F(x) := \nabla\cdot F(x) = \sum_{i=1}^n\frac{\partial F_i(x)}{\partial x_i}.$$

**Ý nghĩa:** đo "mức phân kỳ" (nguồn phát/hút). Nếu $F$ là dòng chất lỏng: $\text{div}\,F>0$ = nguồn, $\text{div}\,F<0$ = hố hút.

### 3.2. Laplacian — định nghĩa chính xác, tránh Bẫy số 1

$$\Delta u(x) := \text{div}(\nabla u(x)) = \sum_{i=1}^n\frac{\partial^2 u(x)}{\partial x_i^2}.$$

$n=1$: $\Delta u = u''$. $n=2$: $\Delta u = u_{xx}+u_{yy}$.

> **Nhấn mạnh Bẫy số 1 bằng ngôn ngữ Phần A:** $\Delta$ tác động **chỉ lên các biến không gian**, giữ $t$ cố định hoàn toàn — nó **không "biết"** đến sự tồn tại của $t$. Vì vậy phương trình nhiệt viết đầy đủ:
> $$\frac{\partial u(x,t)}{\partial t} = \Delta u(x,t) = \sum_i\frac{\partial^2 u(x,t)}{\partial x_i^2}.$$
> Trong 1D: $u_t(x,t) = u_{xx}(x,t)$ — **một đạo hàm cấp 1 theo $t$ bằng một đạo hàm cấp 2 theo $x$**, tuyệt đối **không phải** "đạo hàm cấp 2 bằng đạo hàm cấp 2".

### 3.3. Nguồn gốc vật lý — Laplacian là "độ cong trung bình"

Khai triển Taylor 1D quanh $x$:
$$u(x\pm h,t)\approx u(x,t)\pm h\,u_x + \frac{h^2}{2}u_{xx}.$$
Cộng hai vế:
$$u(x+h,t)+u(x-h,t)-2u(x,t)\approx h^2 u_{xx}(x,t),$$
tức là
$$u_{xx}(x,t)\approx \frac{u(x+h,t)+u(x-h,t)-2u(x,t)}{h^2}.$$

Vế phải = (trung bình hai bên) trừ (giá trị tại $x$), chia tỉ lệ. Vậy $u_{xx}>0$ nghĩa là "giá trị tại $x$ **thấp hơn** trung bình hai lân cận" (lõm) — đây chính là trực giác "độ cong" giải thích vì sao $u_t = u_{xx}$ mô tả khuếch tán nhiệt: chỗ lõm (lạnh) được làm ấm lên, chỗ lồi (nóng) được làm nguội đi.

### 3.4. Định lý Divergence (Gauss–Ostrogradsky)

> **Phát biểu:** $\Omega\subset\mathbb{R}^n$ bị chặn, biên $\partial\Omega$ trơn (từng khúc), $n(x)$ là pháp tuyến ngoài đơn vị, $F$ là trường vector $C^1$ trên $\overline\Omega$. Khi đó:
> $$\int_\Omega\text{div}\,F(x)\,dx = \int_{\partial\Omega}F(x)\cdot n(x)\,dS(x).$$

**Ý nghĩa:** tổng "nguồn sinh ra" bên trong = tổng "chảy ra" qua biên. Đây là **định luật bảo toàn** dạng tích phân.

**Hệ quả — Công thức Green thứ nhất:** áp dụng cho $F = v\nabla u$, dùng $\text{div}(v\nabla u) = v\Delta u + \nabla v\cdot\nabla u$:
$$\int_\Omega v(x)\Delta u(x)\,dx = \int_{\partial\Omega}v(x)\frac{\partial u(x)}{\partial n}\,dS(x) - \int_\Omega\nabla v(x)\cdot\nabla u(x)\,dx.$$

Đây là **"tích phân từng phần nhiều biến"** — dùng khắp Phần 5, 9, 10 tài liệu PDE (nguyên lý Dirichlet, dạng yếu, Lax–Milgram). Nó là bản mở rộng nhiều chiều của $\int_a^b v\,u'' = [vu']_a^b - \int_a^b v'u'$ quen thuộc.

**Trường hợp đặc biệt — chứng minh tính chất giá trị trung bình (mục 5.2 tài liệu gốc):** lấy $v\equiv 1$:
$$\int_\Omega\Delta u(x)\,dx = \int_{\partial\Omega}\frac{\partial u(x)}{\partial n}\,dS(x).$$
Nếu $u$ điều hòa ($\Delta u = 0$) thì vế trái = 0, nên vế phải = 0 — chính xác bước tài liệu gốc dùng.

### 3.5. 1D, 2D — tên cổ điển

"Định lý Green" (2D, tích phân đường ↔ tích phân miền), "định lý Stokes" (3D, tích phân mặt ↔ tích phân đường quanh biên) — đều là biến thể của cùng ý tưởng "tích phân đạo hàm trên miền = tích phân hàm gốc trên biên", tổng quát hóa $\int_a^b f'(x)dx = f(b)-f(a)$. Với PDE, **chỉ cần thành thạo định lý Divergence** là đủ.

---

## PHẦN 4 — Đại số tuyến tính cho phân loại PDE

### 4.1. Dạng toàn phương hai biến

$$Q(\xi,\eta) = A\xi^2 + 2B\xi\eta + C\eta^2,$$
với ma trận liên kết
$$M = \begin{pmatrix}A & B\\ B & C\end{pmatrix},\qquad \det M = AC - B^2.$$

- $\det M > 0$ ($B^2-AC<0$): ellipse → **elliptic**
- $\det M = 0$: parabola → **parabolic**
- $\det M < 0$ ($B^2-AC>0$): hyperbola → **hyperbolic**

### 4.2. Vì sao PDE cấp 2 "giống" conic

PDE tuyến tính cấp 2 tổng quát (hai biến $\xi,\eta$, phần cấp cao nhất):
$$A\,u_{\xi\xi} + 2B\,u_{\xi\eta} + C\,u_{\eta\eta} + (\text{cấp thấp hơn}) = 0.$$

Nếu "thay" $u_{\xi\xi}\to\xi^2$, $u_{\xi\eta}\to\xi\eta$, $u_{\eta\eta}\to\eta^2$ (**phép tương tự đại số để ghi nhớ — không phải phép toán thật**), ta được đúng $Q(\xi,\eta)$ với cùng hệ số. Đây là lý do **thuần túy đại số** (không trùng hợp) khiến phân loại PDE mượn ngôn ngữ conic: dấu $B^2-AC$ quyết định cấu trúc đại số của toán tử cấp cao nhất, và cấu trúc đó quyết định toán tử có "đường đặc trưng thực" hay không.

### 4.3. Ma trận đối xứng, giá trị riêng, elliptic đều nhiều chiều

Với $n$ biến, phần cấp cao nhất: $\sum_{i,j}a_{ij}(x)\partial^2u/\partial x_i\partial x_j$ với $A(x)=(a_{ij})$ **có thể chọn đối xứng** (nhờ Schwarz). Toán tử **elliptic đều** tại $x$ nếu $\exists\theta>0$ sao cho mọi $\xi\in\mathbb{R}^n$:
$$\xi^T A(x)\xi = \sum_{i,j}a_{ij}(x)\xi_i\xi_j \ge \theta|\xi|^2,$$
tức **mọi giá trị riêng của $A(x)$ đều dương**, bị chặn dưới xa 0 đều theo $x$. Đây là tổng quát hóa "$B^2-AC<0$" lên nhiều chiều, xuất hiện ở Phần 10.2 tài liệu PDE. Nhắc lại: ma trận đối xứng thực chéo hóa trực giao được với giá trị riêng thực; "mọi giá trị riêng dương" ⇔ $\xi^TA\xi>0$ với $\xi\ne 0$ ⇔ $A$ **xác định dương**.

---

## PHẦN 5 — Số phức và hàm giải tích

### 5.1–5.2. Định nghĩa và Cauchy–Riemann

$z = x+iy$, $f(z) = u(x,y)+iv(x,y)$ với $u,v$ thực.

> **Khả vi phức:** $f'(z_0) := \lim_{h\to 0,\,h\in\mathbb{C}}\dfrac{f(z_0+h)-f(z_0)}{h}$ tồn tại, **với $h$ tiến về 0 theo mọi hướng** trong mặt phẳng phức (khác đạo hàm thực một biến, nơi $h$ chỉ theo một trục).

> **Định lý:** $f=u+iv$ giải tích tại $(x,y)$ ⇔ $u,v\in C^1$ và thỏa **Cauchy–Riemann**:
> $$\frac{\partial u}{\partial x} = \frac{\partial v}{\partial y},\qquad \frac{\partial u}{\partial y} = -\frac{\partial v}{\partial x}.$$

**Vì sao $u$ điều hòa:** giả sử $u,v\in C^2$ (thực tế $f$ giải tích thì tự động $C^\infty$ — định lý sâu của giải tích phức, ta chỉ dùng kết quả). Đạo hàm phương trình 1 theo $x$, phương trình 2 theo $y$:
$$u_{xx} = v_{yx},\qquad u_{yy} = -v_{xy}.$$
Theo Schwarz $v_{yx}=v_{xy}$, cộng lại:
$$u_{xx}+u_{yy} = v_{yx}-v_{xy} = 0 \Rightarrow \Delta u = 0.$$

Đây chính xác là khẳng định mục 5.1 tài liệu gốc: "$u=\text{Re}(f)$ với $f$ giải tích phức: điều hòa". Tương tự $\Delta v = 0$. Hai hàm $u,v$ liên hệ Cauchy–Riemann gọi là **liên hợp điều hòa** của nhau.

### 5.3. Ví dụ

- $f(z)=z=x+iy\Rightarrow u=x$: điều hòa ($u_{xx}=0=u_{yy}$) ✓
- $f(z)=\log z$ (nhánh chính): $u=\log|z|=\frac12\log(x^2+y^2)$: điều hòa trên $\mathbb{R}^2\setminus\{0\}$ — **nghiệm cơ bản 2D** (mục 5.1 tài liệu gốc)
- $|x|^{2-n}$ trong $\mathbb{R}^n$ ($n\ge 3$): không từ hàm giải tích phức (vì $n>2$ không có cấu trúc phức tự nhiên), nhưng là nghiệm cơ bản tổng quát hóa — kiểm tra trực tiếp bằng đạo hàm riêng là đủ

---

## PHẦN 6 — Chuỗi Fourier

### 6.1. Động cơ: "cơ sở" cho không gian hàm

Trong đại số tuyến tính hữu hạn chiều, cơ sở trực giao $\{e_k\}$ cho phép viết $w=\sum c_k e_k$ với $c_k = w\cdot e_k$ (nếu $e_k$ đơn vị). Chuỗi Fourier làm điều **tương tự** cho không gian hàm (vô hạn chiều): xem $\sin(k\pi x/L)$ như "cơ sở trực giao" của không gian hàm trên $(0,L)$, với tích vô hướng là **tích phân**:
$$\langle f,g\rangle := \int_0^L f(x)g(x)\,dx\qquad\text{(thay cho }\sum_i f_i g_i\text{ hữu hạn chiều)}.$$

### 6.2. Trực giao

"Trực giao" = $\langle f,g\rangle = 0$, hoàn toàn tương tự hai vector vuông góc. Khi tài liệu chứng minh
$$\int_0^L\sin\!\left(\frac{k\pi x}{L}\right)\sin\!\left(\frac{j\pi x}{L}\right)dx = 0\quad(k\ne j),$$
đó chính là phát biểu "hai hàm $\sin$ vuông góc nhau" theo tích vô hướng tích phân.

### 6.3. Khai triển Fourier — công thức hệ số

Giả sử $g(x)=\sum_{k=1}^\infty b_k\sin(k\pi x/L)$ (hội tụ đủ tốt để lấy tích phân từng số hạng — giả thiết kỹ thuật). Lấy tích vô hướng hai vế với $\sin(j\pi x/L)$:
$$\int_0^L g(x)\sin\!\left(\frac{j\pi x}{L}\right)dx = b_j\cdot\frac{L}{2}$$
(mọi $k\ne j$ triệt tiêu do trực giao). Suy ra
$$b_j = \frac{2}{L}\int_0^L g(x)\sin\!\left(\frac{j\pi x}{L}\right)dx.$$
Hoàn toàn tương tự $c_k = \langle w,e_k\rangle/\langle e_k,e_k\rangle$ hữu hạn chiều.

### 6.4. Vì sao phân ly biến số + chồng chất cho nghiệm tổng quát

"Bước 3 — Chồng chất" trong tài liệu gốc dùng **nguyên lý chồng chất** đã học ở ODE tuyến tính (nghiệm tổng quát PT thuần nhất = tổ hợp tuyến tính nghiệm cơ sở). Khác biệt: ODE có "cơ sở" hữu hạn (2 nghiệm độc lập cho cấp 2); PDE sau phân ly có "cơ sở" là **dãy vô hạn** $\{X_k(x)e^{-\lambda_k t}\}_{k=1}^\infty$, và tổ hợp tuyến tính trở thành **chuỗi** vô hạn.

### 6.5. Hội tụ — lưu ý kỹ thuật

Chuỗi Fourier không phải lúc nào cũng hội tụ điểm về đúng $g(x)$: nếu $g$ gián đoạn, chuỗi hội tụ về trung bình cộng hai giới hạn trái/phải (hiện tượng **Gibbs** gây dao động gần điểm gián đoạn). Tuy nhiên chuỗi **luôn** hội tụ **bình phương trung bình** ($\int_0^L|g-\sum_{k=1}^N b_k\sin|^2dx\to 0$) với mọi $g\in L^2(0,L)$ — khái niệm $L^2$ định nghĩa ở Phần 9. PDE thường dùng hội tụ $L^2$, không phải điểm.

---

## PHẦN 7 — Biến đổi Fourier

### 7.1. Từ chuỗi (miền hữu hạn) đến biến đổi (miền vô hạn)

Chuỗi Fourier dùng cho miền **hữu hạn** $(0,L)$ (hay tuần hoàn). Khi miền là toàn $\mathbb{R}^n$ (không biên), tổng rời rạc $\sum_k$ "trở thành" tích phân liên tục $\int d\xi$:
$$\hat g(\xi) := \int_{\mathbb{R}^n}g(x)e^{-i\xi\cdot x}\,dx.$$

Hình dung: thay vì phân tích $g$ theo "nốt nhạc rời rạc" $\sin(k\pi x/L)$ (tần số $k\pi/L$ chỉ nhận $k=1,2,\ldots$), ta phân tích theo **liên tục mọi tần số** $\xi\in\mathbb{R}^n$ — đó là lý do công thức ngược dùng tích phân $\int\hat g(\xi)e^{i\xi\cdot x}d\xi/(2\pi)^n$ thay vì tổng.

### 7.2. Công thức Euler

$e^{i\theta}=\cos\theta+i\sin\theta$. Vậy $e^{i\xi\cdot x}$ chỉ là cách viết gọn **đồng thời** của cả $\cos(\xi\cdot x)$ và $\sin(\xi\cdot x)$ — dùng số phức chỉ để tránh viết tách hai phần.

### 7.3. Tính chất "đạo hàm → nhân" — chứng minh bằng tích phân từng phần

**Đây là tính chất quan trọng nhất, biến PDE thành ODE (theo $\xi$) hoặc đại số.** Giả sử $g$ và đạo hàm triệt tiêu ở vô cực. Theo định nghĩa và tích phân từng phần theo $x_j$:
$$\widehat{\partial_j g}(\xi) = \int\frac{\partial g}{\partial x_j}e^{-i\xi\cdot x}dx = \underbrace{\Big[g\,e^{-i\xi\cdot x}\Big]_{-\infty}^{\infty}}_{=0} - \int g\cdot(-i\xi_j)e^{-i\xi\cdot x}dx = i\xi_j\hat g(\xi).$$

**Vì sao mạnh:** biến "lấy đạo hàm" (giải tích) thành "nhân với $i\xi_j$" (đại số đơn giản). Áp dụng cho $u_t=\Delta u$, lấy Fourier theo $x$ (giữ $t$ nguyên):
$$\widehat{\Delta u}(\xi,t) = \sum_j(i\xi_j)^2\hat u(\xi,t) = -|\xi|^2\hat u(\xi,t),$$
PDE thành **ODE theo $t$** ($\xi$ đóng vai trò "nhãn", **không** lấy đạo hàm theo $\xi$):
$$\frac{\partial\hat u(\xi,t)}{\partial t} = -|\xi|^2\hat u(\xi,t),$$
ODE tuyến tính cấp 1 hệ số hằng (theo $t$, $\xi$ cố định) → nghiệm $\hat u(\xi,t)=\hat u(\xi,0)e^{-|\xi|^2t}$ — đúng bước mục 7.2 tài liệu gốc.

### 7.4. Tích chập

$$(f*g)(x) := \int_{\mathbb{R}^n}f(x-y)g(y)\,dy.$$

**Tính chất:** $\widehat{f*g} = \hat f\cdot\hat g$ (Fourier biến tích chập thành tích thường). Đó là lý do nghiệm phương trình nhiệt viết dạng tích chập $u(\cdot,t)=\Phi(\cdot,t)*g$: lấy Fourier ngược của $\hat u(\xi,t)=\hat g(\xi)e^{-|\xi|^2t}$, nhận ra $e^{-|\xi|^2t}=\hat\Phi(\xi,t)$.

---

## PHẦN 8 — Cơ học Lagrange–Hamilton và biến đổi Legendre

### 8.1. Cơ học Lagrange

Trạng thái hệ cơ học: vị trí $q=q(t)$, vận tốc $\dot q(t)=dq(t)/dt$. Hàm Lagrange $L(q,\dot q)$ (ví dụ $L=\frac12m\dot q^2-V(q)$, động năng trừ thế năng) sinh phương trình Euler–Lagrange:
$$\frac{d}{dt}\frac{\partial L(q(t),\dot q(t))}{\partial\dot q} - \frac{\partial L(q(t),\dot q(t))}{\partial q} = 0.$$

### 8.2. Động lượng và biến đổi Legendre

**Động lượng** $p := \partial L(q,\dot q)/\partial\dot q$ (với $L=\frac12m\dot q^2-V$ thì $p=m\dot q$). **Biến đổi Legendre** chuyển $(q,\dot q)\to(q,p)$ bằng cách định nghĩa **hàm Hamilton**:
$$H(q,p) := p\dot q - L(q,\dot q),\qquad\text{với }\dot q\text{ giải ngược từ }p=\partial L/\partial\dot q.$$

Ví dụ: $H = p\cdot(p/m)-[\frac12m(p/m)^2-V]=p^2/(2m)+V$ — **tổng động + thế năng**, tức năng lượng toàn phần, viết theo $(q,p)$.

### 8.3. Phương trình Hamilton

$$\frac{dq(t)}{dt} = \frac{\partial H(q(t),p(t))}{\partial p},\qquad \frac{dp(t)}{dt} = -\frac{\partial H(q(t),p(t))}{\partial q}.$$

Hệ ODE cấp 1 (bạn đã quen) với cấu trúc đặc biệt: đạo hàm biến này = đạo hàm riêng $H$ theo biến kia (có dấu trừ). Gọi là cấu trúc **symplectic** (chỉ cần biết tên).

### 8.4. Vì sao hệ Charpit "chính là" phương trình Hamilton

Tài liệu xét Hamilton–Jacobi $u_t + H(x,\nabla u)=0$, đặt $F=p_t+H(x,p_x)$ ($p_t=u_t$, $p_x=\nabla u$ đóng vai trò "động lượng" của biến không gian). Hệ Charpit tổng quát cho $F(x,t,u,p,q)=0$:
$$\frac{dx}{ds}=F_p,\quad\frac{dt}{ds}=F_q,\quad\frac{dp}{ds}=-F_x-pF_u,\quad\frac{dq}{ds}=-F_t-qF_u.$$
Khi $F=q+H(x,p)$ ($F_u=0$), rút gọn thành $dx/ds=H_p$, $dp/ds=-H_x$ — **đúng là phương trình Hamilton 8.3**, với $x$ đóng vai trò "vị trí" $q$ và $p=u_x$ đóng vai trò động lượng. Đây là lý do toán học chính xác (không ẩn dụ) đằng sau "đường đặc trưng là quỹ đạo cổ điển".

---

## PHẦN 9 — Tích phân Lebesgue và không gian $L^p$

### 9.1. Vì sao Riemann không đủ

Tích phân Riemann đòi hỏi hàm "không quá gồ ghề". PDE hiện đại (Phần 9–12 tài liệu gốc) cần hàm rất gồ ghề (không liên tục, chỉ xác định "hầu khắp nơi"), và cần không gian hàm **đầy đủ** để áp dụng định lý tồn tại trừu tượng. Riemann không cho không gian đầy đủ; **Lebesgue thì có**.

### 9.2. Ý tưởng Lebesgue

Riemann chia **trục hoành** ($x$) thành khoảng nhỏ, cộng diện tích dải dọc. Lebesgue chia **trục tung** (giá trị $f$) thành khoảng nhỏ, đo "kích thước" (độ đo) của tập $\{x: f(x)\text{ trong khoảng đó}\}$, rồi cộng. Cách này xử lý hàm gồ ghề, và cho phép định nghĩa **"hầu khắp nơi"** (a.e.) — đúng trừ ra tập có **độ đo 0** (tập hữu hạn điểm, tập đếm được điểm luôn có độ đo 0). Đây là nền để nói "$u\in L^p$ xác định hầu khắp nơi" (mục 9.4 tài liệu gốc).

### 9.3. Không gian $L^p$

$$L^p(\Omega) := \left\{f:\Omega\to\mathbb{R}\,\Big|\,\int_\Omega|f(x)|^pdx<\infty\right\},\qquad\|f\|_{L^p} := \left(\int_\Omega|f|^pdx\right)^{1/p}.$$

(Hai hàm bằng nhau a.e. coi là **cùng một phần tử** — quy ước kỹ thuật cần biết.)

$p=2$ đặc biệt: $L^2$ có **tích vô hướng** $\langle f,g\rangle_{L^2}=\int fg$ — chính là tích vô hướng Phần 6, và là lý do $L^2$ là không gian Hilbert (Phần 10).

### 9.4. Tính đầy đủ — lý do thực sự cần Lebesgue

**Dãy Cauchy** trong $(X,\|\cdot\|)$: $\|f_k-f_j\|\to 0$ khi $k,j\to\infty$. **Đầy đủ** (Banach nếu là không gian định chuẩn) nếu mọi dãy Cauchy hội tụ về phần tử **nằm trong chính không gian**.

**Sự thật quan trọng:** $C(\Omega)$ với chuẩn $L^p$ **không đầy đủ** — có dãy hàm liên tục hội tụ (theo chuẩn tích phân) về hàm không liên tục (dãy liên tục xấp xỉ hàm bậc thang). $L^p$ (Lebesgue) chính là **hoàn chỉnh hóa** của $C$ dưới chuẩn $L^p$. Đây đúng tinh thần "hoàn chỉnh hóa $C^k$ dưới chuẩn Sobolev" (mục 9.1 tài liệu gốc) — $W^{k,p}$ là bước hoàn chỉnh hóa tương tự nhưng chuẩn có cả đạo hàm.

---

## PHẦN 10 — Giải tích hàm cơ bản

### 10.1. Không gian định chuẩn và Hilbert

**Không gian định chuẩn** $(X,\|\cdot\|)$: không gian vector với chuẩn thỏa tiên đề quen ($\|x\|=0\Leftrightarrow x=0$; $\|\alpha x\|=|\alpha|\|x\|$; tam giác). Tổng quát hóa $|v|$ trong $\mathbb{R}^n$, chỉ khác $X$ có thể là **không gian hàm** (vô hạn chiều).

**Không gian Hilbert** $H$: định chuẩn mà chuẩn **đến từ tích vô hướng** ($\|x\|=\sqrt{\langle x,x\rangle}$), và đầy đủ. $L^2$, $H^k$ (Sobolev) đều là Hilbert — nhờ có tích vô hướng, bạn nói được "trực giao", "hình chiếu", "góc" giữa các hàm như vector hữu hạn chiều.

### 10.2. Toán tử tuyến tính bị chặn

**Toán tử** $T:X\to Y$ **tuyến tính** nếu $T(\alpha x_1+\beta x_2)=\alpha Tx_1+\beta Tx_2$ (giống ánh xạ tuyến tính hữu hạn chiều, chỉ khác $X,Y$ có thể vô hạn chiều). **Bị chặn** (⇔ liên tục với toán tử tuyến tính) nếu $\exists C: \|Tx\|_Y\le C\|x\|_X$ mọi $x$.

**Toán tử vi phân** như $\Delta$, $\nabla$ **không bị chặn** trên hầu hết không gian tự nhiên (đạo hàm hàm chuẩn nhỏ không đảm bảo kết quả chuẩn nhỏ) — đây là lý do kỹ thuật thực sự tại sao phải cẩn trọng, và là động cơ cho toàn bộ máy móc Sobolev: chọn đúng không gian để toán tử vi phân "cư xử tốt".

### 10.3. Không gian đối ngẫu $H^*$

$X^*$ = tập tất cả **phiếm hàm tuyến tính liên tục** $\ell:X\to\mathbb{R}$ (toán tử tuyến tính bị chặn nhận giá trị **vô hướng**). Khi tài liệu viết "$f\in H^*$" trong Lax–Milgram (mục 10.2), nghĩa là: $f$ không nhất thiết là hàm số cổ điển, mà là **phiếm hàm tuyến tính liên tục** trên $H$ — khái niệm **tổng quát hơn** hàm số, và chính là nơi lý thuyết phân bố (Phần 8 tài liệu gốc) giao với đối ngẫu: **phân bố chính là một phiếm hàm tuyến tính** (liên tục theo nghĩa thích hợp) trên không gian hàm thử $C_c^\infty$.

---

## PHẦN 11 — Riesz và Lax–Milgram

### 11.1. Định lý biểu diễn Riesz

> Cho $H$ Hilbert và $\ell\in H^*$. Khi đó tồn tại **duy nhất** $y\in H$ sao cho
> $$\ell(x) = \langle x,y\rangle\quad\forall x\in H.$$

**Ý nghĩa:** mọi phiếm hàm tuyến tính liên tục trên Hilbert đều "là" tích vô hướng với một vector cố định — giống hệt trong $\mathbb{R}^n$: mọi ánh xạ tuyến tính $\ell:\mathbb{R}^n\to\mathbb{R}$ đều viết $\ell(x)=x\cdot y$ cho $y$ nào đó (ma trận $1\times n$ chính là tích vô hướng với hàng của nó). Riesz tổng quát hóa sự thật đại số tuyến tính quen này lên vô hạn chiều.

### 11.2. Lax–Milgram — tổng quát Riesz cho dạng song tuyến tính không đối xứng

**Dạng song tuyến tính** $B:H\times H\to\mathbb{R}$: tuyến tính theo từng biến (tương tự "dạng toàn phương" Phần 4, nhưng vô hạn chiều và không nhất thiết đối xứng). Hai điều kiện:

- **Bị chặn:** $|B[u,v]|\le C\|u\|\|v\|$
- **Cưỡng bức** (coercive): $B[u,u]\ge\gamma\|u\|^2$ với $\gamma>0$ — tổng quát hóa "ma trận xác định dương" Phần 4.3 ($\xi^TA\xi\ge\theta|\xi|^2$) lên vô hạn chiều, và chính là lý do tài liệu gọi điều kiện "$\int|\nabla u|^2\ge\gamma\int|u|^2$" (**bất đẳng thức Poincaré**) là "cưỡng bức".

> **Định lý Lax–Milgram:** Với $B$ bị chặn và cưỡng bức, mọi $\ell\in H^*$ đều có **duy nhất** $u\in H$ sao cho $B[u,v]=\ell(v)$ với mọi $v\in H$, và $\|u\|\le\|\ell\|/\gamma$.

**Vì sao là công cụ trung tâm Phần 10 tài liệu gốc:** bài toán "giải yếu" $-\Delta u=f$ (mục 10.1) chính xác có dạng $B[u,\varphi]=\ell(\varphi)$ với $B[u,v]=\int\nabla u\cdot\nabla v$, $\ell(v)=\int fv$. Lax–Milgram biến "giải PDE" thành "kiểm tra hai điều kiện đại số (bị chặn + cưỡng bức)" — chiến lược khác hẳn "tìm công thức nghiệm tường minh" quen ở ODE, nhưng cho **tồn tại–duy nhất** chắc chắn ngay cả khi không có công thức.

---

## PHẦN 12 — Phép tính biến phân

### 12.1. Phiếm hàm

**Phiếm hàm** = "hàm nhận hàm số làm đầu vào, trả về số thực". Ví dụ phiếm hàm năng lượng Dirichlet (mục 5.5 tài liệu gốc):
$$J[w] := \frac12\int_\Omega|\nabla w(x)|^2dx$$
nhận hàm $w$ làm đầu vào, trả về **một số**. Đây là khái niệm mới so với "hàm nhận số trả số".

### 12.2. Cực trị hóa phiếm hàm và phương trình Euler–Lagrange

**Bài toán:** tìm $u$ (trong lớp hàm chấp nhận được, ví dụ thỏa điều kiện biên) cực tiểu hóa $J[w]$.

**Ý tưởng chứng minh (biến phân đầu tiên):** giả sử $u$ là cực tiểu. Với **bất kỳ** hàm nhiễu $\varphi$ ($\varphi=0$ trên biên để $u+\varepsilon\varphi$ vẫn thỏa điều kiện biên như $u$) và $\varepsilon$ nhỏ, xét hàm một biến $\varepsilon\mapsto J[u+\varepsilon\varphi]$. Vì $u$ là cực tiểu, hàm một biến này đạt **cực tiểu tại $\varepsilon=0$** — bài toán cực trị hàm một biến quen thuộc: điều kiện cần là đạo hàm bằng 0:
$$\frac{d}{d\varepsilon}\bigg|_{\varepsilon=0}J[u+\varepsilon\varphi]=0\quad\forall\varphi.$$

Tính cho $J[w]=\frac12\int|\nabla w|^2$:
$$\frac{d}{d\varepsilon}\bigg|_{\varepsilon=0}\frac12\int|\nabla u+\varepsilon\nabla\varphi|^2 = \int\nabla u\cdot\nabla\varphi\,dx.$$
(Dùng $|\nabla u+\varepsilon\nabla\varphi|^2 = |\nabla u|^2+2\varepsilon\nabla u\cdot\nabla\varphi+\varepsilon^2|\nabla\varphi|^2$, lấy đạo hàm theo $\varepsilon$ tại $\varepsilon=0$ — chỉ là đạo hàm đa thức bậc 2 theo $\varepsilon$, hoàn toàn sơ cấp.)

Áp dụng Green (Phần 3.4) với $\varphi=0$ trên biên, số hạng biên triệt tiêu:
$$\int\nabla u\cdot\nabla\varphi = -\int(\Delta u)\varphi.$$
Điều kiện cực tiểu: $\int(\Delta u)\varphi=0$ với **mọi** $\varphi$ thỏa điều kiện biên 0. **Bổ đề biến phân cơ bản** (du Bois-Reymond: nếu $\int f\varphi=0$ với mọi $\varphi$ "đủ nhiều" thì $f\equiv 0$) suy ra $\Delta u\equiv 0$ trong $\Omega$.

Đây chính xác là chứng minh mục 5.5 tài liệu gốc, và là ví dụ đơn giản nhất của **phương trình Euler–Lagrange** tổng quát — phương trình mọi cực trị phiếm hàm tích phân phải thỏa, hoàn toàn tương tự "điểm cực trị hàm một biến có đạo hàm bằng 0".

---

## PHẦN 13 — Xác suất và chuyển động Brown

### 13.1. Biến ngẫu nhiên và kỳ vọng

**Biến ngẫu nhiên** $X$: đại lượng giá trị không xác định trước, chỉ biết theo phân phối. **Kỳ vọng** $\mathbb{E}[X]$ = trung bình có trọng số xác suất — nếu $X$ có mật độ $p(x)$ (không âm, $\int p=1$) thì $\mathbb{E}[g(X)]=\int g(x)p(x)dx$.

### 13.2. Phân phối Gauss

$X$ Gauss trung bình 0, phương sai $\sigma^2$ có mật độ:
$$p(x)=\frac{1}{\sqrt{2\pi\sigma^2}}\exp\left(-\frac{x^2}{2\sigma^2}\right).$$

**So với nhân nhiệt** $\Phi(x,t)=(4\pi t)^{-1/2}e^{-x^2/(4t)}$ (1D, mục 4.1 tài liệu gốc): đúng là mật độ Gauss với phương sai $\sigma^2=2t$. **Không trùng hợp** — đây là nội dung chính xác mục 4.5 tài liệu gốc.

### 13.3. Chuyển động Brown

$B(t)$ (1D, chuẩn): quá trình ngẫu nhiên $t\ge 0$ với $B(0)=0$, gia số độc lập, $B(t)-B(s)$ ($t>s$) Gauss trung bình 0, phương sai $t-s$. Mô phỏng chuyển động ngẫu nhiên của hạt phấn hoa trong nước (Einstein 1905) — vô số bước nhảy ngẫu nhiên cực nhỏ, độc lập.

**Liên hệ nhân nhiệt:** mật độ xác suất của $B(t)$ tại thời điểm $t$ chính là $\Phi(x,t)$ (hệ số 4 trong $4\pi t$ đến từ chuẩn hóa hệ số khuếch tán = 1; tổng quát, hệ số khuếch tán $\alpha$ tương ứng phương sai $2\alpha t$).

### 13.4. Feynman–Kac

$$u(x,t) = \mathbb{E}[g(x+B(t))]$$
đọc: "nhiệt độ tại $(x,t)$ = kỳ vọng giá trị ban đầu $g$ tại vị trí ngẫu nhiên $x+B(t)$ (xuất phát $x$, đi ngẫu nhiên Brown trong thời gian $t$)". Vì $B(t)$ có mật độ $\Phi(\cdot,t)$, công thức tương đương chính xác với tích chập $u(\cdot,t)=\Phi(\cdot,t)*g$, chỉ viết lại bằng ngôn ngữ xác suất. **Không cần chứng minh định lý Feynman–Kac tổng quát** — chỉ cần hiểu nó nói gì và tại sao mật độ Gauss khớp nhân nhiệt.

---

## PHẦN 14 — Bessel và Legendre

### 14.1. Vì sao xuất hiện "phương trình mới" khi đổi tọa độ

Phân ly biến số Laplace trên **hình chữ nhật**: ODE cho $X(x)$, $Y(y)$ đều **hệ số hằng** (nghiệm $\sin,\cos,\exp$). Nhưng đổi sang **tọa độ cực** $(r,\theta)$ (tự nhiên cho hình tròn), Laplacian có công thức khác (mục 6.4 tài liệu gốc):
$$\Delta u = \frac{\partial^2 u}{\partial r^2}+\frac{1}{r}\frac{\partial u}{\partial r}+\frac{1}{r^2}\frac{\partial^2 u}{\partial\theta^2}.$$
Hệ số $1/r$, $1/r^2$ (**không hằng**, phụ thuộc $r$) → ODE cho $R(r)$ sau phân ly **không còn hệ số hằng** — lý do xuất hiện họ ODE "mới" không giải bằng $\sin,\cos,\exp$ sơ cấp.

### 14.2. Phương trình Bessel

$$r^2R''(r)+rR'(r)+(k^2r^2-m^2)R(r)=0$$
là ODE tuyến tính cấp 2 **hệ số biến thiên**. Đã biết từ ODE: hệ số biến thiên không có công thức nghiệm sơ cấp tổng quát; phải định nghĩa nghiệm bằng **chuỗi lũy thừa** (Frobenius) hoặc **đặt tên**. Nghiệm đặt tên **hàm Bessel loại một** $J_m(kr)$ — về bản chất là "tên gọi" cho nghiệm của một ODE cụ thể, tương tự cách gọi $e^x,\sin x$ là "tên" cho nghiệm của $y'=y$, $y''=-y$ (chỉ khác $J_m$ phức tạp hơn, định nghĩa qua chuỗi vô hạn — nhưng triết lý giống hệt: **đặt tên nghiệm ODE quan trọng, lập bảng tính chất, dùng như hàm đã biết**).

### 14.3. Phương trình Legendre

Phân ly Laplace trong tọa độ **cầu** (3D), phần góc "vĩ độ":
$$(1-x^2)y''(x)-2xy'(x)+\ell(\ell+1)y(x)=0,$$
nghiệm là **đa thức Legendre** $P_\ell(x)$ ($\ell$ nguyên không âm → đa thức hữu hạn bậc $\ell$ — dễ chịu hơn Bessel). Chỉ cần biết: họ hàm đặc biệt khác, xuất hiện cùng lý do (đổi tọa độ phù hợp hình học miền → ODE hệ số biến thiên mới), không cần thuộc công thức chi tiết để đọc hiểu PDE tổng quan.

---

## PHẦN 15 — Tô pô cơ bản trên $\mathbb{R}^n$

- **Tập mở** $\Omega$: mỗi $x\in\Omega$ có hình cầu nhỏ quanh $x$ nằm hoàn toàn trong $\Omega$ (không có "biên cứng" bên trong).
- **Biên** $\partial\Omega$: điểm mà mọi hình cầu quanh nó chứa cả điểm thuộc lẫn không thuộc $\Omega$.
- **Bao đóng** $\overline\Omega := \Omega\cup\partial\Omega$.
- **Bị chặn**: nằm trong hình cầu bán kính hữu hạn.
- **Compact** (trong $\mathbb{R}^n$): đóng + bị chặn. Tính chất quan trọng nhất: **hàm liên tục trên compact đạt max/min** (Weierstrass — đã dùng ngầm nhiều lần trong giải tích một biến với $[a,b]$) — lý do kỹ thuật thực sự đằng sau nguyên lý cực đại (Phần 4.3, 5.2 tài liệu gốc): cần đảm bảo "điểm đạt cực đại" **tồn tại** trước khi phân tích tính chất.
- **Liên thông**: không tách được thành hai tập mở rời nhau không rỗng. Dùng trong Liouville/nguyên lý cực đại mạnh (mục 5.2: "nếu $u$ điều hòa, **liên thông**, đạt cực đại...").
- **Biên parabolic** $\Gamma_T = (\overline\Omega\times\{0\})\cup(\partial\Omega\times[0,T])$ (mục 4.3): **không phải** khái niệm tô pô chuẩn, mà là **định nghĩa riêng của PDE parabolic** — "biên" thông thường của hình trụ $\overline\Omega\times[0,T]$ bao gồm cả "nắp trên" $\overline\Omega\times\{T\}$, nhưng biên parabolic **cố ý loại bỏ nắp trên** (vì phương trình nhiệt "chảy xuôi thời gian" — dữ liệu tại $t=T$ là **kết quả**, không phải **đầu vào**, nên không thuộc "biên" cần áp điều kiện).

---

## PHẦN 16 — Bảng tra cứu

Tôi tóm lại thành bảng "thuật ngữ → nơi giảng" để bạn tra nhanh:

| Thuật ngữ | Nơi giảng |
|---|---|
| Đa chỉ số $\alpha$, $D^\alpha u$ | Phần 1.3 — ký hiệu gọn đạo hàm riêng cấp cao |
| $\nabla u$, $\Delta u$ | Phần 2.1, 3.2 — chỉ theo biến không gian |
| $\partial u/\partial n = \nabla u\cdot n$ | Phần 2.2 — đạo hàm có hướng theo pháp tuyến |
| $B^2-AC$ phân loại | Phần 4.1–4.2 — dấu định thức dạng toàn phương |
| Elliptic đều, $\xi^TA\xi\ge\theta|\xi|^2$ | Phần 4.3 — ma trận đối xứng xác định dương |
| Hàm điều hòa, $u=\text{Re}(f)$ | Phần 5 — Cauchy–Riemann ⇒ $\Delta u=0$ |
| Trực giao hàm, Fourier | Phần 6 — tích vô hướng $L^2$ |
| $\hat g(\xi)$, đạo hàm → nhân $i\xi_j$ | Phần 7 — Fourier, tích phân từng phần |
| Charpit, Hamilton–Jacobi | Phần 8 — cơ học Hamilton, Legendre |
| $L^p$, hầu khắp nơi | Phần 9 — Lebesgue, hoàn chỉnh hóa |
| Hilbert, đối ngẫu $H^*$ | Phần 10 — giải tích hàm |
| Riesz, Lax–Milgram | Phần 11 — tổng quát "tuyến tính = tích vô hướng" |
| Dirichlet, Euler–Lagrange | Phần 12 — cực trị phiếm hàm |
| Feynman–Kac, Brown | Phần 13 — nhân nhiệt = mật độ Gauss |
| Bessel, Legendre | Phần 14 — nghiệm ODE hệ số biến thiên |
| Biên parabolic, compact, liên thông | Phần 15 — tô pô nền |
| Phân bố, hàm thử $C_c^\infty$, đạo hàm yếu | Đã có trong tài liệu PDE gốc (Phần 8); cần Phần 10 ở đây (đối ngẫu) để hiểu "phân bố = phiếm hàm tuyến tính liên tục" |

---

# TỔNG KẾT — SỢI CHỈ ĐỎ XUYÊN SUỐT

Nếu phải tóm toàn bộ hai file trong **một câu**, thì là:

> **Mọi đại lượng biến thiên đều là hàm của biến độc lập; mọi ký hiệu phải nói rõ hàm nào, biến nào; mọi công thức PDE đều là sự lặp lại của bốn ý tưởng — đạo hàm riêng (Phần 1–2), định lý tích phân (Phần 3), đại số tuyến tính (Phần 4–5, 10–11), và phân tích Fourier/biến phân (Phần 6–8, 12) — cộng với ba "phụ lục" xác suất (13), hàm đặc biệt (14), tô pô (15).**

Và **quy ước ký hiệu của file 2** là "ngữ pháp" để đọc đúng tất cả: không tham số, chỉ hàm; Leibniz; vế này biến thiên thì vế kia không hằng; phân biệt tuyệt đối hàm đa biến / hàm hợp / hàm "lai" $F(x(t),t)$ — vì toàn bộ Bẫy số 1 của tài liệu PDE (Laplacian không "biết" $t$, $\partial_t$ khác $d/dt$, $u(x,t)\ne u(x(t),t)$) đều là hệ quả trực tiếp của việc nắm vững ngữ pháp đó.

Bạn đã có đủ 100% nền tảng. Khi đọc tài liệu PDE gốc, mỗi khi khựng lại ở một thuật ngữ, tra bảng Phần 16 → nhảy về phần tương ứng ở trên → đọc lại định nghĩa + trực giác + kết nối. Đó là cách dùng file nền tảng đúng mục đích.
