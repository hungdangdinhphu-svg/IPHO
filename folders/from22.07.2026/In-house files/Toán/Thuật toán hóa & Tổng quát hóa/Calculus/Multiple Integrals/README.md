https://chat.deepseek.com/share/u2s34wosozw0f0x2pb



---


Bản chất của cả 3 loại này đều là **ép tích phân nhiều chiều về tích phân 1 biến bình thường** bằng cách chọn hệ tọa độ / tham số phù hợp rồi tính tích phân lặp. Dưới đây là quy trình full từ A-Z cho từng thằng (t viết lại theo chuẩn ký hiệu Leibniz cho đỡ bị ngộ nhận biến nhé):

## 1. Tích phân đường: $\int_C \vec{F} \cdot d\vec{r}$

* **Ý nghĩa:** Tính công của trường lực $\vec{F}(x,y,z) = (P, Q, R)$ đẩy vật chạy dọc theo quỹ đạo cong $C$.


* **Công thức:**

$$\int_C \vec{F} \cdot d\vec{r} = \int_C \left(P\,dx + Q\,dy + R\,dz\right) = \int_a^b \vec{F}(\vec{r}(t)) \cdot \frac{d\vec{r}(t)}{dt}\,dt$$


* **Quy trình 3 bước:**
1. **Tham số hóa đường cong $C$:** Biểu diễn toàn bộ tọa độ theo 1 biến độc lập $t \in [a,b]$: $\vec{r}(t) = (x(t), y(t), z(t))$.
* *Mẹo:* Đoạn thẳng từ $A \to B$ thì đặt $\vec{r}(t) = (1-t)\vec{r}_A + t\vec{r}_B$ ($t \in [0,1]$). Đường tròn bán kính $R$ thì $x(t) = R\cos t,\ y(t) = R\sin t$.


2. **Tính vector vận tốc:** $\frac{d\vec{r}(t)}{dt} = \left(\frac{dx(t)}{dt},\ \frac{dy(t)}{dt},\ \frac{dz(t)}{dt}\right)$.
3. **Thế vào và tích phân:** Thay $x(t), y(t), z(t)$ vào $\vec{F}$, nhân vô hướng với $\frac{d\vec{r}(t)}{dt}$, rồi bấm tích phân từ $a \to b$ (nhớ đi **đúng chiều** từ điểm đầu tới điểm cuối, đi ngược chiều là kết quả bị đổi dấu).



**Ví dụ:** Tính công của $\vec{F}(x,y) = (y, x^2)$ dọc cung parabol $y = x^2$ từ $(0,0)$ đến $(1,1)$.

* Đặt $x(t) = t \implies y(t) = t^2$ với $t \in [0,1]$.
* Ta có $\frac{d\vec{r}(t)}{dt} = (1, 2t)$ và $\vec{F}(\vec{r}(t)) = (t^2, t^2)$.
* Tích phân: $\int_0^1 (t^2 \cdot 1 + t^2 \cdot 2t)\,dt = \int_0^1 (t^2 + 2t^3)\,dt = \left[\frac{t^3}{3} + \frac{t^4}{2}\right]_0^1 = \frac{5}{6}$.

---

## 2. Tích phân mặt (Thông lượng): $\iint_S \vec{F} \cdot d\vec{S}$

* **Ý nghĩa:** Đo lượng chất lỏng hoặc số đường sức trường $\vec{F}$ đâm xuyên qua mặt cong $S$.



**Cách 1: Tham số hóa tổng quát $\vec{r}(u,v)$** *(dùng cho mặt cầu, mặt trụ, mặt xuyến...)*

1. Biểu diễn mặt $S$ theo 2 biến $(u,v) \in D$: $\vec{r}(u,v) = (x(u,v), y(u,v), z(u,v))$.
2. Tính 2 vector tiếp tuyến riêng phần $\frac{\partial \vec{r}}{\partial u}$ và $\frac{\partial \vec{r}}{\partial v}$, rồi nhân có hướng để ra vector pháp tuyến diện tích:

$$d\vec{S} = \left(\frac{\partial \vec{r}}{\partial u} \times \frac{\partial \vec{r}}{\partial v}\right) du\,dv$$



*(Check chiều $\hat{n}$: nếu đề yêu cầu hướng ra ngoài / lên trên mà tích có hướng bị ngược chiều thì nhân thêm dấu `-` vào).*
3. Đưa về tích phân bội hai trên miền phẳng $D$: $\iint_D \vec{F}(\vec{r}(u,v)) \cdot \left(\frac{\partial \vec{r}}{\partial u} \times \frac{\partial \vec{r}}{\partial v}\right) du\,dv$.

**Cách 2: Shortcut khi mặt $S$ viết được dưới dạng hàm $z = g(x,y)$** *(gặp cực nhiều)*

* Chọn luôn $(x,y)$ làm tham số: $\vec{r}(x,y) = (x, y, g(x,y))$. Khi đó công thức rút gọn thành:

$$d\vec{S} = \pm \left(-\frac{\partial g}{\partial x},\ -\frac{\partial g}{\partial y},\ 1\right) dx\,dy$$



*(Lấy dấu `+` nếu pháp tuyến hướng lên trục $+z$, dấu `-` nếu hướng xuống dưới).*

**Ví dụ:** Tính thông lượng $\vec{F}(x,y,z) = (0, 0, z)$ qua phần mặt paraboloid $z = 4 - x^2 - y^2$ nằm trên mặt phẳng $z = 0$, pháp tuyến hướng lên.

* Dùng shortcut $g(x,y) = 4 - x^2 - y^2$, hướng lên nên lấy dấu `+`: $d\vec{S} = (2x, 2y, 1)\,dx\,dy$.
* $\vec{F} \cdot d\vec{S} = 0\cdot 2x + 0\cdot 2y + (4 - x^2 - y^2)\cdot 1 = 4 - x^2 - y^2$.
* Chiếu $S$ xuống $Oxy$ đc hình tròn $D: x^2 + y^2 \le 4$. Đổi sang tọa độ cực ($x = r\cos\theta,\ y = r\sin\theta,\ dx\,dy = r\,dr\,d\theta$):

$$\int_0^{2\pi} d\theta \int_0^2 (4 - r^2)r\,dr = 2\pi \left[2r^2 - \frac{r^4}{4}\right]_0^2 = 8\pi$$



---

## 3. Tích phân khối (Bội ba): $\iiint_V f(x,y,z)\,dV$

* **Ý nghĩa:** Cộng dồn mật độ $f$ (khối lượng riêng, điện tích riêng...) trên toàn bộ thể tích $V$.


* **3 hệ tọa độ bắt buộc phải nhớ** *(chọn sai hệ là cận tích phân biến thành ác mộng ngay)*:
1. **Tọa độ Descartes** *(khối hộp, tứ diện, giới hạn bởi mặt phẳng)*:

$$dV = dz\,dy\,dx$$



Chiếu $V$ xuống $Oxy$ tìm miền $D$, chặn trần trên $z_2(x,y)$ và đáy dưới $z_1(x,y)$, rồi tính tích phân lặp từ trong ra ngoài (định lý Fubini):

$$\iint_D \left( \int_{z_1(x,y)}^{z_2(x,y)} f(x,y,z)\,dz \right) dy\,dx$$


2. **Tọa độ Trụ** *(khối trụ, nón, paraboloid tròn xoay)*:
Đặt $x = r\cos\theta,\ y = r\sin\theta,\ z = z$. Định thức Jacobi cho thêm nhân tử $r$:

$$dV = r\,dz\,dr\,d\theta$$


3. **Tọa độ Cầu** *(khối cầu, chỏm cầu)*:
Đặt $x = \rho\sin\phi\cos\theta,\ y = \rho\sin\phi\sin\theta,\ z = \rho\cos\phi$ ($\phi \in [0,\pi]$ là góc cực tính từ trục $+z$, $\theta \in [0,2\pi]$ là góc phương vị). Định thức Jacobi cho nhân tử $\rho^2\sin\phi$:

$$dV = \rho^2\sin\phi\,d\rho\,d\phi\,d\theta$$





**Ví dụ:** Tính khối lượng quả cầu đặc bán kính $R$ có mật độ khối lượng $f(x,y,z) = x^2 + y^2 + z^2$.

