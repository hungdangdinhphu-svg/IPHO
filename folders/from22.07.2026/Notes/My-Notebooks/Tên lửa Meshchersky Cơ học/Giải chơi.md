Phương trình vi phân này là dạng **phương trình tách biến** (separable differential equation) bậc nhất. Để giải chặt chẽ từ góc độ giải tích, ta đi qua từng bước rõ ràng như sau:

### Bước 1: Kiểm tra điều kiện xác định và ý nghĩa của biến giả

* Về mặt vật lý, khối lượng tên lửa luôn dương: $M(t) > 0$ với mọi $t \ge 0$ trong khoảng thời gian tên lửa còn nhiên liệu. Nhờ đó, ta được phép chia cho $M(t)$ và lấy logarit tự nhiên $\ln M(t)$ mà không cần dấu giá trị tuyệt đối.
* Để tránh nhầm lẫn giữa **biến thời gian $t$** (đóng vai trò là cận trên của tích phân) và **biến lấy tích phân**, ta đổi tên biến chạy trong dấu tích phân thành biến giả $\tau$ (với $\tau \in [0, t]$):

$$\frac{dM(\tau)}{M(\tau)} = -\frac{a(\tau) + g}{u}\,d\tau$$



### Bước 2: Lấy tích phân xác định hai vế

Ta lấy tích phân xác định hai vế theo biến $\tau$ từ thời điểm ban đầu $\tau = 0$ đến thời điểm bất kỳ $\tau = t$:


$$\int_0^t \frac{1}{M(\tau)}\,\frac{dM(\tau)}{d\tau}\,d\tau = \int_0^t -\frac{a(\tau) + g}{u}\,d\tau$$

### Bước 3: Xử lý vế trái (VT) bằng quy tắc đổi biến / hàm hợp

Quan sát vế trái, biểu thức $\frac{1}{M(\tau)}\frac{dM(\tau)}{d\tau}$ chính là đạo hàm của hàm hợp $\ln\!\big(M(\tau)\big)$ theo $\tau$:


$$\frac{d}{d\tau}\Big[\ln\!\big(M(\tau)\big)\Big] = \frac{1}{M(\tau)}\,\frac{dM(\tau)}{d\tau}$$

Áp dụng Định lý cơ bản của Giải tích (công thức Newton–Leibniz):


$$\text{VT} = \Big[\ln\!\big(M(\tau)\big)\Big]_{\tau=0}^{\tau=t} = \ln\!\big(M(t)\big) - \ln\!\big(M(0)\big)$$

Vì đề bài cho điều kiện đầu $M(0) = M_0$, ta dùng tính chất $\ln A - \ln B = \ln\frac{A}{B}$:


$$\text{VT} = \ln\!\left(\frac{M(t)}{M_0}\right)$$

*(Ghi chú: Nếu viết theo kiểu đổi biến $m = M(\tau) \implies dm = dM(\tau)$, khi $\tau = 0 \Rightarrow m = M_0$ và $\tau = t \Rightarrow m = M(t)$, ta cũng được $\int_{M_0}^{M(t)} \frac{dm}{m} = \ln\frac{M(t)}{M_0}$. Hai cách này tương đương nhau về mặt bản chất.)*

### Bước 4: Xử lý vế phải (VP)

Vì $u$ là hằng số dương nên ta đưa $-\frac{1}{u}$ ra ngoài dấu tích phân:


$$\text{VP} = -\frac{1}{u}\int_0^t \big[a(\tau) + g\big]\,d\tau$$

### Bước 5: Kết hợp hai vế và giải tìm $M(t)$

Cho $\text{VT} = \text{VP}$:


$$\ln\!\left(\frac{M(t)}{M_0}\right) = -\frac{1}{u}\int_0^t \big[a(\tau) + g\big]\,d\tau$$

Để khử hàm $\ln$, ta lấy hàm mũ cơ số $e$ (hàm $\exp$) cho cả hai vế:


$$\exp\!\left[\ln\!\left(\frac{M(t)}{M_0}\right)\right] = \exp\!\left(-\frac{1}{u}\int_0^t \big[a(\tau) + g\big]\,d\tau\right)$$

Vì $e^{\ln X} = X$ với mọi $X > 0$, ta thu được:


$$\frac{M(t)}{M_0} = \exp\!\left(-\frac{1}{u}\int_0^t \big[a(\tau) + g\big]\,d\tau\right)$$

Cuối cùng, nhân cả hai vế với $M_0$:


$$M(t) = M_0\exp\!\left(-\frac{1}{u}\int_0^t \big[a(\tau) + g\big]\,d\tau\right)$$

---

### Áp dụng kiểm chứng nhanh với hai câu trong bài:

* **Câu a:** Khi $a(\tau) = 0$ (hằng số) và $g$ là hằng số:

$$\int_0^t (0 + g)\,d\tau = \big[g\tau\big]_0^t = gt \implies M(t) = M_0 e^{-\frac{g}{u}t}$$


* **Câu b:** Khi $a(\tau) = 2g$ (hằng số):

$$\int_0^t (2g + g)\,d\tau = \int_0^t 3g\,d\tau = \big[3g\tau\big]_0^t = 3gt \implies M(t) = M_0 e^{-\frac{3g}{u}t}$$
