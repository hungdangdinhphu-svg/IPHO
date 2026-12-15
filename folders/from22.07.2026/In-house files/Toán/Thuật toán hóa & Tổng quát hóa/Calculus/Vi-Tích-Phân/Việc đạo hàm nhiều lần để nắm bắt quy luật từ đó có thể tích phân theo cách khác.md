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

---

# Phương pháp D-lặp — bản hoàn chỉnh

## 0. Tinh thần

Phương pháp này không phải là một mẹo tích phân. Nó là **một cỗ máy sinh công thức** dựa trên một bất đối xứng cơ bản:

> Đạo hàm là bài toán thuận, có thể thuật toán hóa hoàn toàn.  
> Tích phân là bài toán ngược, không thuật toán hóa được.  
> Nhưng ta có thể **dùng bài toán thuận để giải bài toán ngược** bằng cách đoán ansatz rồi kiểm tra bằng đạo hàm.

Vì vậy nó có hai chế độ:

- **Chế độ A — nhận dạng:** gặp \(g(x)\) quen, đạo hàm lặp để nhận ra quy luật, tra ra \(F(x)\).
- **Chế độ B — sinh mới:** gặp \(g(x)\) không có công thức sẵn, tự lập ansatz có tham số, giải hệ số, **tạo ra công thức mới** cho riêng bài toán đó.

Chế độ B là điểm mạnh thật sự. Nó biến người học từ "người nhớ bảng tích phân" thành "người tự chế bảng tích phân cho lớp bài toán mình cần".

---

## 1. Cốt lõi

\[
f(x)+C=\int f'(x)\,dx=\int df(x).
\]

Đây là định lý cơ bản của giải tích, viết theo ký hiệu Leibniz.

Cho \(g(x)=\dfrac{df(x)}{dx}\) tường minh. Cần tìm \(f(x)\).

**Ba bước:**

\[
\text{B1:}\quad \frac{d}{dx}\bigl[g(x)\bigr]=g'(x).
\]

\[
\text{B2:}\quad \text{Nhận xét quy luật biến đổi giữa } g(x) \text{ và } g'(x).
\]

\[
\text{B3:}\quad \text{Từ quy luật, dựng } F(x) \text{ sao cho } \frac{dF(x)}{dx}=g(x).
\]

Bước kiểm tra \(\dfrac{dF(x)}{dx}=g(x)\) là bước chứng minh. Không kiểm tra thì chỉ là đoán.

---

## 2. Thuật toán tổng quát (7 bước)

**Bước 0 — Định nghĩa.** Viết câu định nghĩa rõ ràng:

> Gọi \(f=f(x)\) là hàm số cần tìm sao cho \(\dfrac{df(x)}{dx}=g(x)\) trên khoảng \(I\). Ta tìm \(F=F(x)\) thỏa \(\dfrac{dF(x)}{dx}=g(x)\). Khi đó \(f(x)=F(x)+C\).

**Bước 1 — Viết rõ \(g(x)\).**

**Bước 2 — Chọn không gian ansatz \(V\).**  
\(V\) là một không gian hữu hạn chiều, đóng dưới đạo hàm:

\[
D V\subseteq V,\qquad D=\frac{d}{dx}.
\]

Nghĩa là nếu \(v\in V\) thì \(Dv\in V\).

**Bước 3 — Viết \(F(x)=\sum_{i=1}^n c_i v_i(x)\), với \(v_i\) là cơ sở của \(V\).**

**Bước 4 — Đạo hàm \(F\):**

\[
\frac{dF(x)}{dx}=\sum_{i=1}^n c_i\,Dv_i(x).
\]

Vì \(DV\subseteq V\), mỗi \(Dv_i\) biểu diễn được theo cơ sở \(v_j\):

\[
Dv_i=\sum_{j=1}^n M_{ji}\,v_j.
\]

Đây là một **ma trận hằng số** \(M\).

**Bước 5 — So khớp hệ số.** Viết \(g(x)=\sum_j g_j v_j(x)\). Khi đó

\[
\sum_i c_i M_{ji}=g_j,\qquad j=1,\dots,n.
\]