* Bê sang tọa độ cầu thì $x^2 + y^2 + z^2 = \rho^2$:

$$M = \int_0^{2\pi} d\theta \int_0^\pi \sin\phi\,d\phi \int_0^R \rho^2 \cdot \rho^2\,d\rho = (2\pi) \cdot (2) \cdot \left(\frac{R^5}{5}\right) = \frac{4\pi R^5}{5}$$



Ông có muốn t làm tiếp phần nối 3 thằng này lại bằng bộ ba định lý Green – Stokes – Gauss (Divergence) ngay bên dưới slide đó ko?


---


# Giảng chi tiết: Giải tích Vector & Hệ tọa độ cong (nền tảng cho Điện từ học IPhO)

Dưới đây mình sẽ giảng **từ số 0** đến **đầy đủ** theo đúng mạch của file bạn đưa: trước hết là "ba phép toán vi phân" (gradient – divergence – curl), rồi "ba loại tích phân + bốn định lý", cuối cùng là hệ tọa độ trụ/cầu. Mỗi phần đều có: **định nghĩa → ý nghĩa vật lý → cách tính → ví dụ kiểm chứng → lỗi thường gặp**.

---

## PHẦN 0. Nền tảng cần có trước

### 0.1. Trường vô hướng và trường vector

- **Trường vô hướng** $f(x,y,z)$: mỗi điểm trong không gian gán một **con số**. Ví dụ: nhiệt độ $T(x,y,z)$, điện thế $V(x,y,z)$, mật độ $\rho(x,y,z)$.
- **Trường vector** $\vec F(x,y,z) = (F_x, F_y, F_z)$: mỗi điểm gán một **vector**. Ví dụ: điện trường $\vec E$, từ trường $\vec B$, vận tốc dòng chảy $\vec v$.

> Trong điện từ học: $V$ là trường vô hướng; $\vec E,\vec B$ là trường vector. Mọi phép toán dưới đây là công cụ "đọc" hai loại trường này.

### 0.2. Đạo hàm riêng

$\dfrac{\partial f}{\partial x}$ = đạo hàm theo $x$ **trong khi giữ $y,z$ cố định**. Tương tự cho $y,z$.

### 0.3. Mẹo nhớ "toán tử nabla" $\nabla$

Định nghĩa hình thức:

$$\nabla = \left(\frac{\partial}{\partial x},\ \frac{\partial}{\partial y},\ \frac{\partial}{\partial z}\right) = \vec i\,\partial_x + \vec j\,\partial_y + \vec k\,\partial_z$$

Coi $\nabla$ như một **vector ký hiệu**. Khi đó:

| Phép toán | Ký hiệu | Giống như | Kết quả |
|---|---|---|---|
| Gradient | $\nabla f$ | nhân vector với vô hướng | **vector** |
| Divergence | $\nabla\cdot\vec F$ | tích vô hướng | **vô hướng** |
| Curl | $\nabla\times\vec F$ | tích có hướng | **vector** |

Đây chính là lý do ba công thức Cartesian trong file trông "tự nhiên": gradient là "$\nabla$ nhân $f$", divergence là "$\nabla$ chấm $\vec F$", curl là "$\nabla$ nhân chéo $\vec F$".

---

## PHẦN 1. GRADIENT — "hướng tăng nhanh nhất"

### 1.1. Định nghĩa (Cartesian)

$$\boxed{\ \nabla f = \left(\frac{\partial f}{\partial x},\ \frac{\partial f}{\partial y},\ \frac{\partial f}{\partial z}\right)\ }$$

Kết quả là **một vector** tại mỗi điểm.

### 1.2. Ý nghĩa hình học – vật lý

Xét dịch chuyển nhỏ $d\vec r = (dx,dy,dz)$. Vi phân toàn phần:

$$df = \frac{\partial f}{\partial x}dx + \frac{\partial f}{\partial y}dy + \frac{\partial f}{\partial z}dz = \nabla f \cdot d\vec r.$$

Nếu đi theo hướng đơn vị $\hat u$ với quãng đường $ds$, thì tốc độ biến thiên:

$$\frac{df}{ds} = \nabla f \cdot \hat u = |\nabla f|\cos\alpha.$$

- **Lớn nhất** khi $\hat u \parallel \nabla f$ → $\nabla f$ chỉ **hướng $f$ tăng nhanh nhất**.
- **Độ lớn** $|\nabla f|$ = tốc độ tăng cực đại đó.
- Nếu $f$ không đổi ($df=0$) thì $\nabla f \perp d\vec r$ → **$\nabla f$ vuông góc với mặt đẳng trị** $f=\text{const}$.

### 1.3. Ví dụ tính

$f = x^2y + \sin z$:

$$\nabla f = (2xy,\ x^2,\ \cos z).$$

Tại điểm $(1,2,0)$: $\nabla f = (4,1,1)$ — đi theo hướng này thì $f$ tăng nhanh nhất với tốc độ $\sqrt{18}$.

### 1.4. Liên hệ điện từ học

$$\vec E = -\nabla V.$$

Dấu trừ: điện trường hướng **từ thế cao xuống thế thấp** (ngược chiều tăng của $V$). Đây là lý do đường sức điện vuông góc mặt đẳng thế.

> **Nhận diện khi nào dùng gradient:** đề cho một **hàm vô hướng** ($V$, $T$, áp suất…) và hỏi "trường vector tương ứng" / "hướng biến thiên mạnh nhất".

---

## PHẦN 2. DIVERGENCE — "mật độ nguồn phát"

### 2.1. Định nghĩa

$$\boxed{\ \nabla\cdot\vec F = \frac{\partial F_x}{\partial x}+\frac{\partial F_y}{\partial y}+\frac{\partial F_z}{\partial z}\ }$$

Kết quả là **một số (vô hướng)** tại mỗi điểm.

### 2.2. Vì sao gọi là "nguồn phát"? — chứng minh trực giác

Lấy hộp nhỏ kích thước $\Delta x\,\Delta y\,\Delta z$. Xét thông lượng ra khỏi hộp theo phương $x$:

- Mặt phải ($x+\Delta x$): thông lượng ra $\approx F_x(x+\Delta x)\,\Delta y\,\Delta z$.
- Mặt trái ($x$): thông lượng vào $\approx F_x(x)\,\Delta y\,\Delta z$ → ra là $-F_x(x)\Delta y\Delta z$.

Hiệu:

$$\big[F_x(x+\Delta x)-F_x(x)\big]\Delta y\Delta z \approx \frac{\partial F_x}{\partial x}\,\Delta x\,\Delta y\,\Delta z = \frac{\partial F_x}{\partial x}\,\Delta V.$$

Cộng cả 3 phương, **thông lượng ròng ra ngoài / thể tích**:

$$\frac{\Phi}{\Delta V} \to \frac{\partial F_x}{\partial x}+\frac{\partial F_y}{\partial y}+\frac{\partial F_z}{\partial z} = \nabla\cdot\vec F.$$

Vậy:

$$\boxed{\ \nabla\cdot\vec F = \lim_{V\to 0}\frac{\oiint_S \vec F\cdot d\vec S}{V}\ }$$

- $\nabla\cdot\vec F>0$: điểm đó là **nguồn** (có "vòi phun").
- $\nabla\cdot\vec F<0$: là **giếng/hút** (sink).
- $\nabla\cdot\vec F=0$: **không nén được / solenoidal** — đường sức không sinh ra hay mất đi, chảy khép kín (ví dụ $\vec B$).

### 2.3. Ví dụ

- $\vec F=(x,y,z)$: $\nabla\cdot\vec F = 1+1+1=3$ (nguồn đều khắp nơi).
- $\vec F=(x^2,0,0)$: $\nabla\cdot\vec F = 2x$ (nguồn ở $x>0$, giếng ở $x<0$).
- Trường xuyên tâm $\vec E = \dfrac{q}{4\pi\varepsilon_0 r^2}\hat r$: với $r\neq0$ thì $\nabla\cdot\vec E=0$; nhưng tại gốc có điện tích nên theo nghĩa phân bố (delta Dirac) $\nabla\cdot\vec E = \dfrac{q}{\varepsilon_0}\delta^3(\vec r)$.

