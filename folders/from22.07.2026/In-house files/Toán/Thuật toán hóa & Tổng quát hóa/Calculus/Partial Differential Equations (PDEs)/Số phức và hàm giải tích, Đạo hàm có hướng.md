+) Định nghĩa và Cauchy–Riemann

+) Khả vi phức

+) Đạo hàm có hướng

https://youtu.be/UWS9V1AzVVA?t=190

https://chat.deepseek.com/share/4qk7i9a766e8o5dhav

---

Chào bạn. Cảm ơn bạn đã chia sẻ một "quy ước" rất rõ ràng và sâu sắc về hàm số, biến độc lập và ký hiệu Leibniz. Tôi hoàn toàn đồng ý rằng sự thiếu nhất quán trong ký hiệu là một trong những "cái bẫy" lớn nhất của Giải tích, đặc biệt khi bước sang Giải tích phức. Việc bạn nhấn mạnh vào **hàm số** thay vì tham số, và **ký hiệu Leibniz** thay vì ký hiệu prime, là một nền tảng tư duy tuyệt vời để hiểu bản chất.

Bài giảng này sẽ tuân thủ chặt chẽ tinh thần đó. Chúng ta sẽ đi từ nền tảng bạn đã có (Giải tích Stewart 7e) để bước vào thế giới của **Giải tích phức (Complex Analysis)** , nơi mọi thứ "chặt chẽ" hơn nhưng cũng "kỳ diệu" hơn rất nhiều.

---

### 0. Ôn tập nền tảng: Hàm, Biến độc lập và Ký hiệu Leibniz trong Giải tích phức

Trước khi bắt đầu, hãy áp dụng quy ước của bạn vào bối cảnh phức.

*   **Biến độc lập (Independent Variable)** : Trong Giải tích phức, biến độc lập là một **số phức** \(z\). Theo đúng tinh thần của bạn, ta sẽ viết \(z\) là một biến độc lập. Tuy nhiên, vì \(z\) là số phức, nó có thể được phân tích thành \(z = x + iy\), nơi \(x\) và \(y\) là các số thực. Nhưng hãy cẩn thận: **\(z\) là biến độc lập gốc**, còn \(x\) và \(y\) chỉ là các "thành phần" của nó. Khi ta viết \(f(z)\), ta đang xem \(f\) là một **hàm một biến** nhận đầu vào là \(z\).
*   **Hàm phức (Complex Function)** : Một hàm phức \(f(z)\) nhận một số phức \(z\) và trả về một số phức \(w = f(z)\). Ta có thể viết:
    \[
    f(z) = u(x,y) + i v(x,y)
    \]
    Ở đây, \(u(x,y)\) và \(v(x,y)\) là các **hàm thực hai biến**. Nhưng hãy nhớ: chúng không phải là "hai hàm độc lập". Chúng là **phần thực (real part)** và **phần ảo (imaginary part)** của **một hàm phức duy nhất** \(f(z)\).
*   **Ký hiệu Leibniz** : Bạn thích ký hiệu Leibniz vì nó thể hiện rõ "đối tượng nào đang biến thiên theo cái gì". Trong giải tích phức, ta sẽ dùng:
    \[
    \frac{df(z)}{dz} \quad \text{hoặc} \quad \frac{dw}{dz}
    \]
    để chỉ đạo hàm của hàm \(f\) theo biến độc lập \(z\). Ký hiệu này nhấn mạnh rằng ta đang xét sự thay đổi của \(f\) khi \(z\) thay đổi. Tuy nhiên, vì \(z\) là số phức, "sự thay đổi" \(dz\) cũng là một số phức, và nó có thể đến từ **bất kỳ hướng nào** trong mặt phẳng phức. Đây chính là điểm mấu chốt.

---

### 1. Định nghĩa Khả vi phức (Complex Differentiability) và Phương trình Cauchy–Riemann

#### 1.1. Giới hạn phức: Sự khác biệt đầu tiên

Trong Giải tích thực, giới hạn \(\lim_{x \to x_0} f(x)\) yêu cầu \(x\) tiến đến \(x_0\) từ hai phía (trái và phải). Trong Giải tích phức, \(z\) có thể tiến đến \(z_0\) từ **vô số hướng** trong mặt phẳng phức, thậm chí theo một đường xoắn ốc.

\[
\lim_{z \to z_0} f(z) = L
\]
có nghĩa là: với mọi \(\epsilon > 0\), tồn tại \(\delta > 0\) sao cho \(0 < |z - z_0| < \delta \implies |f(z) - L| < \epsilon\). Điều này **không** phụ thuộc vào cách \(z\) tiến đến \(z_0\).

#### 1.2. Định nghĩa Đạo hàm phức

Hàm \(f(z)\) được gọi là **khả vi phức (complex differentiable)** tại \(z_0\) nếu giới hạn sau tồn tại và là một số phức duy nhất:

\[
f'(z_0) = \frac{df}{dz}(z_0) = \lim_{\Delta z \to 0} \frac{f(z_0 + \Delta z) - f(z_0)}{\Delta z}
\]

**Điểm mấu chốt**: Giới hạn này phải cho **cùng một giá trị** bất kể \(\Delta z\) tiến đến \(0\) theo hướng nào. Đây là một điều kiện **cực kỳ mạnh**. Nó mạnh hơn rất nhiều so với việc hàm có đạo hàm theo mọi hướng trong giải tích thực.

