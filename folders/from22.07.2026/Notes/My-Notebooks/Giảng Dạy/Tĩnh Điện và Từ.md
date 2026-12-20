https://chat.deepseek.com/share/x6xrur7hf8zrrpd7un

# Giảng đầy đủ về "BỘ GỐC TỐI THIỂU" — Từ 5 phương trình Maxwell đến toàn bộ thư viện điện–từ

Trước khi vào nội dung, tôi xin **chốt lại quy ước ký hiệu** mà bạn yêu cầu, vì nó sẽ xuyên suốt toàn bộ bài giảng này.

---

## PHẦN MỞ ĐẦU: QUY ƯỚC KÝ HIỆU & TẠI SAO PHẢI NGHIÊM NGẶT

### 1. Hàm số — chỉ có biến độc lập và hàm

Ta viết:

> Gọi $y = y(t)$ là hàm số mô tả sự biến thiên của $y$ theo biến độc lập $t$.

Trong vật lý, **$t$ là biến độc lập gần như phổ quát**. Mọi đại lượng vật lý mà ta quan tâm đều có thể là hàm của $t$: $q(t)$, $v(t)$, $x(t)$, $I(t)$, $U(t)$, $\Phi(t)$...

**Không dùng tham số.** Thay vì viết $f(x; a)$ với $a$ là tham số, ta viết $f(x, a)$ và coi $x, a$ đều là biến độc lập của hàm đa biến $f$ — trừ khi ta cố định $a$ thì $a$ chỉ là **giá trị** được gán.

### 2. Đạo hàm — chỉ dùng Leibniz

- **Sai:** $dy/dt$ (thiếu biến độc lập)
- **Đúng:** $dy(t)/dt$
- **Sai:** $y' = f(y)$ (ký hiệu prime mơ hồ, và $f(y)$ nhìn như đạo hàm theo $y$)
- **Đúng:** $dy(t)/dt = f(y(t))$

Đây không phải "làm màu". Ký hiệu Leibniz $dy(t)/dt$ **tự nhắc** rằng đạo hàm là theo $t$, còn $f(y(t))$ **tự nhắc** rằng $f$ là hàm của $y$, mà $y$ lại là hàm của $t$. Chuỗi phụ thuộc hiển thị ngay trên giấy.

### 3. Hàm hợp vs hàm đa biến — phân biệt sống còn

| Biểu diễn | Loại | Đạo hàm |
|---|---|---|
| $F(x(t), t)$ | Hàm **đa biến** $(x, t)$ khi nhìn theo $(x,t)$; nhưng khi thay $x(t)$ vào, trở thành hàm **một biến $t$** | Toàn phần: $\dfrac{dF}{dt} = \dfrac{\partial F}{\partial x}\dfrac{dx(t)}{dt} + \dfrac{\partial F}{\partial t}$ |
| $a(v(x(t)))$ | **Hàm hợp** thuần túy — một biến $t$ duy nhất | $\dfrac{da}{dt} = \dfrac{da}{dv}\dfrac{dv}{dx}\dfrac{dx(t)}{dt}$ |
| $F(x_1, x_2, \dots, x_n)$ | Hàm **đa biến thực sự** — các biến độc lập | $\partial F/\partial x_i$ |

**Điểm mấu chốt:** $F(x(t), t)$ **không phải** $F(x(t))$. Trong $F(x(t),t)$, $t$ có mặt **hai lần**: một lần "ẩn" trong $x(t)$, một lần "lộ" ra ngoài. Vì thế $\partial F/\partial t$ (giữ $x$ cố định) **khác** $dF/dt$ (cho $x$ chạy theo $t$).

### 4. Về Non-standard Analysis (NSA) — chỗ này quan trọng cho trực giác

Bạn kể chuyện tự phát minh lại $\mathbb{R}^*$ — điều đó rất đáng nói. Trong NSA:

- $dx$ là **infinitesimal** thực sự: $dx > 0$, $dx < \varepsilon$ với mọi $\varepsilon \in \mathbb{R}_{>0}$.
- Giữa $x$ và $x + dx$ **không có số thực nào**. Nhưng vẫn có $x + dx/2$ — vì $dx/2$ cũng là infinitesimal (không phải số thực), nên "ngắn nhất" không tồn tại theo nghĩa thực.
- Đạo hàm: $\dfrac{df(t)}{dt} = \text{standard part}\left(\dfrac{f(t+dt) - f(t)}{dt}\right)$.
- Tích phân: $\int_a^b f(t)\,dt = \text{standard part}\left(\sum_{k} f(t_k)\,\Delta t\right)$ với $\Delta t$ infinitesimal.

**Tại sao dùng NSA ở đây?** Vì vật lý dùng $\oiint, \oint, \int dV$ như thể chúng là **tổng rời rạc qua vô số phần tử infinitesimal** — đó chính là tinh thần NSA. Khi tôi viết $\oint \mathbf{E}\cdot d\mathbf{S}$, tôi thực sự hình dung: chia mặt $S$ thành vô số mảnh $dS$ (infinitesimal), mỗi mảnh có $\mathbf{E}$ gần như hằng, cộng lại.

**Cảnh báo về divergence:** Trực giác của bạn ngày xưa là đúng — $\nabla\cdot\mathbf{F}(x_0,y_0)$ không phải "xét tại một điểm thuần túy không có $\mathbf{F}$". Thực ra $\mathbf{F}(x_0, y_0)$ là giá trị của trường **tại** điểm đó, và divergence là giới hạn (theo NSA: standard part) của thông lượng qua một hộp infinitesimal quanh điểm đó. Cái "cấn cấn" của bạn chính là dấu hiệu bạn nhận ra **điểm không phải là ô vuông hữu hạn** — và NSA xử lý điều đó đúng đắn.

Với tinh thần đó, toàn bộ bài giảng này sẽ dùng:

- Ký hiệu Leibniz xuyên suốt: $dy(t)/dt$, $\partial F/\partial x$.
- $t$ là biến độc lập, mọi đại lượng là hàm của $t$ (hoặc hàm đa biến có $t$ là một biến).
- $dS, dl, dV, dt$ là infinitesimal theo nghĩa NSA.

---

# TẦNG 0 — NĂM PHƯƠNG TRÌNH LÀ TOÀN BỘ VẬT LÝ

## 0.1. Phát biểu

Ta có năm phương trình, viết dưới dạng **tích phân** (đây là dạng tiên đề, không suy ra từ đâu):

$$
\begin{aligned}
(1)\quad &\oiint_S \mathbf{E}(t)\cdot d\mathbf{S} = \frac{Q_{\text{trong}}(t)}{\varepsilon_0} && \text{[Gauss]}\\[4pt]
(2)\quad &\oiint_S \mathbf{B}(t)\cdot d\mathbf{S} = 0 && \text{[không có từ tích]}\\[4pt]
(3)\quad &\oint_C \mathbf{E}(t)\cdot d\mathbf{l} = -\frac{d\Phi_B(t)}{dt} && \text{[Faraday]}\\[4pt]
(4)\quad &\oint_C \mathbf{B}(t)\cdot d\mathbf{l} = \mu_0 I_{\text{trong}}(t) + \mu_0\varepsilon_0\frac{d\Phi_E(t)}{dt} && \text{[Ampère–Maxwell]}\\[4pt]
(5)\quad &\mathbf{F}(t) = q(t)\bigl(\mathbf{E}(t) + \mathbf{v}(t)\times\mathbf{B}(t)\bigr) && \text{[Lorentz]}
\end{aligned}
$$

Trong đó:
- $S$ là mặt kín tùy ý, $C = \partial S$ là biên của mặt tựa $S$ (đường cong kín).
- $\Phi_B(t) = \iint_S \mathbf{B}(t)\cdot d\mathbf{S}$ là từ thông qua $S$ (chọn một mặt $S$ tựa lên $C$).
- $\Phi_E(t) = \iint_S \mathbf{E}(t)\cdot d\mathbf{S}$ tương tự.
- $Q_{\text{trong}}(t) = \iiint_V \rho(t)\,dV$ là điện tích trong thể tích $V$ bao bởi $S$.
- $I_{\text{trong}}(t) = \iint_S \mathbf{J}(t)\cdot d\mathbf{S}$ là dòng qua $S$.

**Nhấn mạnh về ký hiệu:** Tôi viết $\mathbf{E}(t)$ nghĩa là $\mathbf{E}(x,y,z,t)$ — hàm đa biến của $(x,y,z,t)$, nhưng khi tích phân trên $S$ thì $S$ cố định trong không gian, nên biến duy nhất còn lại là $t$. Tương tự $\mathbf{v}(t)$ là vận tốc của hạt tại thời điểm $t$ — hàm một biến.

## 0.2. Vì sao đây là "toàn bộ vật lý"?

Bởi vì **mọi công thức điện–từ cụ thể khác** đều là một trong hai thứ:

1. **Dạng vi phân** của (1)–(4) — suy ra bằng định lý divergence / Stokes (toán học thuần túy):
   $$
   \begin{aligned}
   \nabla\cdot\mathbf{E}(x,y,z,t) &= \frac{\rho(x,y,z,t)}{\varepsilon_0} && \text{từ (1)}\\
   \nabla\cdot\mathbf{B}(x,y,z,t) &= 0 && \text{từ (2)}\\
   \nabla\times\mathbf{E}(x,y,z,t) &= -\frac{\partial \mathbf{B}(x,y,z,t)}{\partial t} && \text{từ (3)}\\
   \nabla\times\mathbf{B}(x,y,z,t) &= \mu_0\mathbf{J}(x,y,z,t) + \mu_0\varepsilon_0\frac{\partial \mathbf{E}(x,y,z,t)}{\partial t} && \text{từ (4)}
   \end{aligned}
   $$
   **Lưu ý ký hiệu:** $\partial\mathbf{B}/\partial t$ là đạo hàm **riêng** — vì $\mathbf{B} = \mathbf{B}(x,y,z,t)$ là hàm đa biến, ta giữ $x,y,z$ cố định và chỉ cho $t$ chạy. Đây là chỗ bạn cần phân biệt với $d\mathbf{B}(t)/dt$ — đạo hàm toàn phần theo $t$ khi $\mathbf{B}$ được đánh giá **dọc theo một quỹ đạo chuyển động**.

2. **Nghiệm** của (1)–(4) cho một **hình học cụ thể** — đây chính là các "máy suy luận" ở Tầng 1.

## 0.3. Coulomb và Biot–Savart: KHÔNG phải tiên đề riêng

Đây là điểm gây sốc cho người mới — nhưng hoàn toàn đúng.

### Coulomb từ (1) + đối xứng

Xét một điện tích điểm $q$ đặt tại gốc tọa độ. Phân bố nguồn bất biến dưới mọi phép quay quanh gốc → $\mathbf{E}(x,y,z,t)$ cũng phải bất biến dưới mọi phép quay quanh gốc. Hệ quả:

- $\mathbf{E}$ chỉ có thể hướng **xuyên tâm**: $\mathbf{E}(\mathbf{r},t) = E(r,t)\,\hat{\mathbf{r}}$.
- Độ lớn $E(r,t)$ chỉ phụ thuộc $r = |\mathbf{r}|$.

Chọn $S$ là mặt cầu bán kính $r$ tâm gốc. Trên $S$, $\mathbf{E}$ vuông góc với $d\mathbf{S}$ và có độ lớn hằng $E(r,t)$. Do đó:

$$
\oiint_S \mathbf{E}(t)\cdot d\mathbf{S} = E(r,t)\cdot 4\pi r^2.
$$

Vế phải của (1): $Q_{\text{trong}} = q$. Vậy:

$$
E(r,t)\cdot 4\pi r^2 = \frac{q}{\varepsilon_0} \;\Longrightarrow\; E(r,t) = \frac{1}{4\pi\varepsilon_0}\frac{q}{r^2}.
$$

Và vectơ:

$$
\mathbf{E}(\mathbf{r},t) = \frac{1}{4\pi\varepsilon_0}\frac{q}{r^2}\,\hat{\mathbf{r}} = k\frac{q}{r^2}\,\hat{\mathbf{r}}, \qquad k \equiv \frac{1}{4\pi\varepsilon_0}.
$$

**Bạn không cần nhớ $E = kq/r^2$.** Bạn chỉ cần nhớ (1) + đối xứng cầu. Ba bước: (a) nguồn cầu → trường xuyên tâm; (b) Gauss trên mặt cầu → $4\pi r^2 E = q/\varepsilon_0$; (c) giải ra $E$.

### Biot–Savart từ (4) + chồng chất

Đây là ca khó hơn một chút, vì dòng điện là **đoạn thẳng** (không đối xứng cầu). Ta dùng **chồng chất** (Tầng 1.2): chia dòng thành các phần tử $I\,d\mathbf{l}$, mỗi phần tử đóng góp $d\mathbf{B}$.

Từ (4) trong trường hợp tĩnh (bỏ $\partial\mathbf{E}/\partial t$), vi phân hóa cho một phần tử dòng tại gốc:

$$
d\mathbf{B}(\mathbf{r},t) = \frac{\mu_0}{4\pi}\,\frac{I(t)\,d\mathbf{l}\times \hat{\mathbf{r}}}{r^2}.
$$

Đây chính là **định luật Biot–Savart**. Nó **không phải tiên đề** — nó là nghiệm của (4) cho một phần tử dòng, suy ra bằng cách giải phương trình $\nabla\times\mathbf{B} = \mu_0\mathbf{J}$ với $\mathbf{J}$ là delta Dirac tại gốc theo hướng $d\mathbf{l}$.

**Cách nhớ:** Bạn không nhớ $\mu_0/4\pi$ như một con số ma thuật. Bạn nhớ: (4) có $\mu_0$ ở vế phải; nghiệm của $\nabla\times\mathbf{B} = \mu_0\mathbf{J}$ trong 3D có hệ số $1/(4\pi)$ (đây là hệ số hình học của hàm Green trong 3D — cùng hệ số $4\pi$ xuất hiện trong Coulomb, vì cả hai đều là nghiệm của toán tử Laplace 3D). Vậy $d\mathbf{B} = (\mu_0/4\pi)\,I\,d\mathbf{l}\times\hat{\mathbf{r}}/r^2$ tự hiện ra.

## 0.4. Phương trình (5) — Lorentz — sinh ra mọi "lực"

(5) nói: lực lên điện tích $q$ là $q\mathbf{E} + q\mathbf{v}\times\mathbf{B}$. Hai số hạng:

- **$q\mathbf{E}$:** điện tích đứng yên ($\mathbf{v} = 0$) → chỉ còn $q\mathbf{E}$ → lực Coulomb. Vậy **Coulomb force là trường hợp riêng của Lorentz**.
- **$q\mathbf{v}\times\mathbf{B}$:** điện tích chuyển động trong từ trường → lực từ. Từ đây suy ra:
  - Lực lên dây dẫn có dòng $I$: $\mathbf{F} = I\mathbf{l}\times\mathbf{B}$ (cộng $q\mathbf{v}\times\mathbf{B}$ trên mọi hạt tải).
  - Hiệu ứng Hall: hạt tải bị đẩy ngang → tích điện ngang → điện trường Hall cân bằng.
  - Chuyển động quỹ đạo tròn trong B đều: $qvB = mv^2/R$ → $R = mv/(qB)$.
  - Mọi bài "hạt điện trong từ trường" đều là (5) + định luật II Newton $m\,d\mathbf{v}(t)/dt = \mathbf{F}(t)$.

**Tóm tắt Tầng 0:** Năm phương trình tích phân. Không nhớ thêm gì khác. Coulomb, Biot–Savart, mọi lực — đều suy ra.

---

# TẦNG 1 — BỐN "MÁY SUY LUẬN"

Đây là **phần quan trọng nhất** của toàn bộ tài liệu. File lớn gọi đây là "công cụ". Thực chất chỉ có **bốn thao tác toán học** lặp đi lặp lại. Nắm bốn cái này là nắm được 90% khả năng suy luận.

## 1.1. Máy #1 — ĐỐI XỨNG

### Nguyên lý

> Nếu phân bố nguồn bất biến dưới một nhóm biến đổi $G$ (quay, tịnh tiến, phản xạ), thì **trường cũng phải bất biến dưới $G$**.