### 2.4. Liên hệ điện từ học

$$\nabla\cdot\vec E = \frac{\rho}{\varepsilon_0}\quad\text{(Gauss vi phân)},\qquad \nabla\cdot\vec B = 0.$$

> **Nhận diện:** đề hỏi "nguồn của trường", "mật độ điện tích sinh ra điện trường", hoặc cần đổi giữa dạng tích phân–vi phân của định luật Gauss.

---

## PHẦN 3. CURL — "mật độ xoáy"

### 3.1. Định nghĩa (determinant hình thức)

$$\boxed{\ \nabla\times\vec F = \begin{vmatrix}\vec i&\vec j&\vec k\\ \partial_x&\partial_y&\partial_z\\F_x&F_y&F_z\end{vmatrix} = \left(\frac{\partial F_z}{\partial y}-\frac{\partial F_y}{\partial z},\ \frac{\partial F_x}{\partial z}-\frac{\partial F_z}{\partial x},\ \frac{\partial F_y}{\partial x}-\frac{\partial F_x}{\partial y}\right)\ }$$

Kết quả là **một vector**.

### 3.2. Ý nghĩa: lưu số trên đơn vị diện tích

Xét vòng nhỏ trong mặt phẳng $xy$, diện tích $\Delta A$. Lưu số quanh vòng:

$$\oint_C \vec F\cdot d\vec r \approx \left(\frac{\partial F_y}{\partial x}-\frac{\partial F_x}{\partial y}\right)\Delta A.$$

Do đó **thành phần $z$ của curl** chính là "lưu số trên đơn vị diện tích" quanh trục $z$:

$$(\nabla\times\vec F)_z = \lim_{\Delta A\to0}\frac{\oint_C\vec F\cdot d\vec r}{\Delta A}.$$

Tổng quát: $(\nabla\times\vec F)\cdot\hat n$ = mật độ lưu số quanh trục $\hat n$. Vector curl chỉ **trục quay** của "xoáy", độ lớn = cường độ xoáy.

### 3.3. Ví dụ kinh điển

$\vec F=(-y,x,0)$ (trường quay quanh trục $z$):

$$\nabla\times\vec F = \Big(0-0,\ 0-0,\ \frac{\partial x}{\partial x}-\frac{\partial(-y)}{\partial y}\Big) = (0,0,2).$$

Curl hằng $=2$ — tương ứng chuyển động quay đều với "vận tốc góc" $2\omega$ (thực ra $\vec F=\vec\omega\times\vec r$ cho $\nabla\times\vec F=2\vec\omega$).

### 3.4. Hai tính chất vàng

1. **Curl của gradient luôn bằng 0:** $\nabla\times(\nabla f)=\vec 0$ → trường thế **không xoáy**.
2. **Divergence của curl luôn bằng 0:** $\nabla\cdot(\nabla\times\vec F)=0$ → trường xoáy **không có nguồn** (đúng với $\vec B$).

Chiều ngược lại: nếu $\nabla\times\vec F=\vec 0$ **trên miền đơn liên** (không có lỗ), thì tồn tại $f$ sao cho $\vec F=\nabla f$ (trường thế).

### 3.5. Liên hệ điện từ học

$$\nabla\times\vec E = -\frac{\partial\vec B}{\partial t}\quad\text{(Faraday)},\qquad \nabla\times\vec B = \mu_0\vec J + \mu_0\varepsilon_0\frac{\partial\vec E}{\partial t}\quad\text{(Ampère–Maxwell)}.$$

> **Nhận diện:** đề nói "trường xoáy", "cảm ứng điện từ", "lưu số khác 0 quanh vòng kín", hoặc kiểm tra một trường có phải trường thế không.

---

## PHẦN 4. Ba loại tích phân — ngôn ngữ của các định lý

| Loại | Ký hiệu | Vi phân | Ý nghĩa |
|---|---|---|---|
| **Đường** | $\displaystyle\int_C \vec F\cdot d\vec r$ | $d\vec r=(dx,dy,dz)$ | Công của lực dọc đường |
| **Mặt** | $\displaystyle\iint_S \vec F\cdot d\vec S$ | $d\vec S=\hat n\,dS$ | Thông lượng qua mặt |
| **Khối** | $\displaystyle\iiint_V f\,dV$ | $dV=dx\,dy\,dz$ | Tổng đại lượng trong thể tích |

**Cách tính tích phân đường:** tham số hóa $C:\ \vec r(t)$, $t\in[a,b]$:

$$\int_C\vec F\cdot d\vec r = \int_a^b \vec F(\vec r(t))\cdot\vec r'(t)\,dt.$$

**Cách tính tích phân mặt:** tham số hóa $S:\ \vec r(u,v)$ thì $d\vec S = (\vec r_u\times\vec r_v)\,du\,dv$ (hướng theo quy tắc bàn tay phải; với mặt kín thì $\hat n$ hướng **ra ngoài**).

---

## PHẦN 5. BỐN ĐỊNH LÝ CƠ BẢN — "dùng cái nào khi nào"

Đây là **trái tim** của phần này. Bảng quyết định (như trong file):

| Tình huống | Định lý | Công thức |
|---|---|---|
| Tích phân $\int_C\nabla f\cdot d\vec r$ | **Gradient** | $=f(B)-f(A)$ |
| Đường kín trong **mặt phẳng** | **Green** | $\oint_C(Pdx+Qdy)=\iint_D(Q_x-P_y)\,dA$ |
| Đường kín trong **không gian** (biên của mặt $S$) | **Stokes** | $\oint_C\vec F\cdot d\vec r=\iint_S(\nabla\times\vec F)\cdot d\vec S$ |
| Mặt **kín** | **Divergence (Gauss)** | $\oiint_S\vec F\cdot d\vec S=\iiint_V\nabla\cdot\vec F\,dV$ |

### 5.1. Định lý Gradient (Fundamental theorem for line integrals)

$$\boxed{\int_C\nabla f\cdot d\vec r = f(B)-f(A)}$$

**Chứng minh 1 dòng:** $\nabla f\cdot d\vec r = df$ (vi phân toàn phần) nên tích phân chỉ còn $\int_A^B df = f(B)-f(A)$. Đường đi $C$ **không quan trọng**.

**Hệ quả:** $\oint_C\nabla f\cdot d\vec r = 0$ với mọi vòng kín — đây là cơ sở khái niệm "thế năng" trong vật lý (công của lực thế không phụ thuộc đường đi).

**Kiểm chứng số trong file:** $f=x^2y+\sin z$, từ $A(0,0,0)$ đến $B(1,2,\pi/2)$:

- $f(B)=1^2\cdot 2+\sin(\pi/2)=2+1=3$, $f(A)=0$ → kết quả $3$.
- Kiểm tra độc lập bằng tham số hóa đường thẳng $\vec r(t)=(t,2t,\pi t/2)$:
  $\nabla f=(4t^2,\,t^2,\,\cos(\pi t/2))$, $\vec r'(t)=(1,2,\pi/2)$,
  tích vô hướng $=6t^2+\frac{\pi}{2}\cos\frac{\pi t}{2}$.
  $\int_0^1 = 2+1=3$ ✓.

### 5.2. Định lý Green

$$\boxed{\oint_C(P\,dx+Q\,dy) = \iint_D\left(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\right)dA}$$

$C$ là biên của miền phẳng $D$ (hướng dương = ngược chiều kim đồng hồ). Đây chính là **Stokes trong 2D**: vế phải là tích phân của thành phần $z$ của curl.

**Kiểm chứng số:** $\vec F=(-y,x)$ (tức $P=-y,Q=x$), $C$ là đường tròn bán kính $a$:

- Vế trái: tham số $x=a\cos t,y=a\sin t$ → $Pdx+Qdy = a^2dt$ → tích phân $=2\pi a^2$.
- Vế phải: $Q_x-P_y = 1-(-1)=2$, diện tích $\pi a^2$ → $2\pi a^2$ ✓.

### 5.3. Định lý Stokes

$$\boxed{\oint_C\vec F\cdot d\vec r = \iint_S(\nabla\times\vec F)\cdot d\vec S}$$