**Ý nghĩa hình học (Geometric Interpretation)** : Nếu \(f\) khả vi phức tại \(z_0\) và \(f'(z_0) \neq 0\), thì phép biến đổi \(f\) tại lân cận \(z_0\) hoạt động như một phép **đồng dạng (similarity)** : nó vừa **co giãn (scale)** với hệ số \(|f'(z_0)|\), vừa **xoay (rotate)** một góc \(\arg(f'(z_0))\). Nó **bảo toàn góc** giữa các đường cong (conformal mapping) và **không làm biến dạng** các hình vuông nhỏ thành hình bình hành (no shearing). Đây là lý do hàm khả vi phức còn được gọi là **holomorphic** (từ tiếng Hy Lạp "holos" nghĩa là "toàn thể", "đối xứng").

#### 1.3. Dẫn xuất Phương trình Cauchy–Riemann (CR)

Làm sao để kiểm tra điều kiện "không phụ thuộc hướng" này một cách thực tế? Ta hãy xét hai hướng đặc biệt của \(\Delta z\).

Viết \(f(z) = u(x,y) + i v(x,y)\) và \(z = x + iy\).

**Hướng 1: \(\Delta z\) là số thực, \(\Delta z = \Delta x\).** Khi đó \(z + \Delta z = (x + \Delta x) + iy\). Giới hạn trở thành:

\[
f'(z) = \lim_{\Delta x \to 0} \frac{u(x+\Delta x, y) - u(x,y)}{\Delta x} + i \lim_{\Delta x \to 0} \frac{v(x+\Delta x, y) - v(x,y)}{\Delta x} = u_x + i v_x
\]
(Ở đây \(u_x = \frac{\partial u}{\partial x}\), \(v_x = \frac{\partial v}{\partial x}\)).

**Hướng 2: \(\Delta z\) là số ảo, \(\Delta z = i \Delta y\).** Khi đó \(z + \Delta z = x + i(y + \Delta y)\). Giới hạn trở thành:

\[
f'(z) = \lim_{\Delta y \to 0} \frac{u(x, y+\Delta y) - u(x,y)}{i \Delta y} + i \lim_{\Delta y \to 0} \frac{v(x, y+\Delta y) - v(x,y)}{i \Delta y}
\]
Nhớ rằng \(1/i = -i\), ta có:
\[
f'(z) = -i u_y + v_y = v_y - i u_y
\]

Vì đạo hàm phải là duy nhất, hai biểu thức phải bằng nhau:

\[
u_x + i v_x = v_y - i u_y
\]

Cân bằng phần thực và phần ảo, ta được **Phương trình Cauchy–Riemann (Cauchy–Riemann Equations)** :

\[
\boxed{u_x = v_y} \qquad \text{và} \qquad \boxed{u_y = -v_x}
\]

Đây là **điều kiện cần** để hàm phức khả vi. Nếu \(f\) khả vi phức, nó **bắt buộc** phải thỏa mãn CR.

**Điều kiện đủ (Sufficient Condition)** : Nếu \(u\) và \(v\) có các đạo hàm riêng liên tục trong một lân cận của \(z_0\) và thỏa mãn CR tại \(z_0\), thì \(f\) khả vi phức tại \(z_0\). Khi đó, đạo hàm được tính bởi:
\[
f'(z) = u_x + i v_x = v_y - i u_y
\]

**Ví dụ minh họa:**

*   **Hàm \(f(z) = z^2\)**: \(f(x+iy) = (x^2 - y^2) + i(2xy)\). Ta có \(u = x^2 - y^2\), \(v = 2xy\). Kiểm tra: \(u_x = 2x\), \(v_y = 2x\) (khớp). \(u_y = -2y\), \(-v_x = -2y\) (khớp). CR thỏa mãn ở mọi nơi. Vậy \(f(z) = z^2\) khả vi phức ở mọi nơi, và \(f'(z) = 2x + i(2y) = 2(x+iy) = 2z\).
*   **Hàm \(f(z) = \bar{z} = x - iy\)**: \(u = x\), \(v = -y\). \(u_x = 1\), \(v_y = -1\). \(u_x \neq v_y\). CR **không** thỏa mãn ở bất kỳ đâu. Hàm \(\bar{z}\) liên tục ở mọi nơi nhưng **không khả vi phức ở bất kỳ đâu**. Đây là một ví dụ điển hình cho thấy sự khắc nghiệt của giải tích phức.

**Trực giác về CR**: Phương trình CR "khóa chặt" phần thực \(u\) và phần ảo \(v\) với nhau. Chúng không thể biến đổi một cách tùy ý. Nếu bạn biết \(u\), bạn có thể tìm \(v\) (sai khác một hằng số) bằng cách giải CR. Điều này dẫn đến một tính chất sâu sắc: cả \(u\) và \(v\) đều là các **hàm điều hòa (harmonic functions)** , tức là thỏa mãn phương trình Laplace \(\Delta u = u_{xx} + u_{yy} = 0\). Đây là cầu nối giữa Giải tích phức và Vật lý (dòng chảy, tĩnh điện).

---

### 2. Đạo hàm có hướng (Directional Derivative) và mối liên hệ với Đạo hàm phức

Bây giờ, hãy kết nối với khái niệm **đạo hàm có hướng** mà bạn đã biết từ Giải tích thực.

#### 2.1. Định nghĩa Đạo hàm có hướng trong \(\mathbb{R}^2\)

Cho hàm \(F: \mathbb{R}^2 \to \mathbb{R}^2\) (ánh xạ từ mặt phẳng vào mặt phẳng). Đạo hàm có hướng của \(F\) tại điểm \(p\) theo hướng vectơ \(w \in \mathbb{R}^2\) được định nghĩa là:

\[
D_w F(p) = \lim_{t \to 0, t \in \mathbb{R}} \frac{F(p + t w) - F(p)}{t}
\]

Nếu giới hạn này tồn tại, nó cho biết tốc độ thay đổi của \(F\) khi di chuyển từ \(p\) theo hướng \(w\).

#### 2.2. Đạo hàm phức như một "đạo hàm có hướng đặc biệt"

Trong giải tích phức, \(f(z)\) thực chất là một ánh xạ \(F: \mathbb{R}^2 \to \mathbb{R}^2\), với \(F(x,y) = (u(x,y), v(x,y))\). Đạo hàm phức \(f'(z)\) tồn tại khi và chỉ khi **đạo hàm có hướng tồn tại theo mọi hướng \(w \in \mathbb{C}\) và cùng cho một giá trị sau khi nhân với \(w\)**.

Cụ thể, nếu \(f\) khả vi phức tại \(z\), thì với mọi hướng \(w \in \mathbb{C}\):

\[
D_w f(z) = f'(z) \cdot w
\]

**Giải thích**: Đạo hàm có hướng \(D_w f(z)\) là một số phức. Nó phụ thuộc vào hướng \(w\). Nhưng nếu \(f\) khả vi phức, thì sự phụ thuộc vào \(w\) chỉ đơn giản là **phép nhân với \(f'(z)\)**. Nói cách khác, **đạo hàm phức \(f'(z)\) là một ánh xạ tuyến tính từ \(\mathbb{C}\) vào \(\mathbb{C}\) (tức là từ \(\mathbb{R}^2\) vào \(\mathbb{R}^2\)) có dạng đặc biệt: nó là một phép đồng dạng (co giãn + xoay)** .

Hãy so sánh với giải tích thực: Trong giải tích thực, đạo hàm của hàm \(F: \mathbb{R}^2 \to \mathbb{R}^2\) là một **ma trận Jacobian** \(2 \times 2\). Ma trận này có thể là bất kỳ sự kết hợp nào của co giãn, xoay, và **cắt xén (shear)** . Trong giải tích phức, ma trận Jacobian bị **hạn chế** ở dạng:
\[
\begin{pmatrix} a & -b \\ b & a \end{pmatrix}
\]
tương ứng với phép nhân với số phức \(a + ib\). Đây chính là nội dung hình học của phương trình Cauchy–Riemann: **CR loại bỏ hoàn toàn thành phần "cắt xén" (shear)** , chỉ giữ lại co giãn và xoay.

#### 2.3. Liên hệ với Đạo hàm riêng và Wirtinger Derivatives

Đạo hàm có hướng theo hai trục cơ bản:
*   \(D_1 f = u_x + i v_x\)
*   \(D_i f = u_y + i v_y\)

Điều kiện để \(D_i f = i D_1 f\) chính là CR. Thật vậy:
\[
u_y + i v_y = i(u_x + i v_x) = -v_x + i u_x
\]
Cân bằng phần thực và ảo, ta được \(u_y = -v_x\) và \(v_y = u_x\), đúng là CR.

Để hình thức hóa việc "phân biệt \(z\) và \(\bar{z}\)", người ta đưa vào **Wirtinger derivatives** (đạo hàm Wirtinger):

\[
\frac{\partial}{\partial z} = \frac{1}{2}\left( \frac{\partial}{\partial x} - i \frac{\partial}{\partial y} \right), \qquad \frac{\partial}{\partial \bar{z}} = \frac{1}{2}\left( \frac{\partial}{\partial x} + i \frac{\partial}{\partial y} \right)
\]

Một hàm \(f(z)\) là **khả vi phức (holomorphic)** khi và chỉ khi:
\[
\boxed{\frac{\partial f}{\partial \bar{z}} = 0}
\]
Điều này có nghĩa là \(f\) **không phụ thuộc vào \(\bar{z}\)** một cách độc lập. Nó chỉ phụ thuộc vào \(z\). Đây là một cách phát biểu CR rất gọn gàng và trực quan: **hàm khả vi phức là hàm "chỉ phụ thuộc \(z\)", không phụ thuộc \(\bar{z}\)**. Ví dụ, \(f(z) = z^2\) thỏa mãn, còn \(f(z) = \bar{z}\) thì không (\(\frac{\partial \bar{z}}{\partial \bar{z}} = 1 \neq 0\)).

---

### 3. Liên hệ với Non-standard Analysis (NSA) (Tùy chọn)

Bạn có hứng thú với NSA, và điều đó hoàn toàn phù hợp. Trong NSA, ta có tập số **hyperreal** \(\mathbb{R}^*\) chứa các số vô cùng nhỏ (infinitesimals) \(\epsilon\), với \(0 < \epsilon < r\) cho mọi số thực dương \(r\). Trong giải tích phức, ta có thể mở rộng lên **hypercomplex** numbers.

Đạo hàm phức có thể được định nghĩa bằng số vô cùng nhỏ \(\epsilon\) (hypercomplex infinitesimal):
\[
f'(z) \approx \frac{f(z+\epsilon) - f(z)}{\epsilon}
\]
theo nghĩa **standard part** (phần chuẩn) của thương số này là \(f'(z)\), với mọi \(\epsilon\) vô cùng nhỏ khác 0. Điều kiện "không phụ thuộc hướng" được thể hiện ở chỗ: dù \(\epsilon\) là một số vô cùng nhỏ theo bất kỳ "hướng" nào trong mặt phẳng hypercomplex, phần chuẩn của thương số vẫn phải là cùng một số phức \(f'(z)\). Điều này tương thích với trực giác của bạn về "khoảng cách \(dx\)" và "không có số thực nào giữa \(x\) và \(x+dx\)": trong NSA, \(\epsilon\) chính là khoảng cách vô cùng nhỏ đó.

---

### 4. Code Python trực quan

Đoạn code dưới đây sẽ giúp bạn "chạm" vào các khái niệm trên.

```python
import numpy as np
import matplotlib.pyplot as plt

# 1. Kiểm tra Cauchy-Riemann cho f(z) = z^2 và f(z) = conjugate(z)
def check_cr(f, x, y, h=1e-6):
    """
    Kiểm tra CR tại điểm (x,y) bằng vi phân số.
    f là hàm nhận (x,y) và trả về (u,v).
    """
    u0, v0 = f(x, y)
    u_x = (f(x+h, y)[0] - u0)/h
    u_y = (f(x, y+h)[0] - u0)/h
    v_x = (f(x+h, y)[1] - v0)/h
    v_y = (f(x, y+h)[1] - v0)/h
    
    cr1 = np.isclose(u_x, v_y, atol=1e-5)
    cr2 = np.isclose(u_y, -v_x, atol=1e-5)
    return cr1 and cr2, (u_x, u_y, v_x, v_y)

def f_z2(x, y):
    return (x**2 - y**2, 2*x*y)

def f_conj(x, y):
    return (x, -y)

print("Kiểm tra CR cho f(z) = z^2 tại (1,1):")
result, derivs = check_cr(f_z2, 1, 1)
print(f"Thỏa mãn CR? {result}")
print(f"u_x={derivs[0]:.4f}, u_y={derivs[1]:.4f}, v_x={derivs[2]:.4f}, v_y={derivs[3]:.4f}\n")

print("Kiểm tra CR cho f(z) = z* tại (1,1):")
result, derivs = check_cr(f_conj, 1, 1)
print(f"Thỏa mãn CR? {result}")
print(f"u_x={derivs[0]:.4f}, u_y={derivs[1]:.4f}, v_x={derivs[2]:.4f}, v_y={derivs[3]:.4f}\n")

# 2. Minh họa đạo hàm có hướng
def directional_deriv(f, x, y, w, h=1e-6):
    """
    Tính đạo hàm có hướng của f tại (x,y) theo hướng w=(w_x, w_y).
    """
    u0, v0 = f(x, y)
    x_new = x + h * w[0]
    y_new = y + h * w[1]
    u_new, v_new = f(x_new, y_new)
    du_dt = (u_new - u0)/h
    dv_dt = (v_new - v0)/h
    return du_dt + 1j * dv_dt

# Tại điểm z0 = 1+1j
z0 = (1, 1)
# Các hướng khác nhau
directions = {
    "theo trục thực (1,0)": (1, 0),
    "theo trục ảo (0,1)": (0, 1),
    "theo hướng 45 độ (1,1)": (1, 1),
}

print("Đạo hàm có hướng của f(z) = z^2 tại z0 = 1+i:")
f_prime_z0 = 2*(1+1j) # f'(z)=2z
for name, w in directions.items():
    D_w = directional_deriv(f_z2, z0[0], z0[1], w)
    expected = f_prime_z0 * (w[0] + 1j*w[1]) # f'(z0)*w
    print(f"Hướng {name}: D_w f = {D_w:.4f}, kỳ vọng f'(z0)*w = {expected:.4f}")

print("\nĐạo hàm có hướng của f(z) = z* tại z0 = 1+i (không khả vi phức):")
for name, w in directions.items():
    D_w = directional_deriv(f_conj, z0[0], z0[1], w)
    print(f"Hướng {name}: D_w f = {D_w:.4f}")
```

**Kết quả mong đợi**: Với \(f(z)=z^2\), đạo hàm có hướng theo mọi hướng đều bằng \(f'(z_0) \cdot w\). Với \(f(z)=\bar{z}\), đạo hàm có hướng **khác nhau** tùy theo hướng, chứng tỏ nó không khả vi phức.

---

### 5. Tổng kết và những lưu ý cuối cùng

1.  **Khả vi phức là một điều kiện cực kỳ mạnh**. Nó không chỉ đòi hỏi đạo hàm theo mọi hướng tồn tại, mà còn đòi hỏi chúng phải "khớp" với nhau một cách tuyến tính thông qua phép nhân với một số phức duy nhất \(f'(z)\).
2.  **Phương trình Cauchy–Riemann** là biểu hiện đại số của điều kiện này. Chúng "khóa chặt" phần thực và phần ảo, loại bỏ mọi biến dạng "cắt xén" và chỉ giữ lại co giãn + xoay.
3.  **Đạo hàm có hướng** trong giải tích phức không phải là một khái niệm mới, mà là một cách nhìn khác về đạo hàm phức. Nếu bạn biết đạo hàm có hướng theo mọi hướng, bạn có thể kiểm tra được tính khả vi phức.
4.  **Wirtinger derivatives** cung cấp một công cụ hình thức để kiểm tra xem một hàm có "chỉ phụ thuộc \(z\)" hay không. Đây là một cách rất hiệu quả để làm việc với các hàm không khả vi phức.
5.  **Ký hiệu**: Hãy tiếp tục sử dụng ký hiệu Leibniz \(\frac{df}{dz}\) để nhấn mạnh rằng ta đang xét sự thay đổi của hàm \(f\) theo biến độc lập \(z\). Tránh dùng ký hiệu \(f'\) nếu bạn muốn nhấn mạnh "đạo hàm theo cái gì". Tuy nhiên, trong giải tích phức, vì chỉ có một biến độc lập \(z\), nên \(f'\) thường được hiểu ngầm là \(\frac{df}{dz}\).

Hy vọng bài giảng này giúp bạn có một cái nhìn sâu sắc và trực quan về Giải tích phức, đồng thời kết nối được với những nguyên tắc tư duy mà bạn đã đề ra. Nếu bạn muốn đi sâu hơn vào bất kỳ phần nào, hãy cho tôi biết.


---

# Vì sao "khả vi phức" mạnh hơn "có đạo hàm theo mọi hướng" rất nhiều

Trước khi vào code, hãy nắm 3 ý cốt lõi:

**Ý 1 — Đạo hàm là ánh xạ tuyến tính.**
- Trong $\mathbb{R} \to \mathbb{R}$: đạo hàm là **1 con số** ($1$ tham số).
- Trong $\mathbb{R}^2 \to \mathbb{R}^2$: đạo hàm là **ma trận Jacobian $2\times 2$** ($4$ tham số tự do). Ma trận này có thể là bất kỳ tổ hợp nào của co giãn, xoay, **và cắt xén (shear)**.
- Trong $\mathbb{C} \to \mathbb{C}$: "nhân với số phức $a+bi$" tương ứng với ma trận $\begin{pmatrix}a & -b\\ b & a\end{pmatrix}$ — chỉ **2 tham số**.

Vậy khả vi phức = điều kiện **ma trận Jacobian 4 tham số phải sụp xuống họ 2 tham số đặc biệt** $\begin{pmatrix}a&-b\\b&a\end{pmatrix}$. Đó chính là **2 phương trình Cauchy–Riemann** ($u_x = v_y$, $u_y = -v_x$). Mất 2 bậc tự do → cực kỳ rigid.

**Ý 2 — "Có đạo hàm theo mọi hướng" (Gateaux) yếu hơn cả Fréchet, chứ chưa nói gì tới phức.**
Trong $\mathbb{R}^2$, hàm $F(x,y) = \frac{x^2 y}{x^2+y^2}$ có đạo hàm theo **mọi** hướng tại gốc đều bằng $0$, nhưng **không Fréchet khả vi** vì $F(x,y)/\sqrt{x^2+y^2} \not\to 0$ (dọc $y=x$: $F/|r| = 1/(2\sqrt2) \neq 0$). Vậy "mọi hướng tồn tại" còn chưa đủ để có xấp xỉ tuyến tính. Khả vi phức đòi hỏi **xấp xỉ tuyến tính + tuyến tính đó có dạng nhân số phức**.

**Ý 3 — Cái mạnh thật sự đến từ hệ quả.**
Một khi khả vi phức trên tập mở: **tự động $C^\infty$, tự động bằng chuỗi Taylor, có unique continuation, maximum modulus, Liouville, conformal (bảo toàn góc)...** Trong $\mathbb{R}^2$, $C^1$ không kéo theo $C^2$, không kéo theo analytic. Khả vi phức là "một điều kiện duy nhất đẻ ra cả một thế giới rigidity".

---

# Code Python trực quan

```python
import numpy as np
import matplotlib.pyplot as plt

# ================================================================
# Helper: Jacobian số của f: C -> C, xem như F: R^2 -> R^2
# ================================================================
def jacobian(f, x, y, h=1e-6):
    def F(xx, yy):
        w = f(xx + 1j*yy)
        return w.real, w.imag
    u0, v0 = F(x, y)
    return np.array([
        [(F(x+h, y)[0] - u0)/h, (F(x, y+h)[0] - u0)/h],
        [(F(x+h, y)[1] - v0)/h, (F(x, y+h)[1] - v0)/h],
    ])

# ================================================================
# FIGURE 1: Thương sai (difference quotient) theo mọi hướng Δz
# ================================================================
z0 = 1 + 1j
eps = 1e-4
thetas = np.linspace(0, 2*np.pi, 720)
dz = eps * np.exp(1j * thetas)

f_holo  = lambda z: z**2
f_anti  = lambda z: np.conj(z)
f_mixed = lambda z: z**2 + 0.5*np.conj(z)

r_holo  = (f_holo(z0 + dz)  - f_holo(z0))  / dz
r_anti  = (f_anti(z0 + dz)  - f_anti(z0))  / dz
r_mixed = (f_mixed(z0 + dz) - f_mixed(z0)) / dz

fig, axes = plt.subplots(1, 3, figsize=(15, 4.6))
for ax, r, title, color in [
    (axes[0], r_holo,  "f(z) = z²   →  holomorphic",     "tab:green"),
    (axes[1], r_anti,  "f(z) = z̄   →  anti-holomorphic", "tab:red"),
    (axes[2], r_mixed, "f(z) = z² + 0.5z̄  →  mixed",    "tab:orange"),
]:
    ax.plot(r.real, r.imag, color=color, lw=1.5)
    ax.scatter([r[0].real], [r[0].imag], color='black', s=50, zorder=5)
    ax.axhline(0, color='gray', lw=0.5); ax.axvline(0, color='gray', lw=0.5)
    ax.set_aspect('equal'); ax.grid(True, alpha=0.3)
    ax.set_title(title, fontsize=10)
    ax.set_xlabel("Re[(f(z₀+Δz)−f(z₀))/Δz]")
    ax.set_ylabel("Im[(f(z₀+Δz)−f(z₀))/Δz]")

plt.suptitle(
    "Thương sai khi Δz = ε·e^{iθ} quét hết mọi hướng quanh z₀ = 1+i\n"
    "Holomorphic → co về MỘT ĐIỂM (đạo hàm duy nhất). Không holomorphic → vẽ thành đường cong.",
    fontsize=11)
plt.tight_layout()
plt.show()

# In số liệu để thấy rõ
print("=== Thương sai tại z₀ = 1+i ===")
print(f"f(z)=z²:      mean = {r_holo.mean():.4f}, std = {r_holo.std():.2e}  → hằng số 2+2i")
print(f"f(z)=z̄:      |r| = {np.abs(r_anti).mean():.4f}, std|r| = {np.abs(r_anti).std():.2e}  → vòng tròn đơn vị")
print(f"f(z)=z²+0.5z̄: center ≈ {r_mixed.mean():.4f}, |r-center| = {np.abs(r_mixed - r_mixed.mean()).mean():.4f}  → vòng tròn bán kính 0.5")

# ================================================================
# FIGURE 2: Biến dạng lưới vuông + ảnh của hai hướng +x, +y
# ================================================================
def plot_grid_and_arrows(ax, f, xlim, ylim, z0, n=15, arrow_len=0.1):
    xs = np.linspace(*xlim, n); ys = np.linspace(*ylim, n)
    X, Y = np.meshgrid(xs, ys); Z = X + 1j*Y; W = f(Z)
    for i in range(X.shape[0]):
        ax.plot(W[i,:].real, W[i,:].imag, 'b-', alpha=0.45, lw=0.7)
    for j in range(X.shape[1]):
        ax.plot(W[:,j].real, W[:,j].imag, 'b-', alpha=0.45, lw=0.7)
    # Hai mũi tên tại f(z0): ảnh của hướng +x (đỏ) và +y (xanh lá)
    p0  = f(z0)
    p_x = f(z0 + arrow_len)
    p_y = f(z0 + 1j*arrow_len)
    ax.annotate('', xy=(p_x.real, p_x.imag), xytext=(p0.real, p0.imag),
                arrowprops=dict(arrowstyle='->', color='red', lw=2.2))
    ax.annotate('', xy=(p_y.real, p_y.imag), xytext=(p0.real, p0.imag),
                arrowprops=dict(arrowstyle='->', color='green', lw=2.2))
    ax.set_aspect('equal'); ax.grid(True, alpha=0.2)

fig, axes = plt.subplots(2, 2, figsize=(11, 11))
cases = [
    (lambda z: z,                       "f(z) = z  (identity)"),
    (lambda z: z**2,                    "f(z) = z²  (holomorphic: conformal)"),
    (lambda z: np.conj(z),              "f(z) = z̄  (anti-holomorphic: góc bảo toàn, đổi dấu)"),
    (lambda z: z**2 + 0.5*np.conj(z),   "f(z) = z² + 0.5z̄  (KHÔNG holomorphic: góc méo)"),
]
for ax, (f, title) in zip(axes.flat, cases):
    plot_grid_and_arrows(ax, f, (0.8, 1.2), (0.8, 1.2), z0, n=15, arrow_len=0.1)
    ax.set_title(title, fontsize=10)

plt.suptitle(
    "Biến dạng lưới vuông quanh z₀ = 1+i. Mũi tên đỏ/xanh = ảnh của +x / +y.\n"
    "Holomorphic: đỏ ⊥ xanh LUÔN (conformal). Non-holomorphic: góc bị thay đổi (shear).",
    fontsize=10)
plt.tight_layout()
plt.show()

# ================================================================
# FIGURE 3: Ma trận Jacobian — 4 tham số vs 2 tham số
# ================================================================
print("\n=== Jacobian tại z₀ = 1+i ===")
for f, name in [
    (lambda z: z**2,                    "f(z)=z²"),
    (lambda z: np.conj(z),              "f(z)=z̄"),
    (lambda z: z**2 + 0.5*np.conj(z),   "f(z)=z²+0.5z̄"),
]:
    J = jacobian(f, 1, 1)
    ok = (np.isclose(J[0,0], J[1,1], atol=1e-4) and np.isclose(J[0,1], -J[1,0], atol=1e-4))
    print(f"{name:16s} J = [[{J[0,0]:.3f}, {J[0,1]:.3f}],\n"
          f"                    [{J[1,0]:.3f}, {J[1,1]:.3f}]]   dạng [[a,-b],[b,a]]? {ok}")

# ================================================================
# FIGURE 4: Jacobian tác động lên hình vuông đơn vị + đường tròn đơn vị
# ================================================================
fig, axes = plt.subplots(1, 3, figsize=(15, 4.6))
thetas_c = np.linspace(0, 2*np.pi, 200)
square = np.array([[-1,-1],[1,-1],[1,1],[-1,1],[-1,-1]]).T
circle = np.array([np.cos(thetas_c), np.sin(thetas_c)])

for ax, (f, name) in zip(axes, [
    (lambda z: z**2,                    "f(z)=z²  (J dạng similarity)"),
    (lambda z: np.conj(z),              "f(z)=z̄  (J là phản xạ)"),
    (lambda z: z**2 + 0.5*np.conj(z),   "f(z)=z²+0.5z̄  (J có shear)"),
]):
    J = jacobian(f, 1, 1)
    sq_img = J @ square
    ci_img = J @ circle
    ax.plot(square[0], square[1], 'k--', alpha=0.4, label='gốc')
    ax.plot(sq_img[0], sq_img[1], 'b-', lw=2, label='J·hình vuông')
    ax.plot(circle[0], circle[1], 'k:', alpha=0.4)
    ax.plot(ci_img[0], ci_img[1], 'r-', lw=2, label='J·đường tròn')
    ax.set_aspect('equal'); ax.grid(True, alpha=0.3)
    ax.set_title(name, fontsize=10); ax.legend(fontsize=8, loc='upper left')

plt.suptitle(
    "J tác động lên hình vuông & đường tròn đơn vị.\n"
    "Similarity: vuông→vuông, tròn→tròn. Có shear: vuông→bình hành, tròn→ellipse.",
    fontsize=10)
plt.tight_layout()
plt.show()
```

---

# Đọc kết quả từng hình

**Figure 1 — đây là câu trả lời trực tiếp cho câu hỏi của bạn.**
- Với $f(z)=z^2$: thương sai $\dfrac{f(z_0+\Delta z)-f(z_0)}{\Delta z}$ **co về đúng một điểm** $2+2i$ dù $\Delta z$ đến từ hướng nào. Đó là định nghĩa khả vi phức: **giới hạn duy nhất, không phụ thuộc hướng**.
- Với $f(z)=\bar z$: thương sai là $e^{-2i\theta}$ — một **vòng tròn đơn vị** trong mặt phẳng phức. Mỗi hướng $\Delta z$ cho một giá trị khác nhau. Không có đạo hàm phức.
- Với $f(z)=z^2+0.5\bar z$: vòng tròn bán kính $0.5$ tâm $2+2i$. Cũng không có đạo hàm phức.

**Figure 2 — hệ quả hình học.**
- Với $z^2$: lưới vuông → lưới vuông (chỉ xoay + co giãn). Hai mũi tên đỏ ($+x$) và xanh ($+y$) **luôn vuông góc** sau biến đổi — đây là **conformal (bảo toàn góc)**.
- Với $\bar z$: lưới vuông → lưới vuông (nhưng bị lật, mũi tên xanh chỉ xuống dưới thay vì lên trên). Vẫn giữ góc vuông, nhưng đổi **orientation** — gọi là **anti-conformal**.
- Với $z^2+0.5\bar z$: lưới vuông → **lưới bình hành** (shear). Hai mũi tên **không còn vuông góc**. Đây chính là "cắt xén" mà CR loại bỏ.

**Figure 3 — lý do đại số.**
- $f(z)=z^2$: $J=\begin{pmatrix}2&-2\\2&2\end{pmatrix}$ — đúng dạng $\begin{pmatrix}a&-b\\b&a\end{pmatrix}$ ($a=2,b=2$). Đây là phép nhân số phức $2+2i$.
- $f(z)=\bar z$: $J=\begin{pmatrix}1&0\\0&-1\end{pmatrix}$ — không phải $\begin{pmatrix}a&-b\\b&a\end{pmatrix}$ (vì cần $b=0$ từ $J_{12}=0$, nhưng $J_{21}=0$ trong khi phải bằng $b=0$, và $J_{22}=-1\neq a=1$). Đây là **phản xạ**, không phải similarity.
- $f(z)=z^2+0.5\bar z$: $J=\begin{pmatrix}2.5&-2\\2&1.5\end{pmatrix}$ — không đối xứng kiểu similarity, có thành phần shear.

**Figure 4 — hình ảnh trực quan của cùng sự kiện.**
- Similarity: hình vuông → hình vuông, đường tròn → đường tròn (vẫn tròn, chỉ to/nhỏ hơn hoặc xoay).
- Có shear: hình vuông → **bình hành**, đường tròn → **ellipse**. Đây là lý do tại sao ảnh của đường tròn nhỏ quanh $z_0$ dưới hàm holomorphic **luôn là đường tròn** — một tính chất kỳ diệu của ánh xạ conformal.

---

# Tóm gọn một câu

> **Khả vi phức = khả vi Fréchet + Jacobian phải là "nhân số phức" (2 tham số).** Điều kiện "mọi hướng cho cùng giới hạn" mới chỉ là **Gateaux** (yếu hơn Fréchet); còn CR mới là cái "khóa" Jacobian xuống dạng similarity — và chính cái khóa đó tạo ra toàn bộ sự rigid, conformality, analyticity của Giải tích phức.


---

# Mô phỏng trực quan: Đạo hàm có hướng trong $\mathbb{R}^2$ vs Đạo hàm phức

Trước khi vào code, hãy nắm **chuỗi bao hàm nghiêm ngặt (strict inclusions)** — đây là toàn bộ câu chuyện:

$$
\underbrace{\{\text{complex diff}\}}_{\text{holomorphic}} \;\subsetneq\; \underbrace{\{\text{Fréchet diff } \mathbb{R}^2\}}_{\text{J bất kỳ } 2\times 2} \;\subsetneq\; \underbrace{\{\text{Gateaux diff}\}}_{\text{D}_w \text{ tồn tại mọi } w}
$$

Và điều kỳ diệu: **complex diff $\Longrightarrow$ $C^\infty$ + analytic + conformal**, trong khi Fréchet $\mathbb{R}^2$ tổng quát chỉ cho $C^1$ (thậm chí không), còn Gateaux thì chưa chắc liên tục.

---

## Code 1 — Vô hướng $f: \mathbb{R}^2 \to \mathbb{R}$: $D_w f = \nabla f \cdot w$

```python
import numpy as np
import matplotlib.pyplot as plt

# ================================================================
# FIGURE 1: f: R^2 -> R,  D_w f = grad f . w  (TUYẾN TÍNH theo w)
# ================================================================
def f_scalar(x, y): return x**2 + 2*x*y + 3*y**2
def grad_f(x, y):   return np.array([2*x + 2*y, 2*x + 6*y])

x0, y0 = 0.8, 0.5
g = grad_f(x0, y0)
th = np.linspace(0, 2*np.pi, 720)
D_w = g[0]*np.cos(th) + g[1]*np.sin(th)   # = |grad f| cos(theta - theta_grad)

fig, axes = plt.subplots(1, 3, figsize=(16, 5))

# (a) Contour + arrows chi huong
ax = axes[0]
xx = np.linspace(-2, 2, 200); yy = np.linspace(-2, 2, 200)
X, Y = np.meshgrid(xx, yy)
ax.contourf(X, Y, f_scalar(X, Y), levels=25, cmap='viridis', alpha=0.55)
ax.contour(X, Y, f_scalar(X, Y), levels=25, colors='k', alpha=0.3, linewidths=0.5)
ax.plot(x0, y0, 'ro', ms=10, zorder=5)
ax.annotate('', xy=(x0+g[0]*0.35, y0+g[1]*0.35), xytext=(x0, y0),
            arrowprops=dict(arrowstyle='->', color='red', lw=3))
ax.text(x0+g[0]*0.4, y0+g[1]*0.4, 'grad f', color='red', fontsize=14, fontweight='bold')
for ang, col in [(0,'cyan'), (np.pi/2,'magenta'), (np.pi/4,'lime'), (np.pi,'orange')]:
    ax.annotate('', xy=(x0+0.7*np.cos(ang), y0+0.7*np.sin(ang)), xytext=(x0, y0),
                arrowprops=dict(arrowstyle='->', color=col, lw=2))
ax.set_aspect('equal'); ax.grid(True, alpha=0.3)
ax.set_title('f(x,y)=x^2+2xy+3y^2 tai z0=(0.8, 0.5)')

# (b) Polar plot cua D_w f  -> DUONG TRON qua goc
ax = axes[1]
ax.plot(D_w*np.cos(th), D_w*np.sin(th), 'b-', lw=2.5)
ax.quiver(0, 0, g[0], g[1], angles='xy', scale_units='xy', scale=1,
          color='red', width=0.012)
ax.axhline(0, color='gray', lw=0.5); ax.axvline(0, color='gray', lw=0.5)
ax.set_aspect('equal'); ax.grid(True, alpha=0.3)
ax.set_title('Polar: r(theta)=D_w f=grad f . w\n= |grad f| cos(theta - theta_grad)\n-> DUONG TRON qua goc')

# (c) Mat cat theo huong w
ax = axes[2]
t = np.linspace(-1.2, 1.2, 300)
for ang, col, lbl in [(0,'cyan','+x'), (np.pi/2,'magenta','+y'),
                      (np.pi/4,'lime','45 deg'), (np.pi,'orange','-x')]:
    d = np.array([np.cos(ang), np.sin(ang)])
    vals = np.array([f_scalar(x0+tt*d[0], y0+tt*d[1]) for tt in t])
    ax.plot(t, vals, color=col, lw=2, label=f'w->{lbl}')
ax.axvline(0, color='gray', lw=0.5)
ax.set_xlabel('t'); ax.set_ylabel('f(z0 + t*w)')
ax.set_title('Mat cat theo huong w\nDo doc tai t=0 = D_w f')
ax.legend(fontsize=8); ax.grid(True, alpha=0.3)

plt.suptitle('DAO HAM CO HUONG R^2->R: D_w f = grad f . w — TUYEN TINH theo w', fontsize=12)
plt.tight_layout(); plt.show()

print(f"grad f(z0) = ({g[0]:.3f}, {g[1]:.3f}),  |grad f| = {np.linalg.norm(g):.3f}")
print(f"D_w f in [{D_w.min():.3f}, {D_w.max():.3f}]")
```

**Đọc hình:** Panel (b) là điểm mấu chốt — $r(\theta) = D_w f$ chính là một **đường tròn đi qua gốc**. Đây là **hệ quả trực tiếp của tính tuyến tính** $D_w f = \nabla f \cdot w$: mọi đạo hàm có hướng trong $\mathbb{R}^2 \to \mathbb{R}$ đều là **cùng một vector gradient** chiếu lên $w$. Chính vì thế Fréchet differentiability trong trường hợp vô hướng chỉ cần **một vector** $\nabla f$ (2 tham số).

---

## Code 2 — Vector $F: \mathbb{R}^2 \to \mathbb{R}^2$: $D_w F = J \cdot w$ — ellipse vs circle

```python
# ================================================================
# FIGURE 2: D_w F = J . w  — anh cua duong tron don vi
# ================================================================
th = np.linspace(0, 2*np.pi, 360)
W = np.column_stack([np.cos(th), np.sin(th)])  # duong tron don vi

# (A) Non-holomorphic (pure shear)
J_shear = np.array([[1.0, 0.8], [0.0, 1.0]])
imgs_shear = (J_shear @ W.T).T

# (B) Holomorphic f(z)=z^2 tai z0=1+i:  J = [[2,-2],[2,2]] = similarity
J_holo = np.array([[2.0, -2.0], [2.0, 2.0]])
imgs_holo = (J_holo @ W.T).T

fig, axes = plt.subplots(1, 2, figsize=(13, 6))

for ax, J, imgs, title, col in [
    (axes[0], J_shear, imgs_shear,
     'NON-HOLOMORPHIC (shear)\nJ = [[1, 0.8], [0, 1]]', 'tab:blue'),
    (axes[1], J_holo, imgs_holo,
     'HOLOMORPHIC (similarity)\nf(z)=z^2, z0=1+i, f\'(z0)=2+2i', 'tab:green'),
]:
    ax.plot(W[:,0], W[:,1], 'k--', alpha=0.5, lw=2, label='w: duong tron don vi')
    ax.plot(imgs[:,0], imgs[:,1], color=col, lw=2.5, label='D_w F = J . w')
    for k in range(0, 360, 45):
        ax.annotate('', xy=imgs[k], xytext=(0,0),
                    arrowprops=dict(arrowstyle='->', color='red', lw=1.3, alpha=0.7))
    ax.set_aspect('equal'); ax.grid(True, alpha=0.3); ax.legend(fontsize=9)
    ax.set_title(title, fontsize=11)

plt.suptitle('DAO HAM CO HUONG R^2->R^2: D_w F = J . w (anh cua duong tron don vi)\n'
             'Shear -> ELLIPSE.  Holomorphic -> DUONG TRON (similarity).', fontsize=11)
plt.tight_layout(); plt.show()
```

**Đọc hình:** Đây là **visual quan trọng nhất** cho câu hỏi "vì sao mạnh".

- Panel trái: $J$ tùy ý (shear) → ảnh của đường tròn đơn vị là **ellipse** (2 bán trục khác nhau, 2 singular values $\sigma_1 \neq \sigma_2$).
- Panel phải: $J$ holomorphic có dạng $\begin{pmatrix}a&-b\\b&a\end{pmatrix}$ → ảnh là **đường tròn** ($\sigma_1 = \sigma_2 = \sqrt{a^2+b^2}$).

**Ý nghĩa:** Holomorphic = **ma trận Jacobian bị khóa xuống dạng similarity** = **2 tham số** ($a, b$) thay vì **4 tham số tự do** của $J$ tổng quát. Đó chính là 2 phương trình Cauchy–Riemann. Mất 2 bậc tự do → cực kỳ rigid → kéo theo hàng loạt tính chất (conformal, harmonic, analyticity).

---

## Code 3 — Thương sai phức: co về điểm vs vẽ thành đường cong

```python
# ================================================================
# FIGURE 3: (f(z0+dz) - f(z0)) / dz  khi dz quet moi huong
# ================================================================
z0 = 1 + 1j
eps = 1e-4
th = np.linspace(0, 2*np.pi, 720)
dz = eps * np.exp(1j*th)

f_holo  = lambda z: z**2
f_anti  = lambda z: np.conj(z)
f_mixed = lambda z: z**2 + 0.5*np.conj(z)

R_holo  = (f_holo(z0+dz)  - f_holo(z0))  / dz
R_anti  = (f_anti(z0+dz)  - f_anti(z0))  / dz
R_mixed = (f_mixed(z0+dz) - f_mixed(z0)) / dz

fig, axes = plt.subplots(1, 3, figsize=(15, 5))
for ax, R, name, col in [
    (axes[0], R_holo,  'f(z)=z^2  (holomorphic)',     'tab:green'),
    (axes[1], R_anti,  'f(z)=z-bar  (anti-holomorphic)', 'tab:red'),
    (axes[2], R_mixed, 'f(z)=z^2+0.5*z-bar  (mixed)', 'tab:orange'),
]:
    ax.plot(R.real, R.imag, color=col, lw=1.5)
    ax.scatter([R[0].real], [R[0].imag], color='black', s=80, zorder=5, label='dz=+eps')
    c = R.mean()
    ax.scatter([c.real], [c.imag], color='blue', s=120, marker='x', zorder=6, label='tam')
    ax.axhline(0, color='gray', lw=0.5); ax.axvline(0, color='gray', lw=0.5)
    ax.set_aspect('equal'); ax.grid(True, alpha=0.3)
    ax.set_title(name, fontsize=11); ax.legend(fontsize=8)

plt.suptitle('THUONG SAI (f(z0+dz)-f(z0))/dz khi dz quet moi huong\n'
             'Holomorphic -> CO VE 1 DIEM. Non-holomorphic -> ve thanh duong cong.', fontsize=11)
plt.tight_layout(); plt.show()

print("Do tan cua thuong sai (std):")
for nm, R in [('z^2', R_holo), ('z-bar', R_anti), ('z^2+0.5*z-bar', R_mixed)]:
    print(f"  {nm:15s}: std = {R.std():.3e}   |R-mean|_avg = {np.abs(R-R.mean()).mean():.3e}")
```

**Đọc hình:** Đây là **định nghĩa trực tiếp** của khả vi phức.

- $f(z)=z^2$: thương sai **co về đúng một điểm** $2+2i = f'(z_0)$ bất kể $\Delta z$ quét hướng nào. $\text{std} \sim 10^{-16}$.
- $f(z)=\bar z$: thương sai là $e^{-2i\theta}$ — vòng tròn bán kính 1. Không có đạo hàm phức, dù đạo hàm có hướng trong $\mathbb{R}^2$ tồn tại theo **mọi** hướng (vì $\bar z$ là ánh xạ tuyến tính $\mathbb{R}^2 \to \mathbb{R}^2$!).
- $f(z)=z^2+0.5\bar z$: vòng tròn bán kính $0.5$ tâm $2+2i$. Không holomorphic.

**Điểm cực kỳ quan trọng:** $f(z)=\bar z$ có đạo hàm theo mọi hướng trong $\mathbb{R}^2$ (nó là ánh xạ tuyến tính!), nhưng **không khả vi phức** vì thương sai không hội tụ về một điểm. Đây chính là minh họa cho "$D_w$ tồn tại mọi hướng $\neq$ khả vi phức".

---

## Code 4 — Gateaux $\neq$ Fréchet: polar plot phơi bày tính tuyến tính

```python
# ================================================================
# FIGURE 4: GATEAUX != FRECHET
# F(x,y) = x^2*y/(x^2+y^2),  F(0,0)=0
# D_w F(0) = w_x^2 * w_y / |w|^2  — ton tai moi huong, KHONG tuyen tinh theo w
# G(x,y) = x^2+y^2  — Frechet kha vi (J = grad, similarity cho scalar)
# ================================================================
def D_gateaux(wx, wy):
    return wx**2 * wy / (wx**2 + wy**2)

th = np.linspace(0, 2*np.pi, 720)
wx, wy = np.cos(th), np.sin(th)

r_g = np.array([D_gateaux(a, b) for a, b in zip(wx, wy)])
# Frechet example: G tai (0.5, 0.3), grad G = (1, 0.6)
gx, gy = 1.0, 0.6
r_f = gx*np.cos(th) + gy*np.sin(th)

fig, axes = plt.subplots(1, 3, figsize=(15, 5))

# (a) Polar plot — Gateaux example
ax = axes[0]
ax.plot(r_g*wx, r_g*wy, 'b-', lw=2.5)
ax.axhline(0, color='gray', lw=0.5); ax.axvline(0, color='gray', lw=0.5)
ax.set_aspect('equal'); ax.grid(True, alpha=0.3)
ax.set_title('GATEAUX: F=x^2*y/(x^2+y^2)\nr(theta)=D_w F=cos^2(theta)*sin(theta)\n-> 2 mui, KHONG phai duong tron')

# (b) Contour cua F gan goc
ax = axes[1]
xx = np.linspace(-0.5, 0.5, 300); yy = np.linspace(-0.5, 0.5, 300)
X, Y = np.meshgrid(xx, yy)
R2 = X**2 + Y**2
Z = np.where(R2 > 1e-12, X**2*Y/(R2 + 1e-12), 0)
ax.contourf(X, Y, Z, levels=30, cmap='RdBu_r')
ax.contour(X, Y, Z, levels=30, colors='k', alpha=0.3, linewidths=0.5)
ax.plot(0, 0, 'ro', ms=10)
ax.set_aspect('equal')
ax.set_title('F lien tuc tai goc (->0 theo moi tia)\nD_w F ton tai moi huong\nnhung KHONG Frechet kha vi')

# (c) Polar plot — Frechet example
ax = axes[2]
ax.plot(r_f*wx, r_f*wy, 'g-', lw=2.5)
ax.quiver(0, 0, gx, gy, angles='xy', scale_units='xy', scale=1,
          color='red', width=0.012)
ax.axhline(0, color='gray', lw=0.5); ax.axvline(0, color='gray', lw=0.5)
ax.set_aspect('equal'); ax.grid(True, alpha=0.3)
ax.set_title('FRECHET: G=x^2+y^2 tai (0.5,0.3)\nr(theta)=grad G . w = |grad G| cos(theta-theta_grad)\n-> DUONG TRON qua goc')

plt.suptitle('GATEAUX (ton tai moi huong)  !=  FRECHET (xap xi tuyen tinh)\n'
             'Frechet <=> w |-> D_w F TUYEN TINH <=> polar plot la DUONG TRON qua goc.', fontsize=11)
plt.tight_layout(); plt.show()
```

**Đọc hình:** Đây là **counterexample kinh điển** chứng minh "đạo hàm theo mọi hướng" yếu hơn Fréchet.

- $F(x,y) = \dfrac{x^2 y}{x^2+y^2}$, $F(0,0)=0$:
  - $F$ **liên tục** tại gốc: $|F(x,y)| \le |x|^2 |y|/(x^2+y^2) \le r \to 0$.
  - $D_w F(0) = w_x^2 w_y / |w|^2 = \cos^2\theta \sin\theta$ — **tồn tại theo mọi hướng**.
  - Nhưng $w \mapsto \cos^2\theta\sin\theta$ **không tuyến tính** theo $w$: ví dụ $D_{(1,0)} F + D_{(0,1)} F = 0 + 0 = 0 \neq D_{(1,1)} F = \tfrac12$.
  - Do đó **không Fréchet khả vi** (Fréchet đòi hỏi $D_w F = J \cdot w$ cho một ma trận $J$ duy nhất).
- Polar plot panel (a) cho thấy rõ: **2 múi** — hoàn toàn khác đường tròn qua gốc của panel (c) (trường hợp Fréchet).

---

# Giải thích bằng lời: vì sao khả vi phức "mạnh hơn rất nhiều"?

## 1. Ba khái niệm, ba mức độ chặt chẽ khác nhau

| Khái niệm | Điều kiện | Hệ quả |
|---|---|---|
| **Gateaux** (đạo hàm có hướng tồn tại mọi hướng) | $\forall w, D_w F$ tồn tại | **Chưa chắc liên tục**, chưa chắc có xấp xỉ tuyến tính |
| **Fréchet $\mathbb{R}^2$** (khả vi thực) | $\exists J$ tuyến tính: $F(x) = F(x_0) + J(x-x_0) + o(\|x-x_0\|)$ | $J$ **bất kỳ** $2\times 2$ (4 tham số). Không kéo theo $C^2$ |
| **Khả vi phức** (holomorphic) | $\exists f'(z_0) \in \mathbb{C}$: $f(z) = f(z_0) + f'(z_0)(z-z_0) + o(\|z-z_0\|)$ | $J$ **bị khóa** dạng $\begin{pmatrix}a&-b\\b&a\end{pmatrix}$ → **$C^\infty$ + analytic** |

## 2. Điểm mấu chốt: "cùng giới hạn" là điều kiện gì?

Câu "$\lim_{\Delta z \to 0} \dfrac{f(z_0+\Delta z)-f(z_0)}{\Delta z}$ không phụ thuộc hướng $\Delta z$" **không chỉ** có nghĩa là "đạo hàm theo mọi hướng tồn tại". Nó có nghĩa mạnh hơn nhiều:

$$
\forall w \in \mathbb{C}, \; D_w f(z_0) = f'(z_0) \cdot w
$$

Tức là **tất cả** $D_w f$ phải là **cùng một phép nhân số phức** $f'(z_0)$. Nói cách khác, **ánh xạ $w \mapsto D_w f$ phải là similarity** — không chỉ tuyến tính, mà còn **bảo toàn góc** (conformal).

So sánh:
- **Gateaux**: $\forall w, D_w F$ tồn tại. Không yêu cầu tuyến tính → polar plot có thể là **2 múi**.
- **Fréchet $\mathbb{R}^2$**: $D_w F = J \cdot w$ với $J$ bất kỳ → polar plot là **ellipse** (2 singular values $\sigma_1, \sigma_2$ bất kỳ).
- **Complex**: $D_w f = f'(z_0) \cdot w$ với $f'(z_0) \in \mathbb{C}$ → polar plot là **đường tròn** ($\sigma_1 = \sigma_2$).

Mỗi mức độ "khóa" thêm một bậc tự do:
$$
\text{Gateaux} \xrightarrow{\text{tuyến tính}} \text{Fréchet } J \text{ bất kỳ} \xrightarrow{\text{similarity (CR)}} \text{Complex } J = \begin{pmatrix}a&-b\\b&a\end{pmatrix}
$$

## 3. Vì sao similarity lại kéo theo $C^\infty$ + analytic?

Đây là **phép màu của CR** (và là lý do Giải tích phức có "rigidity" kỳ diệu):

1. $J$ dạng similarity $\Longleftrightarrow$ $u_x = v_y$, $u_y = -v_x$ (CR).
2. CR $\Longrightarrow$ $\Delta u = u_{xx} + u_{yy} = 0$ và $\Delta v = 0$ ($u, v$ **harmonic**).
3. Hàm harmonic **tự động analytic** (định lý về regularity của nghiệm elliptic).
4. Từ đó $f$ **tự động có đạo hàm mọi cấp**, khai triển Taylor hội tụ, unique continuation, maximum modulus, Liouville...

Trong $\mathbb{R}^2$ tổng quát: $J$ tùy ý cho phép shear, nên $F$ chỉ $C^1$ (nếu $J$ liên tục), **không** có bất kỳ regularity tự động nào. Một $C^1$ function trong $\mathbb{R}^2$ có thể không $C^2$, không analytic.

## 4. Tóm gọn một câu

> **Khả vi phức = Fréchet $\mathbb{R}^2$ + Jacobian bị khóa xuống dạng similarity (CR).** Cái "khóa" 2 phương trình CR chính là điều kiện "mọi hướng cho cùng thương sai", và chính nó tạo ra toàn bộ sự rigid (analyticity, conformality, harmonicity). Gateaux chỉ là "đạo hàm tồn tại theo mọi hướng", yếu hơn Fréchet — và Fréchet $\mathbb{R}^2$ yếu hơn khả vi phức rất nhiều.

Code 2 và Code 4 chính là **hai hình ảnh trực quan** cho hai khoảng cách đó: ellipse vs circle (Fréchet vs phức), và 2 múi vs circle (Gateaux vs Fréchet).
