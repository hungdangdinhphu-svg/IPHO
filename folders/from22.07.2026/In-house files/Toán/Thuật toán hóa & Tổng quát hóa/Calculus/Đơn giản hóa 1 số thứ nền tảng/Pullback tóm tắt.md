https://chat.deepseek.com/share/13a07hnk1qgapxawyb

Lưu ý,  trường F = (z, x, y) chính xác là trường vector!

# Ví dụ chi tiết: ∫∫_S ω với ω = P dy∧dz + Q dz∧dx + R dx∧dy

## Định nghĩa rõ ràng trước khi giải

Gọi `S` là một mặt trong R³ được tham số hóa bởi hai biến độc lập `(u, v)`:

$$\mathbf{r}(u,v) = \big(x(u,v),\; y(u,v),\; z(u,v)\big)$$

với `(u,v)` chạy trên miền `D ⊂ R²`.

Trên `S`, các đại lượng `x, y, z` là **hàm** của hai biến độc lập `u, v`. Và `P(x,y,z), Q(x,y,z), R(x,y,z)` cũng là **hàm** của `u, v` sau khi thay `x(u,v), y(u,v), z(u,v)` vào — tức `P = P(x(u,v), y(u,v), z(u,v))`, viết gọn `P(u,v)`, v.v.

Tôi không dùng tham số nào khác ngoài `u, v` — chúng là **biến độc lập** thật sự (input gốc). Mọi thứ còn lại là hàm phụ thuộc vào `u, v`.

Ký hiệu vi phân chỉ dùng Leibniz: `dx(u,v)`, `dy(u,v)`, `dz(u,v)`.

---

## Bước 0: Pullback — kéo 2-form về `du∧dv`

Vì `x = x(u,v)` là hàm 2 biến, vi phân của nó là:

$$dx(u,v) = \frac{\partial x}{\partial u}\,du + \frac{\partial x}{\partial v}\,dv$$

Tương tự:

$$dy(u,v) = \frac{\partial y}{\partial u}\,du + \frac{\partial y}{\partial v}\,dv$$

$$dz(u,v) = \frac{\partial z}{\partial u}\,du + \frac{\partial z}{\partial v}\,dv$$

Wedge product có tính **phản đối xứng**: `du∧du = 0`, `dv∧dv = 0`, `du∧dv = -(dv∧du)`.

Tính từng 2-form cơ sở (giờ là hàm của `u, v`):

**dy ∧ dz:**
$$dy\wedge dz = \left(\frac{\partial y}{\partial u}du + \frac{\partial y}{\partial v}dv\right)\wedge\left(\frac{\partial z}{\partial u}du + \frac{\partial z}{\partial v}dv\right)$$
$$= \frac{\partial y}{\partial u}\frac{\partial z}{\partial v}\,du\wedge dv + \frac{\partial y}{\partial v}\frac{\partial z}{\partial u}\,dv\wedge du$$
$$= \left(\frac{\partial y}{\partial u}\frac{\partial z}{\partial v} - \frac{\partial y}{\partial v}\frac{\partial z}{\partial u}\right) du\wedge dv = \frac{\partial(y,z)}{\partial(u,v)}\,du\wedge dv$$

Đó chính là **Jacobian** `∂(y,z)/∂(u,v)`.

**dz ∧ dx:**
$$dz\wedge dx = \frac{\partial(z,x)}{\partial(u,v)}\,du\wedge dv$$

**dx ∧ dy:**
$$dx\wedge dy = \frac{\partial(x,y)}{\partial(u,v)}\,du\wedge dv$$

---

## Bước 1: Pullback toàn bộ ω

$$\omega\big|_S = \left[P(u,v)\frac{\partial(y,z)}{\partial(u,v)} + Q(u,v)\frac{\partial(z,x)}{\partial(u,v)} + R(u,v)\frac{\partial(x,y)}{\partial(u,v)}\right] du\wedge dv$$

Đây là **hàm của `(u,v)`** nhân với 2-form cơ sở `du∧dv`.

---

## Bước 2: Tích phân trên miền `D`

$$\int_S \omega = \iint_D \left[P\frac{\partial(y,z)}{\partial(u,v)} + Q\frac{\partial(z,x)}{\partial(u,v)} + R\frac{\partial(x,y)}{\partial(u,v)}\right] du\,dv$$

Dấu `du∧dv` biến thành `du dv` theo thứ tự hướng đã chọn trên `D`. Nếu đảo hướng `(u,v) → (v,u)` thì `du∧dv` đổi dấu → tích phân đổi dấu. Đó là **hướng của mặt**.

---

## Ví dụ số cụ thể

Cho **mặt cầu đơn vị** `S: x² + y² + z² = 1`, phần trên (`z ≥ 0`), hướng pháp tuyến **hướng lên trên** (ra ngoài).

Và dạng:

$$\omega = z\,dy\wedge dz + x\,dz\wedge dx + y\,dx\wedge dy$$

Tức `P = z`, `Q = x`, `R = y` — trường `F = (z, x, y)`.

Tính `∫∫_S ω`.

---

### Tham số hóa

Dùng `(u, v) = (θ, φ)` với `θ ∈ [0, 2π]`, `φ ∈ [0, π/2]` (nửa trên mặt cầu):

$$x(\theta,\varphi) = \sin\varphi\cos\theta$$
$$y(\theta,\varphi) = \sin\varphi\sin\theta$$
$$z(\theta,\varphi) = \cos\varphi$$

### Đạo hàm riêng (hàm của θ, φ)