$C=\partial S$ là biên của mặt $S$, hướng $C$ và pháp tuyến $\hat n$ theo **quy tắc bàn tay phải**.

**Trực giác:** "tổng các xoáy nhỏ trên mặt" = "lưu số dọc biên". Giống như Green nhưng mặt có thể cong trong không gian.

**Kiểm chứng số:** $\vec F=(-y,x,0)$, $\nabla\times\vec F=(0,0,2)$. Mặt là đĩa phẳng $z=0$ bán kính $a$, $d\vec S=(0,0,dA)$:
$\iint 2\,dA = 2\pi a^2$, khớp lưu số $2\pi a^2$ ở trên ✓.

### 5.4. Định lý Divergence (Gauss)

$$\boxed{\oiint_S\vec F\cdot d\vec S = \iiint_V(\nabla\cdot\vec F)\,dV}$$

$S=\partial V$ là mặt kín bao thể tích $V$, $\hat n$ hướng ra ngoài.

**Trực giác:** "tổng nguồn trong thể tích" = "thông lượng ròng thoát ra qua biên". Nếu bên trong không có nguồn ($\nabla\cdot\vec F=0$) thì bao nhiêu chảy vào bằng bấy nhiêu chảy ra.

**Kiểm chứng số:** $\vec F=(x,y,z)$, $\nabla\cdot\vec F=3$, cầu bán kính $R$:

- Vế phải: $3\cdot\frac{4}{3}\pi R^3 = 4\pi R^3$.
- Vế trái trực tiếp: trên mặt cầu $\hat n=\hat r$, $\vec F=R\hat r$ → $\vec F\cdot\hat n=R$, diện tích $4\pi R^2$ → $4\pi R^3$ ✓.

### 5.5. Quy tắc thực dụng khi làm bài Vật lý (rất quan trọng cho IPhO)

> Nếu đề hỏi thông lượng qua mặt **không kín** nhưng có **đối xứng cao** (cầu, trụ, phẳng), hãy **"đóng kín" mặt đó** bằng cách thêm mặt phụ (thường thông lượng qua mặt phụ = 0 hoặc dễ tính), rồi áp dụng Divergence. Tích phân khối của $\nabla\cdot\vec F$ thường là hằng số hoặc rất đơn giản với các trường vật lý cơ bản → luôn dễ hơn tích phân mặt trực tiếp.

---

## PHẦN 6. HỆ TỌA ĐỘ CONG — Trụ & Cầu

### 6.1. Tọa độ trụ $(\rho,\varphi,z)$

**Định nghĩa:** $\rho$ = khoảng cách tới trục $z$, $\varphi$ = góc phương vị trong mặt $xy$, $z$ giữ nguyên.

**Chuyển đổi:**

$$\rho=\sqrt{x^2+y^2},\quad \varphi=\operatorname{atan2}(y,x),\quad z=z;$$
$$x=\rho\cos\varphi,\quad y=\rho\sin\varphi,\quad z=z.$$

**Vector đơn vị:** $\hat\rho,\hat\varphi,\hat z$ — **phụ thuộc vị trí** (khác $\vec i,\vec j,\vec k$ cố định!). Quan hệ: $\hat\rho=(\cos\varphi,\sin\varphi,0)$, $\hat\varphi=(-\sin\varphi,\cos\varphi,0)$.

**Hệ số scale (scale factors):** $h_\rho=1,\ h_\varphi=\rho,\ h_z=1$. Giải thích: dịch $d\rho$ → độ dài $d\rho$; dịch $d\varphi$ → độ dài $\rho\,d\varphi$ (**đây là nguồn gốc mọi hệ số $1/\rho$**); dịch $dz$ → $dz$.

**Các phép toán:**

$$\nabla f = \frac{\partial f}{\partial\rho}\hat\rho+\frac1\rho\frac{\partial f}{\partial\varphi}\hat\varphi+\frac{\partial f}{\partial z}\hat z$$

$$\nabla\cdot\vec F = \frac1\rho\frac{\partial(\rho F_\rho)}{\partial\rho}+\frac1\rho\frac{\partial F_\varphi}{\partial\varphi}+\frac{\partial F_z}{\partial z}$$

$$\nabla\times\vec F = \left(\frac1\rho\frac{\partial F_z}{\partial\varphi}-\frac{\partial F_\varphi}{\partial z}\right)\hat\rho+\left(\frac{\partial F_\rho}{\partial z}-\frac{\partial F_z}{\partial\rho}\right)\hat\varphi+\frac1\rho\left(\frac{\partial(\rho F_\varphi)}{\partial\rho}-\frac{\partial F_\rho}{\partial\varphi}\right)\hat z$$

> Lưu ý cấu trúc: mỗi khi đạo hàm theo $\varphi$ thì kèm $1/\rho$; trong divergence có $\frac1\rho\partial_\rho(\rho F_\rho)$ thay vì $\partial_\rho F_\rho$ — vì "diện tích mặt trụ" tỉ lệ $\rho$.

### 6.2. Tọa độ cầu $(r,\theta,\varphi)$

**Định nghĩa:** $r$ = khoảng cách tới gốc, $\theta$ = góc cực (từ trục $z$, $0\le\theta\le\pi$), $\varphi$ = góc phương vị.

**Chuyển đổi:**

$$r=\sqrt{x^2+y^2+z^2},\quad \theta=\arccos(z/r),\quad \varphi=\operatorname{atan2}(y,x);$$
$$x=r\sin\theta\cos\varphi,\quad y=r\sin\theta\sin\varphi,\quad z=r\cos\theta.$$

**Hệ số scale:** $h_r=1,\ h_\theta=r,\ h_\varphi=r\sin\theta$ (dịch $d\theta$ → cung $r\,d\theta$; dịch $d\varphi$ → cung $r\sin\theta\,d\varphi$).

**Các phép toán:**

$$\nabla f = \frac{\partial f}{\partial r}\hat r+\frac1r\frac{\partial f}{\partial\theta}\hat\theta+\frac1{r\sin\theta}\frac{\partial f}{\partial\varphi}\hat\varphi$$

$$\nabla\cdot\vec F = \frac1{r^2}\frac{\partial(r^2F_r)}{\partial r}+\frac1{r\sin\theta}\frac{\partial(\sin\theta\,F_\theta)}{\partial\theta}+\frac1{r\sin\theta}\frac{\partial F_\varphi}{\partial\varphi}$$

$$\nabla\times\vec F = \frac1{r\sin\theta}\left(\frac{\partial(\sin\theta F_\varphi)}{\partial\theta}-\frac{\partial F_\theta}{\partial\varphi}\right)\hat r+\frac1r\left(\frac1{\sin\theta}\frac{\partial F_r}{\partial\varphi}-\frac{\partial(rF_\varphi)}{\partial r}\right)\hat\theta+\frac1r\left(\frac{\partial(rF_\theta)}{\partial r}-\frac{\partial F_r}{\partial\theta}\right)\hat\varphi$$

> **Vì sao $r^2$ trong divergence cầu?** Vì diện tích mặt cầu $\propto r^2$; viết $\frac1{r^2}\partial_r(r^2F_r)$ chính là "thông lượng ròng qua hai mặt cầu / thể tích".

### 6.3. Kiểm chứng số (đúng như file nêu)

**(a) Trường xuyên tâm $F_r=r^2$** (tức $\vec F=r^2\hat r = r(x,y,z)$ trong Cartesian):

- Cartesian: $\nabla\cdot(rx,ry,rz) = 3r+\frac{x^2+y^2+z^2}{r}=3r+r=4r$.
- Công thức cầu: $\frac1{r^2}\partial_r(r^2\cdot r^2)=\frac1{r^2}\cdot4r^3=4r$ ✓.

**(b) Trường xoáy $F_\varphi=\rho$ trong trụ** (tức $\vec F=\rho\hat\varphi=(-y,x,0)$):

- Công thức trụ, thành phần $z$: $\frac1\rho\partial_\rho(\rho\cdot\rho)=\frac1\rho\cdot2\rho=2$ ✓ (khớp curl Cartesian $=2$).

### 6.4. Mẹo chọn hệ tọa độ (cơ học, khỏi suy nghĩ)

