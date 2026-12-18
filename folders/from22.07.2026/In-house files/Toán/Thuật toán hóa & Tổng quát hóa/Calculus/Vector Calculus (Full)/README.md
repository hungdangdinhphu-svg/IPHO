
**1. Div (Divergence) là gì, trả về cái gì, vì sao?**

Là gì: Mức độ tỏa ra hay hút vào của trường vectơ tại đúng một điểm.

Trả về cái gì: Một số vô hướng (một con số thực, có thể dương, âm hoặc $0$) tại mỗi điểm.

Vì sao: Một vectơ ở một điểm chỉ cho biết mũi tên trỏ đi đâu; muốn biết xung quanh điểm đó mũi tên đang bung ra xa hay dồn lại gần, bạn phải so sánh giá trị thành phần của nó giữa hai phía đối diện dọc theo từng trục (tức là lấy đạo hàm riêng $\frac{\partial F_x}{\partial x} + \frac{\partial F_y}{\partial y} + \frac{\partial F_z}{\partial z}$).

$> 0$: Tỏa ra nhiều hơn hút vào (có "nguồn").$< 0$: Hút vào nhiều hơn tỏa ra (có "bể hút").$= 0$: Cân bằng, vào bao nhiêu ra bấy nhiêu.

**2. Curl là gì, trả về cái gì, vì sao?**

Là gì: Mức độ xoáy vòng cục bộ của trường vectơ quanh một điểm.

Trả về cái gì: Một vectơ (trong không gian 3D) tại mỗi điểm.

Vì sao: Nếu đặt một cái chong chóng nhỏ xíu tại một điểm trong dòng chảy của trường vectơ, dòng chảy có thể làm nó quay. Để mô tả độ mạnh của vòng xoáy lẫn mặt phẳng/trục quay trong không gian 3D, một con số là không đủ — cần một vectơ (hướng của vectơ curl chỉ trục quay theo quy tắc nắm tay phải, độ dài cho biết độ mạnh của độ xoáy). Trong 3D nó có dạng:

$$\operatorname{curl}\mathbf{F} = \left(\frac{\partial F_z}{\partial y} - \frac{\partial F_y}{\partial z},\ \frac{\partial F_x}{\partial z} - \frac{\partial F_z}{\partial x},\ \frac{\partial F_y}{\partial x} - \frac{\partial F_x}{\partial y}\right)$$

Vì sao lại là hiệu chéo (như $\frac{\partial F_y}{\partial x} - \frac{\partial F_x}{\partial y}$)? Vì để tạo thành một vòng quay trong mặt phẳng $(x, y)$, tốc độ dòng chảy theo $y$ phải thay đổi khi dịch sang $x$, trừ đi cách dòng chảy theo $x$ thay đổi khi dịch lên $y$.


---

https://share.gemini.google/Y1KH5IGOdjg3

https://chat.deepseek.com/share/hi57isoqujye3rk35k

https://vi.wikipedia.org/wiki/T%C3%ADch_ph%C3%A2n_%C4%91%C6%B0%E1%BB%9Dng#/media/T%E1%BA%ADp_tin:Line_integral_of_scalar_field.gif

# GIẢI TÍCH VECTOR (VECTOR CALCULUS)

> Tài liệu tổng hợp đầy đủ theo chương trình chuẩn (tương ứng Chương 16 – Stewart, *Calculus*), bao gồm lý thuyết, công thức, định lý và ví dụ minh họa cho từng phần.

---

## Mục lục