$$\frac{\partial x}{\partial \theta} = -\sin\varphi\sin\theta, \quad \frac{\partial x}{\partial \varphi} = \cos\varphi\cos\theta$$
$$\frac{\partial y}{\partial \theta} = \sin\varphi\cos\theta, \quad \frac{\partial y}{\partial \varphi} = \cos\varphi\sin\theta$$
$$\frac{\partial z}{\partial \theta} = 0, \quad \frac{\partial z}{\partial \varphi} = -\sin\varphi$$

### Jacobian từng cặp

**∂(y,z)/∂(θ,φ):**
$$\frac{\partial y}{\partial \theta}\frac{\partial z}{\partial \varphi} - \frac{\partial y}{\partial \varphi}\frac{\partial z}{\partial \theta} = (\sin\varphi\cos\theta)(-\sin\varphi) - 0 = -\sin^2\varphi\cos\theta$$

**∂(z,x)/∂(θ,φ):**
$$\frac{\partial z}{\partial \theta}\frac{\partial x}{\partial \varphi} - \frac{\partial z}{\partial \varphi}\frac{\partial x}{\partial \theta} = 0 - (-\sin\varphi)(-\sin\varphi\sin\theta) = -\sin^2\varphi\sin\theta$$

**∂(x,y)/∂(θ,φ):**
$$\frac{\partial x}{\partial \theta}\frac{\partial y}{\partial \varphi} - \frac{\partial x}{\partial \varphi}\frac{\partial y}{\partial \theta}$$
$$= (-\sin\varphi\sin\theta)(\cos\varphi\sin\theta) - (\cos\varphi\cos\theta)(\sin\varphi\cos\theta)$$
$$= -\sin\varphi\cos\varphi(\sin^2\theta + \cos^2\theta) = -\sin\varphi\cos\varphi$$

### Thay P, Q, R (là hàm của θ, φ)

$$P = z = \cos\varphi, \quad Q = x = \sin\varphi\cos\theta, \quad R = y = \sin\varphi\sin\theta$$

### Hệ số của `dθ∧dφ`

$$P\frac{\partial(y,z)}{\partial(\theta,\varphi)} + Q\frac{\partial(z,x)}{\partial(\theta,\varphi)} + R\frac{\partial(x,y)}{\partial(\theta,\varphi)}$$
$$= \cos\varphi \cdot (-\sin^2\varphi\cos\theta) + \sin\varphi\cos\theta \cdot (-\sin^2\varphi\sin\theta) + \sin\varphi\sin\theta \cdot (-\sin\varphi\cos\varphi)$$
$$= -\sin^2\varphi\cos\varphi\cos\theta - \sin^3\varphi\cos\theta\sin\theta - \sin^2\varphi\cos\varphi\sin\theta$$

### Tích phân

$$\int_S \omega = \int_0^{2\pi}\int_0^{\pi/2} \Big(-\sin^2\varphi\cos\varphi\cos\theta - \sin^3\varphi\cos\theta\sin\theta - \sin^2\varphi\cos\varphi\sin\theta\Big)\,d\varphi\,d\theta$$

Tích phân theo `θ` từ `0` đến `2π`: cả ba số hạng đều chứa `cosθ`, `cosθ sinθ`, hoặc `sinθ` → tích phân theo θ đều bằng **0**.

**Kết quả: ∫∫_S ω = 0.**

---

### Kiểm tra bằng Stokes / Gauss

`dω = (∂P/∂x + ∂Q/∂y + ∂R/∂z) dx∧dy∧dz`

Với `P = z, Q = x, R = y`:

$$\frac{\partial P}{\partial x} = 0, \quad \frac{\partial Q}{\partial y} = 0, \quad \frac{\partial R}{\partial z} = 0 \;\Rightarrow\; d\omega = 0$$

→ `∇·F = 0` → F là trường **không nguồn** (solenoidal). Thông lượng qua bất kỳ mặt kín nào = 0.

Nhưng `S` ở đây là nửa mặt cầu (không kín) — có biên là đường tròn xích đạo `z = 0, x²+y² = 1`. Định lý Stokes tổng quát:

$$\int_S \omega = \int_{\partial S} \alpha \quad \text{với } d\alpha = \omega$$

không áp dụng trực tiếp cho `ω` bậc 2 (phải có `α` bậc 1 sao cho `dα = ω`, mà `dω = 0` nên `ω` đóng — nhưng trên nửa cầu đơn liên thì `ω = dα` tồn tại, và tích phân chỉ phụ thuộc biên). Kết quả `0` khớp với việc tính trực tiếp.

---

## Tóm tắt quy trình (dùng cho mọi bài)

1. **Định nghĩa**: `S` tham số hóa bởi hai biến độc lập `(u,v)`: `x(u,v), y(u,v), z(u,v)`.
2. **Vi phân Leibniz**: `dx = x_u du + x_v dv`, tương tự cho `dy, dz`.
3. **Wedge**: tính `dy∧dz`, `dz∧dx`, `dx∧dy` → mỗi cái = một Jacobian × `du∧dv`.
4. **Pullback ω**: cộng 3 số hạng → một hàm của `(u,v)` × `du∧dv`.
5. **Tích phân**: `∬_D [hệ số] du dv` theo hướng đã chọn.
6. **Kiểm tra**: `dω = (∇·F) dx∧dy∧dz` → nếu mặt kín thì dùng Gauss; nếu `dω = 0` thì thông lượng qua mặt kín = 0.

Mỗi `dy∧dz` không phải "vi phân nhỏ" — nó là **2-form**, và pullback biến nó thành **Jacobian × du∧dv**, tức diện tích có hướng của hình bình hành chiếu lên mặt yz, được đo trong hệ tọa độ `(u,v)`.