| Đối xứng | Hệ | Ví dụ điện từ |
|---|---|---|
| Quanh **một trục** | Trụ $(\rho,\varphi,z)$ | dây dẫn thẳng dài, ống dây solenoid, tụ trụ |
| Quanh **một điểm** | Cầu $(r,\theta,\varphi)$ | điện tích điểm, quả cầu tích điện đều, nguyên tử |
| **Mặt phẳng** vô hạn | Cartesian | bản tụ phẳng, mặt phẳng tích điện |

Quy tắc: **đối xứng gì → chọn hệ có tọa độ "đi theo" đối xứng đó → trường chỉ phụ thuộc 1 biến → tích phân 1 lớp.**

---

## PHẦN 7. Tổng hợp — bảng "tra cứu nhanh" cho bài thi

### 7.1. Ba phép toán vi phân

| | Kết quả | Ý nghĩa | Điện từ |
|---|---|---|---|
| $\nabla f$ | vector | hướng tăng nhanh nhất | $\vec E=-\nabla V$ |
| $\nabla\cdot\vec F$ | vô hướng | mật độ nguồn | $\nabla\cdot\vec E=\rho/\varepsilon_0$; $\nabla\cdot\vec B=0$ |
| $\nabla\times\vec F$ | vector | mật độ xoáy | $\nabla\times\vec E=-\partial_t\vec B$; $\nabla\times\vec B=\mu_0\vec J+\mu_0\varepsilon_0\partial_t\vec E$ |

### 7.2. Bốn định lý

| Định lý | "Tổng trong" = "trên biên" |
|---|---|
| Gradient | $f(B)-f(A)$ = tích phân $\nabla f$ dọc $C$ |
| Green | $\iint_D(Q_x-P_y)$ = $\oint_C(Pdx+Qdy)$ |
| Stokes | $\iint_S(\nabla\times\vec F)\cdot d\vec S$ = $\oint_C\vec F\cdot d\vec r$ |
| Divergence | $\iiint_V\nabla\cdot\vec F\,dV$ = $\oiint_S\vec F\cdot d\vec S$ |

### 7.3. Lỗi thường gặp (tránh mất điểm)

1. **Nhầm $\nabla\cdot$ và $\nabla\times$**: divergence ra số, curl ra vector.
2. **Quên hệ số $1/\rho$, $1/r$, $1/(r\sin\theta)$** khi làm trong tọa độ cong — đây là lỗi phổ biến nhất.
3. **Quên $\frac1\rho\partial_\rho(\rho F_\rho)$** — không được viết $\partial_\rho F_\rho$.
4. **Chiều pháp tuyến $d\vec S$**: mặt kín phải hướng **ra ngoài**; Stokes phải theo quy tắc bàn tay phải với hướng $C$.
5. **$\nabla\times\vec F=0$ chưa đủ kết luận trường thế** nếu miền có "lỗ" (không đơn liên) — ví dụ trường của dây dẫn thẳng quanh trục có curl $=0$ nhưng lưu số quanh dây $\neq0$.
6. **Vector đơn vị cong phụ thuộc vị trí** — không được đạo hàm như hằng số khi đổi sang Cartesian.

---

## PHẦN 8. Bài tập tự kiểm tra (để khắc sâu)

1. Cho $V(x,y,z)=x^2+y^2-2z^2$. Tính $\vec E=-\nabla V$ và kiểm tra $\nabla\times\vec E=\vec 0$.
2. Cho $\vec F=(x^2,xy,z)$. Tính $\nabla\cdot\vec F$ và $\nabla\times\vec F$.
3. Dùng định lý Divergence tính thông lượng của $\vec F=(x^3,y^3,z^3)$ qua mặt cầu đơn vị.
4. Chứng minh $\oint_C \vec r\cdot d\vec r=0$ bằng định lý Gradient (gợi ý: $\vec r=\nabla(r^2/2)$).
5. Trong tọa độ cầu, tính $\nabla\cdot(\hat r/r^2)$ với $r\neq0$ và giải thích kết quả $0$ (liên hệ định luật Gauss cho điện tích điểm).

---

## Kết luận — "bộ não" của phần này

Toàn bộ Giải tích Vector cho Điện từ học gói trong **một câu**:

> **Gradient** sinh ra trường thế (và $\vec E$ là trừ gradient của $V$); **Divergence** đếm nguồn (điện tích là nguồn của $\vec E$, không có nguồn từ cho $\vec B$); **Curl** đếm xoáy (biến thiên $\vec B$ sinh xoáy $\vec E$); và **bốn định lý** chỉ là bốn cách nói "tổng đạo hàm trong miền = giá trị trên biên" — giúp đổi bài toán khó (tích phân mặt/đường) thành bài toán dễ (tích phân khối/đạo hàm), đặc biệt khi có đối xứng trụ/cầu.

Nếu bạn muốn, mình có thể đi tiếp: **giải chi tiết 5 bài tập trên**, hoặc **áp dụng cụ thể vào các bài IPhO điện từ** (tụ trụ, solenoid, quả cầu tích điện, từ trường của dây dài) để thấy các công thức này "chạy" như thế nào trong đề thi thật.


---


# TÍCH PHÂN BỘI (MULTIPLE INTEGRALS) TRONG VẬT LÝ HSGQG

> Tài liệu này được viết theo đúng tinh thần triết lý trong "Thảo luận lớn về Cách giải Đề thi HSGQG Vật Lý": không dạy "dạng bài", mà dạy **First Principles + Điều kiện Cần/Đủ + Thuật toán xử lý CHỖ**. Tích phân bội ở đây được xem như một **CÔNG CỤ (ℓ)** trong thư viện công cụ của bạn, với `Dom(ℓ)`, `Pre(ℓ)`, `Post(ℓ)` được định nghĩa rõ ràng.

---

## PHẦN 0: TẠI SAO CẦN TÍCH PHÂN BỘI — TRỰC GIÁC TRƯỚC

### 0.1. Vấn đề gốc

Rất nhiều công thức Vật Lý phổ thông — ví dụ $m = \rho V$, $I = \frac{1}{2}mr^2$ (đĩa tròn), $E = \frac{kQ}{r^2}$ — chỉ đúng khi vật là **đều, đối xứng cao, hoặc là điểm**. Nhưng vật thật thì:

- Khối lượng riêng có thể thay đổi theo vị trí: $\rho(x,y,z)$.
- Điện tích phân bố trên một mặt, một khối, không phải một điểm.
- Hình dạng vật rắn không đơn giản (đĩa, cầu, trụ, nêm, vành không đều...).

**Insight cốt lõi:** Khi một đại lượng vật lý (khối lượng, điện tích, mô-men quán tính, điện trường, lực hấp dẫn, công, thông lượng...) được **sinh ra bởi một mật độ (density) trải trên một miền nhiều chiều**, ta không thể cộng "thô" được nữa — ta phải **chia nhỏ miền thành vô số phần tử vi phân, tính đóng góp của từng phần tử, rồi lấy tổng (lấy giới hạn tổng Riemann)**. Đó chính là bản chất của tích phân bội.

> Tích phân bội **không phải là một chủ đề toán học tách biệt** — nó là **phép tổng quát hóa phép cộng** khi đại lượng cần cộng trải trên 2 hoặc 3 chiều không gian.

### 0.2. Tư duy diễn dịch (First Principles)

Mọi công thức "mẹo" bạn học (như $I_{đĩa} = \frac{1}{2}mr^2$) đều là **hệ quả** của một tích phân bội tổng quát hơn:

$$I = \iiint_V r_\perp^2 \, \rho(\vec{r}) \, dV$$

Khi $\rho$ = hằng số và hình dạng đối xứng cao, tích phân này "sụp" xuống thành công thức đóng (closed-form) quen thuộc. Khi vật không đều hoặc hình dạng lạ, bạn **bắt buộc phải quay về tích phân gốc** — đây chính là lý do đề thi HSGQG/VPHO/IPHO rất thích ra các bài "phá vỡ" công thức mẹo.

---

## PHẦN 1: NỀN TẢNG TOÁN HỌC (Pre-requisite)

### 1.1. Định nghĩa (First Principles)

**Tích phân hai lớp (double integral)** trên miền phẳng $D \subset \mathbb{R}^2$:

$$\iint_D f(x,y)\, dA = \lim_{n\to\infty} \sum_{i=1}^{n} f(x_i^*, y_i^*)\, \Delta A_i$$

Tức là: chia $D$ thành $n$ ô diện tích $\Delta A_i$ rất nhỏ, nhân giá trị hàm tại mỗi ô với diện tích ô đó, cộng lại, rồi cho $n \to \infty$.

**Tích phân ba lớp (triple integral)** trên miền khối $V \subset \mathbb{R}^3$:

$$\iiint_V f(x,y,z)\, dV = \lim_{n\to\infty} \sum_{i=1}^{n} f(x_i^*, y_i^*, z_i^*)\, \Delta V_i$$

**Điều kiện cần để tích phân tồn tại (well-posedness)**: $f$ liên tục (hoặc liên tục từng khúc) trên miền $D$ (hoặc $V$) đóng và bị chặn.

### 1.2. Định lý Fubini — "CÔNG CỤ" biến tích phân bội thành tích phân lặp

**Phát biểu**: Nếu $f$ liên tục trên hình chữ nhật/hộp $R$, thì:

$$\iint_R f(x,y)\, dA = \int_a^b \left( \int_c^d f(x,y)\, dy \right) dx = \int_c^d \left( \int_a^b f(x,y)\, dx \right) dy$$

**Ý nghĩa thực chiến**: Đây là cách DUY NHẤT để tính tích phân bội bằng tay — biến nó thành **chuỗi các tích phân một biến lồng nhau**, tính từ trong ra ngoài.

**Pre(Fubini)**: Miền tích phân phải được mô tả được bằng cận trên-dưới rõ ràng cho từng biến (xem Phần 3). Nếu miền $D$ không phải hình chữ nhật, ta phải viết cận của biến trong dưới dạng **hàm của biến ngoài**.

### 1.3. Các hệ tọa độ và Jacobian — CÔNG CỤ đổi biến

Đây là phần **quan trọng nhất** về mặt kỹ thuật. Chọn sai hệ tọa độ = tự làm khó mình.

#### a) Tọa độ cực (2D): $(x,y) \to (r,\theta)$

$$x = r\cos\theta,\quad y = r\sin\theta, \qquad dA = r\, dr\, d\theta$$

**Pre**: Dùng khi miền có **đối xứng trụ/tròn quanh gốc tọa độ** (đĩa, vành, hình quạt).

#### b) Tọa độ trụ (3D): $(x,y,z) \to (r,\theta,z)$

$$x = r\cos\theta,\ y = r\sin\theta,\ z = z, \qquad dV = r\, dr\, d\theta\, dz$$

**Pre**: Dùng khi vật có **trục đối xứng** (hình trụ, dây dẫn thẳng dài, cuộn dây solenoid).

#### c) Tọa độ cầu (3D): $(x,y,z) \to (\rho,\theta,\phi)$

$$x = \rho\sin\phi\cos\theta,\ y = \rho\sin\phi\sin\theta,\ z = \rho\cos\phi, \qquad dV = \rho^2 \sin\phi\, d\rho\, d\phi\, d\theta$$

(quy ước: $\phi$ là góc tính từ trục $z$, $\theta$ là góc phương vị — **LƯU Ý: một số sách Vật Lý đảo ký hiệu $\theta \leftrightarrow \phi$ so với sách Toán, luôn kiểm tra lại định nghĩa trước khi dùng!**)

**Pre**: Dùng khi vật có **đối xứng tâm** (quả cầu, vỏ cầu).

#### d) Jacobian tổng quát — khi đổi biến bất kỳ $(x,y) \to (u,v)$

$$dA = \left| \frac{\partial(x,y)}{\partial(u,v)} \right| du\, dv, \qquad \frac{\partial(x,y)}{\partial(u,v)} = \det\begin{pmatrix} \partial x/\partial u & \partial x/\partial v \\ \partial y/\partial u & \partial y/\partial v \end{pmatrix}$$

**Nguyên tắc chuyển tầng**: Trước khi học các hệ tọa độ "có sẵn" (cực, trụ, cầu), hãy hiểu rằng chúng chỉ là **trường hợp riêng của phép đổi biến tổng quát qua Jacobian**. Nắm Jacobian → bạn có thể tự chế hệ tọa độ phù hợp cho bài lạ (ví dụ tọa độ elip, tọa độ parabol).

---

## PHẦN 2: ĐIỀU KIỆN CẦN & ĐỦ — KHI NÀO PHẢI DÙNG TÍCH PHÂN BỘI

Đây là phần giải quyết **Vấn đề tìm kiếm (Search Problem)** theo đúng tinh thần tài liệu gốc: tìm **CHỖ** mà công cụ "Tích phân bội" cần được áp dụng.

### 2.1. Điều kiện CẦN (Necessary — thiếu thì chắc chắn không cần tích phân bội)

Bài toán phải có **ít nhất một đại lượng trải liên tục trên miền ≥ 2 chiều** mà bạn cần "cộng dồn" đóng góp. Các tín hiệu nhận diện trong đề bài:

- Đề cho **mật độ** (khối lượng riêng $\rho(\vec r)$, mật độ điện tích mặt $\sigma$, mật độ điện tích khối $\rho_q$, mật độ dòng $\vec J$) **là hàm của vị trí**, không phải hằng số.
- Đề hỏi về đại lượng tổng: khối lượng, điện tích, mô-men quán tính, mô-men lưỡng cực, trọng tâm, điện trường/từ trường tại một điểm do một vật **có kích thước** (không phải điện tích điểm) gây ra, công của lực biến thiên, thông lượng qua một mặt không phẳng, lực hút hấp dẫn giữa hai vật có kích thước.
- Hình dạng vật **không đối xứng đủ cao** để dùng định luật Gauss/Ampere "tắt" (xem 2.3).

### 2.2. Điều kiện ĐỦ (Sufficient — có precondition này thì chắc chắn thiết lập được)

Bạn **chắc chắn thiết lập được** tích phân bội khi và chỉ khi bạn xác định được **đầy đủ 4 thành phần**:

1. **Phần tử vi phân** $dm$, $dq$, $dI$, $dE$,... — biểu thức cho đóng góp của MỘT phần tử nhỏ của vật.
2. **Hệ tọa độ** mô tả vị trí của phần tử đó, phù hợp với đối xứng của vật (Phần 1.3).
3. **Miền lấy tích phân** $D$ hoặc $V$ — biên của vật trong hệ tọa độ đã chọn, viết được thành cận trên/dưới tường minh.
4. **Hàm cần lấy tổng** $f$ tại vị trí phần tử đó (ví dụ $r_\perp^2$ cho mô-men quán tính).

**Nếu thiếu bất kỳ thành phần nào trong 4 cái trên → bạn CHƯA thể viết tích phân, phải quay lại mô hình hóa.**

### 2.3. Khi nào KHÔNG NÊN "brute-force" bằng tích phân bội

Đây là "điểm neo" bẫy thường gặp: đề cho vật có đối xứng rất cao (cầu, trụ, phẳng vô hạn) để **gài bạn đi tích phân trực tiếp trong khi có công cụ mạnh hơn**:

- Đối xứng cầu/trụ/phẳng cho điện trường, trọng trường → ưu tiên xét **Định luật Gauss** trước (biến tích phân mặt thành phép nhân đại số).
- Vật đối xứng cho mô-men quán tính đã có sẵn qua **Định lý trục song song (Parallel Axis)** hoặc **Định lý cộng trục vuông góc (Perpendicular Axis, chỉ cho vật phẳng)** → tránh tích phân lại từ đầu nếu có thể lắp ghép từ các mảnh đã biết.

**Nguyên tắc chọn công cụ**: Luôn luôn kiểm tra đối xứng trước — nếu đối xứng đủ cao và công cụ "tắt" áp dụng được, dùng nó. Tích phân bội là công cụ **tổng quát nhất nhưng tốn thời gian nhất** — chỉ dùng khi các công cụ "tắt" (Gauss, định lý trục,...) không thỏa Pre của chúng.

---

## PHẦN 3: "THUẬT TOÁN" THIẾT LẬP TÍCH PHÂN BỘI TRONG VẬT LÝ

