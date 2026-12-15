Việc đạo hàm nhiều lần để nắm bắt quy luật từ đó có thể tích phân theo cách khác.md

## Cốt lõi

Ta có,

$$f(x) + C = \int f'(x)\,dx = \int df(x)$$

Nó hẳn là định lý cơ bản của giải tích.

Trước hết, 

Ta có hàm f'(x) tường minh đã biết, df(x) thì là f'(x)dx, còn f(x) thì đang đi tìm;

B1: Đạo hàm hàm số f'(x), trả về hàm f''(x)

$$\frac{d}{dx}\bigl[f'(x)\bigr]$$

Bây giờ, ta đã có hàm f''(x) là hàm đã biết và tường minh.

B2: Nhận xét quy luật biến đổi giữa f'(x) và f''(x).

Làm đúng cách, ta có vẻ thường trong nhiều trường hợp, trong nhiều lớp bài toán quan trọng, ta có thể trực tiếp bỏ qua rất nhiều các quy tắc phải ghi nhớ của Tích phân (không phải tất cả), và chỉ cần biết cách đạo hàm. 

Trong khi đạo hàm có thể được 'thuật toán hóa' một cách dễ dàng như một quy trình cố định, thì tích phân là bài toán ngược. Ta có thể khai thác điều này để hỗ trợ học sinh, sinh viên trong nhiều trường hợp hữu ích.

B3: Từ quy luật biến đổi của f'(x) và f''(x), ta trực tiếp áp dụng thẳng để ra f(x).

## Phương pháp D-lặp

(đối chiếu quy luật đạo hàm để tìm nguyên hàm)

Dưới đây tôi hoàn thiện ý tưởng của bạn thành một **phương pháp có tên, có nền tảng, có thuật toán, có bảng quy luật, có ví dụ và có giới hạn rõ ràng**. Tôi giữ đúng quy ước của bạn: **chỉ dùng ký hiệu Leibniz**, **không dùng tham số**, **chỉ dùng biến độc lập và hàm**, và **kiểm tra đạo hàm là bước bắt buộc**.

Tên gọi đề xuất:

> **Phương pháp D-lặp — đối chiếu quy luật đạo hàm để tìm nguyên hàm**  
> (D-iteration / derivative-pattern antiderivative)

Ý tưởng cốt lõi: thay vì cố nhớ một kho tích phân, ta **đạo hàm lặp hàm đã biết \(g(x)\)** để nhìn quy luật, rồi **đoán một hàm \(F(x)\) có đạo hàm đúng bằng \(g(x)\)**. Cuối cùng **kiểm tra bằng đạo hàm**. Nếu đúng thì \(F(x)+C\) là họ nguyên hàm.

---

## 1. Quy ước ký hiệu

Gọi \(x\) là biến độc lập. Gọi \(f=f(x)\) là hàm cần tìm, và

\[
g(x)=\frac{df(x)}{dx}
\]

là hàm đã biết tường minh. Ta muốn tìm \(f(x)\).

Ta viết:

\[
f(x)+C=\int \frac{df(x)}{dx}\,dx=\int df(x).
\]

Trong Vật Lý, thay \(x\) bằng \(t\):

\[
f(t)+C=\int \frac{df(t)}{dt}\,dt=\int df(t).
\]

Không viết \(y'\), \(f'\), \(dy/dt\) thiếu biến. Luôn viết \(dy(t)/dt\), \(df(x)/dx\), v.v.

---

## 2. Nền tảng lý thuyết

### 2.1. Định lý cơ bản

Nếu trên một khoảng \(I\), hàm \(F=F(x)\) khả vi và

\[
\frac{dF(x)}{dx}=g(x)
\]

thì mọi nguyên hàm của \(g(x)\) trên \(I\) có dạng

\[
f(x)=F(x)+C.
\]

Thật vậy, nếu \(F\) và \(G\) đều có đạo hàm bằng \(g\), thì

\[
\frac{d}{dx}\bigl(F(x)-G(x)\bigr)=0,
\]

nên \(F(x)-G(x)\) là hằng số trên từng khoảng liên thông.

**Hệ quả thực hành:** Ta không cần “chứng minh bằng cảm giác”. Chỉ cần tìm được \(F(x)\) sao cho

\[
\frac{dF(x)}{dx}=g(x),
\]

rồi kết luận \(f(x)=F(x)+C\). Bước kiểm tra đạo hàm là bước chứng minh.

### 2.2. Toán tử đạo hàm

Ký hiệu

\[
D h(x)=\frac{dh(x)}{dx}.
\]

Bài toán tích phân là bài toán ngược:

\[
D f(x)=g(x)\quad\Longleftrightarrow\quad f(x)=\int g(x)\,dx.
\]

Phương pháp D-lặp làm như sau:

1. Biết \(g(x)=Df(x)\).
2. Tính \(Dg(x)\), \(D^2g(x)\), \(D^3g(x)\), … để tìm quy luật.
3. Từ quy luật, đoán \(F(x)\) sao cho \(DF(x)=g(x)\).
4. Kiểm tra \(DF(x)=g(x)\).
5. Kết luận \(f(x)=F(x)+C\).

### 2.3. Khi nào phương pháp đóng?

Một lớp hàm \(V=\operatorname{span}\{b_1(x),\dots,b_n(x)\}\) được gọi là **đóng dưới đạo hàm** nếu

\[
D b_i(x)\in V\quad\text{với mọi }i.
\]

Nếu \(g(x)\in V\) và ta tìm \(F(x)\in V\) sao cho \(DF(x)=g(x)\), thì bài toán trở thành một hệ phương trình đại số tuyến tính. Các lớp quan trọng:

- Đa thức: \(1,x,x^2,\dots,x^n\).
- Hàm mũ: \(e^{ax}\).
- Hàm lượng giác: \(\sin(ax),\cos(ax)\).
- Đa thức nhân hàm mũ: \(P(x)e^{ax}\).
- Đa thức nhân sin/cos: \(P(x)\sin(ax)+Q(x)\cos(ax)\).

Với các lớp này, D-lặp cho một **thuật toán hoàn chỉnh**.

Nếu \(g(x)\) không nằm trong một lớp đóng hữu hạn chiều nào, phương pháp có thể thất bại hoặc phải mở rộng lớp bằng các hàm đặc biệt. Ví dụ \(e^{-x^2}\), \(\sin x/x\), \(1/\ln x\) không có nguyên hàm sơ cấp.

---

## 3. Thuật toán D-lặp hoàn chỉnh

### Bước 0. Viết câu định nghĩa đầu bài

Ví dụ:

> Gọi \(f=f(x)\) là hàm số cần tìm sao cho  
> \[
> \frac{df(x)}{dx}=g(x)
> \]
> trên khoảng \(I\). Ta tìm một hàm \(F=F(x)\) thỏa  
> \[
> \frac{dF(x)}{dx}=g(x).
> \]
> Khi đó \(f(x)=F(x)+C\).

### Bước 1. Viết rõ \(g(x)\)

\[
g(x)=\frac{df(x)}{dx}.
\]

### Bước 2. Chọn lớp hàm thử

fact: có thể 'tiền xử lý' bằng cách quy tắc đơn giản của tích phân như khi hàm có phép cộng/trừ, ta có thể tách ra thành tích phân từng phần tử đó riêng rồi cộng/trừ dồn lại, hoặc nếu có hằng số k nhân vào thì ta có thể tách ra ngoài, cơ bản ấy mà. Dù gì thì đa thức là sự kết hợp của các phần tử con.

Dựa vào dạng của \(g(x)\):

- Đa thức → thử đa thức cao hơn một bậc.
- \(e^{ax}\) → thử \(A e^{ax}\).
- \(\sin(ax),\cos(ax)\) → thử \(A\sin(ax)+B\cos(ax)\).
- \(P(x)e^{ax}\) → thử \(Q(x)e^{ax}\), với \(Q\) cùng bậc với \(P\).
- \(P(x)\sin(ax)+R(x)\cos(ax)\) → thử cùng dạng.
- Phân thức có tử là đạo hàm mẫu → thử \(\ln|u(x)|\).
- Dạng \(u'(x)/(1+u(x)^2)\) → thử \(\arctan u(x)\).

### Bước 3. Đạo hàm lặp \(g(x)\)

Tính

\[
\frac{dg(x)}{dx},\quad \frac{d^2g(x)}{dx^2},\quad \frac{d^3g(x)}{dx^3},\dots
\]

đến khi thấy một trong các quy luật:

- Đạo hàm một lúc thì bằng \(0\): \(g\) là đa thức.
- \(\frac{dg(x)}{dx}=\lambda g(x)\): \(g\) là hàm mũ.
- \(\frac{d^2g(x)}{dx^2}=-a^2 g(x)\): \(g\) là tổ hợp sin/cos.
- Đạo hàm làm bậc đa thức giảm dần: \(g=P(x)e^{ax}\) hoặc \(P(x)\sin(ax)+Q(x)\cos(ax)\).
- Đạo hàm làm xuất hiện mẫu số lũy thừa: có thể liên quan log hoặc phân thức.

### Bước 4. Viết ansatz và so khớp hệ số

Ví dụ ansatz:

\[
F(x)=Q(x)e^{ax}.
\]

Khi đó

\[
\frac{dF(x)}{dx}=e^{ax}\left(\frac{dQ(x)}{dx}+aQ(x)\right).
\]

So khớp với \(g(x)=P(x)e^{ax}\):

\[
\frac{dQ(x)}{dx}+aQ(x)=P(x).
\]

Giải hệ số của \(Q\).

### Bước 5. Kiểm tra bắt buộc

Luôn tính

\[
\frac{dF(x)}{dx}
\]

và so với \(g(x)\). Nếu đúng, kết luận:

\[
f(x)=F(x)+C.
\]

Nếu sai, sửa ansatz hoặc kết luận phương pháp chưa đóng cho lớp này.

### Bước 6. Nếu là tích phân xác định

\[
\int_a^b g(x)\,dx=F(b)-F(a).
\]

---

## 4. Bảng quy luật đạo hàm dùng để tra ngược

| Dạng \(g(x)=\frac{df(x)}{dx}\) | Quy luật đạo hàm | Một nguyên hàm \(F(x)\) |
|---|---|---|
| \(a\) hằng | \(D(ax)=a\) | \(ax\) |
| \(x^n,\ n\ne -1\) | \(D\frac{x^{n+1}}{n+1}=x^n\) | \(\frac{x^{n+1}}{n+1}\) |
| \(e^{ax}\) | \(D e^{ax}=a e^{ax}\) | \(\frac{e^{ax}}{a}\) |
| \(\sin(ax)\) | \(D\cos(ax)=-a\sin(ax)\) | \(-\frac{\cos(ax)}{a}\) |
| \(\cos(ax)\) | \(D\sin(ax)=a\cos(ax)\) | \(\frac{\sin(ax)}{a}\) |
| \(P(x)e^{ax}\) | \(D(Qe^{ax})=e^{ax}(Q'+aQ)\) | \(Q(x)e^{ax}\), giải \(Q'+aQ=P\) |
| \(P\sin(ax)+R\cos(ax)\) | đạo hàm đóng trong cùng lớp | \(A\sin(ax)+B\cos(ax)\) |
| \(\frac{u'(x)}{u(x)}\) | \(D\ln|u(x)|=\frac{u'(x)}{u(x)}\) | \(\ln|u(x)|\) |
| \(\frac{u'(x)}{1+u(x)^2}\) | \(D\arctan u(x)=\frac{u'(x)}{1+u(x)^2}\) | \(\arctan u(x)\) |
| \(\frac{u'(x)}{\sqrt{1-u(x)^2}}\) | \(D\arcsin u(x)=\frac{u'(x)}{\sqrt{1-u(x)^2}}\) | \(\arcsin u(x)\) |

Bảng này không thay thế D-lặp; nó là **bộ nhớ quy luật đạo hàm** để nhận dạng nhanh.

---

## 5. Ví dụ chi tiết

### Ví dụ 1. Đa thức

Tìm \(f=f(x)\) biết

\[
\frac{df(x)}{dx}=g(x)=4x^3-6x+2.
\]

**Bước 1.** \(g(x)=4x^3-6x+2\).

**Bước 2.** \(g\) là đa thức bậc 3, nên \(F\) thử là đa thức bậc 4.

**Bước 3.** Đạo hàm lặp:

\[
\frac{dg(x)}{dx}=12x^2-6,
\]

\[
\frac{d^2g(x)}{dx^2}=24x,
\]

\[
\frac{d^3g(x)}{dx^3}=24,
\]

\[
\frac{d^4g(x)}{dx^4}=0.
\]

Quy luật: bậc giảm dần, nên nguyên hàm là đa thức bậc 4.

**Bước 4.** Thử

\[
F(x)=x^4-3x^2+2x.
\]

**Bước 5.** Kiểm tra:

\[
\frac{dF(x)}{dx}=4x^3-6x+2=g(x).
\]

Đúng. Vậy

\[
f(x)=x^4-3x^2+2x+C.
\]

---

### Ví dụ 2. Hàm mũ

Tìm \(f=f(x)\) biết

\[
\frac{df(x)}{dx}=g(x)=e^{3x}.
\]

**Bước 3.** Đạo hàm lặp:

\[
\frac{dg(x)}{dx}=3e^{3x}=3g(x).
\]

Quy luật: \(Dg=3g\). Vậy thử \(F(x)=A e^{3x}\).

\[
\frac{dF(x)}{dx}=3A e^{3x}=e^{3x}.
\]

Suy ra \(3A=1\), tức \(A=1/3\).

**Bước 5.** Kiểm tra:

\[
\frac{d}{dx}\left(\frac{1}{3}e^{3x}\right)=e^{3x}.
\]

Vậy

\[
f(x)=\frac{1}{3}e^{3x}+C.
\]

---

### Ví dụ 3. Lượng giác

Tìm \(f=f(x)\) biết

\[
\frac{df(x)}{dx}=g(x)=\sin(3x)+2\cos(3x).
\]

**Bước 3.** Đạo hàm lặp:

\[
\frac{dg(x)}{dx}=3\cos(3x)-6\sin(3x),
\]

\[
\frac{d^2g(x)}{dx^2}=-9\sin(3x)-18\cos(3x)=-9g(x).
\]

Quy luật:

\[
\frac{d^2g(x)}{dx^2}=-9g(x).
\]

Đây là quy luật sin/cos với tần số \(3\). Thử

\[
F(x)=A\sin(3x)+B\cos(3x).
\]

Khi đó

\[
\frac{dF(x)}{dx}=3A\cos(3x)-3B\sin(3x).
\]

So khớp với \(\sin(3x)+2\cos(3x)\):

\[
-3B=1,\qquad 3A=2.
\]

Suy ra

\[
B=-\frac{1}{3},\qquad A=\frac{2}{3}.
\]

Vậy

\[
F(x)=\frac{2}{3}\sin(3x)-\frac{1}{3}\cos(3x).
\]

**Bước 5.** Kiểm tra:

\[
\frac{dF(x)}{dx}
=2\cos(3x)+\sin(3x)
=g(x).
\]

Vậy

\[
f(x)=\frac{2}{3}\sin(3x)-\frac{1}{3}\cos(3x)+C.
\]

---

### Ví dụ 4. Đa thức nhân hàm mũ

Tìm \(f=f(x)\) biết

\[
\frac{df(x)}{dx}=g(x)=x^2 e^x.
\]

**Bước 3.** Đạo hàm lặp:

\[
\frac{dg(x)}{dx}=e^x(x^2+2x),
\]

\[
\frac{d^2g(x)}{dx^2}=e^x(x^2+4x+2),
\]

\[
\frac{d^3g(x)}{dx^3}=e^x(x^2+6x+6).
\]

Quy luật: vẫn là \(e^x\) nhân đa thức bậc 2. Vậy thử

\[
F(x)=Q(x)e^x,
\]

với \(Q(x)=ax^2+bx+c\).

Ta có

\[
\frac{dF(x)}{dx}=e^x\left(\frac{dQ(x)}{dx}+Q(x)\right).
\]

Cần

\[
\frac{dQ(x)}{dx}+Q(x)=x^2.
\]

Tính:

\[
\frac{dQ(x)}{dx}+Q(x)
=a x^2+(2a+b)x+(b+c).
\]

So khớp:

\[
a=1,
\]

\[
2a+b=0\Rightarrow b=-2,
\]

\[
b+c=0\Rightarrow c=2.
\]

Vậy

\[
Q(x)=x^2-2x+2.
\]

**Bước 5.** Kiểm tra:

\[
\frac{d}{dx}\left[e^x(x^2-2x+2)\right]
=e^x\left[(2x-2)+(x^2-2x+2)\right]
=e^x x^2.
\]

Vậy

\[
f(x)=e^x(x^2-2x+2)+C.
\]

---

### Ví dụ 5. Logarit

Tìm \(f=f(x)\) biết

\[
\frac{df(x)}{dx}=g(x)=\ln x,\qquad x>0.
\]

**Bước 3.** Đạo hàm lặp:

\[
\frac{dg(x)}{dx}=\frac{1}{x},
\]

\[
\frac{d^2g(x)}{dx^2}=-\frac{1}{x^2},
\]

\[
\frac{d^3g(x)}{dx^3}=\frac{2}{x^3}.
\]

Quy luật không đóng trong lớp đa thức. Nhưng nhận dạng quy luật đạo hàm:

\[
\frac{d}{dx}\bigl(x\ln x-x\bigr)=\ln x+1-1=\ln x.
\]

Vậy

\[
F(x)=x\ln x-x.
\]

**Bước 5.** Kiểm tra:

\[
\frac{dF(x)}{dx}=\ln x.
\]

Vậy

\[
f(x)=x\ln x-x+C.
\]

Đây là ví dụ cho thấy D-lặp **không phải lúc nào cũng tự đóng**; ta phải dùng bảng quy luật đạo hàm đã biết.

---

### Ví dụ 6. Phân thức có tử là đạo hàm mẫu

Tìm \(f=f(x)\) biết

\[
\frac{df(x)}{dx}=g(x)=\frac{2x+1}{x^2+x+1}.
\]

Nhận dạng:

\[
u(x)=x^2+x+1,
\qquad
\frac{du(x)}{dx}=2x+1.
\]

Quy luật:

\[
\frac{d}{dx}\ln|u(x)|=\frac{u'(x)}{u(x)}.
\]

Vậy thử

\[
F(x)=\ln|x^2+x+1|.
\]

**Bước 5.** Kiểm tra:

\[
\frac{dF(x)}{dx}
=\frac{2x+1}{x^2+x+1}=g(x).
\]

Vậy

\[
f(x)=\ln|x^2+x+1|+C.
\]

Ở đây \(x^2+x+1>0\) với mọi \(x\), nên có thể viết \(\ln(x^2+x+1)+C\).

---

### Ví dụ 7. Arctan — trường hợp cần bảng quy luật

Tìm \(f=f(x)\) biết

\[
\frac{df(x)}{dx}=g(x)=\frac{1}{1+x^2}.
\]

Đạo hàm lặp:

\[
\frac{dg(x)}{dx}=-\frac{2x}{(1+x^2)^2},
\]

\[
\frac{d^2g(x)}{dx^2}=\frac{6x^2-2}{(1+x^2)^3}.
\]

Các đạo hàm này không tạo thành một lớp hữu hạn chiều đơn giản. Phải dùng quy luật đã biết:

\[
\frac{d}{dx}\arctan x=\frac{1}{1+x^2}.
\]

Vậy

\[
f(x)=\arctan x+C.
\]

Đây là giới hạn quan trọng: **D-lặp không thay thế toàn bộ bảng đạo hàm; nó là công cụ tổ chức và khám phá quy luật.**

---

### Ví dụ 8. Vật Lý với biến độc lập \(t\)

Gọi \(x=x(t)\) là hàm vị trí theo biến độc lập \(t\). Biết

\[
\frac{dx(t)}{dt}=v(t)=3t^2+2.
\]

Tìm \(x(t)\).

**Bước 3.** Đạo hàm lặp:

\[
\frac{dv(t)}{dt}=6t,
\]

\[
\frac{d^2v(t)}{dt^2}=6,
\]

\[
\frac{d^3v(t)}{dt^3}=0.
\]

Quy luật: \(v(t)\) là đa thức bậc 2, nên \(x(t)\) là đa thức bậc 3.

Thử

\[
x(t)=t^3+2t+C.
\]

**Bước 5.** Kiểm tra:

\[
\frac{dx(t)}{dt}=3t^2+2=v(t).
\]

Vậy

\[
x(t)=t^3+2t+C.
\]

---

## 6. Mở rộng sang phương trình vi phân

Với phương trình vi phân tách biến:

\[
\frac{dy(t)}{dt}=f(y(t)),
\]

nếu \(f(y)\ne 0\), ta viết

\[
\frac{dy(t)}{f(y(t))}=dt.
\]

Tích phân hai vế theo biến tương ứng:

\[
\int \frac{1}{f(y)}\,dy=t+C.
\]

Sau đó dùng D-lặp để tính nguyên hàm bên trái nếu nó thuộc lớp đóng.

Ví dụ:

\[
\frac{dy(t)}{dt}=y(t).
\]

Tách biến:

\[
\frac{dy(t)}{y(t)}=dt.
\]

Tích phân:

\[
\ln|y(t)|=t+C.
\]

Suy ra

\[
y(t)=A e^t,
\]

với \(A\) là hằng số. Ở đây quy luật đạo hàm là

\[
\frac{d}{dt}e^t=e^t.
\]

---

## 7. Mở rộng đa biến

Nếu biết

\[
\frac{\partial F(x,y)}{\partial x}=g(x,y),
\]

thì tích phân theo \(x\), coi \(y\) là biến độc lập:

\[
F(x,y)=\int g(x,y)\,dx+\phi(y).
\]

Sau đó kiểm tra đạo hàm riêng theo \(y\) nếu cần.

Nếu \(y=y(x)\), thì đạo hàm toàn phần phải dùng quy tắc chuỗi:

\[
\frac{dF(x,y(x))}{dx}
=
\frac{\partial F(x,y)}{\partial x}
+
\frac{\partial F(x,y)}{\partial y}
\frac{dy(x)}{dx}.
\]

Đây là chỗ cần phân biệt rất rõ giữa **hàm đa biến** và **hàm hợp một biến**, đúng như bạn đã nhấn mạnh.

---

## 8. Các lỗi thường gặp

1. **Quên hằng số \(C\).**  
   Nguyên hàm là một họ hàm, không phải một hàm.

2. **Đoán mà không kiểm tra đạo hàm.**  
   Quy luật chỉ là gợi ý; kiểm tra đạo hàm là chứng minh.

3. **Nhầm \(Dg=\lambda g\) với mọi hàm mũ.**  
   Chỉ đúng khi \(g(x)=A e^{\lambda x}\).

4. **Nhầm sin/cos với tần số.**  
   Với \(\sin(ax)\), hệ số là \(a\), không phải \(1\).

5. **Quên trị tuyệt đối trong log.**  
   \(\int \frac{u'(x)}{u(x)}dx=\ln|u(x)|+C\) trên khoảng \(u(x)\ne0\).

6. **Cố ép D-lặp cho hàm không sơ cấp.**  
   Với \(e^{-x^2}\), \(\sin x/x\), \(1/\ln x\), không có nguyên hàm sơ cấp. Phải dùng hàm đặc biệt hoặc tính số.

7. **Dùng \(dy/dt\) khi \(y\) không phải hàm của \(t\).**  
   Luôn viết rõ biến: \(dy(t)/dt\), \(df(x)/dx\).

8. **Coi hằng số là hàm.**  
   Nếu vế trái biến thiên theo \(t\), vế phải không thể là hằng số. Đây chính là quy tắc bạn đã nêu.

---

## 9. Mẫu trình bày tự luận

> Gọi \(f=f(x)\) là hàm số cần tìm sao cho  
> \[
> \frac{df(x)}{dx}=g(x)
> \]
> trên khoảng \(I\). Ta tìm một hàm \(F=F(x)\) thỏa  
> \[
> \frac{dF(x)}{dx}=g(x).
> \]
> Đạo hàm lặp \(g(x)\) cho thấy quy luật …  
> Do đó ta thử \(F(x)=\dots\)  
> Kiểm tra:  
> \[
> \frac{dF(x)}{dx}=\dots=g(x).
> \]
> Vậy  
> \[
> f(x)=F(x)+C.
> \]

Với Vật Lý:

> Gọi \(x=x(t)\) là hàm vị trí theo biến độc lập \(t\), với  
> \[
> \frac{dx(t)}{dt}=v(t).
> \]
> Ta tìm \(X=X(t)\) sao cho  
> \[
> \frac{dX(t)}{dt}=v(t).
> \]
> Khi đó \(x(t)=X(t)+C\).

---

## 10. Tóm tắt một trang

\[
\boxed{
g(x)=\frac{df(x)}{dx}
\quad\Longrightarrow\quad
f(x)+C=\int g(x)\,dx
}
\]

**Quy trình D-lặp:**

1. Viết \(g(x)=df(x)/dx\).
2. Chọn lớp hàm thử theo dạng \(g\).
3. Tính \(Dg,D^2g,D^3g,\dots\) để tìm quy luật.
4. Viết ansatz \(F(x)\), so khớp hệ số.
5. Kiểm tra \(\frac{dF(x)}{dx}=g(x)\).
6. Kết luận \(f(x)=F(x)+C\).

**Đặc biệt hiệu quả với đa thức, mũ, sin/cos, đa thức nhân mũ/lượng giác.**

**không phải mọi hàm đều nằm trong lớp đóng hữu hạn chiều; với log, arctan, arcsin, phân thức phức tạp, cần bảng quy luật đạo hàm hoặc kỹ thuật khác. Luôn kiểm tra đạo hàm để biến “đoán” thành “chứng minh”**

https://chat.deepseek.com/share/wufpvxr0waha5ez986