Đây là một **hệ phương trình đại số tuyến tính** cho \(c_1,\dots,c_n\).

**Bước 6 — Giải hệ, kiểm tra \(\dfrac{dF(x)}{dx}=g(x)\).**

**Bước 7 — Kết luận \(f(x)=F(x)+C\).**

Toàn bộ bài toán tích phân trong lớp \(V\) trở thành **một bài toán đại số tuyến tính**. Đây là lý do phương pháp có thể thuật toán hóa.

---

## 3. Bảng không gian ansatz chuẩn

| Dạng \(g(x)\) | Không gian ansatz \(V\) | Cơ sở |
|---|---|---|
| Đa thức bậc \(\le n\) | Đa thức bậc \(\le n+1\) | \(1,x,\dots,x^{n+1}\) |
| \(e^{ax}\) | \(\operatorname{span}\{e^{ax}\}\) | \(e^{ax}\) |
| \(\sin(ax),\cos(ax)\) | \(\operatorname{span}\{\sin(ax),\cos(ax)\}\) | \(\sin(ax),\cos(ax)\) |
| \(P(x)e^{ax}\), \(\deg P=n\) | \(\operatorname{span}\{x^k e^{ax}:0\le k\le n\}\) | \(e^{ax},xe^{ax},\dots,x^n e^{ax}\) |
| \(P(x)\sin(ax)+R(x)\cos(ax)\) | \(\operatorname{span}\{x^k\sin(ax),x^k\cos(ax):0\le k\le \max(\deg P,\deg R)\}\) | \(2(n+1)\) hàm |
| \(\dfrac{u'(x)}{u(x)}\) | \(\operatorname{span}\{\ln|u(x)|\}\) | \(\ln|u(x)|\) |
| \(\dfrac{u'(x)}{1+u(x)^2}\) | \(\operatorname{span}\{\arctan u(x)\}\) | \(\arctan u(x)\) |
| \(\dfrac{u'(x)}{\sqrt{1-u(x)^2}}\) | \(\operatorname{span}\{\arcsin u(x)\}\) | \(\arcsin u(x)\) |
| \(u'(x)u(x)^n\), \(n\ne -1\) | \(\operatorname{span}\{u(x)^{n+1}\}\) | \(u(x)^{n+1}\) |
| \(\dfrac{u'(x)}{u(x)^2}\) | \(\operatorname{span}\{1/u(x)\}\) | \(1/u(x)\) |
| Hữu tỷ \(P/Q\), \(\deg P<\deg Q\) | phân tích thành phân thức đơn giản | xem §6 |

**Nguyên tắc chọn \(V\):** \(V\) phải chứa \(g(x)\) và phải đóng dưới \(D\). Nếu \(g\) là đa thức bậc \(n\), \(V\) phải là đa thức bậc \(n+1\) (vì đạo hàm làm giảm bậc một). Nếu \(g\) có dạng \(P(x)e^{ax}\), \(V\) phải chứa đủ các bậc của \(P\) nhân \(e^{ax}\).

---

## 4. Sinh công thức có tham số

Đây là chế độ B mạnh nhất: **một lần làm, dùng cho cả họ tham số**.

### Ví dụ 4.1 — Sinh công thức \(\int e^{ax}\sin(bx)\,dx\)

Gọi \(F=F(x)\) cần tìm với

\[
\frac{dF(x)}{dx}=e^{ax}\sin(bx),\qquad a,b\ne 0.
\]

**Ansatz:**

\[
F(x)=A\,e^{ax}\sin(bx)+B\,e^{ax}\cos(bx).
\]

**Đạo hàm:**

\[
\frac{dF(x)}{dx}
=e^{ax}\bigl[(Aa-Bb)\sin(bx)+(Ab+Ba)\cos(bx)\bigr].
\]

**So khớp:**

\[
Aa-Bb=1,\qquad Ab+Ba=0.
\]

**Giải:**

Từ phương trình hai: \(B=-Ab/a\). Thay vào phương trình một:

\[
Aa+\frac{Ab^2}{a}=1
\quad\Longrightarrow\quad
A=\frac{a}{a^2+b^2}.
\]

Suy ra

\[
B=-\frac{b}{a^2+b^2}.
\]

**Kiểm tra:** đạo hàm \(F\) đúng bằng \(e^{ax}\sin(bx)\).

**Kết luận:**

\[
\int e^{ax}\sin(bx)\,dx
=
\frac{e^{ax}\bigl[a\sin(bx)-b\cos(bx)\bigr]}{a^2+b^2}+C.
\]

Một lần làm cho mọi \(a,b\). Đây là công thức chuẩn, nhưng điều quan trọng là **nó được sinh ra, không phải nhớ**.

### Ví dụ 4.2 — Sinh công thức \(\int x^n e^{ax}\,dx\) cho từng \(n\)

Với \(n\) cố định, ansatz

\[
F(x)=(A_n x^n+\dots+A_1 x+A_0)e^{ax}.
\]

Đạo hàm:

\[
\frac{dF(x)}{dx}
=e^{ax}\left[\frac{dQ(x)}{dx}+aQ(x)\right],
\qquad Q(x)=\sum_{k=0}^n A_k x^k.
\]

So khớp với \(x^n e^{ax}\):

\[
\frac{dQ(x)}{dx}+aQ(x)=x^n.
\]

Đây là một hệ tam giác, giải từ bậc cao xuống:

\[
aA_n=1\Rightarrow A_n=\frac{1}{a},
\]

\[
aA_{n-1}+nA_n=0\Rightarrow A_{n-1}=-\frac{n}{a^2},
\]

\[
aA_{n-2}+(n-1)A_{n-1}=0\Rightarrow A_{n-2}=\frac{n(n-1)}{a^3},
\]

và cứ thế. Công thức tổng quát:

\[
\int x^n e^{ax}\,dx
=
e^{ax}\sum_{k=0}^{n}\frac{(-1)^k\,n!}{(n-k)!\,a^{k+1}}\,x^{n-k}+C.
\]

Không cần nhớ. Chỉ cần biết quy trình.

### Ví dụ 4.3 — Sinh công thức \(\int x\sin(ax)\,dx\)

**Ansatz:**

\[
F(x)=(Ax+B)\sin(ax)+(Cx+D)\cos(ax).
\]

**Đạo hàm:**

\[
\frac{dF(x)}{dx}
=\bigl[A-a(Cx+D)\bigr]\sin(ax)
+\bigl[a(Ax+B)+C\bigr]\cos(ax).
\]

**So khớp với \(x\sin(ax)\):**

\[
-aC=1,\quad A-aD=0,\quad aA=0,\quad aB+C=0.
\]

**Giải:**

\[
A=0,\quad D=0,\quad C=-\frac{1}{a},\quad B=\frac{1}{a^2}.
\]

**Kết luận:**

\[
\int x\sin(ax)\,dx
=
\frac{1}{a^2}\sin(ax)-\frac{x}{a}\cos(ax)+C.
\]

**Kiểm tra:**

\[
\frac{d}{dx}\left(\frac{\sin(ax)}{a^2}-\frac{x\cos(ax)}{a}\right)
=\frac{\cos(ax)}{a}-\frac{\cos(ax)}{a}+x\sin(ax)
=x\sin(ax).
\]

---

## 5. Chế độ B — "công thức chưa với tới"

Đây là phần bạn nhấn mạnh: khi bảng tích phân chuẩn không có, ta **tự lập công thức**.

### Ví dụ 5.1 — \(\int x^2 e^x \sin(x)\,dx\)

Không có trong bảng tích phân phổ thông. Nhưng D-lặp xử lý được.

**Ansatz:**

\[
F(x)=P(x)e^x\sin(x)+Q(x)e^x\cos(x),
\]

với \(P(x)=Ax^2+Bx+C\), \(Q(x)=Dx^2+Ex+G\).

**Đạo hàm:**

\[
\frac{dF(x)}{dx}
=e^x\bigl[(P'+P-Q)\sin(x)+(P+Q'+Q)\cos(x)\bigr].
\]

**So khớp với \(x^2e^x\sin(x)\):**

\[
P'+P-Q=x^2,\qquad P+Q'+Q=0.
\]

Thay \(P,Q\):

\[
(A-D)x^2+(2A+B-E)x+(B+C-G)=x^2,
\]

\[
(A+D)x^2+(B+2D+E)x+(C+E+G)=0.
\]

**Giải hệ:**

\[
A-D=1,\quad 2A+B-E=0,\quad B+C-G=0,
\]

\[
A+D=0,\quad B+2D+E=0,\quad C+E+G=0.
\]

Từ \(A+D=0\) và \(A-D=1\): \(A=\tfrac12\), \(D=-\tfrac12\).

Từ \(2A+B-E=0\) và \(B+2D+E=0\): \(B=0\), \(E=1\).

Từ \(B+C-G=0\) và \(C+E+G=0\): \(C=-\tfrac12\), \(G=-\tfrac12\).

**Kết quả:**

\[
P(x)=\frac{x^2-1}{2},\qquad Q(x)=\frac{-x^2+2x-1}{2}=-\frac{(x-1)^2}{2}.
\]

\[
F(x)=\frac{e^x}{2}\Bigl[(x^2-1)\sin(x)-(x-1)^2\cos(x)\Bigr].
\]

**Kiểm tra** (bắt buộc):

\[
\frac{dF(x)}{dx}=x^2e^x\sin(x).
\]

**Kết luận:**

\[
\int x^2 e^x\sin(x)\,dx
=
\frac{e^x}{2}\Bigl[(x^2-1)\sin(x)-(x-1)^2\cos(x)\Bigr]+C.
\]

Đây là một công thức **không có sẵn trong bảng**, nhưng D-lặp sinh ra nó một cách có hệ thống. Và nếu cần \(\int x^3e^x\sin(x)\,dx\), ta chỉ việc tăng bậc ansatz — quy trình y hệt.

### Ví dụ 5.2 — \(\int e^{2x}\sin(3x)\cos(5x)\,dx\)

Bảng tích phân thường không có dạng tích ba hàm. Nhưng:

\[
\sin(3x)\cos(5x)=\frac12\bigl[\sin(8x)-\sin(2x)\bigr].
\]

Nên

\[
\int e^{2x}\sin(3x)\cos(5x)\,dx
=
\frac12\int e^{2x}\sin(8x)\,dx-\frac12\int e^{2x}\sin(2x)\,dx.
\]

Mỗi tích phân dùng công thức §4.1 với \(a=2\), \(b=8\) và \(b=2\):

\[
\int e^{2x}\sin(8x)\,dx
=
\frac{e^{2x}[2\sin(8x)-8\cos(8x)]}{4+64}
=
\frac{e^{2x}[\sin(8x)-4\cos(8x)]}{34}.
\]

\[
\int e^{2x}\sin(2x)\,dx
=
\frac{e^{2x}[2\sin(2x)-2\cos(2x)]}{4+4}
=
\frac{e^{2x}[\sin(2x)-\cos(2x)]}{4}.
\]

**Kết quả:**

\[
\int e^{2x}\sin(3x)\cos(5x)\,dx
=
\frac{e^{2x}}{68}\bigl[\sin(8x)-4\cos(8x)\bigr]
-\frac{e^{2x}}{8}\bigl[\sin(2x)-\cos(2x)\bigr]+C.
\]

Không cần nhớ công thức tích ba hàm. Chỉ cần biến đổi lượng giác + D-lặp cho từng mảnh.

### Ví dụ 5.3 — \(\int \dfrac{x}{(x^2+1)^2}\,dx\)

**Ansatz:**

\[
F(x)=\frac{A}{x^2+1}.
\]

**Đạo hàm:**

\[
\frac{dF(x)}{dx}=-\frac{2Ax}{(x^2+1)^2}.
\]

**So khớp với \(\dfrac{x}{(x^2+1)^2}\):**

\[
-2A=1\Rightarrow A=-\frac12.
\]

**Kết luận:**

\[
\int \frac{x}{(x^2+1)^2}\,dx=-\frac{1}{2(x^2+1)}+C.
\]

Đây là ví dụ cho thấy ansatz không nhất thiết phải là đa thức nhân hàm mũ; nó có thể là **phân thức có mẫu là lũy thừa của một đa thức**. Nguyên tắc: chọn \(V\) sao cho \(DV\subseteq V\). Ở đây \(V=\operatorname{span}\{1/(x^2+1)\}\) đóng dưới \(D\) **theo hướng** \(D(1/(x^2+1))=-2x/(x^2+1)^2\), tức là đạo hàm rơi vào lớp rộng hơn. Ta cần \(g\) nằm trong ảnh của \(D\) trên \(V\). Đó là điều kiện thực tế.

---

## 6. Quy trình phân thức hữu tỷ

Đây là phần bạn nói "chủ yếu lười thôi". Đúng, nhưng cần quy trình rõ ràng để không lười sai chỗ.

Cho \(\displaystyle\int \frac{P(x)}{Q(x)}\,dx\).

### Bước 1 — Chia Euclid nếu \(\deg P\ge \deg Q\)

\[
\frac{P(x)}{Q(x)}=S(x)+\frac{R(x)}{Q(x)},\qquad \deg R<\deg Q.
\]

Phần \(S(x)\) là đa thức → D-lặp / quy tắc lũy thừa.

### Bước 2 — Phân tích \(Q(x)\) trên \(\mathbb{R}\)

\[
Q(x)=\prod_i (x-a_i)^{m_i}\prod_j \bigl((x-p_j)^2+q_j^2\bigr)^{n_j},
\qquad q_j>0.
\]

### Bước 3 — Phân thức đơn giản

\[
\frac{R(x)}{Q(x)}
=
\sum_i\sum_{k=1}^{m_i}\frac{A_{ik}}{(x-a_i)^k}
+
\sum_j\sum_{k=1}^{n_j}\frac{B_{jk}x+C_{jk}}{\bigl((x-p_j)^2+q_j^2\bigr)^k}.
\]

### Bước 4 — Tích phân từng mảnh bằng D-lặp / nhận dạng

| Mảnh | Nguyên hàm |
|---|---|
| \(\dfrac{1}{x-a}\) | \(\ln|x-a|\) |
| \(\dfrac{1}{(x-a)^k}\), \(k\ge 2\) | \(-\dfrac{1}{(k-1)(x-a)^{k-1}}\) |
| \(\dfrac{Bx+C}{(x-p)^2+q^2}\) | tách thành \(\dfrac{B}{2}\ln((x-p)^2+q^2)+\dfrac{C+Bp}{q}\arctan\dfrac{x-p}{q}\) |
| \(\dfrac{Bx+C}{((x-p)^2+q^2)^k}\), \(k\ge 2\) | tách phần log + phần arctan + phần truy hồi bậc thấp hơn |

### Ví dụ 6.1 — \(\int \dfrac{x^4+1}{x^2-1}\,dx\)

**Chia Euclid:**

\[
x^4+1=(x^2-1)(x^2+1)+2.
\]

Nên

\[
\int \frac{x^4+1}{x^2-1}\,dx
=
\int (x^2+1)\,dx+2\int\frac{1}{x^2-1}\,dx.
\]

**Mảnh 1:** \(\int(x^2+1)\,dx=\dfrac{x^3}{3}+x\). (D-lặp: đạo hàm \(x^3/3+x\) là \(x^2+1\).)

**Mảnh 2:** \(\dfrac{1}{x^2-1}=\dfrac12\left(\dfrac{1}{x-1}-\dfrac{1}{x+1}\right)\). Nên

\[
2\int\frac{1}{x^2-1}\,dx=\ln|x-1|-\ln|x+1|=\ln\left|\frac{x-1}{x+1}\right|.
\]

**Kết quả:**

\[
\int \frac{x^4+1}{x^2-1}\,dx
=
\frac{x^3}{3}+x+\ln\left|\frac{x-1}{x+1}\right|+C.
\]

### Ví dụ 6.2 — \(\int \dfrac{1}{x^4+1}\,dx\)

Đây là ví dụ "công thức chưa với tới" nhưng D-lặp + phân thức đơn giản xử lý được.

**Phân tích:**

\[
x^4+1=(x^2+\sqrt2 x+1)(x^2-\sqrt2 x+1).
\]

**Phân thức đơn giản:**

\[
\frac{1}{x^4+1}
=
\frac{Ax+B}{x^2+\sqrt2 x+1}
+
\frac{Cx+D}{x^2-\sqrt2 x+1}.
\]

Giải hệ số (bạn có thể tự làm; kết quả):

\[
A=-C=\frac{1}{2\sqrt2},\qquad B=D=\frac12.
\]

**Từng mảnh:** mẫu là tam thức bậc hai vô nghiệm, tách thành phần log + arctan. Sau khi làm gọn:

\[
\int\frac{dx}{x^4+1}
=
\frac{1}{4\sqrt2}\ln\frac{x^2+\sqrt2 x+1}{x^2-\sqrt2 x+1}
+
\frac{1}{2\sqrt2}\left[\arctan(\sqrt2 x+1)+\arctan(\sqrt2 x-1)\right]+C.
\]

Đây là công thức mà nhiều sinh viên chỉ nhớ máy móc. D-lặp cho thấy nó **không phải phép màu**: nó là kết quả của một quy trình tuyến tính.

---

## 7. Thu gọn về hàm đặc biệt (reduction)

Khi \(g(x)\) không có nguyên hàm sơ cấp, D-lặp vẫn hữu ích: nó **thu gọn** tích phân khó về một tích phân chuẩn + các số hạng sơ cấp.

### Ví dụ 7.1 — \(\int x^3 e^{-x^2}\,dx\)

**Ansatz:**

\[
F(x)=(Ax^2+B)e^{-x^2}.
\]

**Đạo hàm:**

\[
\frac{dF(x)}{dx}
=e^{-x^2}\bigl[2Ax-2x(Ax^2+B)\bigr]
=e^{-x^2}\bigl[-2Ax^3+(2A-2B)x\bigr].
\]

**So khớp với \(x^3e^{-x^2}\):**

\[
-2A=1\Rightarrow A=-\frac12,\qquad 2A-2B=0\Rightarrow B=A=-\frac12.
\]

**Kết quả:**

\[
\int x^3e^{-x^2}\,dx=-\frac{x^2+1}{2}e^{-x^2}+C.
\]

### Ví dụ 7.2 — \(\int x^4 e^{-x^2}\,dx\)

Ansatz \((Ax^3+Bx)e^{-x^2}\) không đủ (như đã tính: hệ mâu thuẫn). Điều đó có nghĩa là nguyên hàm **không thuần sơ cấp**; nó chứa \(\int e^{-x^2}\,dx\).

**Ansatz mở rộng:**

\[
F(x)=(Ax^3+Bx)e^{-x^2}+c\int e^{-x^2}\,dx.
\]

Đạo hàm:

\[
\frac{dF(x)}{dx}
=e^{-x^2}\bigl[-2Ax^4+(3A-2B)x^2+B\bigr]+c\,e^{-x^2}.
\]

**So khớp với \(x^4e^{-x^2}\):**

\[
-2A=1\Rightarrow A=-\frac12,
\]

\[
3A-2B=0\Rightarrow B=-\frac34,
\]

\[
B+c=0\Rightarrow c=\frac34.
\]

**Kết quả:**

\[
\int x^4e^{-x^2}\,dx
=
-\left(\frac{x^3}{2}+\frac{3x}{4}\right)e^{-x^2}
+\frac34\int e^{-x^2}\,dx+C.
\]

Đây là **công thức truy hồi**: tích phân bậc 4 thu gọn về tích phân bậc 0. Tương tự, \(\int x^6e^{-x^2}\,dx\) thu gọn về \(\int x^2e^{-x^2}\,dx\), rồi về \(\int e^{-x^2}\,dx\). Cứ thế, mọi \(\int x^{2n}e^{-x^2}\,dx\) thu gọn về một tích phân chuẩn duy nhất là \(\int e^{-x^2}\,dx\).

**Ý nghĩa:** D-lặp không chỉ sinh công thức; nó còn **phân loại độ khó** của tích phân. Nếu ansatz đóng hoàn toàn → sơ cấp. Nếu ansatz buộc phải mở rộng mãi → không sơ cấp, và ta biết chính xác nó cần hàm đặc biệt nào.

---

## 8. Giới hạn thực sự

Phương pháp D-lặp **không** giải được:

1. **Hàm không sơ cấp:** \(e^{-x^2}\), \(\sin x/x\), \(1/\ln x\), \(\sqrt{1+x^3}\), v.v. — không có ansatz hữu hạn chiều nào đóng. Phải dùng hàm đặc biệt (erf, Si, Ci, Ei, elliptic) hoặc tính số.

2. **Không gian ansatz vô hạn chiều:** ví dụ \(\int \tan(x)\,dx\) — thực ra vẫn làm được bằng nhận dạng \(\tan x=(\sin x)/\cos x = -(\cos x)'/\cos x\), nhưng nếu không nhận ra thì ansatz hữu hạn không đóng.

3. **Tích phân không có dạng đóng ngay cả với hàm đặc biệt:** một số tích phân chỉ tính được bằng số.

4. **Ansatz sai lớp:** nếu chọn \(V\) không chứa \(g\) hoặc không đóng dưới \(D\), hệ sẽ vô nghiệm hoặc nghiệm sai. Luôn kiểm tra đạo hàm.

**Nhưng:** ngay cả trong các trường hợp trên, D-lặp vẫn cho **thu gọn** (reduction) hoặc **khai triển tiệm cận**, hữu ích cho Vật Lý và tính số.

---

## 9. Bảng "xưởng công thức"

Các công thức có thể sinh ra bằng D-lặp (không cần nhớ):

| Tích phân | Ansatz | Kết quả |
|---|---|---|
| \(\int e^{ax}\sin(bx)\,dx\) | \(Ae^{ax}\sin+B e^{ax}\cos\) | \(\dfrac{e^{ax}(a\sin bx-b\cos bx)}{a^2+b^2}\) |
| \(\int e^{ax}\cos(bx)\,dx\) | \(Ae^{ax}\sin+B e^{ax}\cos\) | \(\dfrac{e^{ax}(a\cos bx+b\sin bx)}{a^2+b^2}\) |
| \(\int x^n e^{ax}\,dx\) | \(Q(x)e^{ax}\), \(\deg Q=n\) | \(e^{ax}\sum_{k=0}^n\dfrac{(-1)^k n!}{(n-k)!a^{k+1}}x^{n-k}\) |
| \(\int x\sin(ax)\,dx\) | \((Ax+B)\sin+(Cx+D)\cos\) | \(\dfrac{\sin ax}{a^2}-\dfrac{x\cos ax}{a}\) |
| \(\int x^2\sin(ax)\,dx\) | bậc 2 | \(\dfrac{2x\sin ax}{a^2}+\dfrac{(2-a^2x^2)\cos ax}{a^3}\) |
| \(\int x^2e^x\sin x\,dx\) | bậc 2 nhân \(e^x\sin,\cos\) | \(\dfrac{e^x}{2}[(x^2-1)\sin x-(x-1)^2\cos x]\) |
| \(\int \dfrac{u'}{u}\,dx\) | \(\ln\|u\|\) | \(\ln\|u(x)\|\) |
| \(\int \dfrac{u'}{1+u^2}\,dx\) | \(\arctan u\) | \(\arctan u(x)\) |
| \(\int \dfrac{u'}{\sqrt{1-u^2}}\,dx\) | \(\arcsin u\) | \(\arcsin u(x)\) |
| \(\int \dfrac{x}{(x^2+1)^2}\,dx\) | \(A/(x^2+1)\) | \(-1/(2(x^2+1))\) |
| \(\int x^3e^{-x^2}\,dx\) | \((Ax^2+B)e^{-x^2}\) | \(-(x^2+1)e^{-x^2}/2\) |
| \(\int x^4e^{-x^2}\,dx\) | \((Ax^3+Bx)e^{-x^2}+c\int e^{-x^2}\) | \(-(x^3/2+3x/4)e^{-x^2}+\tfrac34\int e^{-x^2}\) |

Đây là **bảng cá nhân** có thể mở rộng mãi: mỗi lần gặp dạng mới, chạy D-lặp một lần, ghi lại công thức, và từ đó không cần nhớ nữa — chỉ cần nhớ quy trình.

---

## 10. Mẫu trình bày tự luận

**Dạng tích phân bất định:**

> Gọi \(f=f(x)\) là hàm số cần tìm sao cho
> \[
> \frac{df(x)}{dx}=g(x)
> \]
> trên khoảng \(I\). Ta tìm \(F=F(x)\) thỏa \(\dfrac{dF(x)}{dx}=g(x)\).  
> Chọn không gian ansatz \(V=\operatorname{span}\{\dots\}\). Viết \(F(x)=\dots\).  
> Đạo hàm: \(\dfrac{dF(x)}{dx}=\dots\).  
> So khớp hệ số: \(\dots\). Giải: \(\dots\).  
> Kiểm tra: \(\dfrac{dF(x)}{dx}=g(x)\).  
> Vậy
> \[
> f(x)=F(x)+C.
> \]

**Dạng Vật Lý (biến độc lập \(t\)):**

> Gọi \(x=x(t)\) là hàm vị trí theo biến độc lập \(t\), với
> \[
> \frac{dx(t)}{dt}=v(t).
> \]
> Ta tìm \(X=X(t)\) sao cho \(\dfrac{dX(t)}{dt}=v(t)\). Khi đó \(x(t)=X(t)+C\).

**Dạng phương trình vi phân tách biến:**

> Gọi \(y=y(t)\) là hàm cần tìm với
> \[
> \frac{dy(t)}{dt}=f(y(t)),\qquad f(y(t))\ne 0.
> \]
> Tách biến: \(\dfrac{dy(t)}{f(y(t))}=dt\).  
> Tích phân: \(\displaystyle\int\frac{dy}{f(y)}=t+C\).  
> Dùng D-lặp cho tích phân bên trái. Kết luận \(y(t)\).

---

## 11. Tóm tắt một trang

\[
\boxed{
g(x)=\frac{df(x)}{dx}
\;\Longrightarrow\;
f(x)+C=\int g(x)\,dx
}
\]

**Quy trình D-lặp:**

1. Viết \(g(x)=df(x)/dx\).
2. Chọn không gian ansatz \(V\) đóng dưới \(D\), chứa \(g\).
3. Viết \(F(x)=\sum c_i v_i(x)\).
4. Đạo hàm \(F\), so khớp hệ số với \(g\).
5. Giải hệ tuyến tính cho \(c_i\).
6. **Kiểm tra** \(\dfrac{dF(x)}{dx}=g(x)\).
7. Kết luận \(f(x)=F(x)+C\).

**Ba chế độ:**

- **Nhận dạng:** \(g\) quen → tra bảng quy luật đạo hàm.
- **Sinh mới:** \(g\) lạ → lập ansatz, giải hệ, có công thức mới.
- **Thu gọn:** \(g\) không sơ cấp → biểu diễn qua tích phân chuẩn + số hạng sơ cấp.

**Điểm mạnh:** biến tích phân thành đại số tuyến tính; sinh công thức tham số một lần dùng mãi; xử lý được biến thể ngoài bảng tích phân chuẩn; phân loại độ khó (sơ cấp / không sơ cấp) một cách tự nhiên.

**Điểm giới hạn:** không đóng với hàm không sơ cấp; cần bảng quy luật đạo hàm cho các dạng đặc biệt (log, arctan, arcsin); luôn phải kiểm tra đạo hàm để biến đoán thành chứng minh.

**Tinh thần:** đạo hàm là thuận, tích phân là ngược. D-lặp khai thác bất đối xứng đó. Nó không thay thế tư duy, nhưng nó biến "nhớ công thức" thành "chạy quy trình" — và quy trình thì có thể mở rộng, sửa, cá nhân hóa cho từng lớp bài toán.

https://chat.deepseek.com/share/qvnu7ffka06jova0b2