1. [Trường Vector (Vector Fields)](#1-trường-vector-vector-fields)
2. [Tích phân Đường (Line Integrals)](#2-tích-phân-đường-line-integrals)
3. [Định lý Cơ bản cho Tích phân Đường](#3-định-lý-cơ-bản-cho-tích-phân-đường)
4. [Định lý Green](#4-định-lý-green)
5. [Curl (Rota) và Divergence (Dive)](#5-curl-rota-và-divergence-dive)
6. [Mặt Tham số hóa và Diện tích](#6-mặt-tham-số-hóa-và-diện-tích)
7. [Tích phân Mặt (Surface Integrals)](#7-tích-phân-mặt-surface-integrals)
8. [Định lý Stokes](#8-định-lý-stokes)
9. [Định lý Divergence (Gauss)](#9-định-lý-divergence-gauss)
10. [Tổng kết & Bảng công thức](#10-tổng-kết--bảng-công-thức)

---

## 1. Trường Vector (Vector Fields)

### 1.1 Định nghĩa

Một **trường vector** trên $\mathbb{R}^2$ (hoặc $\mathbb{R}^3$) là một hàm $\mathbf{F}$ gán cho mỗi điểm $(x,y)$ (hoặc $(x,y,z)$) một **vector** $\mathbf{F}(x,y)$:

$$\mathbf{F}(x,y) = P(x,y)\,\mathbf{i} + Q(x,y)\,\mathbf{j}$$

$$\mathbf{F}(x,y,z) = P(x,y,z)\,\mathbf{i} + Q(x,y,z)\,\mathbf{j} + R(x,y,z)\,\mathbf{k}$$

Trong đó $P, Q, R$ là các **hàm vô hướng** (scalar field), gọi là các **hàm thành phần** của $\mathbf{F}$.

**Ý nghĩa vật lý:** trường vận tốc của chất lỏng, trường lực hấp dẫn, trường lực tĩnh điện, trường gradient...

### 1.2 Trường Gradient

Nếu $f$ là hàm nhiều biến khả vi thì **gradient** của nó:

$$\nabla f(x,y,z) = f_x\,\mathbf{i} + f_y\,\mathbf{j} + f_z\,\mathbf{k}$$

là một trường vector, gọi là **trường vector gradient**.

**Định nghĩa trường bảo toàn (conservative field):** $\mathbf{F}$ được gọi là trường vector bảo toàn nếu nó là gradient của một hàm vô hướng nào đó, tức tồn tại $f$ sao cho $\mathbf{F} = \nabla f$. Hàm $f$ được gọi là **hàm thế vị** (potential function) của $\mathbf{F}$.

### 1.3 Ví dụ minh họa

**Ví dụ:** Trường vector $\mathbf{F}(x,y) = -y\,\mathbf{i} + x\,\mathbf{j}$ — mỗi vector vuông góc với bán kính vector tại điểm đó, độ lớn bằng khoảng cách tới gốc tọa độ → mô tả chuyển động quay quanh gốc tọa độ.

---

## 2. Tích phân Đường (Line Integrals)

### 2.1 Tích phân đường của hàm vô hướng

Cho đường cong trơn $C$ tham số hóa bởi $\mathbf{r}(t) = (x(t), y(t))$, $a \le t \le b$. Tích phân đường của $f$ dọc $C$:

$$\int_C f(x,y)\,ds = \int_a^b f(x(t), y(t))\sqrt{\left(\frac{dx}{dt}\right)^2 + \left(\frac{dy}{dt}\right)^2}\,dt$$

Với $ds = |\mathbf{r}'(t)|\,dt$ là vi phân độ dài cung.

**Tích phân theo $x$ và theo $y$:**

$$\int_C f(x,y)\,dx = \int_a^b f(x(t),y(t))\,x'(t)\,dt, \qquad \int_C f(x,y)\,dy = \int_a^b f(x(t),y(t))\,y'(t)\,dt$$

**Tính chất:** Nếu $C$ gồm nhiều đoạn trơn $C_1, C_2, \dots, C_n$ nối tiếp nhau thì:

$$\int_C f\,ds = \int_{C_1} f\,ds + \int_{C_2} f\,ds + \cdots + \int_{C_n} f\,ds$$

### 2.2 Tích phân đường trong không gian

Tương tự với $\mathbf{r}(t) = (x(t), y(t), z(t))$:

$$\int_C f(x,y,z)\,ds = \int_a^b f(\mathbf{r}(t))\,|\mathbf{r}'(t)|\,dt$$

### 2.3 Tích phân đường của trường vector

Cho $\mathbf{F}$ là trường vector liên tục xác định trên $C$. Tích phân đường của $\mathbf{F}$ dọc $C$ (thường biểu diễn **công** sinh ra khi di chuyển một hạt dọc $C$ trong trường lực $\mathbf{F}$):

$$\int_C \mathbf{F} \cdot d\mathbf{r} = \int_a^b \mathbf{F}(\mathbf{r}(t)) \cdot \mathbf{r}'(t)\,dt = \int_C \mathbf{F} \cdot \mathbf{T}\,ds$$

Trong đó $\mathbf{T}$ là vector tiếp tuyến đơn vị. Nếu $\mathbf{F} = P\,\mathbf{i} + Q\,\mathbf{j} + R\,\mathbf{k}$:

$$\int_C \mathbf{F}\cdot d\mathbf{r} = \int_C P\,dx + Q\,dy + R\,dz$$

**Lưu ý quan trọng:** Tích phân đường của trường vector phụ thuộc vào **hướng** của $C$: $\int_{-C} \mathbf{F}\cdot d\mathbf{r} = -\int_C \mathbf{F}\cdot d\mathbf{r}$, trong khi tích phân đường của hàm vô hướng thì **không** phụ thuộc hướng.

### 2.4 Ví dụ

Tính $\int_C \mathbf{F}\cdot d\mathbf{r}$ với $\mathbf{F}(x,y) = xy\,\mathbf{i} + y^2\,\mathbf{j}$, $C: \mathbf{r}(t) = (t^2, t^3)$, $0\le t\le 1$.

- $\mathbf{r}'(t) = (2t, 3t^2)$
- $\mathbf{F}(\mathbf{r}(t)) = (t^2\cdot t^3, t^6) = (t^5, t^6)$
- $\mathbf{F}\cdot\mathbf{r}' = 2t^6 + 3t^8$
- $\int_0^1 (2t^6 + 3t^8)\,dt = \dfrac{2}{7} + \dfrac{1}{3} = \dfrac{13}{21}$

---

## 3. Định lý Cơ bản cho Tích phân Đường

### 3.1 Định lý Cơ bản (Fundamental Theorem for Line Integrals)

Cho $C$ là đường cong trơn từng khúc nằm trong miền $D$, với $\mathbf{r}(t)$, $a \le t \le b$, điểm đầu $A = \mathbf{r}(a)$ và điểm cuối $B = \mathbf{r}(b)$. Nếu $f$ khả vi và $\nabla f$ liên tục trên $C$ thì:

$$\int_C \nabla f \cdot d\mathbf{r} = f(B) - f(A)$$

**Ý nghĩa:** Tích phân đường của trường gradient chỉ phụ thuộc điểm đầu và điểm cuối, **không** phụ thuộc đường đi.

### 3.2 Tính độc lập đường đi (Independence of Path)

$\int_C \mathbf{F}\cdot d\mathbf{r}$ được gọi là **độc lập đường đi** trong miền $D$ nếu $\int_{C_1}\mathbf{F}\cdot d\mathbf{r} = \int_{C_2}\mathbf{F}\cdot d\mathbf{r}$ với mọi đường $C_1, C_2$ có cùng điểm đầu, điểm cuối trong $D$.

**Định lý:** $\int_C \mathbf{F}\cdot d\mathbf{r}$ độc lập đường đi trong $D$ (mở, liên thông) $\iff$ $\int_C \mathbf{F}\cdot d\mathbf{r} = 0$ với mọi đường cong **đóng** $C$ trong $D$.

**Định lý:** Nếu $\mathbf{F}$ liên tục trên miền mở liên thông $D$ và $\int_C\mathbf{F}\cdot d\mathbf{r}$ độc lập đường đi trong $D$, thì $\mathbf{F}$ là trường vector bảo toàn, tức tồn tại $f$ với $\mathbf{F}=\nabla f$.

### 3.3 Điều kiện nhận biết trường bảo toàn

Nếu $\mathbf{F} = P\,\mathbf{i} + Q\,\mathbf{j}$ là trường bảo toàn, với $P, Q$ có đạo hàm riêng cấp 1 liên tục trên miền mở $D$ thì trên $D$:

$$\frac{\partial P}{\partial y} = \frac{\partial Q}{\partial x}$$

**Định lý đảo (quan trọng):** Nếu $P, Q$ có đạo hàm riêng liên tục trên miền **mở, đơn liên** (simply-connected) $D$, và $\dfrac{\partial P}{\partial y} = \dfrac{\partial Q}{\partial x}$ trên toàn $D$, thì $\mathbf{F}$ là trường bảo toàn.

> **Miền đơn liên**: miền liên thông mà mọi đường cong đóng đơn trong nó đều có thể co lại thành 1 điểm mà không ra khỏi miền (không có "lỗ thủng").

### 3.4 Cách tìm hàm thế vị $f$

Giải hệ $f_x = P$, $f_y = Q$ (và $f_z = R$ trong không gian) bằng cách lấy tích phân từng phần rồi so khớp đạo hàm riêng.

**Ví dụ:** $\mathbf{F}(x,y) = (3+2xy)\,\mathbf{i} + (x^2-3y^2)\,\mathbf{j}$.

Kiểm tra: $P_y = 2x = Q_x$ ✓ → $\mathbf{F}$ bảo toàn.

- $f_x = 3+2xy \Rightarrow f = 3x + x^2y + g(y)$
- $f_y = x^2 + g'(y) = x^2 - 3y^2 \Rightarrow g'(y) = -3y^2 \Rightarrow g(y) = -y^3 + K$

Vậy $f(x,y) = 3x + x^2y - y^3 + K$.

### 3.5 Định luật bảo toàn năng lượng

Trong trường lực bảo toàn $\mathbf{F} = -\nabla p$ ($p$: thế năng), tổng động năng + thế năng là hằng số dọc theo quỹ đạo chuyển động — đây là nguồn gốc tên gọi "trường bảo toàn".

---

## 4. Định lý Green

### 4.1 Phát biểu

Cho $C$ là đường cong **đóng, đơn, trơn từng khúc**, hướng dương (ngược chiều kim đồng hồ), biên của miền $D$. Nếu $P, Q$ có đạo hàm riêng liên tục trên một miền mở chứa $D$ thì:

$$\oint_C P\,dx + Q\,dy = \iint_D \left(\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}\right)dA$$

### 4.2 Ứng dụng tính diện tích

Chọn $P, Q$ sao cho $Q_x - P_y = 1$, ví dụ $P=0, Q=x$ hoặc $P=-y, Q=0$ hoặc đối xứng $P=-y/2, Q=x/2$:

$$A = \oint_C x\,dy = -\oint_C y\,dx = \frac{1}{2}\oint_C x\,dy - y\,dx$$

### 4.3 Mở rộng cho miền không đơn liên

Với miền $D$ có biên gồm nhiều đường cong (ví dụ miền có lỗ thủng), định lý Green vẫn áp dụng được nếu biên ngoài lấy hướng dương, biên trong (các lỗ) lấy hướng âm (để miền $D$ luôn nằm "bên trái" khi đi dọc biên).

### 4.4 Ví dụ

Tính $\oint_C xy^2\,dx + x^2y\,dy$ với $C$ là biên hình vuông $[0,1]\times[0,1]$ hướng dương.

$Q_x - P_y = 2xy - 2xy = 0 \Rightarrow \oint_C \mathbf{F}\cdot d\mathbf{r} = 0$.

---

## 5. Curl (Rota) và Divergence (Dive)

### 5.1 Toán tử Nabla

$$\nabla = \frac{\partial}{\partial x}\mathbf{i} + \frac{\partial}{\partial y}\mathbf{j} + \frac{\partial}{\partial z}\mathbf{k}$$

### 5.2 Curl (Rota)

Với $\mathbf{F} = P\mathbf{i}+Q\mathbf{j}+R\mathbf{k}$:

$$\text{curl}\,\mathbf{F} = \nabla \times \mathbf{F} = \left(\frac{\partial R}{\partial y}-\frac{\partial Q}{\partial z}\right)\mathbf{i} + \left(\frac{\partial P}{\partial z}-\frac{\partial R}{\partial x}\right)\mathbf{j} + \left(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\right)\mathbf{k}$$

Dễ nhớ dưới dạng định thức:

$$\text{curl}\,\mathbf{F} = \begin{vmatrix} \mathbf{i} & \mathbf{j} & \mathbf{k} \\ \partial/\partial x & \partial/\partial y & \partial/\partial z \\ P & Q & R \end{vmatrix}$$

**Ý nghĩa:** đo mức độ "xoáy" (quay) của trường tại một điểm.

**Định lý:** Nếu $f$ có đạo hàm riêng cấp 2 liên tục thì $\text{curl}(\nabla f) = \mathbf{0}$. Do đó: *mọi trường bảo toàn đều có curl bằng 0* (điều kiện cần).

**Định lý (đảo, trên miền đơn liên):** Nếu $\mathbf{F}$ xác định trên toàn $\mathbb{R}^3$, có đạo hàm riêng liên tục và $\text{curl}\,\mathbf{F} = \mathbf{0}$ thì $\mathbf{F}$ là trường bảo toàn.

### 5.3 Divergence (Dive)

$$\text{div}\,\mathbf{F} = \nabla\cdot\mathbf{F} = \frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y} + \frac{\partial R}{\partial z}$$

Kết quả là **hàm vô hướng**. Ý nghĩa: đo "tốc độ giãn nở/nguồn phát" của trường tại một điểm (nguồn nếu div > 0, hút/rò nếu div < 0).

**Định lý:** $\text{div}(\text{curl}\,\mathbf{F}) = 0$ với mọi trường $\mathbf{F}$ có đạo hàm riêng cấp 2 liên tục.

### 5.4 Toán tử Laplace

$$\nabla^2 f = \text{div}(\nabla f) = \frac{\partial^2 f}{\partial x^2} + \frac{\partial^2 f}{\partial y^2} + \frac{\partial^2 f}{\partial z^2}$$

### 5.5 Dạng vector của định lý Green

$$\oint_C \mathbf{F}\cdot d\mathbf{r} = \iint_D (\text{curl}\,\mathbf{F})\cdot\mathbf{k}\,dA \qquad \oint_C \mathbf{F}\cdot\mathbf{n}\,ds = \iint_D \text{div}\,\mathbf{F}(x,y)\,dA$$

---

## 6. Mặt Tham số hóa và Diện tích

### 6.1 Mặt tham số hóa

Một mặt $S$ được cho bởi hàm vector 2 biến:

$$\mathbf{r}(u,v) = x(u,v)\,\mathbf{i} + y(u,v)\,\mathbf{j} + z(u,v)\,\mathbf{k}, \quad (u,v)\in D$$

**Ví dụ điển hình:**
- Mặt cầu bán kính $a$: $\mathbf{r}(\phi,\theta) = a\sin\phi\cos\theta\,\mathbf{i} + a\sin\phi\sin\theta\,\mathbf{j} + a\cos\phi\,\mathbf{k}$
- Mặt trụ: $\mathbf{r}(\theta,z) = a\cos\theta\,\mathbf{i} + a\sin\theta\,\mathbf{j} + z\,\mathbf{k}$
- Đồ thị hàm $z=f(x,y)$: $\mathbf{r}(x,y) = x\,\mathbf{i} + y\,\mathbf{j} + f(x,y)\,\mathbf{k}$

### 6.2 Mặt phẳng tiếp xúc & vector pháp tuyến

Tại điểm $(u_0, v_0)$, hai vector tiếp tuyến:

$$\mathbf{r}_u = \frac{\partial x}{\partial u}\mathbf{i}+\frac{\partial y}{\partial u}\mathbf{j}+\frac{\partial z}{\partial u}\mathbf{k}, \qquad \mathbf{r}_v = \frac{\partial x}{\partial v}\mathbf{i}+\frac{\partial y}{\partial v}\mathbf{j}+\frac{\partial z}{\partial v}\mathbf{k}$$

**Mặt trơn (smooth)** tại điểm nếu $\mathbf{r}_u \times \mathbf{r}_v \ne \mathbf{0}$ — vector pháp tuyến tại điểm đó là $\mathbf{r}_u\times\mathbf{r}_v$.

### 6.3 Diện tích mặt tham số hóa

$$A(S) = \iint_D |\mathbf{r}_u \times \mathbf{r}_v|\,dA$$

**Trường hợp đồ thị $z=f(x,y)$:**

$$A(S) = \iint_D \sqrt{1+\left(\frac{\partial z}{\partial x}\right)^2+\left(\frac{\partial z}{\partial y}\right)^2}\,dA$$

### 6.4 Ví dụ: Diện tích mặt cầu

$|\mathbf{r}_\phi \times \mathbf{r}_\theta| = a^2\sin\phi$, nên:

$$A = \int_0^{2\pi}\int_0^\pi a^2\sin\phi\,d\phi\,d\theta = 4\pi a^2$$

---

## 7. Tích phân Mặt (Surface Integrals)

### 7.1 Tích phân mặt của hàm vô hướng

$$\iint_S f(x,y,z)\,dS = \iint_D f(\mathbf{r}(u,v))\,|\mathbf{r}_u\times\mathbf{r}_v|\,dA$$

Trường hợp $z=g(x,y)$:

$$\iint_S f\,dS = \iint_D f(x,y,g(x,y))\sqrt{1+g_x^2+g_y^2}\,dA$$

### 7.2 Mặt định hướng (Oriented Surfaces)

Mặt $S$ gọi là **định hướng được (orientable)** nếu có thể chọn một trường vector pháp tuyến đơn vị $\mathbf{n}$ liên tục trên toàn $S$ (ví dụ: *dải Möbius* **không** định hướng được).

Với mặt kín, quy ước **hướng dương** là pháp tuyến hướng ra ngoài.

### 7.3 Tích phân mặt của trường vector (Thông lượng – Flux)

$$\iint_S \mathbf{F}\cdot d\mathbf{S} = \iint_S \mathbf{F}\cdot\mathbf{n}\,dS = \iint_D \mathbf{F}(\mathbf{r}(u,v))\cdot(\mathbf{r}_u\times\mathbf{r}_v)\,dA$$

Đại lượng này gọi là **thông lượng (flux)** của $\mathbf{F}$ qua $S$.

**Trường hợp $z=g(x,y)$, hướng lên trên:**

$$\iint_S \mathbf{F}\cdot d\mathbf{S} = \iint_D \left(-P\frac{\partial g}{\partial x} - Q\frac{\partial g}{\partial y} + R\right)dA$$

### 7.4 Ví dụ

Tính thông lượng của $\mathbf{F} = z\,\mathbf{i} + y\,\mathbf{j} + x\,\mathbf{k}$ qua mặt cầu đơn vị hướng ra ngoài.

Dùng tham số hóa cầu: kết quả tính được $\iint_S \mathbf{F}\cdot d\mathbf{S} = \dfrac{4\pi}{3}$ (có thể kiểm chứng nhanh hơn bằng định lý Divergence ở Mục 9).

---

## 8. Định lý Stokes

### 8.1 Phát biểu

Cho $S$ là mặt định hướng, trơn từng khúc, có biên là đường cong $C$ đóng, đơn, trơn từng khúc, với **hướng dương** (theo quy tắc bàn tay phải: nếu ngón cái chỉ theo pháp tuyến $\mathbf{n}$ thì các ngón còn lại chỉ chiều đi dọc $C$). Nếu $\mathbf{F}$ có các thành phần với đạo hàm riêng liên tục trên một miền mở chứa $S$:

$$\oint_C \mathbf{F}\cdot d\mathbf{r} = \iint_S \text{curl}\,\mathbf{F}\cdot d\mathbf{S}$$

**Ý nghĩa:** Định lý Green là trường hợp đặc biệt của định lý Stokes khi $S$ nằm phẳng trong mặt $xy$.

### 8.2 Ứng dụng

- Chuyển tích phân đường khó thành tích phân mặt dễ hơn (hoặc ngược lại).
- Nếu $C$ là biên của **nhiều** mặt $S_1, S_2$ khác nhau (cùng hướng phù hợp) thì $\iint_{S_1}\text{curl}\,\mathbf{F}\cdot d\mathbf{S} = \iint_{S_2}\text{curl}\,\mathbf{F}\cdot d\mathbf{S}$ — chọn mặt tính toán đơn giản nhất.

### 8.3 Ví dụ

Tính $\oint_C \mathbf{F}\cdot d\mathbf{r}$ với $\mathbf{F} = -y^2\mathbf{i} + x\mathbf{j} + z^2\mathbf{k}$, $C$ là giao của mặt trụ $x^2+y^2=1$ và mặt phẳng $y+z=2$, hướng ngược chiều kim đồng hồ nhìn từ trên xuống.

$\text{curl}\,\mathbf{F} = (0,0,1+2y)$. Chọn $S$ là phần mặt phẳng $y+z=2$ nằm trong trụ, pháp tuyến hướng lên: $\mathbf{r}_x\times\mathbf{r}_y = (0,1,1)$.

$$\oint_C \mathbf{F}\cdot d\mathbf{r} = \iint_{x^2+y^2\le 1} (1+2y)\,dA = \pi$$

(vì $\iint 2y\,dA = 0$ do đối xứng, $\iint 1\,dA = \pi$).

---

## 9. Định lý Divergence (Gauss)

### 9.1 Phát biểu

Cho $E$ là miền **rắn đơn giản** (solid region) trong $\mathbb{R}^3$, biên là mặt kín $S$ với hướng dương (pháp tuyến hướng ra ngoài). Nếu các thành phần của $\mathbf{F}$ có đạo hàm riêng liên tục trên miền mở chứa $E$:

$$\iint_S \mathbf{F}\cdot d\mathbf{S} = \iiint_E \text{div}\,\mathbf{F}\,dV$$

### 9.2 Ý nghĩa vật lý

Thông lượng ra khỏi mặt kín $S$ bằng tổng "lượng phát sinh" (nguồn) bên trong $E$ — nền tảng cho định luật Gauss trong điện từ học, phương trình liên tục trong cơ học chất lỏng.

### 9.3 Ví dụ

Tính thông lượng của $\mathbf{F} = xy\,\mathbf{i} + (y^2+e^{xz^2})\,\mathbf{j} + \sin(xy)\,\mathbf{k}$ qua biên của miền $E$ giới hạn bởi parabol $z=1-x^2$ (giữa) và các mặt phẳng tọa độ.

$\text{div}\,\mathbf{F} = y + 2y + 0 = 3y$. Nếu $E$ đối xứng qua mặt phẳng $y=0$... (tùy miền cụ thể, kỹ thuật là chuyển sang tính $\iiint_E 3y\,dV$ bằng tích phân bội — đơn giản hơn nhiều so với tính trực tiếp 3-4 mặt tích phân mặt).

**Ví dụ chuẩn:** Với $\mathbf{F}=z\mathbf{i}+y\mathbf{j}+x\mathbf{k}$ qua mặt cầu đơn vị: $\text{div}\,\mathbf{F}=1$, nên

$$\iint_S \mathbf{F}\cdot d\mathbf{S} = \iiint_E 1\,dV = \frac{4}{3}\pi(1)^3 = \frac{4\pi}{3}$$

(khớp với kết quả tính trực tiếp ở Mục 7.4).

---

## 10. Tổng kết & Bảng công thức

### 10.1 Bộ ba định lý lớn — "Họ hàng" của Định lý cơ bản của Giải tích

| Định lý | Miền | Biên | Công thức |
|---|---|---|---|
| **Fundamental Theorem (đường)** | Đường cong $C$ | 2 điểm đầu/cuối | $\int_C \nabla f\cdot d\mathbf{r} = f(B)-f(A)$ |
| **Green** | Miền phẳng $D$ | Đường cong đóng $C$ | $\oint_C P\,dx+Q\,dy = \iint_D (Q_x-P_y)\,dA$ |
| **Stokes** | Mặt cong $S$ | Đường cong đóng $C$ | $\oint_C \mathbf{F}\cdot d\mathbf{r} = \iint_S \text{curl}\,\mathbf{F}\cdot d\mathbf{S}$ |
| **Divergence (Gauss)** | Khối $E$ | Mặt kín $S$ | $\iint_S \mathbf{F}\cdot d\mathbf{S} = \iiint_E \text{div}\,\mathbf{F}\,dV$ |

Tất cả đều có chung một tinh thần: **tích phân của "đạo hàm" trên một miền = tích phân của hàm gốc trên biên của miền đó.**

### 10.2 Bảng công thức nhanh

| Đại lượng | Công thức |
|---|---|
| Trường gradient | $\nabla f = f_x\mathbf{i}+f_y\mathbf{j}+f_z\mathbf{k}$ |
| Tích phân đường (vô hướng) | $\int_C f\,ds = \int_a^b f(\mathbf{r}(t))\|\mathbf{r}'(t)\|dt$ |
| Tích phân đường (trường vector) | $\int_C \mathbf{F}\cdot d\mathbf{r} = \int_a^b \mathbf{F}(\mathbf{r}(t))\cdot\mathbf{r}'(t)\,dt$ |
| Điều kiện trường bảo toàn (2D) | $P_y = Q_x$ |
| Curl | $\nabla\times\mathbf{F}$ |
| Divergence | $\nabla\cdot\mathbf{F}$ |
| Diện tích mặt tham số | $\iint_D \|\mathbf{r}_u\times\mathbf{r}_v\|\,dA$ |
| Thông lượng | $\iint_S \mathbf{F}\cdot d\mathbf{S}$ |

### 10.3 Lưu đồ chọn công cụ giải bài tập

```mermaid
graph TD
    A["Bài toán giải tích vector"] --> B{"Tích phân đường trên C đóng?"}
    B -- "Có, trong mặt phẳng" --> C["Dùng định lý Green"]
    B -- "Có, trong không gian, C là biên mặt S" --> D["Dùng định lý Stokes"]
    B -- "Không, C hở, F bảo toàn?" --> E["Dùng Fundamental Theorem: f(B)-f(A)"]
    A --> F{"Tích phân mặt (thông lượng) qua S?"}
    F -- "S là mặt kín, biên khối E" --> G["Dùng định lý Divergence"]
    F -- "S hở" --> H["Tính trực tiếp qua tham số hóa"]
```

### 10.4 Lời khuyên khi học

1. Luôn kiểm tra **điều kiện định hướng** (hướng đường cong / pháp tuyến mặt) trước khi áp dụng định lý — sai hướng sẽ sai dấu.
2. Khi gặp tích phân mặt/đường **phức tạp**, luôn tự hỏi: "có thể dùng Green/Stokes/Divergence để đổi sang miền dễ tính hơn không?"
3. Ghi nhớ: **curl = 0** là điều kiện cần (và đủ trên miền đơn liên) để trường bảo toàn; **div(curl F) = 0** luôn đúng — dùng để kiểm tra tính toán.
4. Luyện tập tham số hóa mặt (cầu, trụ, nón, mặt phẳng, đồ thị hàm) thật thành thạo — đây là bước hay sai nhất.

---

*Tài liệu biên soạn dựa trên cấu trúc chương trình Giải tích Vector chuẩn (Chương "Vector Calculus"). Phù hợp để ôn tập, dạy học hoặc tra cứu nhanh công thức.*


---

---

# GIẢI TÍCH VECTOR — HIỂU TẬN GỐC, LÀM TẬN CÙNG

> **Tinh thần của tài liệu này:** Kế thừa triết lý ký hiệu từ file thứ nhất của bạn — *"không dùng tham số, chỉ dùng biến độc lập và hàm; chỉ dùng ký hiệu Leibniz"*. Trong Giải tích Vector, "biến độc lập" mở rộng thành: tọa độ không gian $(x,y,z)$, tham số đường $t$, tham số mặt $(u,v)$. Nguyên tắc bất di bất dịch: **luôn viết rõ cái gì phụ thuộc cái gì**.

---

# PHẦN 0 — TRIẾT LÝ KÝ HIỆU (áp dụng cho Giải tích Vector)

## 0.1 Vì sao ký hiệu là "bẫy" trong Giải tích?

Trong Giải tích 1 biến, ta có hàm $y = y(t)$. Ký hiệu $dy/dt$ là *tỉ số của hai vi phân*, không phải "dấu gạch chéo". Nhưng trong Giải tích Vector, có **ba loại biến độc lập** cùng tồn tại:

| Loại biến độc lập | Ký hiệu | Xuất hiện ở đâu |
|---|---|---|
| Tọa độ không gian | $x, y, z$ | Trường vector, đạo hàm riêng |
| Tham số đường | $t$ (hoặc $s$ = độ dài cung) | Đường cong $C$, tích phân đường |
| Tham số mặt | $u, v$ | Mặt $S$, tích phân mặt |

**Quy tắc vàng:** Khi viết một biểu thức, hãy tự hỏi: *"Cái gì là biến độc lập ở đây?"* và viết rõ.

- ❌ $d\mathbf{r}/dt$ (không rõ $\mathbf{r}$ là hàm của gì)
- ✅ $\mathbf{r}(t) = (x(t), y(t), z(t))$, và $\dfrac{d\mathbf{r}(t)}{dt} = \left(\dfrac{dx(t)}{dt}, \dfrac{dy(t)}{dt}, \dfrac{dz(t)}{dt}\right)$

- ❌ $\partial P/\partial y$ (không rõ $P$ là hàm của gì)
- ✅ $P = P(x,y,z)$, và $\dfrac{\partial P(x,y,z)}{\partial y}$ nghĩa là đạo hàm riêng theo biến thứ hai, giữ $x, z$ cố định.

## 0.2 Ba "cái bẫy" chết người

**Bẫy 1: Nhầm "biến" với "giá trị".**
$f(x,y) = x^2 + y^2$ là một *quy tắc*. $f(1,2) = 5$ là một *giá trị*. Khi viết $\nabla f$, đó là một *trường vector* (một hàm), không phải một vector cụ thể.

**Bẫy 2: Nhầm "trường vector" với "vector".**
$\mathbf{F}(x,y) = -y\,\mathbf{i} + x\,\mathbf{j}$ là một *quy tắc* gán mỗi điểm một vector. $\mathbf{F}(1,0) = \mathbf{j}$ là một *vector cụ thể* tại điểm $(1,0)$.

**Bẫy 3: Nhầm "hướng" với "chiều".**
Đường cong có *hai* hướng đi. Tích phân đường của trường vector *đổi dấu* khi đảo hướng; tích phân đường của hàm vô hướng *không đổi*. Đây là nguồn gốc của vô số lỗi dấu.

## 0.3 Cách viết chuẩn trong tài liệu này

Mọi bài giải sẽ bắt đầu bằng câu định nghĩa rõ ràng:

> *"Gọi $\mathbf{r}(t) = (x(t), y(t), z(t))$, $t \in [a,b]$ là hàm vector mô tả đường cong $C$ theo biến độc lập $t$..."*

---

# PHẦN 1 — TỪ ĐIỂN THUẬT NGỮ GỐC RỄ

Tôi sẽ đi từ gốc. Mỗi thuật ngữ được định nghĩa bằng ngôn ngữ thường, kèm "ý nghĩa vật lý" và "cái bẫy".

## 1.1 Hàm số (Function)

**Định nghĩa gốc:** Một quy tắc gán mỗi giá trị của biến độc lập cho **đúng một** giá trị của biến phụ thuộc.

- **Biến độc lập** (independent variable): cái ta *chủ động chọn*. Ký hiệu: $t$, $x$, $u$, $v$...
- **Biến phụ thuộc** (dependent variable): cái *tự động thay đổi* theo. Ký hiệu: $y(t)$, $f(x)$, $\mathbf{r}(t)$...

**Trong Giải tích Vector:** Một trường vector $\mathbf{F}(x,y,z)$ là một hàm gán mỗi bộ ba $(x,y,z)$ một vector 3 chiều. Biến độc lập là $(x,y,z)$; biến phụ thuộc là $\mathbf{F}$.

> **Bẫy:** Viết $\mathbf{F} = \mathbf{F}(x,y,z)$ nhưng đôi khi người ta lười viết $\mathbf{F}(x,y,z)$ và chỉ viết $\mathbf{F}$. Hãy luôn nhớ: $\mathbf{F}$ *là một hàm*, không phải một vector.

## 1.2 Trường vô hướng (Scalar Field)

**Định nghĩa gốc:** Một hàm gán mỗi điểm trong không gian một **số thực**.

- Ví dụ: nhiệt độ $T(x,y,z)$ tại mỗi điểm trong phòng; áp suất $p(x,y,z)$; thế năng $V(x,y,z)$.

**Ký hiệu:** $f: \mathbb{R}^3 \to \mathbb{R}$, $f = f(x,y,z)$.

## 1.3 Trường vector (Vector Field)

**Định nghĩa gốc:** Một hàm gán mỗi điểm trong không gian một **vector**.

$$\mathbf{F}(x,y,z) = P(x,y,z)\,\mathbf{i} + Q(x,y,z)\,\mathbf{j} + R(x,y,z)\,\mathbf{k}$$

- $P, Q, R$ là các **hàm thành phần** (component functions) — chúng là các trường vô hướng.
- **Ý nghĩa vật lý:** trường vận tốc chất lỏng $\mathbf{v}(x,y,z)$; trường lực hấp dẫn $\mathbf{g}(x,y,z)$; trường điện $\mathbf{E}(x,y,z)$.

> **Bẫy:** $\mathbf{F}(x,y,z)$ là *một hàm*, nhưng $\mathbf{F}(1,2,3)$ là *một vector cụ thể*. Đừng nhầm.

## 1.4 Gradient

**Định nghĩa gốc:** Cho $f = f(x,y,z)$ là trường vô hướng khả vi. **Gradient** của $f$ là trường vector:

$$\nabla f(x,y,z) = \frac{\partial f(x,y,z)}{\partial x}\,\mathbf{i} + \frac{\partial f(x,y,z)}{\partial y}\,\mathbf{j} + \frac{\partial f(x,y,z)}{\partial z}\,\mathbf{k}$$

- **Ý nghĩa hình học:** $\nabla f$ chỉ theo hướng *tăng nhanh nhất* của $f$; độ lớn $|\nabla f|$ là *tốc độ tăng nhanh nhất*.
- **Ý nghĩa vật lý:** Trong vật lý, lực bảo toàn $\mathbf{F} = -\nabla V$ (dấu trừ vì lực hướng về *giảm* thế năng).

> **Bẫy:** $\nabla f$ là một *hàm* (trường vector), không phải một vector tại một điểm. Viết $\nabla f(1,2,3)$ mới là vector cụ thể.

## 1.5 Trường bảo toàn (Conservative Field) và Hàm thế vị (Potential Function)

**Định nghĩa gốc:** $\mathbf{F}$ là **trường bảo toàn** nếu tồn tại một trường vô hướng $f$ sao cho:

$$\mathbf{F}(x,y,z) = \nabla f(x,y,z) \quad \text{với mọi } (x,y,z)$$

Hàm $f$ đó gọi là **hàm thế vị** của $\mathbf{F}$.

- **Ý nghĩa vật lý:** "Bảo toàn" vì công của lực $\mathbf{F}$ khi di chuyển từ $A$ đến $B$ chỉ phụ thuộc $A, B$, không phụ thuộc đường đi → năng lượng được bảo toàn.
- **Cái bẫy:** "Trường bảo toàn" là *tính chất toàn cục* (trên cả miền), không phải tại một điểm. Một trường có thể có $\text{curl} = 0$ tại mọi điểm nhưng *không* bảo toàn nếu miền có "lỗ thủng" (xem mục 1.9).

## 1.6 Đường cong (Curve), Tham số hóa (Parametrization), Vector tiếp tuyến (Tangent Vector)

**Định nghĩa gốc:** Một đường cong $C$ trong không gian là ảnh của một hàm vector liên tục:

$$\mathbf{r}(t) = x(t)\,\mathbf{i} + y(t)\,\mathbf{j} + z(t)\,\mathbf{k}, \quad t \in [a,b]$$

- $t$ là **tham số** (parameter) — biến độc lập của đường cong.
- **Vector tiếp tuyến** tại $t$: $\mathbf{r}'(t) = \dfrac{d\mathbf{r}(t)}{dt} = \left(\dfrac{dx(t)}{dt}, \dfrac{dy(t)}{dt}, \dfrac{dz(t)}{dt}\right)$.
- **Vector tiếp tuyến đơn vị:** $\mathbf{T}(t) = \dfrac{\mathbf{r}'(t)}{|\mathbf{r}'(t)|}$.

> **Bẫy:** Cùng một đường cong có *vô số* tham số hóa. Tích phân đường của hàm vô hướng *không* phụ thuộc tham số hóa; tích phân đường của trường vector *không* phụ thuộc tham số hóa nhưng *phụ thuộc hướng*.

## 1.7 Vi phân độ dài cung (Arc Length Element) $ds$

**Định nghĩa gốc:** Khi đi dọc đường cong một đoạn "vô cùng nhỏ" ứng với $dt$, độ dài cung là:

$$ds = |\mathbf{r}'(t)|\,dt = \sqrt{\left(\frac{dx(t)}{dt}\right)^2 + \left(\frac{dy(t)}{dt}\right)^2 + \left(\frac{dz(t)}{dt}\right)^2}\,dt$$

- **Ý nghĩa:** $ds$ là "thước đo" tự nhiên trên đường cong.
- **Trong vật lý:** $ds = v(t)\,dt$ nếu $t$ là thời gian và $\mathbf{r}(t)$ là quỹ đạo.

## 1.8 Tích phân đường (Line Integral)

Có **hai loại** — đây là nguồn gốc của mọi nhầm lẫn:

**Loại 1 — Tích phân đường của hàm vô hướng** (theo độ dài cung):

$$\int_C f(x,y,z)\,ds = \int_a^b f(\mathbf{r}(t))\,|\mathbf{r}'(t)|\,dt$$

- Kết quả: một **số**.
- **Không phụ thuộc hướng** của $C$.
- Ý nghĩa: khối lượng của dây có mật độ $f$.

**Loại 2 — Tích phân đường của trường vector** (theo vector):

$$\int_C \mathbf{F}\cdot d\mathbf{r} = \int_a^b \mathbf{F}(\mathbf{r}(t))\cdot \mathbf{r}'(t)\,dt = \int_C \mathbf{F}\cdot \mathbf{T}\,ds$$

- Kết quả: một **số** (công).
- **Phụ thuộc hướng:** $\int_{-C}\mathbf{F}\cdot d\mathbf{r} = -\int_C\mathbf{F}\cdot d\mathbf{r}$.
- Ý nghĩa: công của lực $\mathbf{F}$ dọc $C$.

> **Bẫy chết người:** Ký hiệu $\int_C \mathbf{F}\cdot d\mathbf{r}$ đôi khi được viết $\int_C P\,dx + Q\,dy + R\,dz$. Đây là *cùng một thứ*:
> $$\int_C P\,dx + Q\,dy + R\,dz = \int_a^b \left[P(\mathbf{r}(t))\frac{dx(t)}{dt} + Q(\mathbf{r}(t))\frac{dy(t)}{dt} + R(\mathbf{r}(t))\frac{dz(t)}{dt}\right]dt$$

## 1.9 Miền liên thông, Miền đơn liên (Simply-Connected Domain)

- **Miền liên thông** (connected): "một mảnh" — không bị chia cắt.
- **Miền đơn liên** (simply-connected): liên thông và *không có lỗ thủng* — mọi đường cong đóng trong miền đều co lại được về một điểm mà không ra khỏi miền.

| Miền | Liên thông? | Đơn liên? |
|---|---|---|
| Hình tròn đơn vị | ✅ | ✅ |
| Vành khăn $1 < x^2+y^2 < 4$ | ✅ | ❌ (có lỗ ở giữa) |
| $\mathbb{R}^2 \setminus \{(0,0)\}$ | ✅ | ❌ |
| Hai hình tròn rời nhau | ❌ | — |

> **Tại sao quan tâm?** Định lý "$\text{curl}\,\mathbf{F} = \mathbf{0} \Rightarrow \mathbf{F}$ bảo toàn" chỉ đúng trên miền **đơn liên**. Trên vành khăn, có những trường curl = 0 nhưng không bảo toàn (ví dụ $\mathbf{F} = (-y/(x^2+y^2),\, x/(x^2+y^2))$).

## 1.10 Định hướng (Orientation)

- **Đường cong:** có hai hướng đi. "Hướng dương" của biên miền phẳng $D$ là hướng sao cho miền $D$ nằm **bên trái** khi đi dọc biên → ngược chiều kim đồng hồ.
- **Mặt $S$:** có hai phía. Chọn một **vector pháp tuyến đơn vị** $\mathbf{n}$ liên tục → đó là định hướng. Với mặt kín, "hướng dương" là pháp tuyến **hướng ra ngoài**.
- **Mặt định hướng được** (orientable): chọn được $\mathbf{n}$ liên tục. Dải Möbius *không* định hướng được.

## 1.11 Curl (Rota) và Divergence (Dive)

**Curl** — đo mức "xoáy" (quay) của trường tại một điểm:

$$\text{curl}\,\mathbf{F} = \nabla \times \mathbf{F} = \begin{vmatrix} \mathbf{i} & \mathbf{j} & \mathbf{k} \\ \dfrac{\partial}{\partial x} & \dfrac{\partial}{\partial y} & \dfrac{\partial}{\partial z} \\ P & Q & R \end{vmatrix}$$

Kết quả là một **trường vector**.

**Divergence** — đo "độ giãn nở / nguồn phát" của trường tại một điểm:

$$\text{div}\,\mathbf{F} = \nabla\cdot\mathbf{F} = \frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y} + \frac{\partial R}{\partial z}$$

Kết quả là một **trường vô hướng**.

| | Curl | Divergence |
|---|---|---|
| Ký hiệu | $\nabla \times \mathbf{F}$ | $\nabla \cdot \mathbf{F}$ |
| Kết quả | Vector | Số (vô hướng) |
| Ý nghĩa | Độ xoáy | Độ nguồn/hút |
| $\mathbf{F}$ bảo toàn | $\text{curl}\,\mathbf{F} = \mathbf{0}$ (điều kiện cần) | — |
| Luôn đúng | $\text{div}(\text{curl}\,\mathbf{F}) = 0$ | — |

> **Bẫy:** $\text{curl}\,\mathbf{F} = \mathbf{0}$ là điều kiện **cần** để bảo toàn, nhưng chỉ **đủ** trên miền đơn liên.

## 1.12 Toán tử Nabla và Laplace

$$\nabla = \frac{\partial}{\partial x}\mathbf{i} + \frac{\partial}{\partial y}\mathbf{j} + \frac{\partial}{\partial z}\mathbf{k}$$

$$\nabla^2 f = \text{div}(\nabla f) = \frac{\partial^2 f}{\partial x^2} + \frac{\partial^2 f}{\partial y^2} + \frac{\partial^2 f}{\partial z^2}$$

## 1.13 Mặt tham số hóa (Parametrized Surface), Vector pháp tuyến

**Định nghĩa gốc:** Một mặt $S$ trong không gian là ảnh của hàm vector hai biến:

$$\mathbf{r}(u,v) = x(u,v)\,\mathbf{i} + y(u,v)\,\mathbf{j} + z(u,v)\,\mathbf{k}, \quad (u,v) \in D$$

- Hai **vector tiếp tuyến** tại $(u,v)$:
$$\mathbf{r}_u = \frac{\partial \mathbf{r}(u,v)}{\partial u}, \quad \mathbf{r}_v = \frac{\partial \mathbf{r}(u,v)}{\partial v}$$
- **Vector pháp tuyến** (chưa chuẩn hóa): $\mathbf{r}_u \times \mathbf{r}_v$.
- **Vector pháp tuyến đơn vị:** $\mathbf{n} = \dfrac{\mathbf{r}_u \times \mathbf{r}_v}{|\mathbf{r}_u \times \mathbf{r}_v|}$.

> **Bẫy:** $\mathbf{r}_u \times \mathbf{r}_v$ phụ thuộc thứ tự $u, v$. Đổi thứ tự → đổi dấu → đổi hướng pháp tuyến.

## 1.14 Vi phân diện tích (Surface Area Element) $dS$

$$dS = |\mathbf{r}_u \times \mathbf{r}_v|\,du\,dv$$

- **Diện tích mặt:** $A(S) = \iint_D |\mathbf{r}_u \times \mathbf{r}_v|\,du\,dv$.
- **Trường hợp đồ thị** $z = g(x,y)$: $dS = \sqrt{1 + g_x^2 + g_y^2}\,dx\,dy$.

## 1.15 Thông lượng (Flux)

**Định nghĩa gốc:** Thông lượng của trường vector $\mathbf{F}$ qua mặt định hướng $S$:

$$\iint_S \mathbf{F}\cdot d\mathbf{S} = \iint_S \mathbf{F}\cdot \mathbf{n}\,dS = \iint_D \mathbf{F}(\mathbf{r}(u,v))\cdot(\mathbf{r}_u \times \mathbf{r}_v)\,du\,dv$$

- **Ý nghĩa vật lý:** lượng chất lỏng chảy qua mặt $S$ theo hướng $\mathbf{n}$ trong một đơn vị thời gian.
- **Ý nghĩa điện từ:** thông lượng điện trường qua mặt kín tỉ lệ với điện tích bên trong (định luật Gauss).

## 1.16 Tích phân bội (Multiple Integral) — công cụ tính toán

- **Tích phân kép:** $\iint_D f(x,y)\,dA$ — tính trên miền phẳng.
- **Tích phân bội ba:** $\iiint_E f(x,y,z)\,dV$ — tính trên khối.
- **Đổi biến:** $dA = |J|\,du\,dv$ với $J = \det\begin{pmatrix} x_u & x_v \\ y_u & y_v \end{pmatrix}$ là định thức Jacobian.

---

# PHẦN 2 — LÝ THUYẾT + VÍ DỤ CƠ BẢN CHO TỪNG MỤC

## Mục 2.1 — Trường Vector

### Lý thuyết

Một trường vector trên $\mathbb{R}^3$ là hàm $\mathbf{F}: \mathbb{R}^3 \to \mathbb{R}^3$:

$$\mathbf{F}(x,y,z) = P(x,y,z)\,\mathbf{i} + Q(x,y,z)\,\mathbf{j} + R(x,y,z)\,\mathbf{k}$$

**Trường gradient:** Nếu $f$ khả vi, $\nabla f$ là một trường vector.

**Trường bảo toàn:** $\mathbf{F}$ bảo toàn $\iff$ $\exists f: \mathbf{F} = \nabla f$.

### Ví dụ cơ bản

**Ví dụ 2.1a.** Cho $f(x,y) = x^2y + y^3$. Tính $\nabla f$ và vẽ (mô tả) trường gradient.

**Giải:**
$$\nabla f(x,y) = \frac{\partial f}{\partial x}\,\mathbf{i} + \frac{\partial f}{\partial y}\,\mathbf{j} = 2xy\,\mathbf{i} + (x^2 + 3y^2)\,\mathbf{j}$$

Tại điểm $(1,1)$: $\nabla f(1,1) = 2\mathbf{i} + 4\mathbf{j}$ — vector chỉ theo hướng tăng nhanh nhất của $f$ tại $(1,1)$.

**Ví dụ 2.1b.** Xét $\mathbf{F}(x,y) = -y\,\mathbf{i} + x\,\mathbf{j}$. Mô tả trường này.

**Giải:** Tại mỗi điểm $(x,y)$, vector $\mathbf{F}$ vuông góc với bán kính vector $(x,y)$ (vì $(-y)(x) + (x)(y) = 0$) và có độ lớn $\sqrt{x^2+y^2}$. Đây là trường mô tả **chuyển động quay** quanh gốc tọa độ, ngược chiều kim đồng hồ.

---

## Mục 2.2 — Tích phân đường

### Lý thuyết

**Loại 1 (hàm vô hướng):**
$$\int_C f\,ds = \int_a^b f(\mathbf{r}(t))\,|\mathbf{r}'(t)|\,dt$$

**Loại 2 (trường vector):**
$$\int_C \mathbf{F}\cdot d\mathbf{r} = \int_a^b \mathbf{F}(\mathbf{r}(t))\cdot \mathbf{r}'(t)\,dt = \int_C P\,dx + Q\,dy + R\,dz$$

**Tính chất:**
- $\int_{-C}\mathbf{F}\cdot d\mathbf{r} = -\int_C\mathbf{F}\cdot d\mathbf{r}$
- $\int_C f\,ds = \int_{-C} f\,ds$ (không đổi dấu)
- Nếu $C = C_1 \cup C_2$: $\int_C = \int_{C_1} + \int_{C_2}$

### Ví dụ cơ bản

**Ví dụ 2.2a.** Cho $C$: $\mathbf{r}(t) = (t, t^2, 0)$, $t \in [0,1]$. Tính $\int_C (x + y)\,ds$.

**Giải:**
- $\mathbf{r}'(t) = (1, 2t, 0)$, $|\mathbf{r}'(t)| = \sqrt{1 + 4t^2}$.
- $f(\mathbf{r}(t)) = t + t^2$.
- $\int_0^1 (t + t^2)\sqrt{1+4t^2}\,dt$.

Đặt $u = 1+4t^2$, $du = 8t\,dt$... tích phân này khá phức tạp. Ta chỉ cần dựng đúng công thức là đủ cho ví dụ cơ bản.

**Ví dụ 2.2b.** Cho $\mathbf{F}(x,y) = xy\,\mathbf{i} + y^2\,\mathbf{j}$, $C$: $\mathbf{r}(t) = (t^2, t^3)$, $t \in [0,1]$. Tính $\int_C \mathbf{F}\cdot d\mathbf{r}$.

**Giải:**
- $\mathbf{r}'(t) = (2t, 3t^2)$.
- $\mathbf{F}(\mathbf{r}(t)) = (t^2 \cdot t^3, (t^3)^2) = (t^5, t^6)$.
- $\mathbf{F}\cdot\mathbf{r}' = t^5 \cdot 2t + t^6 \cdot 3t^2 = 2t^6 + 3t^8$.
- $\int_0^1 (2t^6 + 3t^8)\,dt = \dfrac{2}{7} + \dfrac{3}{9} = \dfrac{2}{7} + \dfrac{1}{3} = \dfrac{6+7}{21} = \dfrac{13}{21}$.

---

## Mục 2.3 — Định lý cơ bản cho tích phân đường

### Lý thuyết

**Định lý:** Nếu $\mathbf{F} = \nabla f$ (bảo toàn) và $C$ đi từ $A$ đến $B$, thì:

$$\int_C \mathbf{F}\cdot d\mathbf{r} = f(B) - f(A)$$

**Hệ quả 1:** Tích phân đường của trường bảo toàn **độc lập đường đi**.

**Hệ quả 2:** Nếu $C$ đóng (A = B) và $\mathbf{F}$ bảo toàn: $\oint_C \mathbf{F}\cdot d\mathbf{r} = 0$.

**Điều kiện nhận biết (2D):** Nếu $P_y = Q_x$ trên miền **đơn liên**, thì $\mathbf{F} = (P,Q)$ bảo toàn.

**Điều kiện nhận biết (3D):** Nếu $\text{curl}\,\mathbf{F} = \mathbf{0}$ trên miền **đơn liên**, thì $\mathbf{F}$ bảo toàn.

### Cách tìm hàm thế vị $f$

Giải hệ:
$$\frac{\partial f}{\partial x} = P, \quad \frac{\partial f}{\partial y} = Q, \quad \frac{\partial f}{\partial z} = R$$

**Ví dụ 2.3a.** Cho $\mathbf{F}(x,y) = (3 + 2xy)\,\mathbf{i} + (x^2 - 3y^2)\,\mathbf{j}$. Chứng minh bảo toàn và tìm $f$.

**Giải:**
- $P_y = 2x$, $Q_x = 2x$ → bằng nhau, miền $\mathbb{R}^2$ đơn liên → bảo toàn.
- $f_x = 3 + 2xy \Rightarrow f = 3x + x^2y + g(y)$.
- $f_y = x^2 + g'(y) = x^2 - 3y^2 \Rightarrow g'(y) = -3y^2 \Rightarrow g(y) = -y^3 + K$.
- Vậy $f(x,y) = 3x + x^2y - y^3 + K$.

**Ví dụ 2.3b.** Tính $\int_C \mathbf{F}\cdot d\mathbf{r}$ với $\mathbf{F}$ như trên, $C$ từ $A=(0,0)$ đến $B=(1,2)$.

**Giải:** $f(B) - f(A) = (3 + 2 - 8) - 0 = -3$.

---

## Mục 2.4 — Định lý Green

### Lý thuyết

Cho $D$ là miền phẳng, biên $\partial D = C$ là đường cong đóng, đơn, trơn từng khúc, **hướng dương** (ngược chiều kim đồng hồ). Nếu $P, Q$ có đạo hàm riêng liên tục:

$$\oint_C P\,dx + Q\,dy = \iint_D \left(\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}\right)dA$$

**Ứng dụng tính diện tích:**
$$A(D) = \frac{1}{2}\oint_C x\,dy - y\,dx$$

**Mở rộng cho miền không đơn liên:** Biên ngoài hướng dương, biên trong (lỗ) hướng âm.

### Ví dụ cơ bản

**Ví dụ 2.4a.** Tính $\oint_C xy^2\,dx + x^2y\,dy$ với $C$ là biên hình vuông $[0,1]\times[0,1]$ hướng dương.

**Giải:** $P = xy^2$, $Q = x^2y$. $Q_x - P_y = 2xy - 2xy = 0$. Vậy tích phân $= 0$.

**Ví dụ 2.4b.** Tính diện tích ellipse $\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} = 1$ bằng công thức Green.

**Giải:** Tham số hóa: $x = a\cos t$, $y = b\sin t$, $t \in [0,2\pi]$.
$$A = \frac{1}{2}\int_0^{2\pi} (a\cos t)(b\cos t) - (b\sin t)(-a\sin t)\,dt = \frac{1}{2}\int_0^{2\pi} ab\,dt = \pi ab.$$

---

## Mục 2.5 — Curl và Divergence

### Lý thuyết

$$\text{curl}\,\mathbf{F} = \left(\frac{\partial R}{\partial y} - \frac{\partial Q}{\partial z}\right)\mathbf{i} + \left(\frac{\partial P}{\partial z} - \frac{\partial R}{\partial x}\right)\mathbf{j} + \left(\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}\right)\mathbf{k}$$

$$\text{div}\,\mathbf{F} = \frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y} + \frac{\partial R}{\partial z}$$

**Đồng nhất thức quan trọng:**
- $\text{curl}(\nabla f) = \mathbf{0}$ (mọi trường gradient đều "không xoáy")
- $\text{div}(\text{curl}\,\mathbf{F}) = 0$ (mọi trường "xoáy" đều "không nguồn")

### Ví dụ cơ bản

**Ví dụ 2.5a.** Cho $\mathbf{F}(x,y,z) = x^2y\,\mathbf{i} + yz^2\,\mathbf{j} + zx^2\,\mathbf{k}$. Tính curl và div.

**Giải:**
- $P = x^2y$, $Q = yz^2$, $R = zx^2$.
- $\text{curl}\,\mathbf{F} = (R_y - Q_z, P_z - R_x, Q_x - P_y) = (0 - 2yz, 0 - 2zx, 0 - x^2) = (-2yz, -2zx, -x^2)$.
- $\text{div}\,\mathbf{F} = 2xy + z^2 + x^2$.

**Ví dụ 2.5b.** Kiểm tra $\mathbf{F} = \nabla f$ với $f = xyz$. Tính curl.

**Giải:** $\mathbf{F} = (yz, xz, xy)$. $\text{curl}\,\mathbf{F} = (x-x, y-y, z-z) = \mathbf{0}$ ✓ (đúng như lý thuyết).

---

## Mục 2.6 — Mặt tham số hóa và Diện tích

### Lý thuyết

Mặt $S$: $\mathbf{r}(u,v) = x(u,v)\mathbf{i} + y(u,v)\mathbf{j} + z(u,v)\mathbf{k}$, $(u,v) \in D$.

- Vector pháp tuyến: $\mathbf{r}_u \times \mathbf{r}_v$.
- Diện tích: $A(S) = \iint_D |\mathbf{r}_u \times \mathbf{r}_v|\,du\,dv$.
- Đồ thị $z = g(x,y)$: $A(S) = \iint_D \sqrt{1 + g_x^2 + g_y^2}\,dx\,dy$.

### Ví dụ cơ bản

**Ví dụ 2.6a.** Tham số hóa mặt cầu bán kính $a$ và tính diện tích.

**Giải:**
$$\mathbf{r}(\phi,\theta) = a\sin\phi\cos\theta\,\mathbf{i} + a\sin\phi\sin\theta\,\mathbf{j} + a\cos\phi\,\mathbf{k}, \quad \phi \in [0,\pi], \theta \in [0,2\pi]$$

Tính: $\mathbf{r}_\phi \times \mathbf{r}_\theta = a^2\sin\phi\,(\sin\phi\cos\theta, \sin\phi\sin\theta, \cos\phi)$, $|\mathbf{r}_\phi \times \mathbf{r}_\theta| = a^2\sin\phi$.

$$A = \int_0^{2\pi}\int_0^\pi a^2\sin\phi\,d\phi\,d\theta = 4\pi a^2.$$

**Ví dụ 2.6b.** Tham số hóa mặt trụ $x^2+y^2=a^2$, $0\le z\le h$. Tính diện tích.

**Giải:** $\mathbf{r}(\theta,z) = (a\cos\theta, a\sin\theta, z)$. $\mathbf{r}_\theta \times \mathbf{r}_z = a(\cos\theta, \sin\theta, 0)$, độ lớn $a$. $A = \int_0^h\int_0^{2\pi} a\,d\theta\,dz = 2\pi ah$.

---

## Mục 2.7 — Tích phân mặt

### Lý thuyết

**Hàm vô hướng:** $\iint_S f\,dS = \iint_D f(\mathbf{r}(u,v))\,|\mathbf{r}_u \times \mathbf{r}_v|\,du\,dv$.

**Trường vector (thông lượng):** $\iint_S \mathbf{F}\cdot d\mathbf{S} = \iint_D \mathbf{F}(\mathbf{r}(u,v))\cdot(\mathbf{r}_u \times \mathbf{r}_v)\,du\,dv$.

**Trường hợp $z = g(x,y)$, hướng lên:**
$$\iint_S \mathbf{F}\cdot d\mathbf{S} = \iint_D \left(-P g_x - Q g_y + R\right)dx\,dy$$

### Ví dụ cơ bản

**Ví dụ 2.7a.** Tính thông lượng $\mathbf{F} = (0,0,z)$ qua mặt cầu đơn vị hướng ra ngoài.

**Giải:** Trên mặt cầu đơn vị, $\mathbf{n} = (x,y,z)$ (vector pháp tuyến đơn vị hướng ra ngoài). $\mathbf{F}\cdot\mathbf{n} = z\cdot z = z^2$.

$$\iint_S z^2\,dS = \int_0^{2\pi}\int_0^\pi \cos^2\phi \cdot \sin\phi\,d\phi\,d\theta = 2\pi \cdot \frac{2}{3} = \frac{4\pi}{3}.$$

---

## Mục 2.8 — Định lý Stokes

### Lý thuyết

Cho $S$ là mặt định hướng, biên $\partial S = C$ đóng, đơn, hướng dương (quy tắc bàn tay phải). Nếu $\mathbf{F}$ có đạo hàm riêng liên tục:

$$\oint_C \mathbf{F}\cdot d\mathbf{r} = \iint_S \text{curl}\,\mathbf{F}\cdot d\mathbf{S}$$

**Ý nghĩa:** Lưu số của $\mathbf{F}$ dọc biên = thông lượng của "độ xoáy" qua mặt.

### Ví dụ cơ bản

**Ví dụ 2.8a.** Cho $\mathbf{F} = -y^2\mathbf{i} + x\mathbf{j} + z^2\mathbf{k}$, $C$ là giao của trụ $x^2+y^2=1$ và mặt phẳng $y+z=2$, hướng ngược chiều kim đồng hồ nhìn từ trên xuống. Tính $\oint_C \mathbf{F}\cdot d\mathbf{r}$.

**Giải:**
- $\text{curl}\,\mathbf{F} = (0, 0, 1+2y)$.
- Chọn $S$: phần mặt phẳng $y+z=2$ trong trụ, pháp tuyến hướng lên: $\mathbf{r}_x \times \mathbf{r}_y = (0,1,1)$.
- $\iint_S \text{curl}\,\mathbf{F}\cdot d\mathbf{S} = \iint_{x^2+y^2\le 1} (0,0,1+2y)\cdot(0,1,1)\,dA = \iint (1+2y)\,dA = \pi$ (do $\iint 2y\,dA = 0$).

---

## Mục 2.9 — Định lý Divergence (Gauss)

### Lý thuyết

Cho $E$ là khối rắn, biên $\partial E = S$ kín, hướng dương (pháp tuyến ra ngoài). Nếu $\mathbf{F}$ có đạo hàm riêng liên tục:

$$\iint_S \mathbf{F}\cdot d\mathbf{S} = \iiint_E \text{div}\,\mathbf{F}\,dV$$

**Ý nghĩa:** Thông lượng ra khỏi mặt kín = tổng "nguồn phát" bên trong.

### Ví dụ cơ bản

**Ví dụ 2.9a.** Tính thông lượng $\mathbf{F} = z\mathbf{i} + y\mathbf{j} + x\mathbf{k}$ qua mặt cầu đơn vị hướng ra ngoài.

**Giải:** $\text{div}\,\mathbf{F} = 0 + 1 + 0 = 1$.
$$\iint_S \mathbf{F}\cdot d\mathbf{S} = \iiint_E 1\,dV = \frac{4\pi}{3}.$$

---

## Mục 2.10 — Bộ ba định lý lớn — "Họ hàng" của Định lý cơ bản

| Định lý | Miền | Biên | Công thức |
|---|---|---|---|
| **Fundamental Theorem** | Đường $C$ | 2 điểm $A, B$ | $\int_C \nabla f\cdot d\mathbf{r} = f(B)-f(A)$ |
| **Green** | Miền phẳng $D$ | Đường kín $C$ | $\oint_C P\,dx+Q\,dy = \iint_D (Q_x-P_y)\,dA$ |
| **Stokes** | Mặt $S$ | Đường kín $C$ | $\oint_C \mathbf{F}\cdot d\mathbf{r} = \iint_S \text{curl}\,\mathbf{F}\cdot d\mathbf{S}$ |
| **Divergence** | Khối $E$ | Mặt kín $S$ | $\iint_S \mathbf{F}\cdot d\mathbf{S} = \iiint_E \text{div}\,\mathbf{F}\,dV$ |

**Tinh thần chung:** *Tích phân của "đạo hàm" trên miền = tích phân của hàm gốc trên biên.*

---

# PHẦN 3 — VÍ DỤ TỔNG QUÁT CỰC LỚN (GIẢI CHI TIẾT)

> **Đề bài:** Cho ba trường:
> $$\mathbf{F}(x,y,z) = (y^2 + 2xz)\,\mathbf{i} + (2xy + z)\,\mathbf{j} + (x^2 + y)\,\mathbf{k}$$
> $$\mathbf{G}(x,y,z) = -y\,\mathbf{i} + x\,\mathbf{j} + z\,\mathbf{k}$$
> $$\mathbf{H}(x,y) = x^2y\,\mathbf{i} + x^3\,\mathbf{j}$$
>
> Cho:
> - $C_1$: $\mathbf{r}(t) = (\cos t, \sin t, \sin t + 2)$, $t \in [0, \pi/2]$, đi từ $A = \mathbf{r}(0)$ đến $B = \mathbf{r}(\pi/2)$.
> - $C$: cùng công thức nhưng $t \in [0, 2\pi]$ (đường kín).
> - $S$: phần mặt phẳng $z = y + 2$ nằm trong trụ $x^2 + y^2 \le 1$, pháp tuyến hướng lên.
> - $E$: khối $\{x^2 + y^2 \le 1,\ 0 \le z \le y + 2\}$.
> - $D$: hình tròn đơn vị $x^2 + y^2 \le 1$, biên $\partial D$ hướng dương.

### Câu 1 — Đọc hiểu và ký hiệu

**Xác định biến độc lập và hàm thành phần.**

- $\mathbf{F}$: biến độc lập $(x,y,z)$; hàm thành phần $P = y^2+2xz$, $Q = 2xy+z$, $R = x^2+y$.
- $\mathbf{G}$: $P = -y$, $Q = x$, $R = z$.
- $\mathbf{H}$: biến độc lập $(x,y)$; $P = x^2y$, $Q = x^3$.
- Đường $C_1$, $C$: biến độc lập $t$; $\mathbf{r}(t) = (\cos t, \sin t, \sin t+2)$.
- Mặt $S$: biến độc lập $(u,v)$; sẽ tham số hóa ở Câu 9.
- Khối $E$: biến độc lập $(x,y,z)$.

**Điểm đầu và cuối của $C_1$:**
- $A = \mathbf{r}(0) = (1, 0, 2)$.
- $B = \mathbf{r}(\pi/2) = (0, 1, 3)$.

### Câu 2 — Kiểm tra $\mathbf{F}$ bảo toàn và tìm hàm thế vị

**Điều kiện cần:** $\text{curl}\,\mathbf{F} = \mathbf{0}$.

$$\text{curl}\,\mathbf{F} = \begin{vmatrix} \mathbf{i} & \mathbf{j} & \mathbf{k} \\ \partial_x & \partial_y & \partial_z \\ y^2+2xz & 2xy+z & x^2+y \end{vmatrix}$$

- Thành phần $\mathbf{i}$: $\partial_y(x^2+y) - \partial_z(2xy+z) = 1 - 1 = 0$.
- Thành phần $\mathbf{j}$: $\partial_z(y^2+2xz) - \partial_x(x^2+y) = 2x - 2x = 0$.
- Thành phần $\mathbf{k}$: $\partial_x(2xy+z) - \partial_y(y^2+2xz) = 2y - 2y = 0$.

Vậy $\text{curl}\,\mathbf{F} = \mathbf{0}$. Miền xác định là $\mathbb{R}^3$ (đơn liên) → $\mathbf{F}$ **bảo toàn**.

**Tìm $f$:**
- $f_x = y^2 + 2xz \Rightarrow f = xy^2 + x^2z + g(y,z)$.
- $f_y = 2xy + g_y = 2xy + z \Rightarrow g_y = z \Rightarrow g = yz + h(z)$.
- $f_z = x^2 + y + h'(z) = x^2 + y \Rightarrow h'(z) = 0 \Rightarrow h = \text{const}$.

$$\boxed{f(x,y,z) = xy^2 + x^2z + yz}$$

**Kiểm tra:** $f_x = y^2+2xz$ ✓, $f_y = 2xy+z$ ✓, $f_z = x^2+y$ ✓.

### Câu 3 — Tính $\int_{C_1} \mathbf{F}\cdot d\mathbf{r}$ bằng định lý cơ bản

$$f(A) = f(1,0,2) = 1\cdot 0 + 1\cdot 2 + 0 = 2$$
$$f(B) = f(0,1,3) = 0 + 0 + 3 = 3$$

$$\boxed{\int_{C_1} \mathbf{F}\cdot d\mathbf{r} = f(B) - f(A) = 3 - 2 = 1}$$

### Câu 4 — Tính trực tiếp $\int_{C_1} \mathbf{F}\cdot d\mathbf{r}$ để kiểm chứng

**Tham số hóa:**
- $\mathbf{r}(t) = (\cos t, \sin t, \sin t + 2)$.
- $\mathbf{r}'(t) = (-\sin t, \cos t, \cos t)$.

**Tính $\mathbf{F}(\mathbf{r}(t))$:**
- $P = \sin^2 t + 2\cos t(\sin t + 2) = \sin^2 t + 2\cos t\sin t + 4\cos t$.
- $Q = 2\cos t\sin t + (\sin t + 2) = 2\cos t\sin t + \sin t + 2$.
- $R = \cos^2 t + \sin t$.

**Tính $\mathbf{F}\cdot\mathbf{r}'$:**
$$= P(-\sin t) + Q(\cos t) + R(\cos t)$$

Khai triển và rút gọn (như đã tính trong phần nháp):
$$\mathbf{F}\cdot\mathbf{r}' = -\sin^3 t + \cos^3 t + 2\cos^2 t\sin t - 2\cos t\sin^2 t - 2\cos t\sin t + 2\cos t$$

**Tính tích phân từng hạng tử:**
- $\int_0^{\pi/2} -\sin^3 t\,dt = -\dfrac{2}{3}$.
- $\int_0^{\pi/2} \cos^3 t\,dt = \dfrac{2}{3}$.
- $\int_0^{\pi/2} 2\cos^2 t\sin t\,dt = \dfrac{2}{3}$.
- $\int_0^{\pi/2} -2\cos t\sin^2 t\,dt = -\dfrac{2}{3}$.
- $\int_0^{\pi/2} -2\cos t\sin t\,dt = -1$.
- $\int_0^{\pi/2} 2\cos t\,dt = 2$.

**Tổng:** $-\dfrac{2}{3} + \dfrac{2}{3} + \dfrac{2}{3} - \dfrac{2}{3} - 1 + 2 = 1$ ✓

$$\boxed{\int_{C_1} \mathbf{F}\cdot d\mathbf{r} = 1}$$

Khớp với Câu 3. Định lý cơ bản được kiểm chứng.

### Câu 5 — Tính $\oint_C \mathbf{F}\cdot d\mathbf{r}$ trên đường kín

Vì $\mathbf{F}$ bảo toàn và $C$ là đường kín ($A = B$), ta có ngay:

$$\boxed{\oint_C \mathbf{F}\cdot d\mathbf{r} = f(A) - f(A) = 0}$$

**Ý nghĩa:** Trường bảo toàn có lưu số bằng 0 trên mọi đường kín — đây là đặc trưng của nó.

### Câu 6 — Tính curl và div của $\mathbf{F}$ và $\mathbf{G}$

**Đã tính ở Câu 2:**
$$\boxed{\text{curl}\,\mathbf{F} = \mathbf{0}}, \qquad \text{div}\,\mathbf{F} = \partial_x(y^2+2xz) + \partial_y(2xy+z) + \partial_z(x^2+y) = 2z + 2x + 0 = 2(x+z)$$

**Với $\mathbf{G} = (-y, x, z)$:**
$$\text{curl}\,\mathbf{G} = \begin{vmatrix} \mathbf{i} & \mathbf{j} & \mathbf{k} \\ \partial_x & \partial_y & \partial_z \\ -y & x & z \end{vmatrix} = (0-0, 0-0, 1-(-1)) = (0, 0, 2) = 2\mathbf{k}$$

$$\text{div}\,\mathbf{G} = -1 + 1 + 1 = 1$$

$$\boxed{\text{curl}\,\mathbf{G} = (0,0,2), \qquad \text{div}\,\mathbf{G} = 1}$$

**Nhận xét:** $\mathbf{G}$ có curl khác 0 → không bảo toàn. Div = 1 → có "nguồn" đều khắp nơi.

### Câu 7 — Tính $\oint_C \mathbf{G}\cdot d\mathbf{r}$ bằng Stokes

**Chọn $S$:** phần mặt phẳng $z = y+2$ trong trụ $x^2+y^2 \le 1$, pháp tuyến hướng lên.

**Tham số hóa $S$:** $\mathbf{r}(u,v) = (u, v, v+2)$, $(u,v) \in D: u^2+v^2 \le 1$.
- $\mathbf{r}_u = (1,0,0)$, $\mathbf{r}_v = (0,1,1)$.
- $\mathbf{r}_u \times \mathbf{r}_v = (0, -1, 1)$ — có thành phần $z$ dương → hướng lên ✓.

**Áp dụng Stokes:**
$$\oint_C \mathbf{G}\cdot d\mathbf{r} = \iint_S \text{curl}\,\mathbf{G}\cdot d\mathbf{S} = \iint_D (0,0,2)\cdot(0,-1,1)\,du\,dv = \iint_D 2\,du\,dv = 2\pi$$

$$\boxed{\oint_C \mathbf{G}\cdot d\mathbf{r} = 2\pi}$$

### Câu 8 — Tính trực tiếp $\oint_C \mathbf{G}\cdot d\mathbf{r}$

**Tham số hóa $C$:** $\mathbf{r}(t) = (\cos t, \sin t, \sin t+2)$, $t \in [0,2\pi]$.
- $\mathbf{r}'(t) = (-\sin t, \cos t, \cos t)$.
- $\mathbf{G}(\mathbf{r}(t)) = (-\sin t, \cos t, \sin t+2)$.

$$\mathbf{G}\cdot\mathbf{r}' = \sin^2 t + \cos^2 t + (\sin t+2)\cos t = 1 + \sin t\cos t + 2\cos t$$

$$\oint_C \mathbf{G}\cdot d\mathbf{r} = \int_0^{2\pi} (1 + \sin t\cos t + 2\cos t)\,dt = 2\pi + 0 + 0 = 2\pi$$

$$\boxed{\oint_C \mathbf{G}\cdot d\mathbf{r} = 2\pi}$$

Khớp với Stokes ✓.

### Câu 9 — Tham số hóa $S$ và tính $\iint_S \mathbf{G}\cdot d\mathbf{S}$

**Tham số hóa:** $\mathbf{r}(u,v) = (u, v, v+2)$, $(u,v) \in D: u^2+v^2 \le 1$.

**Vector pháp tuyến:** $\mathbf{r}_u \times \mathbf{r}_v = (0,-1,1)$.

**Tính thông lượng:**
$$\iint_S \mathbf{G}\cdot d\mathbf{S} = \iint_D (-v, u, v+2)\cdot(0,-1,1)\,du\,dv = \iint_D (0 - u + v + 2)\,du\,dv$$

$$= \iint_D (v - u + 2)\,du\,dv = 0 - 0 + 2\pi = 2\pi$$

(do $\iint_D u\,dA = \iint_D v\,dA = 0$ bởi đối xứng).

$$\boxed{\iint_S \mathbf{G}\cdot d\mathbf{S} = 2\pi}$$

> **Lưu ý:** Đây là thông lượng của $\mathbf{G}$, *không phải* của $\text{curl}\,\mathbf{G}$. Stokes ở Câu 7 tính $\iint_S \text{curl}\,\mathbf{G}\cdot d\mathbf{S} = 2\pi$ — tình cờ cùng giá trị nhưng là hai đại lượng khác nhau.

### Câu 10 — Tính thông lượng $\mathbf{G}$ qua $\partial E$ bằng Divergence

**Khối $E$:** $\{x^2+y^2 \le 1,\ 0 \le z \le y+2\}$.

**Divergence theorem:**
$$\iint_{\partial E} \mathbf{G}\cdot d\mathbf{S} = \iiint_E \text{div}\,\mathbf{G}\,dV = \iiint_E 1\,dV = \text{Vol}(E)$$

**Tính thể tích:**
$$\text{Vol}(E) = \iint_{x^2+y^2\le 1} \left[(y+2) - 0\right]dA = \iint (y+2)\,dA = 0 + 2\pi = 2\pi$$

$$\boxed{\iint_{\partial E} \mathbf{G}\cdot d\mathbf{S} = 2\pi}$$

**Kiểm chứng trực tiếp trên từng mặt:**
- **Nắp trên ($S$, $z=y+2$, pháp tuyến lên):** Đã tính ở Câu 9: $2\pi$.
- **Đáy ($z=0$, pháp tuyến xuống):** $\mathbf{G} = (-y, x, 0)$, $\mathbf{n} = (0,0,-1)$, $\mathbf{G}\cdot\mathbf{n} = 0$ → $0$.
- **Mặt bên (trụ $x^2+y^2=1$, $0\le z\le y+2$):** $\mathbf{n} = (\cos t, \sin t, 0)$, $\mathbf{G}\cdot\mathbf{n} = -\sin t\cos t + \cos t\sin t + 0 = 0$ → $0$.

Tổng: $2\pi + 0 + 0 = 2\pi$ ✓

### Câu 11 — Định lý Green cho $\mathbf{H}$ trên $D$

**Tính bằng Green:**
$$P = x^2y, \quad Q = x^3$$
$$Q_x - P_y = 3x^2 - x^2 = 2x^2$$

$$\oint_{\partial D} \mathbf{H}\cdot d\mathbf{r} = \iint_D 2x^2\,dA$$

Dùng tọa độ cực: $\iint_D x^2\,dA = \int_0^{2\pi}\int_0^1 r^2\cos^2\theta \cdot r\,dr\,d\theta = \left(\int_0^1 r^3\,dr\right)\left(\int_0^{2\pi}\cos^2\theta\,d\theta\right) = \frac{1}{4}\cdot\pi = \frac{\pi}{4}$.

$$\boxed{\oint_{\partial D} \mathbf{H}\cdot d\mathbf{r} = 2\cdot\frac{\pi}{4} = \frac{\pi}{2}}$$

**Kiểm chứng trực tiếp:** $\mathbf{r}(t) = (\cos t, \sin t)$, $t \in [0,2\pi]$.
$$\oint = \int_0^{2\pi} \left[\cos^2 t\sin t\cdot(-\sin t) + \cos^3 t\cdot\cos t\right]dt = \int_0^{2\pi} \cos^2 t(\cos^2 t - \sin^2 t)\,dt$$
$$= \int_0^{2\pi} \cos^2 t\cos(2t)\,dt = \int_0^{2\pi} \frac{1+\cos 2t}{2}\cos 2t\,dt = 0 + \frac{1}{2}\int_0^{2\pi}\cos^2 2t\,dt = \frac{\pi}{2}$$ ✓

### Tổng kết ví dụ lớn

| Câu | Nội dung | Kết quả |
|---|---|---|
| 2 | Hàm thế vị của $\mathbf{F}$ | $f = xy^2 + x^2z + yz$ |
| 3 | $\int_{C_1}\mathbf{F}\cdot d\mathbf{r}$ (định lý cơ bản) | $1$ |
| 4 | $\int_{C_1}\mathbf{F}\cdot d\mathbf{r}$ (trực tiếp) | $1$ ✓ |
| 5 | $\oint_C \mathbf{F}\cdot d\mathbf{r}$ | $0$ |
| 6 | $\text{curl}\,\mathbf{F}, \text{div}\,\mathbf{F}, \text{curl}\,\mathbf{G}, \text{div}\,\mathbf{G}$ | $\mathbf{0}, 2(x+z), (0,0,2), 1$ |
| 7 | $\oint_C \mathbf{G}\cdot d\mathbf{r}$ (Stokes) | $2\pi$ |
| 8 | $\oint_C \mathbf{G}\cdot d\mathbf{r}$ (trực tiếp) | $2\pi$ ✓ |
| 9 | $\iint_S \mathbf{G}\cdot d\mathbf{S}$ | $2\pi$ |
| 10 | $\iint_{\partial E} \mathbf{G}\cdot d\mathbf{S}$ (Divergence) | $2\pi$ ✓ |
| 11 | $\oint_{\partial D} \mathbf{H}\cdot d\mathbf{r}$ (Green) | $\pi/2$ |

---

# PHẦN 4 — BÀI TẬP LỚN (ĐỘ KHÓ TRUNG BÌNH)

> **Đề bài:** Cho
> $$\mathbf{F}(x,y,z) = (2xy + z)\,\mathbf{i} + (x^2 + 2yz)\,\mathbf{j} + (y^2 + x)\,\mathbf{k}$$
> $$\mathbf{G}(x,y,z) = -y\,\mathbf{i} + x\,\mathbf{j} + z\,\mathbf{k}$$
> $$\mathbf{H}(x,y) = -y\,\mathbf{i} + x\,\mathbf{j}$$
>
> Cho:
> - $C$: đường tròn $x^2 + y^2 = 4$ trong mặt phẳng $z = 1$, hướng ngược chiều kim đồng hồ nhìn từ trên xuống.
> - $S$: đĩa tròn $x^2 + y^2 \le 4$ trong mặt phẳng $z = 1$, pháp tuyến hướng lên.
> - $E$: khối trụ $\{x^2 + y^2 \le 4,\ 0 \le z \le 1\}$.
> - $D$: hình tròn $x^2 + y^2 \le 4$ trong mặt phẳng $xy$, biên $\partial D$ hướng dương.

**Câu hỏi:**

**(a)** Xác định các hàm thành phần của $\mathbf{F}$, $\mathbf{G}$, $\mathbf{H}$. Viết rõ biến độc lập của từng trường.

**(b)** Chứng minh $\mathbf{F}$ là trường bảo toàn. Tìm hàm thế vị $f(x,y,z)$.

**(c)** Tính $\int_C \mathbf{F}\cdot d\mathbf{r}$ bằng định lý cơ bản. Giải thích tại sao kết quả không phụ thuộc vào việc chọn điểm đầu.

**(d)** Tính $\text{curl}\,\mathbf{F}$ và $\text{div}\,\mathbf{F}$. Nhận xét.

**(e)** Tính $\text{curl}\,\mathbf{G}$ và $\text{div}\,\mathbf{G}$.

**(f)** Dùng Stokes tính $\oint_C \mathbf{G}\cdot d\mathbf{r}$.

**(g)** Tính trực tiếp $\oint_C \mathbf{G}\cdot d\mathbf{r}$ để kiểm chứng.

**(h)** Tham số hóa $S$ và tính $\iint_S \mathbf{G}\cdot d\mathbf{S}$.

**(i)** Dùng Divergence tính thông lượng $\mathbf{G}$ qua $\partial E$. Kiểm chứng bằng cách tính trực tiếp trên từng mặt của $\partial E$.

**(j)** Dùng Green tính $\oint_{\partial D} \mathbf{H}\cdot d\mathbf{r}$. Kiểm chứng trực tiếp.

---

**Gợi ý đáp số (để tự kiểm tra):**

- (b) $f(x,y,z) = x^2y + xz + y^2z$.
- (c) $0$ (đường kín, trường bảo toàn).
- (d) $\text{curl}\,\mathbf{F} = \mathbf{0}$, $\text{div}\,\mathbf{F} = 2y + 2z + 0 = 2(y+z)$.
- (e) $\text{curl}\,\mathbf{G} = (0,0,2)$, $\text{div}\,\mathbf{G} = 1$.
- (f) $2\cdot\text{Area}(S) = 2\cdot 4\pi = 8\pi$.
- (g) $8\pi$.
- (h) $4\pi$ (vì $\mathbf{G}\cdot\mathbf{n} = z = 1$ trên $S$, diện tích $4\pi$).
- (i) $\text{Vol}(E) = \pi\cdot 2^2\cdot 1 = 4\pi$. Trực tiếp: nắp trên $4\pi$, đáy $0$, mặt bên $0$.
- (j) $2\cdot\text{Area}(D) = 8\pi$.

---

# PHẦN 5 — BÀI TẬP LỚN (ĐỘ KHÓ KHÓ)

> **Đề bài:** Cho
> $$\mathbf{F}(x,y,z) = x^2y\,\mathbf{i} + yz^2\,\mathbf{j} + zx^2\,\mathbf{k}$$
> $$\mathbf{G}(x,y) = \frac{-y}{x^2+y^2}\,\mathbf{i} + \frac{x}{x^2+y^2}\,\mathbf{j}$$
>
> Cho:
> - $E$: khối $\{1 \le x^2 + y^2 \le 4,\ 0 \le z \le x^2 + y^2\}$ (miền "vành khăn" 3D).
> - $S$: phần mặt paraboloid $z = x^2 + y^2$ với $1 \le x^2 + y^2 \le 4$, pháp tuyến hướng **xuống**.
> - $C = \partial S$: biên của $S$ (gồm hai đường tròn: $x^2+y^2=1$ tại $z=1$ và $x^2+y^2=4$ tại $z=4$), định hướng phù hợp với $S$ theo quy tắc bàn tay phải.
> - $D$: vành khăn phẳng $\{1 \le x^2 + y^2 \le 4\}$ trong mặt phẳng $xy$, biên $\partial D$ hướng dương (biên ngoài ngược chiều kim đồng hồ, biên trong cùng chiều kim đồng hồ).

**Câu hỏi:**

**(a)** Xác định hàm thành phần của $\mathbf{F}$ và $\mathbf{G}$. Viết rõ biến độc lập. Giải thích tại sao $\mathbf{G}$ **không xác định** tại gốc tọa độ.

**(b)** Tính $\text{curl}\,\mathbf{F}$ và $\text{div}\,\mathbf{F}$. Chứng minh $\mathbf{F}$ **không** bảo toàn.

**(c)** Tính $\text{curl}\,\mathbf{G}$ và $\text{div}\,\mathbf{G}$ trên miền xác định của nó. Nhận xét về mối quan hệ giữa kết quả và tính bảo toàn của $\mathbf{G}$.

**(d)** Tính $\oint_{C_1} \mathbf{G}\cdot d\mathbf{r}$ với $C_1$ là đường tròn $x^2+y^2=1$ hướng ngược chiều kim đồng hồ. Tính $\oint_{C_2} \mathbf{G}\cdot d\mathbf{r}$ với $C_2$ là đường tròn $x^2+y^2=4$ hướng ngược chiều kim đồng hồ.

**(e)** Áp dụng định lý Green cho $\mathbf{G}$ trên vành khăn $D$. Giải thích tại sao kết quả **không** mâu thuẫn với kết quả câu (d) (gợi ý: biên trong của $D$ có hướng **âm** so với $C_1$).

**(f)** Tham số hóa $S$ và tính $\iint_S \text{curl}\,\mathbf{F}\cdot d\mathbf{S}$.

**(g)** Dùng Stokes tính $\oint_C \mathbf{F}\cdot d\mathbf{r}$. Lưu ý: $C$ gồm hai thành phần với hướng ngược nhau.

**(h)** Dùng Divergence tính thông lượng $\mathbf{F}$ qua $\partial E$. (Gợi ý: $\partial E$ gồm 4 mặt: nắp trên $z = x^2+y^2$, đáy $z=0$, trụ trong $x^2+y^2=1$, trụ ngoài $x^2+y^2=4$.)

**(i)** Kiểm chứng Divergence bằng cách tính trực tiếp thông lượng qua từng mặt của $\partial E$. (Đây là phần dài nhất — hãy kiên nhẫn.)

**(j)** Tính $\oint_{\partial D} \mathbf{G}\cdot d\mathbf{r}$ bằng định lý Green trên vành khăn. So sánh với câu (d) và giải thích mối quan hệ.

---

**Gợi ý đáp số (để tự kiểm tra):**

- (a) $\mathbf{F}$: $P=x^2y$, $Q=yz^2$, $R=zx^2$; $\mathbf{G}$: $P=-y/(x^2+y^2)$, $Q=x/(x^2+y^2)$; $\mathbf{G}$ không xác định tại $(0,0)$ vì mẫu = 0.
- (b) $\text{curl}\,\mathbf{F} = (-2yz, -2zx, -x^2) \ne \mathbf{0}$ → không bảo toàn. $\text{div}\,\mathbf{F} = 2xy + z^2 + x^2$.
- (c) $\text{curl}\,\mathbf{G} = \mathbf{0}$, $\text{div}\,\mathbf{G} = 0$ trên $\mathbb{R}^2\setminus\{(0,0)\}$. Curl = 0 nhưng miền có lỗ → **không** kết luận được bảo toàn.
- (d) $\oint_{C_1}\mathbf{G}\cdot d\mathbf{r} = 2\pi$; $\oint_{C_2}\mathbf{G}\cdot d\mathbf{r} = 2\pi$.
- (e) Green trên vành khăn: $\oint_{\partial D} = \iint_D 0\,dA = 0$. Nhưng $\partial D = C_2 - C_1$ (biên trong hướng âm), nên $\oint_{C_2} - \oint_{C_1} = 2\pi - 2\pi = 0$ ✓. Không mâu thuẫn.
- (f) $\text{curl}\,\mathbf{F} = (-2yz, -2zx, -x^2)$. Với $S$: $z = x^2+y^2$, pháp tuyến xuống. Kết quả là một tích phân kép khá phức tạp — hãy dựng đúng công thức.
- (g) Kết quả Stokes phải khớp với (f).
- (h) $\iiint_E \text{div}\,\mathbf{F}\,dV = \iiint_E (2xy + z^2 + x^2)\,dV$. Hạng tử $2xy$ triệt tiêu do đối xứng $x \leftrightarrow -x$. Còn lại $\iiint (z^2 + x^2)\,dV$ — tính bằng tọa độ trụ.
- (i) Kiểm chứng từng mặt — đây là bài tập luyện kỹ năng tham số hóa mặt.
- (j) $\oint_{\partial D}\mathbf{G}\cdot d\mathbf{r} = 0$ (theo Green), khớp với (e).

---

# PHỤ LỤC — CHECKLIST TỰ HỌC

| Kỹ năng | Đã thành thạo? |
|---|---|
| Viết rõ biến độc lập cho mọi hàm | ☐ |
| Phân biệt tích phân đường loại 1 và loại 2 | ☐ |
| Nhớ dấu khi đảo hướng đường cong | ☐ |
| Kiểm tra trường bảo toàn bằng curl / $P_y = Q_x$ | ☐ |
| Tìm hàm thế vị | ☐ |
| Tham số hóa mặt cầu, trụ, nón, mặt phẳng, đồ thị | ☐ |
| Xác định vector pháp tuyến đúng hướng | ☐ |
| Nhớ quy tắc bàn tay phải cho Stokes | ☐ |
| Nhớ pháp tuyến hướng ra ngoài cho Divergence | ☐ |
| Nhận diện miền đơn liên vs. có lỗ | ☐ |
| Dùng Green cho miền có lỗ (biên trong hướng âm) | ☐ |

---

*Tài liệu biên soạn theo triết lý ký hiệu "hàm-first, Leibniz-only" từ file thứ nhất, mở rộng cho Giải tích Vector. Mọi ví dụ đều có thể kiểm chứng chéo bằng ít nhất hai phương pháp.*