Đây là hệ quả của **tính duy nhất nghiệm** (máy #3) cộng với tính bất biến của phương trình: nếu $\mathbf{E}$ là nghiệm, thì $g\cdot\mathbf{E}$ (biến đổi qua $g\in G$) cũng là nghiệm; nếu nguồn bất biến, thì $g\cdot\mathbf{E}$ và $\mathbf{E}$ có cùng nguồn → theo tính duy nhất, $g\cdot\mathbf{E} = \mathbf{E}$.

### Hệ quả 1: Biến tích phân thành đại số

Khi đối xứng "đủ lớn" (cầu, trụ, phẳng vô hạn), $\mathbf{E}$ hoặc $\mathbf{B}$ có độ lớn hằng trên một mặt/đường đặc biệt, và hướng vuông góc/tiếp tuyến. Khi đó $\oiint\mathbf{E}\cdot d\mathbf{S}$ hoặc $\oint\mathbf{B}\cdot d\mathbf{l}$ **thu về một số hạng duy nhất** → phương trình tích phân thành **đại số một dòng**.

**Ví dụ 1 — Cầu:** đã làm ở 0.3. Kết quả $E(r,t) = q/(4\pi\varepsilon_0 r^2)$.

**Ví dụ 2 — Trụ vô hạn, mật độ dòng $\lambda$ (điện tích trên đơn vị dài):**

Đối xứng trụ (quay quanh trục + tịnh tiến dọc trục) → $\mathbf{E}$ xuyên tâm theo bán kính trụ, $E = E(r,t)$. Chọn $S$ là mặt trụ đồng trục bán kính $r$, chiều dài $L$. Hai nắp không đóng góp (vì $\mathbf{E}$ song song nắp? Không — $\mathbf{E}$ xuyên tâm theo $r$, nên vuông góc với nắp → đóng góp 0). Mặt bên: $\mathbf{E}\perp$ mặt bên? Không — $\mathbf{E}$ xuyên tâm **trong** mặt bên → $\mathbf{E}\cdot d\mathbf{S} = E\,dS$. Vậy:

$$
E(r,t)\cdot 2\pi r L = \frac{\lambda L}{\varepsilon_0} \;\Longrightarrow\; E(r,t) = \frac{\lambda}{2\pi\varepsilon_0 r}.
$$

**Ví dụ 3 — Mặt phẳng vô hạn, mật độ $\sigma$:**

Đối xứng phẳng (tịnh tiến trong mặt + quay quanh pháp tuyến) → $\mathbf{E}$ vuông góc mặt phẳng, hướng ra xa, độ lớn chỉ phụ thuộc khoảng cách $|z|$. Chọn hộp Gauss hình trụ hai nắp song song với mặt phẳng, mỗi nắp diện tích $A$. Hai nắp đóng góp $2E(z)A$; mặt bên đóng góp 0 (vì $\mathbf{E}$ song song mặt bên). Vậy:

$$
2E(z,t)\cdot A = \frac{\sigma A}{\varepsilon_0} \;\Longrightarrow\; E(z,t) = \frac{\sigma}{2\varepsilon_0}.
$$

(Chú ý: kết quả **không phụ thuộc $z$** — trường đều hai bên mặt phẳng. Và mỗi bên chỉ có $\sigma/(2\varepsilon_0)$; tổng hai bên là $\sigma/\varepsilon_0$.)

### Hệ quả 2: Phản xạ gương — vector cực vs giả vector

Đây là chỗ nhiều sinh viên phải học thuộc bảng "E nằm trong gương / B vuông góc gương". **Không cần học thuộc** — suy ra bằng hai câu hỏi.

**Định nghĩa:**

- **Vector cực** (polar vector): đổi dấu khi phản xạ qua gương. Ví dụ: vị trí $\mathbf{r}$, vận tốc $\mathbf{v}$, điện trường $\mathbf{E}$, lực $\mathbf{F}$.
- **Giả vector** (axial vector): **không** đổi dấu kiểu đó khi phản xạ qua gương (thực ra: đổi dấu theo quy tắc khác — dưới phản xạ, giả vector biến đổi như $\mathbf{a}\times\mathbf{b}$ với $\mathbf{a},\mathbf{b}$ là vector cực). Ví dụ: $\mathbf{B}$, mômen động lượng $\mathbf{L} = \mathbf{r}\times\mathbf{p}$, mômen lực $\boldsymbol{\tau}$.

**Tại sao $\mathbf{E}$ là vector cực?** Vì $\mathbf{E}$ xuất hiện trong $\mathbf{F} = q\mathbf{E}$ — mà $\mathbf{F}$ là vector cực (lực đẩy theo phương $\mathbf{r}$). Vậy $\mathbf{E}$ phải là vector cực.

**Tại sao $\mathbf{B}$ là giả vector?** Vì $\mathbf{B}$ xuất hiện trong $q\mathbf{v}\times\mathbf{B}$ — tích có hướng của hai vector cực $\mathbf{v}$ và $\mathbf{B}$ phải cho vector cực $\mathbf{F}$. Mà tích có hướng của hai vector cực là giả vector. Vậy $\mathbf{B}$ phải là **giả vector** (để tích $\mathbf{v}\times\mathbf{B}$ là vector cực — tức giả×cực = cực, đúng quy tắc).

**Suy ra bảng gương:** Xét gương phẳng, phân bố nguồn đối xứng qua gương.

- **Điện trường $\mathbf{E}$ (cực):** Nếu nguồn soi gương cho ra cùng phân bố, thì $\mathbf{E}$ phải biến đổi như vector cực. Hệ quả: thành phần **tiếp tuyến** (nằm trong gương) **đổi dấu**? Không — đợi, ta phải cẩn thận.

Thực ra quy tắc đúng là: dưới phản xạ qua gương phẳng vuông góc với trục $z$ (tức $z\mapsto -z$):

- Vector cực $(E_x, E_y, E_z) \mapsto (E_x, E_y, -E_z)$? Không — phản xạ qua gương $z=0$: $(x,y,z)\mapsto(x,y,-z)$, vector cực biến đổi như $(v_x,v_y,v_z)\mapsto(v_x,v_y,-v_z)$. Nhưng nếu nguồn **bất biến** dưới phép soi gương này (tức là nguồn đối xứng qua gương), thì trường cũng phải bất biến: $\mathbf{E}(x,y,-z) = (E_x(x,y,z), E_y(x,y,z), -E_z(x,y,z))$.

Hệ quả tại mặt gương $z=0$: $\mathbf{E}(x,y,0) = (E_x, E_y, -E_z)$ nhưng cũng phải bằng $(E_x, E_y, E_z)$ (vì đó là cùng điểm) → $E_z = -E_z$ → $E_z = 0$. Vậy **thành phần pháp tuyến của $\mathbf{E}$ bằng 0 tại mặt gương** — tức $\mathbf{E}$ **nằm trong gương** (tiếp tuyến).

- **Từ trường $\mathbf{B}$ (giả):** Dưới phản xạ $(x,y,z)\mapsto(x,y,-z)$, giả vector biến đổi như $(B_x, B_y, B_z)\mapsto(-B_x, -B_y, B_z)$ — vì nó là tích có hướng của hai vector cực, và mỗi cực đổi dấu thành phần $z$... thực ra quy tắc chung: giả vector biến đổi **ngược** với vector cực dưới phép nghịch đảo không gian. Cụ thể: phản xạ qua $z=0$ tác động lên giả vector như phép quay $\pi$ quanh trục $z$ — tức $(B_x, B_y, B_z)\mapsto(-B_x, -B_y, B_z)$? Không, phản xạ khác quay. Để chính xác:

Phản xạ qua gương $z=0$: ma trận $M = \text{diag}(1, 1, -1)$. Vector cực: $\mathbf{v}\mapsto M\mathbf{v} = (v_x, v_y, -v_z)$. Giả vector: $\mathbf{a}\mapsto (\det M) M \mathbf{a} = -M\mathbf{a} = (-a_x, -a_y, a_z)$.

Vậy nếu nguồn bất biến qua gương, $\mathbf{B}(x,y,-z) = (-B_x, -B_y, B_z)$. Tại $z=0$: $(-B_x,-B_y,B_z) = (B_x,B_y,B_z)$ → $B_x = B_y = 0$. Vậy **thành phần tiếp tuyến của $\mathbf{B}$ bằng 0 tại gương** — tức $\mathbf{B}$ **vuông góc với gương**.

**Tóm tắt:** Không cần nhớ bảng. Chỉ cần nhớ: $\mathbf{E}$ là vector cực, $\mathbf{B}$ là giả vector. Rồi tự suy.

### Khi nào đối xứng "không đủ lớn"?

Khi phân bố nguồn không có nhóm đối xứng nào đủ mạnh để làm $\mathbf{E}$ hằng trên một mặt kín hay $\mathbf{B}$ hằng trên một đường kín. Ví dụ: một lưỡng cực điện, một vòng dây bán kính hữu hạn, một thanh tích điện hữu hạn. Khi đó Gauss/Ampère **vô dụng để tính trường** — bạn phải dùng máy #2 (chồng chất).

## 1.2. Máy #2 — CHỒNG CHẤT (tuyến tính)

### Nguyên lý

> (1)–(4) đều **tuyến tính** trong nguồn: nếu nguồn $A$ cho trường $\mathbf{E}_A$, nguồn $B$ cho $\mathbf{E}_B$, thì nguồn $A+B$ cho $\mathbf{E}_A + \mathbf{E}_B$.

Đây là hệ quả của việc (1)–(4) là phương trình vi phân/tích phân **bậc nhất, hệ số hằng, tuyến tính** trong $\mathbf{E}, \mathbf{B}, \rho, \mathbf{J}$.

**Hệ quả 1: Tích phân liên tục.** Nếu nguồn là phân bố liên tục $\rho(\mathbf{r},t)$, thì:

$$
\mathbf{E}(\mathbf{r},t) = \frac{1}{4\pi\varepsilon_0}\iiint \frac{\rho(\mathbf{r}',t)}{|\mathbf{r}-\mathbf{r}'|^2}\,\hat{\mathbf{r}-\mathbf{r}'}\,dV'.
$$

Đây chỉ là **tổng chồng chất** của vô số điện tích điểm $dq = \rho\,dV'$, mỗi cái dùng Coulomb (đã suy ở 0.3). Tương tự cho $\mathbf{B}$:

$$
\mathbf{B}(\mathbf{r},t) = \frac{\mu_0}{4\pi}\iiint \frac{\mathbf{J}(\mathbf{r}',t)\times\hat{\mathbf{r}-\mathbf{r}'}}{|\mathbf{r}-\mathbf{r}'|^2}\,dV'.
$$

**Hệ quả 2: "Khoét lỗ" bằng nguồn âm.** Muốn tính trường của một vật thể có hốc (ví dụ cầu đặc có hốc cầu), bạn **không cần công thức riêng**. Bạn viết:

$$
\text{trường(vật có hốc)} = \text{trường(vật đặc)} - \text{trường(phần bị khoét)}.
$$

Dấu trừ tương ứng với nguồn **âm** (mật độ $-\rho$) trong phần bị khoét. Đây là chồng chất thuần túy. Bạn tự viết lại bất cứ lúc nào.

**Ví dụ:** Cầu bán kính $R$, mật độ $\rho$, có hốc cầu bán kính $R/2$ tâm cách tâm cầu $R/2$. Trường tại một điểm $P$ bất kỳ = trường(cầu đặc bán kính $R$, $\rho$) − trường(cầu đặc bán kính $R/2$, $\rho$) đặt tại tâm hốc. Không cần nhớ công thức nào riêng.

**Hệ quả 3: Mạch tuyến tính.** Định lý Thevenin/Norton chỉ là **chồng chất nguồn** được gói ghém: triệt từng nguồn một, tính đáp ứng, cộng lại. Không phải định lý mới.

## 1.3. Máy #3 — TÍNH DUY NHẤT NGHIỆM

### Nguyên lý

> Nếu tìm được **một** hàm thỏa mãn phương trình trường (Laplace/Poisson — hệ quả vi phân của (1)) **và** đúng điều kiện biên, thì đó là **nghiệm duy nhất**.

Đây là định lý toán học thuần túy (định lý duy nhất nghiệm cho bài toán biên Dirichlet/Neumann của phương trình Laplace). Ý nghĩa vật lý: **bạn được phép "đoán rồi kiểm tra"**.

### Hệ quả 1: Phương pháp ảnh điện

Bài toán: điện tích điểm $q$ đặt cách mặt phẳng vật dẫn nối đất khoảng $d$. Tìm trường trong miền $z > 0$ (ngoài vật dẫn).

**Chiến lược "đoán":** Ta không giải phương trình Poisson trong miền có biên phức tạp. Ta **đoán** một điện tích ảo $q' = -q$ đặt tại $z = -d$ (đối xứng qua mặt phẳng). Hệ hai điện tích thật + ảo có:

- Trường trong miền $z>0$ thỏa mãn $\nabla\cdot\mathbf{E} = \rho_{\text{thật}}/\varepsilon_0$ (vì điện tích ảo nằm ngoài miền $z>0$).
- Tại mặt phẳng $z=0$: điện thế do cặp $q, -q$ đối xứng là **hằng** (bằng 0) trên toàn mặt phẳng — đúng điều kiện biên của vật dẫn nối đất.

Theo tính duy nhất nghiệm, trường trong $z>0$ **chính là** trường của cặp thật–ảo. Không cần giải gì thêm.

**Tại sao công cô lập $q$ khi đưa vào gần vật dẫn chỉ bằng *nửa* năng lượng tương tác thật–ảnh?**

Đây là câu hỏi kinh điển. Câu trả lời: **ảnh không phải điện tích thật** — nó là "đạo cụ toán học" để mô tả trường trong miền thực. Năng lượng thật của hệ (điện tích thật + vật dẫn) phải tính bằng:

$$
W_{\text{thật}} = \int_{\text{đường đi thật}} \mathbf{F}_{\text{thật}}(t)\cdot d\mathbf{x}(t),
$$

trong đó $\mathbf{F}_{\text{thật}}(t) = q\mathbf{E}_{\text{ảnh}}(\mathbf{x}(t),t)$ là lực Coulomb do **ảnh** tác động lên $q$ (vì trường trong miền thực đúng bằng trường của cặp thật–ảo). Nhưng khi tích phân, bạn chỉ đi một nửa "khoảng cách tương tác" — vì ảnh luôn đối xứng qua gương và di chuyển "cùng lúc" theo $q$ (khi $q$ dịch chuyển $dz$, ảnh cũng dịch chuyển $-dz$ ở phía bên kia). Do đó năng lượng thật chỉ bằng một nửa năng lượng tương tác của cặp thật–ảo **nếu cả hai đều là thật**.

**Không cần nhớ riêng công thức ảnh cho cầu/phẳng.** Chỉ cần nhớ **chiến lược**: đoán ảnh sao cho biên thành đẳng thế đúng yêu cầu. Công thức ảnh cụ thể (ví dụ ảnh của $q$ qua cầu dẫn bán kính $R$: $q' = -qR/d$ đặt cách tâm $R^2/d$) tự suy ra bằng hình học + điều kiện biên.

### Hệ quả 2: "Đoán nghiệm" cho mọi bài toán biên

Bất cứ khi nào bạn có một hàm $\varphi(x,y,z,t)$ (điện thế) thỏa:

- $\nabla^2\varphi = -\rho/\varepsilon_0$ trong miền,
- $\varphi$ đúng giá trị trên biên,

thì $\varphi$ là nghiệm duy nhất. Bạn không cần lo "có nghiệm khác không". Đây là công cụ cực mạnh để **kiểm tra** một công thức đã nhớ (hoặc đoán): chỉ cần kiểm tra phương trình + biên.

## 1.4. Máy #4 — BẢO TOÀN

### Nguyên lý

> Mọi đại lượng mà hệ **không trao đổi** với bên ngoài thì **không đổi** theo thời gian (hoặc qua biến đổi).

Đây là nguyên lý "đóng kín hệ phương trình" — khi bạn thiếu phương trình để giải, hãy hỏi: **có đại lượng bảo toàn nào tôi chưa dùng?**

### Các bảo toàn cơ bản trong điện–từ

**1. Bảo toàn điện tích** — hệ quả trực tiếp của (1)+(4) (lấy divergence của (4), dùng $\nabla\cdot(\nabla\times\mathbf{B}) = 0$):

$$
\nabla\cdot\mathbf{J} + \frac{\partial\rho}{\partial t} = 0.
$$

Dạng tích phân trên thể tích $V$:

$$
\oiint_{\partial V}\mathbf{J}(t)\cdot d\mathbf{S} = -\frac{dQ_{\text{trong}}(t)}{dt}.
$$

**Ứng dụng — KCL:** Tại một nút mạch (thể tích nhỏ quanh nút), dòng dừng ($\partial\rho/\partial t = 0$) → $\oiint\mathbf{J}\cdot d\mathbf{S} = 0$ → tổng dòng vào = tổng dòng ra. Đây là **KCL**, và nó **không phải luật riêng** — nó là bảo toàn điện tích.

**Ứng dụng — Mạch tụ:** Trên "đảo" cô lập (một bản tụ + dây nối, không nối với bản kia), điện tích tổng bảo toàn. Khi nối hai tụ, điện tích tổng $Q_1 + Q_2$ bảo toàn — dùng thay vì giải phương trình vi phân.

**2. Bảo toàn năng lượng** — nếu không ma sát, không bức xạ:

$$
W_{\text{tổng}}(t) = \text{const}.
$$

Trong mạch LC lý tưởng: $\frac{1}{2}LI(t)^2 + \frac{1}{2}\frac{q(t)^2}{C} = \text{const}$ — đây là **bảo toàn năng lượng**, không phải phương trình mới.

**3. Bảo toàn từ thông qua mạch siêu dẫn** — vì điện trở bằng 0, $\oint\mathbf{E}\cdot d\mathbf{l} = 0$ (không có sụt thế), kết hợp (3) → $d\Phi_B(t)/dt = 0$ → $\Phi_B(t) = \text{const}$.

**4. Bảo toàn mômen động lượng** — khi lực xuyên tâm hoặc đối xứng trục:

$$
\frac{d\mathbf{L}(t)}{dt} = \boldsymbol{\tau}(t) = \mathbf{r}(t)\times\mathbf{F}(t).
$$

Nếu $\mathbf{F}$ xuyên tâm ($\mathbf{F}\parallel\mathbf{r}$), $\boldsymbol{\tau} = 0$ → $\mathbf{L} = \text{const}$.

**Ứng dụng — bài va chạm ngắn trong từ trường:** Thay vì giải phương trình chuyển động đầy đủ $m\,d\mathbf{v}(t)/dt = q\mathbf{v}(t)\times\mathbf{B}$, dùng xung lượng:

$$
m\,\Delta\mathbf{v} = \int \mathbf{F}(t)\,dt = q\int \mathbf{v}(t)\times\mathbf{B}\,dt = q\,\Delta\mathbf{r}\times\mathbf{B}
$$

(nếu $\mathbf{B}$ hằng và $\Delta t$ ngắn). Đây là **bảo toàn/xung lượng** thay cho giải ODE.

**5. Bảo toàn mômen động lượng chính tắc** — khi có từ trường đối xứng trục:

$$
p_\varphi = m r^2 \dot\varphi(t) + q A_\varphi r = \text{const},
$$

trong đó $A_\varphi$ là thành phần góc của thế vector. Đây là **bảo toàn mômen động lượng tổng quát hóa** khi có từ trường — không phải công thức riêng, mà là hệ quả của đối xứng trục (máy #1) + bảo toàn (máy #4).

**Tóm tắt Tầng 1:** Bốn máy. Khi gặp bài toán:

1. Có đối xứng đủ lớn? → Máy #1 (Gauss/Ampère đại số).
2. Không? → Máy #2 (chồng chất: chia nhỏ, tích phân).
3. Có vật dẫn? → Máy #3 (đoán ảnh, kiểm tra biên).
4. Thiếu phương trình? → Máy #4 (bảo toàn: Q, W, L, Φ).

---

# TẦNG 2 — TỪ TRƯỜNG LIÊN TỤC SANG MẠCH RỜI RẠC

## 2.1. Phép gần đúng "gộp thông số" (lumped-element)

Toàn bộ lý thuyết mạch (R, L, C, KCL, KVL, Ohm, AC) là (1)–(5) dưới **một phép gần đúng duy nhất**:

$$
\text{kích thước mạch} \;\ll\; c \times \text{thời gian đặc trưng}.
$$

Nghĩa là: thời gian ánh sáng truyền qua mạch nhỏ hơn nhiều so với thời gian thay đổi của tín hiệu. Khi đó, trường trong mạch gần như **tĩnh** tại mỗi thời điểm (quasi-static), và ta có thể **gộp** toàn bộ phân bố trường thành các thông số tập trung $R, L, C$.

**Lưu ý ký hiệu:** Trong Tầng 2, $I = I(t)$, $U = U(t)$, $q = q(t)$ đều là hàm của $t$. Các thông số $R, L, C$ là **hằng** (không phụ thuộc $t$) — chúng là "giá trị" gán cho linh kiện, không phải biến.

## 2.2. Định nghĩa các đại lượng gộp

### R — điện trở

Từ Ohm vi mô $\mathbf{J}(x,y,z,t) = \sigma\mathbf{E}(x,y,z,t)$ (đây là hệ quả của (5) + mô hình dẫn điện: electron bị kéo bởi $q\mathbf{E}$ nhưng va chạm với mạng tinh thể → vận tốc trôi tỉ lệ $\mathbf{E}$). Tích phân dọc đường dòng:

$$
R = \rho\int\frac{dl}{S(l)}, \qquad \rho \equiv \frac{1}{\sigma}.
$$

Đây là **tích phân** của $\mathbf{E}/\mathbf{J}$ dọc dòng. Với dây đều $S$ không đổi, chiều dài $\ell$: $R = \rho\ell/S$.

### C — điện dung

$$
C = \frac{Q}{U}, \qquad U = \int_{\text{bản 1}}^{\text{bản 2}} \mathbf{E}(t)\cdot d\mathbf{l}.
$$

Từ (1): $Q$ trên bản dương → trường giữa hai bản. Tích phân $\mathbf{E}\cdot d\mathbf{l}$ cho $U$. Tỉ số $Q/U$ là $C$ — **hình học quyết định** $C$, không phụ thuộc $Q$ hay $U$.

**Ví dụ — tụ phẳng:** Hai bản diện tích $A$, cách $d$. Từ (1) + đối xứng phẳng: $E = \sigma/\varepsilon_0 = Q/(\varepsilon_0 A)$ giữa hai bản. $U = Ed = Qd/(\varepsilon_0 A)$. Vậy:

$$
C = \frac{Q}{U} = \frac{\varepsilon_0 A}{d}.
$$

**Ví dụ — tụ cầu:** Hai vỏ cầu bán kính $R_1 < R_2$. Từ (1) + đối xứng cầu: $E(r) = Q/(4\pi\varepsilon_0 r^2)$ giữa hai vỏ. $U = \int_{R_1}^{R_2} E(r)\,dr = \frac{Q}{4\pi\varepsilon_0}\left(\frac{1}{R_1} - \frac{1}{R_2}\right)$. Vậy:

$$
C = \frac{4\pi\varepsilon_0}{\frac{1}{R_1} - \frac{1}{R_2}}.
$$

**Không cần nhớ các công thức này.** Chỉ cần: (1) → $\mathbf{E}$ → tích phân → $U$ → $C = Q/U$.

### L — độ tự cảm

$$
L = \frac{\Phi_B(t)}{I(t)}, \qquad \Phi_B(t) = \iint_S \mathbf{B}(t)\cdot d\mathbf{S},
$$

trong đó $S$ là mặt tựa lên chính mạch, và $\mathbf{B}$ là từ trường do **chính dòng $I(t)$ trong mạch** sinh ra (từ (4) + Biot–Savart).

**Ví dụ — cuộn dây hình xuyến:** $N$ vòng, lõi tiết diện $A$, chiều dài $\ell$. Từ (4) + đối xứng trụ: $B = \mu_0 N I/\ell$ trong lõi. $\Phi_B = N B A = \mu_0 N^2 I A/\ell$. Vậy:

$$
L = \frac{\mu_0 N^2 A}{\ell}.
$$

**Không cần nhớ.** Chỉ cần: (4) → $\mathbf{B}$ → thông lượng → $L = \Phi/I$.

### KCL — định luật Kirchhoff dòng

Từ $\nabla\cdot\mathbf{J} = 0$ (dòng dừng) tích phân trên thể tích quanh nút:

$$
\oiint_{\partial V}\mathbf{J}(t)\cdot d\mathbf{S} = 0 \;\Longrightarrow\; \sum I_{\text{vào}}(t) = \sum I_{\text{ra}}(t).
$$

Đây là **bảo toàn điện tích** (máy #4). Không phải luật riêng.

### KVL — định luật Kirchhoff áp

Từ (3): $\oint_C \mathbf{E}(t)\cdot d\mathbf{l} = -d\Phi_B(t)/dt$. Trong gần đúng quasi-static, $\Phi_B$ của **riêng vòng mạch** nhỏ (bỏ qua) **trừ khi** mạch có cuộn cảm (khi đó $\Phi_B$ của cuộn không bỏ qua được). Vậy:

- **Mạch thuần trở:** $\Phi_B \approx 0$ → $\oint\mathbf{E}\cdot d\mathbf{l} = 0$ → $\sum IR = \sum \varepsilon$ (Ohm toàn mạch).
- **Mạch có cuộn:** $\Phi_B$ của cuộn = $LI(t)$ → $-d\Phi_B/dt = -L\,dI(t)/dt$ → số hạng "$L\,dI(t)/dt$" trong KVL **chính là** phần $\Phi_B$ mà ta "quên bỏ qua" ở bước quasi-static.
- **Mạch có tụ:** Tụ là nơi tích $Q$ → KCL tại bản tụ cho $q(t) = \int I(t)\,dt$ (hoặc $I(t) = dq(t)/dt$). Đây vẫn là **bảo toàn điện tích** tại "đảo" (bản tụ + dây nối).

**Hệ quả quan trọng:** Bạn **không cần nhớ KVL như luật riêng**. Nó **là** (3) trong giới hạn tĩnh. Số hạng $L\,dI(t)/dt$ chính là phần $\Phi_B$ không bỏ qua được.

### Dòng xoay chiều (AC)

**Không phải kiến thức mới.** Chỉ là nghiệm riêng dạng $e^{j\omega t}$ của cùng hệ phương trình vi phân tuyến tính ở trên. Cụ thể:

Giả sử $I(t) = I_0 e^{j\omega t}$ (hàm phức, phần thực là dòng thật). Khi đó:

- Điện trở: $U_R(t) = R\,I(t)$ → $U_R = R I$.
- Cuộn: $U_L(t) = L\,dI(t)/dt = j\omega L\,I(t)$ → $U_L = j\omega L I$.
- Tụ: $I(t) = C\,dU_C(t)/dt$ → $U_C(t) = \frac{1}{j\omega C}I(t)$ → $U_C = \frac{1}{j\omega C}I$.

Vậy **trở kháng** $Z_R = R$, $Z_L = j\omega L$, $Z_C = 1/(j\omega C)$ — chỉ là **đạo hàm/tích phân viết lại bằng số phức**. Rồi áp **y hệt** luật mạch 1 chiều (KCL, KVL, Ohm) với $R \to Z$. Không học riêng "quy tắc AC".

---

# TẦNG 3 — NĂNG LƯỢNG: MỘT TÍCH PHÂN SINH RA MỌI CÔNG THỨC

## 3.1. Gốc duy nhất

$$
W(t) = \iiint_V \left(\frac{1}{2}\varepsilon_0 |\mathbf{E}(x,y,z,t)|^2 + \frac{|\mathbf{B}(x,y,z,t)|^2}{2\mu_0}\right)dV.
$$

Đây là **mật độ năng lượng trường điện từ**. Mọi công thức năng lượng trong file lớn là **tích phân** của biểu thức này cho một cấu hình $\mathbf{E}, \mathbf{B}$ cụ thể.

## 3.2. Tái tạo công thức năng lượng — ví dụ

### Vỏ cầu bán kính $R$, điện tích $Q$

Từ (1) + đối xứng cầu: $E(r) = Q/(4\pi\varepsilon_0 r^2)$ cho $r > R$ (ngoài vỏ); $E = 0$ bên trong (vỏ dẫn).

$$
W = \frac{1}{2}\varepsilon_0\int_R^\infty \left(\frac{Q}{4\pi\varepsilon_0 r^2}\right)^2 4\pi r^2\,dr = \frac{Q^2}{8\pi\varepsilon_0}\int_R^\infty \frac{dr}{r^2} = \frac{Q^2}{8\pi\varepsilon_0 R} = \frac{kQ^2}{2R}.
$$

### Cầu đặc bán kính $R$, mật độ $\rho$, tổng $Q = \frac{4}{3}\pi R^3\rho$

Từ (1) + đối xứng cầu:

- Bên trong ($r < R$): $E(r) = \frac{Qr}{4\pi\varepsilon_0 R^3}$ (vì $Q_{\text{trong}} = Q(r/R)^3$).
- Bên ngoài ($r > R$): $E(r) = \frac{Q}{4\pi\varepsilon_0 r^2}$.

$$
\begin{aligned}
W_{\text{trong}} &= \frac{1}{2}\varepsilon_0\int_0^R \left(\frac{Qr}{4\pi\varepsilon_0 R^3}\right)^2 4\pi r^2\,dr = \frac{Q^2}{8\pi\varepsilon_0 R^6}\int_0^R r^4\,dr = \frac{Q^2}{40\pi\varepsilon_0 R}.\\
W_{\text{ngoài}} &= \frac{1}{2}\varepsilon_0\int_R^\infty \left(\frac{Q}{4\pi\varepsilon_0 r^2}\right)^2 4\pi r^2\,dr = \frac{Q^2}{8\pi\varepsilon_0 R}.\\
W_{\text{tổng}} &= \frac{Q^2}{40\pi\varepsilon_0 R} + \frac{Q^2}{8\pi\varepsilon_0 R} = \frac{3Q^2}{20\pi\varepsilon_0 R} = \frac{3kQ^2}{5R}.
\end{aligned}
$$

**Không cần nhớ $3kQ^2/(5R)$.** Chỉ cần: viết $E(r)$ (Tầng 1.1), bình phương, nhân $\frac{1}{2}\varepsilon_0$, tích phân $4\pi r^2\,dr$.

### Tụ điện: $W = \frac{1}{2}CU^2$

Từ định nghĩa $C = Q/U$ và trường đều giữa bản (hoặc không đều — vẫn đúng):

$$
W = \frac{1}{2}\varepsilon_0\int E^2\,dV.
$$

Với tụ phẳng: $E = U/d$, $V = Ad$. $W = \frac{1}{2}\varepsilon_0 (U/d)^2 Ad = \frac{1}{2}\frac{\varepsilon_0 A}{d}U^2 = \frac{1}{2}CU^2$. ✓

Với tụ bất kỳ: dùng $Q = CU$ và $W = Q^2/(2C) = \frac{1}{2}CU^2$ — nhưng phải **chứng minh** $W = Q^2/(2C)$ từ tích phân trường. Thực ra:

$$
W = \frac{1}{2}\varepsilon_0\int E^2\,dV = \frac{1}{2}\varepsilon_0\int \mathbf{E}\cdot(-\nabla\varphi)\,dV = \frac{1}{2}\varepsilon_0\oint\varphi\,\mathbf{E}\cdot d\mathbf{S} + \frac{1}{2}\int\varphi\rho\,dV.
$$

Với tụ (hai bản, mỗi bản đẳng thế), số hạng đầu triệt tiêu (trường ra vô cùng, $\varphi \to 0$ đủ nhanh), số hạng sau = $\frac{1}{2}(Q\cdot U_+ + (-Q)\cdot U_-) = \frac{1}{2}QU = \frac{1}{2}CU^2$. ✓

### Cuộn cảm: $W = \frac{1}{2}LI^2$

Tương tự:

$$
W = \int\frac{B^2}{2\mu_0}\,dV = \frac{1}{2}LI^2.
$$

Ví dụ cuộn xuyến: $B = \mu_0 N I/\ell$, $V = A\ell$. $W = \frac{1}{2\mu_0}(\mu_0 N I/\ell)^2 A\ell = \frac{1}{2}\frac{\mu_0 N^2 A}{\ell}I^2 = \frac{1}{2}LI^2$. ✓

## 3.3. Lực từ năng lượng — nguyên lý công ảo

**Chỉ một ý tưởng, hai cách diễn đạt do đổi biến:**

- **Cô lập điện tích / từ thông** (không có nguồn bơm thêm năng lượng): hệ tự giảm năng lượng để sinh công cơ học:
  $$
  F = -\frac{\partial W}{\partial x}\bigg|_{Q\text{ cố định}}.
  $$
- **Giữ cố định điện áp / dòng** (nguồn nối sẵn, nguồn phải bơm thêm năng lượng khi hệ dịch chuyển):
  $$
  F = +\frac{\partial W}{\partial x}\bigg|_{U\text{ cố định}}.
  $$

**Đây không phải hai công thức khác nhau** — chỉ là **Legendre transform** giữa hai biến $(Q, x)$ và $(U, x)$.

**Kiểm tra:** Tụ phẳng, $C(x)$ phụ thuộc vị trí (ví dụ điện môi thò vào). $W = Q^2/(2C(x))$ nếu $Q$ cố định:

$$
F = -\frac{\partial}{\partial x}\frac{Q^2}{2C(x)} = +\frac{Q^2}{2C(x)^2}\frac{\partial C}{\partial x}.
$$

Nếu $U$ cố định, $W = \frac{1}{2}C(x)U^2$:

$$
F = +\frac{\partial}{\partial x}\frac{1}{2}C(x)U^2 = \frac{1}{2}U^2\frac{\partial C}{\partial x}.
$$

Nhưng $Q = C(x)U$, nên $Q^2/(2C^2) = U^2/2$ → hai kết quả **trùng nhau**. ✓

**Bẫy "nhầm giữ Q với giữ U"** (trong file lớn, mục D.9, D.17) **biến mất** nếu bạn luôn tự hỏi: *lúc dịch chuyển, nguồn có đang nối không?*

- Nối → dùng dấu $+$ (vì nguồn bơm thêm năng lượng).
- Cắt nguồn / cô lập → dùng dấu $-$ (vì hệ tự cấp năng lượng).

## 3.4. Nhiệt toả khi chuyển mạch

**Nguyên lý:** Nhiệt toả = năng lượng mất đi so với bảo toàn $Q$ (máy #4), **không phụ thuộc $R$**.

**Ví dụ 1 — Nối hai tụ $C_1$ (điện áp $U_1$) và $C_2$ (điện áp $U_2$):**

Bảo toàn điện tích: $Q_{\text{tổng}} = C_1 U_1 + C_2 U_2$. Điện áp chung sau khi nối: $U_f = Q_{\text{tổng}}/(C_1 + C_2)$.

Năng lượng ban đầu: $W_i = \frac{1}{2}C_1 U_1^2 + \frac{1}{2}C_2 U_2^2$.

Năng lượng cuối: $W_f = \frac{1}{2}(C_1+C_2)U_f^2 = \frac{(C_1U_1 + C_2U_2)^2}{2(C_1+C_2)}$.

Nhiệt:

$$
Q_{\text{nhiệt}} = W_i - W_f = \frac{1}{2}\frac{C_1 C_2}{C_1 + C_2}(U_1 - U_2)^2.
$$

**Không phụ thuộc $R$** — vì $R$ chỉ quyết định **tốc độ** toả nhiệt (thời gian), không quyết định **tổng** nhiệt. Tích phân $\int I(t)^2 R\,dt$ không đổi khi đổi $R$ vì cả $I(t)$ và thời gian đều đổi bù trừ, miễn trạng thái đầu–cuối như nhau.

**Ví dụ 2 — Nạp tụ $C$ từ nguồn $U$ qua điện trở $R$:**

- Công nguồn cấp: $W_{\text{nguồn}} = \int U\,dq = U\cdot CU = CU^2$.
- Năng lượng tụ nhận: $\frac{1}{2}CU^2$.
- Nhiệt: $CU^2 - \frac{1}{2}CU^2 = \frac{1}{2}CU^2$.

**Không phụ thuộc $R$.** Đây là "nghịch lý nửa năng lượng" kinh điển — nhưng không nghịch lý nếu bạn dùng bảo toàn năng lượng (máy #4).

---

# TẦNG 4 — CẢM ỨNG ĐIỆN TỪ: CHỈ LÀ (3) ÁP DỤNG ĐÚNG MIỀN TÍCH PHÂN

## 4.1. Phát biểu chính xác của (3)

$$
\oint_C \mathbf{E}(x,y,z,t)\cdot d\mathbf{l} = -\frac{d}{dt}\iint_S \mathbf{B}(x,y,z,t)\cdot d\mathbf{S},
$$

trong đó $C$ là **đường cong kín cố định trong không gian**, $S$ là **mặt tựa lên $C$** (cũng cố định). Đạo hàm $d/dt$ tác động lên $\mathbf{B}$ (vì $S$ cố định, chỉ $\mathbf{B}$ biến thiên theo $t$).

**Lưu ý ký hiệu:** $\mathbf{E}$ và $\mathbf{B}$ là hàm đa biến $(x,y,z,t)$. Khi tích phân trên $C$ hoặc $S$ cố định, biến duy nhất còn lại là $t$ → $d/dt$ là đạo hàm thường (không phải riêng) của tích phân theo $t$.

## 4.2. Khi vật liệu (dây) chuyển động — hai cách

Khi vòng mạch **chuyển động** trong không gian, ta phải tách hai đóng góp:

**Cách A — Dùng (3) với vòng mạch vẽ qua không gian dễ tính $\Phi(t)$:**

$$
\varepsilon_{\text{tổng}}(t) = -\frac{d\Phi_B(t)}{dt},
$$

trong đó $\Phi_B(t) = \iint_{S(t)} \mathbf{B}(x,y,z,t)\cdot d\mathbf{S}$ và $S(t)$ là mặt tựa lên vòng mạch **tại thời điểm $t$** (vòng mạch chuyển động → $S(t)$ chuyển động). Đạo hàm $d/dt$ giờ tác động lên **cả** $\mathbf{B}$ **và** $S(t)$ — đây là **đạo hàm toàn phần** theo $t$ của một tích phân với miền biến thiên.

**Cách B — Trực tiếp từ Lorentz (5):**

$$
\varepsilon_{\text{tổng}}(t) = \oint_{C(t)} (\mathbf{v}(t)\times\mathbf{B}(t))\cdot d\mathbf{l},
$$

trong đó $\mathbf{v}(t)$ là vận tốc của phần tử dây tại điểm đang xét. Đây là **suất điện động động** (motional emf) — lực từ $q\mathbf{v}\times\mathbf{B}$ đẩy hạt tải trong dây chuyển động.

**Hai cách luôn cho cùng kết quả** — vì cùng là hệ quả của (3)+(5). File lớn dùng cả hai chỉ để **kiểm tra chéo**, không phải hai định luật khác nhau.

**Ví dụ — Thanh trượt trên ray:**

Thanh dài $\ell$ trượt với vận tốc $v(t)$ trên hai ray song song trong từ trường đều $\mathbf{B}$ vuông góc mặt phẳng ray.

- **Cách B:** $\mathbf{v}(t)\times\mathbf{B}$ có độ lớn $v(t)B$, hướng dọc thanh. Tích phân dọc thanh: $\varepsilon = v(t)B\ell$.
- **Cách A:** Diện tích vòng mạch $S(t) = \ell x(t)$ với $dx(t)/dt = v(t)$. $\Phi(t) = B\ell x(t)$. $d\Phi/dt = B\ell v(t)$. $\varepsilon = -d\Phi/dt = -B\ell v(t)$ (dấu tùy quy ước). Độ lớn trùng. ✓

**Ví dụ — Thanh quay quanh một đầu:**

Thanh dài $R$ quay với vận tốc góc $\omega$ trong $\mathbf{B}$ vuông góc mặt quay.

- **Cách B:** Phần tử tại bán kính $r$ có $v(r) = \omega r$. $\mathbf{v}\times\mathbf{B}$ có độ lớn $\omega r B$, hướng dọc thanh. Tích phân:
  $$
  \varepsilon = \int_0^R \omega r B\,dr = \frac{1}{2}\omega B R^2.
  $$
- **Cách A:** Diện tích quét trong $dt$: $dS = \frac{1}{2}R^2\omega\,dt$. $d\Phi/dt = B\cdot\frac{1}{2}R^2\omega$. $\varepsilon = \frac{1}{2}\omega B R^2$. ✓

**Ví dụ — Đĩa Faraday:** Tương tự thanh quay — mọi bán kính đều là "thanh quay", suất điện động giữa tâm và vành là $\frac{1}{2}\omega B R^2$.

**Tóm tắt:** Mọi công thức "thanh trượt", "đĩa Faraday", "thanh quay" chỉ là **Cách B với hình học khác nhau** (vận tốc $\mathbf{v}(t)$ khác nhau theo bán kính với vật quay → tích phân ra $\frac{1}{2}\omega R^2$).

## 4.3. Điện trường xoáy không có thế

Từ (3): $\oint_C \mathbf{E}\cdot d\mathbf{l} = -d\Phi_B/dt \neq 0$ khi $\mathbf{B}$ biến thiên. Nhưng định nghĩa "có thế" là $\mathbf{E} = -\nabla\varphi$, tức $\oint\mathbf{E}\cdot d\mathbf{l} = 0$ **luôn đúng**. Mâu thuẫn!

**Giải quyết:** Thế $\varphi$ **chỉ tồn tại khi** (3) có vế phải $= 0$ (tĩnh). Khi $\mathbf{B}$ biến thiên, $\mathbf{E}$ có thành phần **xoáy** (không có thế vô hướng) — gọi là **điện trường cảm ứng**. Không cần nhớ là "ngoại lệ" — chỉ cần nhớ: **$\varphi$ chỉ tồn tại khi $\partial\mathbf{B}/\partial t = 0$**.

---

# TẦNG 5 — QUY TRÌNH GIẢI

Đây là **quy trình không đổi** — chỉ là áp Tầng 0–4 theo thứ tự:

1. **Liệt kê nguồn, vật dẫn/đảo, đại lượng cần tìm.** Xác định rõ: điện tích nào, dòng nào, vật dẫn nào nối đất/nối nguồn, cần tìm $\mathbf{E}, \mathbf{B}, U, I, F, W$ hay gì.

2. **Hỏi: có đối xứng đủ lớn?** → Dùng máy #1 (Gauss/Ampère đại số). Nếu cầu/trụ/phẳng vô hạn → giải một dòng.

3. **Không đủ đối xứng** → Chồng chất (máy #2): chia nhỏ, tích phân, hoặc đoán nghiệm + tính duy nhất (máy #3, cho vật dẫn).

4. **Mạch gộp** (kích thước $\ll$ thời gian/c) → Chuyển sang Tầng 2 ($R, L, C$, KCL, KVL).

5. **Cần lực/nhiệt/năng lượng** → Tầng 3 (tích phân $W$, rồi đạo hàm đúng biến cố định — hỏi "nguồn có nối không?").

6. **Có chuyển động + từ trường** → Tầng 4 (chọn Cách A hoặc B, dùng cách nào tính $\Phi(t)$ hoặc $\mathbf{v}\times\mathbf{B}$ dễ hơn).

7. **Thiếu phương trình để đóng hệ** → Quay lại máy #4 (bảo toàn: $Q$, năng lượng, động lượng, mômen, từ thông).

8. **Kiểm tra:** thứ nguyên, giới hạn đặc biệt, dấu (nguồn có đang nối không?), số ẩn = số phương trình.

---

# TẦNG 6 — TÁI TẠO THỬ 5 CÔNG THỨC TRONG FILE LỚN

Đây là **bài kiểm tra** xem bộ gốc có đủ không. Tôi sẽ làm chi tiết cả 5.

## 6.1. Điện trường của đĩa tròn trên trục (D.2)

**Bài toán:** Đĩa tròn bán kính $R$, mật độ điện mặt $\sigma$, tâm tại gốc, nằm trong mặt phẳng $xy$. Tìm $\mathbf{E}$ tại điểm trên trục $z$ cách tâm khoảng $z$.

**Giải bằng máy #2 (chồng chất):**

Chia đĩa thành các vòng tròn mỏng bán kính $r$, bề rộng $dr$ (infinitesimal). Điện tích vòng: $dq = \sigma\cdot 2\pi r\,dr$.

**Trường của một vòng tròn bán kính $r$ tại điểm trên trục cách $z$:**

Vòng tròn có đối xứng trục quay → $\mathbf{E}$ trên trục chỉ có thành phần $z$ (thành phần ngang triệt tiêu do đối xứng). Mỗi phần tử $dq'$ trên vòng cách điểm xét khoảng $s = \sqrt{r^2 + z^2}$. Thành phần $z$ của $d\mathbf{E}$:

$$
dE_z = \frac{1}{4\pi\varepsilon_0}\frac{dq'}{s^2}\cdot\frac{z}{s} = \frac{1}{4\pi\varepsilon_0}\frac{z\,dq'}{(r^2+z^2)^{3/2}}.
$$

Tích phân quanh vòng: $E_z^{\text{vòng}} = \frac{1}{4\pi\varepsilon_0}\frac{z\cdot (2\pi r\,dr\,\sigma)}{(r^2+z^2)^{3/2}}$.

**Tích phân theo $r$ từ $0$ đến $R$:**

$$
E_z(z) = \frac{\sigma z}{2\varepsilon_0}\int_0^R \frac{r\,dr}{(r^2+z^2)^{3/2}} = \frac{\sigma z}{2\varepsilon_0}\left[-\frac{1}{\sqrt{r^2+z^2}}\right]_0^R = \frac{\sigma}{2\varepsilon_0}\left(1 - \frac{z}{\sqrt{R^2+z^2}}\right).
$$

**Kiểm tra giới hạn:**

- $z \to \infty$: $1 - z/\sqrt{R^2+z^2} = 1 - 1/\sqrt{1+R^2/z^2} \approx \frac{R^2}{2z^2}$. Vậy $E_z \approx \frac{\sigma R^2}{4\varepsilon_0 z^2} = \frac{Q}{4\pi\varepsilon_0 z^2}$ (vì $Q = \sigma\pi R^2$). ✓ Đúng Coulomb cho điện tích điểm.
- $z \to 0$: $E_z \to \sigma/(2\varepsilon_0)$. ✓ Đúng trường mặt phẳng vô hạn gần đĩa.
- $R \to \infty$: $E_z \to \sigma/(2\varepsilon_0)$. ✓

**Không cần nhớ công thức.** Chỉ cần: chồng chất vòng tròn → tích phân.

## 6.2. Điện trở tương đương khối lập phương (D.15)

**Bài toán:** 12 cạnh của khối lập phương, mỗi cạnh điện trở $R$. Tính điện trở giữa hai đỉnh đối diện (đường chéo khối).

**Giải bằng máy #1 (đối xứng) + Tầng 2 (KCL, Ohm):**

Gọi đỉnh vào là $A$, đỉnh ra là $G$ (đối diện qua tâm khối).

**Bước 1 — Phân tầng đỉnh theo khoảng cách từ $A$:**

- Tầng 0: $A$ (1 đỉnh).
- Tầng 1: 3 đỉnh kề $A$ (gọi $B, D, E$).
- Tầng 2: 3 đỉnh kề $G$ (gọi $C, F, H$).
- Tầng 3: $G$ (1 đỉnh).

**Bước 2 — Đối xứng:** Khối lập phương có đối xứng bậc 3 quanh đường chéo $AG$. Do đó 3 đỉnh tầng 1 **cùng điện thế**, 3 đỉnh tầng 2 **cùng điện thế**. Ta có thể **gộp** chúng lại.

**Bước 3 — Gộp và đếm cạnh:**

- Giữa tầng 0 và tầng 1: 3 cạnh (từ $A$ đến $B, D, E$), mắc **song song** → $R/3$.
- Giữa tầng 1 và tầng 2: mỗi đỉnh tầng 1 nối với 2 đỉnh tầng 2 → tổng 6 cạnh, tất cả **song song** (vì hai đầu đều cùng thế) → $R/6$.
- Giữa tầng 2 và tầng 3: 3 cạnh → $R/3$.

**Bước 4 — Nối tiếp:**

$$
R_{\text{tương đương}} = \frac{R}{3} + \frac{R}{6} + \frac{R}{3} = \frac{2R + R + 2R}{6} = \frac{5R}{6}.
$$

**Không có công thức riêng.** Chỉ là: KCL (= bảo toàn điện tích) + đối xứng (gộp nút) + Ohm nối tiếp/song song.

## 6.3. Lực kéo điện môi vào tụ nối nguồn $U$ (D.8)

**Bài toán:** Tụ phẳng: bản diện tích $A = b\ell$ (chiều rộng $b$, chiều dài $\ell$), khoảng cách $d$. Một tấm điện môi $\varepsilon_r$ được kéo vào theo chiều dài, thò vào đoạn $x$. Tụ nối nguồn $U$. Tìm lực điện kéo tấm vào.

**Giải bằng Tầng 3:**

**Bước 1 — Điện dung $C(x)$:** Tụ tương đương gồm hai phần song song:

- Phần không có điện môi: diện tích $b(\ell - x)$, $C_1 = \varepsilon_0 b(\ell-x)/d$.
- Phần có điện môi: diện tích $bx$, $C_2 = \varepsilon_0\varepsilon_r b x/d$.

$$
C(x) = C_1 + C_2 = \frac{\varepsilon_0 b}{d}\bigl(\ell + (\varepsilon_r - 1)x\bigr).
$$

**Bước 2 — Năng lượng:** Nguồn đang nối → $U$ cố định:

$$
W(x,U) = \frac{1}{2}C(x)U^2.
$$

**Bước 3 — Lực:** Dùng $F = +\partial W/\partial x$ (vì nguồn đang nối):

$$
F = \frac{1}{2}U^2\frac{\partial C}{\partial x} = \frac{1}{2}U^2\cdot\frac{\varepsilon_0 b}{d}(\varepsilon_r - 1).
$$

**Dấu dương** → lực kéo tấm vào (tăng $x$). ✓

**Kiểm tra:** Nếu $\varepsilon_r = 1$ (không có điện môi), $F = 0$. ✓ Nếu $U = 0$, $F = 0$. ✓

## 6.4. Bất biến đoạn nhiệt / mômen động lượng chính tắc trong $\mathbf{B}$ không đều (M.3)

**Bài toán:** Hạt điện tích $q$ chuyển động trong từ trường đối xứng trục (ví dụ: từ trường của solenoid dài, $\mathbf{B} = B(r,z)\hat{\mathbf{z}}$ trong lòng, nhưng có thành phần xuyên tâm nhỏ ở gần đầu cuộn). Chứng minh mômen động lượng chính tắc bảo toàn.

**Giải bằng máy #1 (đối xứng trục) + máy #4 (bảo toàn):**

**Bước 1 — Đối xứng trục:** Hệ bất biến dưới phép quay quanh trục $z$ → **không có lực theo phương $\varphi$** (lực Lorentz $q\mathbf{v}\times\mathbf{B}$: nếu $\mathbf{B}$ chỉ có $B_r, B_z$, thì $\mathbf{v}\times\mathbf{B}$ có thành phần $\varphi$ tỉ lệ $v_z B_r - v_r B_z$... nhưng đối xứng trục đảm bảo thành phần $\varphi$ của **lực tổng** bằng 0? Không — thực ra lực $\varphi$ có thể khác 0, nhưng **mômen** theo trục $z$ thì bảo toàn vì $\tau_z = r F_\varphi$ và $F_\varphi$ có thể khác 0... Hmm, cẩn thận.

Thực ra: đối xứng trục → Lagrangian bất biến dưới phép quay $\varphi \to \varphi + \delta\varphi$ → **động lượng chính tắc liên hợp với $\varphi$** bảo toàn (định lý Noether). Đó là:

$$
p_\varphi = \frac{\partial L}{\partial \dot\varphi} = m r^2 \dot\varphi + q A_\varphi r = \text{const}.
$$

Trong đó $A_\varphi$ là thành phần góc của thế vector $\mathbf{A}$ (định nghĩa $\mathbf{B} = \nabla\times\mathbf{A}$).

**Bước 2 — Với từ trường đều $\mathbf{B} = B\hat{\mathbf{z}}$:** Chọn $\mathbf{A} = \frac{1}{2}B r\hat{\boldsymbol{\varphi}}$ (kiểm tra: $\nabla\times\mathbf{A} = B\hat{\mathbf{z}}$ ✓). Vậy $A_\varphi = Br/2$, và:

$$
p_\varphi = m r^2\dot\varphi + \frac{qB r^2}{2} = \text{const}.
$$

Tức là:

$$
L_z + \frac{qB r^2}{2} = \text{const},
$$

trong đó $L_z = m r^2\dot\varphi$ là mômen động lượng cơ học.

**Không phải công thức riêng.** Là **bảo toàn mômen động lượng tổng quát hóa** khi có từ trường — hệ quả của đối xứng trục (máy #1) + bảo toàn (máy #4).

## 6.5. Nhiệt $\frac{1}{2}C\xi^2$ khi nạp tụ qua nguồn (D.9)

**Bài toán:** Tụ $C$ ban đầu không tích điện, nạp qua nguồn điện áp $\xi$ (qua điện trở $R$ bất kỳ). Tính nhiệt toả.

**Giải bằng Tầng 3 + máy #4:**

**Bước 1 — Công nguồn cấp:** Nguồn giữ $U = \xi$ cố định. Điện tích cuối: $Q = C\xi$. Công nguồn:

$$
W_{\text{nguồn}} = \int \xi\,dq = \xi\cdot Q = C\xi^2.
$$

**Bước 2 — Năng lượng tụ nhận:**

$$
W_{\text{tụ}} = \frac{1}{2}CU^2 = \frac{1}{2}C\xi^2.
$$

**Bước 3 — Bảo toàn năng lượng (máy #4):**

$$
W_{\text{nguồn}} = W_{\text{tụ}} + Q_{\text{nhiệt}} \;\Longrightarrow\; Q_{\text{nhiệt}} = C\xi^2 - \frac{1}{2}C\xi^2 = \frac{1}{2}C\xi^2.
$$

**Không phụ thuộc $R$** — vì $R$ không xuất hiện trong hai số hạng trên. $R$ chỉ quyết định **tốc độ** nạp (thời gian), không quyết định **tổng** nhiệt.

---

# TỔNG KẾT — MỘT CÂU

> **5 phương trình (Maxwell tích phân + Lorentz) + 4 máy suy luận (đối xứng, chồng chất, tính duy nhất, bảo toàn) + 1 tích phân năng lượng + phép gần đúng "gộp thông số" = toàn bộ file lớn.**

Mọi công thức cụ thể là một lần áp dụng có chủ đích của bộ gốc này vào một hình học/điều kiện cụ thể. **Hãy luyện suy lại chứ đừng thuộc lòng.**

---

## LỜI CUỐI VỀ KÝ HIỆU VÀ NSA

Với quy ước của bạn:

- $dy(t)/dt$ — luôn có biến độc lập.
- $F(x(t),t)$ — phân biệt rõ với $F(x(t))$; dùng $\partial/\partial t$ cho đạo hàm riêng, $d/dt$ cho đạo hàm toàn phần.
- Không tham số — mọi thứ là hàm của $t$ (hoặc hàm đa biến có $t$ là một biến).
- $dS, dl, dV, dt$ — infinitesimal theo nghĩa NSA: thực sự $> 0$, nhỏ hơn mọi số thực dương, và $dx/2$ vẫn là infinitesimal (không có "ngắn nhất").

Khi bạn viết $\oiint \mathbf{E}(t)\cdot d\mathbf{S}$, bạn đang thực sự làm một **tổng hyperfinite** (theo NSA) trên vô số mảnh infinitesimal — đó là lý do trực giác "pixel màn hình" của bạn đúng. Và khi bạn viết $d\Phi_B(t)/dt$, bạn đang lấy **standard part** của tỉ số $\Delta\Phi_B/\Delta t$ với $\Delta t$ infinitesimal — đó là lý do ký hiệu Leibniz $d/dt$ không hề "mơ hồ" nếu bạn nhớ nó là standard part của một tỉ số hyperreal.

**Chúc bạn suy luận vui vẻ.** Bộ gốc này đủ để tái tạo toàn bộ thư viện — không cần nhớ 150 công thức.