Đây là quy trình **máy móc**, giảm tối thiểu phụ thuộc trực giác, áp dụng được cho hầu hết bài HSGQG.

### Bước 1 — Xác định đại lượng vi phân gốc (Isolate the differential element)

Viết biểu thức cho phần tử vi phân **cơ bản nhất** liên quan đến mật độ đề cho. Ví dụ:

- $dm = \rho\, dV$ (khối), $dm = \sigma\, dA$ (mặt), $dm = \lambda\, dl$ (dây/thanh).
- $dq = \sigma\, dA$, $dq = \rho_q\, dV$, $dq = \lambda\, dl$.

### Bước 2 — Chọn hệ tọa độ theo đối xứng của VẬT (không phải theo thói quen)

Quy tắc chọn (Pre của từng hệ tọa độ, xem 1.3):

| Hình dạng vật | Hệ tọa độ nên chọn |
|---|---|
| Thanh thẳng, dây thẳng | Descartes 1D dọc theo thanh |
| Vành tròn, đĩa tròn, hình quạt | Cực (2D) |
| Trụ, ống trụ, dây dài | Trụ (3D) |
| Cầu, vỏ cầu | Cầu (3D) |
| Hình dạng bất kỳ không đối xứng | Descartes, hoặc tự xây hệ tọa độ phù hợp qua Jacobian |

### Bước 3 — Viết biên của vật trong hệ tọa độ đã chọn (xác định miền $D$/$V$)

Đây là bước hay gây lỗi nhất. Nguyên tắc:

- **Cận của biến NGOÀI CÙNG** (được lấy tích phân sau cùng) phải là **hằng số**.
- **Cận của các biến TRONG** có thể là hàm của các biến ngoài nó.
- Vẽ hình, xác định "quét" biến nào trước — thường quét biến có khoảng giá trị **phụ thuộc vào biến còn lại** trước (tích phân trong), biến độc lập sau (tích phân ngoài).

**Kỹ thuật kiểm tra nhanh**: Thử với 1-2 giá trị biên cụ thể, xem có khớp hình học không (dimensional/sanity check).

### Bước 4 — Viết hàm cần lấy tổng tại vị trí phần tử (đưa về CÙNG hệ tọa độ với bước 2)

Ví dụ: với mô-men quán tính quanh trục $z$, hàm cần lấy tổng là $r_\perp^2$ — khoảng cách vuông góc từ phần tử đến trục quay, **viết theo hệ tọa độ đã chọn**, KHÔNG được lẫn hệ tọa độ khác.

**Bẫy thường gặp**: Trộn lẫn biến tích phân của các hệ tọa độ khác nhau trong cùng một tích phân (ví dụ dùng $r$ của tọa độ cầu cho field point, nhưng $r'$ của tọa độ trụ cho source point, mà không phân biệt rõ) — đây là lỗi kinh điển khi tính điện trường/trọng trường gây bởi vật có kích thước.

### Bước 5 — Ráp tích phân và áp dụng Fubini

$$\text{Đại lượng cần tìm} = \iint_D \text{hoặc} \iiint_V (\text{hàm Bước 4}) \times (\text{phần tử Bước 1, viết lại theo hệ tọa độ}) $$

Chuyển thành tích phân lặp theo đúng thứ tự biên đã xác định ở Bước 3.

### Bước 6 — Kiểm tra tính hợp lệ của kết quả (Derivation Validity — Phần 7 Model Specification)

- **Phân tích thứ nguyên**: Kết quả có đúng đơn vị không?
- **Giới hạn đặc biệt**: Cho tham số về 0 hoặc vô cùng, kết quả có khớp với trường hợp đã biết không? (ví dụ: cho bán kính trong của vành $\to 0$, công thức có trở về công thức đĩa đặc không?)
- **Đối xứng**: Kết quả có tôn trọng đối xứng của bài toán không? (ví dụ điện trường do vật đối xứng trụ phải vuông góc với trục, không có thành phần dọc trục nếu vô hạn dài)

---

## PHẦN 4: CÁC BẤT BIẾN (INVARIANTS) CẦN KHẮC CỐT GHI TÂM

Đây là những điều **không đổi dù bài toán biến tấu thế nào** — chúng chính là "cốt lõi" theo First Principles:

1. **Nguyên lý chồng chất (Superposition)**: Mọi tích phân bội trong Vật Lý THỰC CHẤT là áp dụng nguyên lý chồng chất ở dạng liên tục — tổng vô hạn các đóng góp vi phân độc lập. Đây là lý do tích phân bội áp dụng được cho khối lượng, điện tích, lực hấp dẫn, điện trường (tuyến tính) nhưng **KHÔNG áp dụng trực tiếp được cho các đại lượng phi tuyến** (ví dụ không thể tích phân "thế năng hấp dẫn của hệ" bằng cách cộng thế năng từng cặp phần tử một cách ngây thơ — phải cẩn thận đếm đôi/không đếm đôi).

2. **Tính cộng được (Additivity) theo miền**: $\iint_{D_1 \cup D_2} f\, dA = \iint_{D_1} f\, dA + \iint_{D_2} f\, dA$ nếu $D_1, D_2$ không giao nhau. → Đây là cơ sở cho kỹ thuật **"chia để trị"**: vật hình dạng phức tạp = tổng/hiệu của các vật hình dạng đơn giản (ví dụ: vành = đĩa lớn − đĩa nhỏ; tích phân cũng cộng/trừ theo).

3. **Jacobian luôn dương (giá trị tuyệt đối)**: $dA, dV$ luôn dương bất kể hướng đổi biến — quên dấu trị tuyệt đối là lỗi rất phổ biến khi đổi biến.

4. **Thứ tự lấy tích phân có thể đổi (Fubini) NHƯNG cận phải đổi theo tương ứng** — đổi thứ tự tích phân mà giữ nguyên cận là lỗi nghiêm trọng.

5. **Đối xứng của bài toán quyết định đối xứng của kết quả** — nếu nguồn đối xứng cầu thì field cũng phải đối xứng cầu (chỉ phụ thuộc $\rho$, hướng theo $\hat\rho$). Đây là bất biến dùng để **kiểm tra ngược (sanity check)** kết quả tích phân.

---

## PHẦN 5: ỨNG DỤNG VẬT LÝ CHI TIẾT (Modular Library — Thư viện precondition)

### 5.1. Khối lượng và khối tâm

$$m = \iiint_V \rho\, dV, \qquad \vec{r}_{cm} = \frac{1}{m}\iiint_V \vec{r}\, \rho\, dV$$

**Pre**: Biết $\rho(\vec r)$ (có thể hằng số hoặc hàm vị trí).

**Mẹo giảm bậc**: Nếu vật đối xứng qua một mặt phẳng/trục/tâm, khối tâm tự động nằm trên đó theo đối xứng — **không cần tích phân cho các thành phần đó**, chỉ tích phân cho thành phần không đối xứng.

### 5.2. Mô-men quán tính

$$I = \iiint_V r_\perp^2\, \rho\, dV$$

**Thư viện kết quả chuẩn (để kiểm tra/kiểm tra giới hạn, KHÔNG học thuộc để thay tích phân khi vật không đều)**:

- Thanh đồng chất dài $L$, quanh trục qua giữa, vuông góc thanh: $I = \frac{1}{12}mL^2$
- Đĩa đặc đồng chất bán kính $R$, quanh trục đối xứng: $I = \frac{1}{2}mR^2$
- Vành mỏng bán kính $R$: $I = mR^2$
- Cầu đặc đồng chất: $I = \frac{2}{5}mR^2$
- Vỏ cầu mỏng: $I = \frac{2}{3}mR^2$

**Định lý trục song song (Steiner)**: $I = I_{cm} + md^2$ — dùng để **tránh tích phân lại** khi trục quay không qua khối tâm, với điều kiện đủ là bạn đã biết $I_{cm}$.

### 5.3. Điện trường do vật tích điện có kích thước (bài kinh điển HSGQG)

$$\vec{E}(\vec{r}) = \frac{1}{4\pi\varepsilon_0} \iiint_{V'} \frac{(\vec{r} - \vec{r}')}{|\vec{r} - \vec{r}'|^3}\, \rho_q(\vec{r}')\, dV'$$

