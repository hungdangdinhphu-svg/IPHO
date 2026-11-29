+) ODE tìm 1 hàm một biến thỏa phương trình. ODEs tìm **nhiều hàm một biến** (vì hàm đa biến thì phải chuyển sang PDE trở lên) thỏa nhiều phương trình.

+) PDE tìm 1 hàm (trường) đa biến thỏa phương trình. PDEs tìm **nhiều hàm đa biến** thỏa phương trình.

+) PDE, u(x,t) :

Điều kiện đầu (Initial Conditions - IC): Đếm theo cấp đạo hàm cao nhất của $t$. Nếu PDE có cấp $k_t$ theo $t$, ta cần $k_t$ hàm số xác định trên toàn miền $\Omega$ tại $t = 0$:

$$u(x, 0) = f_0(x), \quad \frac{\partial u}{\partial t}(x, 0) = f_1(x), \dots, \frac{\partial^{k_t - 1} u}{\partial t^{k_t - 1}}(x, 0) = f_{k_t - 1}(x)$$

(Khác bọt lớn nhất với ODE: mỗi điều kiện đầu của PDE là cả một hàm số của $x$ chứa vô hạn thông tin, chứ ko phải 1 con số lẻ tẻ).

Điều kiện biên (Boundary Conditions - BC): Đếm theo cấp đạo hàm theo không gian $x$ trên biên $\partial \Omega$. Với PDE cấp $2m$ theo không gian (hay gặp nhất là cấp 2: $\frac{\partial^2 u(x,t)}{\partial x^2}$), ta cần $m$ điều kiện biên (tức là 1 điều kiện) tại mỗi mặt biên để chốt xem sóng/nhiệt chạm tường thì phản xạ hay thoát ra ngoài.

+) 