**Lưu ý CỰC KỲ QUAN TRỌNG**: $\vec r$ (điểm khảo sát/field point) và $\vec r'$ (điểm nguồn/source point, biến tích phân) là **hai điểm khác nhau** — đây là nguồn lỗi số 1 khi học sinh mới làm quen. Luôn vẽ hình, đặt tên rõ ràng, không bao giờ nhầm lẫn.

**Quy trình giảm bậc cho bài thi** (ví dụ: đĩa tích điện đều, tính $E$ trên trục):

1. Chia đĩa thành các **vành tròn** bán kính $r'$, bề dày $dr'$ → mỗi vành có $dq = \sigma \cdot 2\pi r' dr'$ (đã "tích phân sẵn" theo góc nhờ đối xứng — đây là mẹo giảm từ tích phân 2 lớp xuống 1 lớp).
2. Điện trường do một vành trên trục đã là công thức đã biết (hoặc tự suy từ First Principles bằng đối xứng: thành phần vuông góc trục triệt tiêu).
3. Tích phân theo $r'$ từ $0$ đến $R$.

**Đây chính là minh họa cho "Tư duy Lắp ghép" (Modular Thinking)**: không nhất thiết phải viết tích phân 2 lớp đầy đủ nếu một chiều đã "cho không" nhờ đối xứng — hãy tận dụng đối xứng để **hạ bậc tích phân trước khi brute-force**.

### 5.4. Thông lượng và Định luật Gauss (khi nào tích phân mặt "sụp" thành đại số)

$$\Phi_E = \oiint_S \vec{E}\cdot d\vec{A} = \frac{Q_{in}}{\varepsilon_0}$$

**Pre để "tắt" tích phân mặt thành phép nhân**: Phải chọn được **mặt Gauss** sao cho trên đó $|\vec E|$ không đổi và $\vec E \parallel d\vec A$ (hoặc vuông góc, khi đó không đóng góp). Điều này CHỈ xảy ra khi vật nguồn có đối xứng cầu/trụ/phẳng **và** bạn chọn mặt Gauss cùng dạng đối xứng đó.

**Nếu Pre này không thỏa** (vật không đối xứng đủ cao) → phải quay về tích phân bội trực tiếp như 5.3.

### 5.5. Công của lực biến thiên trên đường cong / qua miền 2D-3D

$$W = \int_C \vec{F}\cdot d\vec{l} \quad (\text{tích phân đường, không phải tích phân bội — phân biệt rõ!})$$

Lưu ý: tích phân đường (line integral) **khác** tích phân bội — nhiều học sinh nhầm lẫn khi bài có cả hai loại trong cùng đề (ví dụ: công của điện trường do vật tích điện có kích thước → cần tích phân bội để tìm $\vec E$ trước, sau đó tích phân đường để tìm $W$).

---

## PHẦN 6: CÁC BẪY THƯỜNG GẶP TRONG ĐỀ THI

1. **Nhầm field point và source point** khi tính trường gây bởi vật có kích thước (5.3).
2. **Không hạ bậc tích phân** dù đối xứng cho phép — brute-force tích phân 2-3 lớp trong khi chỉ cần 1 lớp (tốn thời gian phòng thi).
3. **Cận tích phân sai thứ tự** khi đổi Fubini — đặc biệt khi miền không phải hình chữ nhật/hộp.
4. **Quên Jacobian** hoặc quên trị tuyệt đối khi đổi biến.
5. **Dùng công thức "mẹo" đóng (closed-form)** (như $I = \frac{1}{2}mR^2$) cho vật **không đều** $\rho \neq$ hằng số — đây là bẫy kinh điển, đề sẽ cho $\rho(r)$ biến thiên để buộc bạn quay về tích phân gốc.
6. **Bỏ sót miền tích phân** khi vật có lỗ/khoét — quên dùng tính cộng được theo miền (Phần 4.2) để trừ phần khoét.
7. **Nhầm $\theta$ và $\phi$** giữa quy ước Toán học và quy ước Vật Lý trong tọa độ cầu (Phần 1.3c).
8. **Không kiểm tra giới hạn/thứ nguyên** sau khi ra kết quả → bỏ lỡ cơ hội tự phát hiện sai sót ngay trong phòng thi.

---

## PHẦN 7: QUY TRÌNH KIỂM TRA TỔNG HỢP (Checklist trước khi viết tích phân)

```
┌─────────────────────────────────────────────┐
│ 1. Đại lượng cần tìm là TỔNG của cái gì?     │
│    → Viết phần tử vi phân (dm, dq, dI,...)    │
├─────────────────────────────────────────────┤
│ 2. Vật có đối xứng gì? (cầu/trụ/phẳng/không) │
│    → Có dùng được Gauss/định lý trục không?   │
│    Có → dùng công cụ "tắt". Không → bước 3.   │
├─────────────────────────────────────────────┤
│ 3. Chọn hệ tọa độ khớp đối xứng vật           │
├─────────────────────────────────────────────┤
│ 4. Viết biên miền D/V theo hệ tọa độ đó,      │
│    xác định thứ tự quét biến                  │
├─────────────────────────────────────────────┤
│ 5. Viết hàm cần lấy tổng f, CÙNG hệ tọa độ    │
│    với phần tử vi phân (không trộn hệ)        │
├─────────────────────────────────────────────┤
│ 6. Tận dụng đối xứng để HẠ BẬC nếu có thể     │
│    (ví dụ: tích phân góc "cho không")         │
├─────────────────────────────────────────────┤
│ 7. Ráp Fubini, tính từ trong ra ngoài          │
├─────────────────────────────────────────────┤
│ 8. Kiểm tra: thứ nguyên? giới hạn đặc biệt?    │
│    đối xứng kết quả có hợp lý không?           │
└─────────────────────────────────────────────┘
```

---

## PHẦN 8: BÀI TẬP LUYỆN TẬP ĐỀ XUẤT (tự giải, không tra lời giải trước)

1. Tìm mô-men quán tính của một thanh có khối lượng riêng theo chiều dài biến thiên $\lambda(x) = \lambda_0 (1 + x/L)$, dài $L$, quanh trục vuông góc qua một đầu thanh.
2. Tìm điện trường trên trục đối xứng của một **vành** (không phải đĩa đặc) bán kính $R$, tích điện đều $Q$, tại điểm cách tâm vành khoảng $z$ trên trục. So sánh giới hạn $z \gg R$ với công thức điện tích điểm.
3. Một đĩa tích điện với mật độ mặt không đều $\sigma(r) = \sigma_0 (r/R)$ (tăng dần ra biên). Tìm điện tích tổng và điện trường tại tâm đối xứng... (gợi ý: tại tâm, dùng đối xứng để lý luận trước khi tích phân).
4. Tìm khối tâm của một tấm phẳng hình một phần tư đĩa tròn bán kính $R$, khối lượng riêng mặt đều $\sigma$.
5. (Nâng cao - mức VPHO) Tìm lực hấp dẫn giữa một thanh mảnh dài $L$ khối lượng $M$ và một chất điểm khối lượng $m$ đặt trên đường kéo dài của thanh, cách đầu gần nhất một khoảng $d$. So sánh với công thức lực hấp dẫn điểm khi $d \gg L$.

---

## LỜI KẾT PHẦN NÀY

Tích phân bội không phải là "một chương Toán phải học riêng" — nó là **ngôn ngữ hình thức của Nguyên lý chồng chất liên tục**. Một khi bạn thấm được Bước 1–6 ở Phần 3 như phản xạ, bạn sẽ thấy: "đĩa tích điện", "thanh không đều", "khối cầu đặc biệt", "nêm có mật độ biến thiên" — tất cả **chỉ là lá khác màu mọc từ cùng một gốc cây**, đúng như triết lý tổng của tài liệu gốc.

**Nhắc lại bất biến quan trọng nhất**: *Nếu bạn không thể viết đủ 4 thành phần (phần tử vi phân, hệ tọa độ, miền, hàm cần tổng), bạn chưa thực sự hiểu bài — hãy quay lại mô hình hóa, đừng cố "đoán" công thức.*
