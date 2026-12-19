3blue1brown: https://www.youtube.com/watch?v=fNk_zzaMoSs&list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab

https://chat.deepseek.com/share/ftpo6bc4h9ma7ftf49


Dưới đây là **bản giảng tổng quát – hoàn chỉnh – có hệ thống về Đại số tuyến tính (Linear Algebra)**, từ nền tảng đến nâng cao. Vì một câu trả lời không thể thay thế trọn bộ sách và mọi chứng minh, tôi trình bày theo dạng **“bản đồ toàn cảnh + định nghĩa + định lý chính + ý nghĩa + thuật toán + mở rộng”**. Bạn có thể dùng nó như khung học tập hoàn chỉnh; mỗi mục có thể tách thành một chương riêng.

Ký hiệu: \(\mathbb F\) là một trường, thường là \(\mathbb R\) hoặc \(\mathbb C\); \(V,W\) là không gian vectơ trên \(\mathbb F\). Nếu không nói gì thêm, ta xét không gian hữu hạn chiều.

---

## 0. Đại số tuyến tính là gì?

Đại số tuyến tính nghiên cứu:

1. **Không gian vectơ**: tập hợp các vectơ có phép cộng và nhân vô hướng.
2. **Ánh xạ tuyến tính**: ánh xạ bảo toàn hai phép toán đó.
3. **Ma trận**: biểu diễn tọa độ của ánh xạ tuyến tính.
4. **Hệ phương trình tuyến tính**: bài toán \(Ax=b\).
5. **Cấu trúc**: cơ sở, chiều, hạng, định thức, trị riêng, dạng chuẩn.
6. **Hình học**: độ dài, góc, trực giao, chiếu, thể tích.
7. **Phân tích và ứng dụng**: SVD, bình phương tối thiểu, phân rã ma trận, số học, học máy, cơ học lượng tử, tối ưu.

Tư tưởng trung tâm:

\[
\text{Ánh xạ tuyến tính } T:V\to W
\quad\Longleftrightarrow\quad
\text{ma trận } A \text{ khi chọn cơ sở}.
\]

Ma trận không phải “bản chất”; nó là **tọa độ** của ánh xạ tuyến tính. Đổi cơ sở thì ma trận đổi theo công thức đồng dạng.

---

## 1. Trường, vectơ, không gian vectơ

### 1.1. Trường

Một trường \(\mathbb F\) là tập có hai phép toán \(+,\cdot\), thỏa các tiên đề: giao hoán, kết hợp, phân phối, có \(0,1\), mọi phần tử khác \(0\) có nghịch đảo.

Ví dụ: \(\mathbb Q,\mathbb R,\mathbb C,\mathbb F_p\) với \(p\) nguyên tố.

Tính tổng quát quan trọng: nhiều định lý đại số tuyến tính đúng trên **mọi trường**, không chỉ \(\mathbb R\). Nhưng tích vô hướng, độ dài, góc cần \(\mathbb R\) hoặc \(\mathbb C\).

### 1.2. Không gian vectơ

\(V\) là không gian vectơ trên \(\mathbb F\) nếu có phép cộng \(V\times V\to V\) và nhân vô hướng \(\mathbb F\times V\to V\) thỏa:

- \((u+v)+w=u+(v+w)\),
- \(u+v=v+u\),
- có \(0_V\),
- có \(-u\),
- \(a(u+v)=au+av\),
- \((a+b)u=au+bu\),
- \((ab)u=a(bu)\),
- \(1u=u\).

Phần tử của \(V\) gọi là vectơ; phần tử của \(\mathbb F\) gọi là vô hướng.

### 1.3. Không gian con

\(U\subseteq V\) là không gian con nếu:

\[
0\in U,\qquad u,v\in U\Rightarrow u+v\in U,\qquad a\in\mathbb F,u\in U\Rightarrow au\in U.
\]

Tương đương: \(U\neq\varnothing\) và \(au+bv\in U\) với mọi \(a,b\in\mathbb F\), \(u,v\in U\).

Ví dụ: \(\ker T\), \(\operatorname{im}T\), span của một tập, nghiệm của hệ thuần nhất.

### 1.4. Tổ hợp tuyến tính, span, độc lập tuyến tính

Cho \(v_1,\dots,v_k\in V\).

\[
\operatorname{span}(v_1,\dots,v_k)
=
\left\{\sum_{i=1}^k a_i v_i : a_i\in\mathbb F\right\}.
\]

Tập \(\{v_1,\dots,v_k\}\) **độc lập tuyến tính** nếu

\[
\sum_{i=1}^k a_i v_i=0 \Rightarrow a_i=0\ \forall i.
\]

Nếu không, nó **phụ thuộc tuyến tính**.

Ý nghĩa: độc lập = không vectơ nào là tổ hợp tuyến tính của các vectơ còn lại.

### 1.5. Cơ sở và chiều

Tập \(B\subseteq V\) là **cơ sở** nếu:

1. \(B\) độc lập tuyến tính,
2. \(\operatorname{span}(B)=V\).

Mọi không gian vectơ hữu hạn chiều có cơ sở. Số phần tử của mọi cơ sở là như nhau, gọi là **chiều**:

\[
\dim V = |B|.
\]

Nếu \(B=(b_1,\dots,b_n)\) là cơ sở, mỗi \(v\in V\) có biểu diễn duy nhất

\[
v=\sum_{i=1}^n x_i b_i.
\]

Vector \(x=(x_1,\dots,x_n)\in\mathbb F^n\) là **tọa độ** của \(v\) trong \(B\), ký hiệu \([v]_B\).

### 1.6. Không gian con sinh bởi tập, tổng và giao

Nếu \(U,W\le V\):

\[
U+W=\{u+w:u\in U,w\in W\}.
\]

Định lý chiều:

\[
\dim(U+W)=\dim U+\dim W-\dim(U\cap W).
\]

Tổng trực tiếp \(U\oplus W\) nếu \(U\cap W=\{0\}\), khi đó

\[
\dim(U\oplus W)=\dim U+\dim W.
\]

### 1.7. Không gian thương

Với \(U\le V\), \(V/U\) là tập các lớp \(v+U\). Phép toán:

\[
(v+U)+(w+U)=(v+w)+U,\qquad a(v+U)=av+U.
\]

Khi đó

\[
\dim(V/U)=\dim V-\dim U.
\]

Không gian thương rất quan trọng trong đại số tuyến tính trừu tượng và định lý đồng cấu.

---

## 2. Ma trận

### 2.1. Định nghĩa

Ma trận \(A\in M_{m\times n}(\mathbb F)\) là bảng \(m\) hàng, \(n\) cột:

\[
A=(a_{ij}),\quad 1\le i\le m,\ 1\le j\le n.
\]

Ma trận vuông \(n\times n\) có \(m=n\). Ký hiệu \(M_n(\mathbb F)\).

### 2.2. Phép toán ma trận

- Cộng: \((A+B)_{ij}=a_{ij}+b_{ij}\).
- Nhân vô hướng: \((cA)_{ij}=ca_{ij}\).
- Nhân ma trận: nếu \(A\in M_{m\times n}\), \(B\in M_{n\times p}\), thì
  \[
  (AB)_{ij}=\sum_{k=1}^n a_{ik}b_{kj}.
  \]
- Chuyển vị: \((A^T)_{ij}=a_{ji}\).
- Liên hợp phức: \((A^*)_{ij}=\overline{a_{ji}}\).
- Vết: \(\operatorname{tr}(A)=\sum_i a_{ii}\).

Tính chất quan trọng:

\[
(AB)^T=B^TA^T,\qquad (AB)^{-1}=B^{-1}A^{-1},
\]
\[
\operatorname{tr}(AB)=\operatorname{tr}(BA),\qquad \operatorname{tr}(A)=\sum \lambda_i.
\]

Nhân ma trận không giao hoán: \(AB\neq BA\) nói chung.

### 2.3. Ma trận khả nghịch

\(A\in M_n(\mathbb F)\) khả nghịch nếu tồn tại \(A^{-1}\) với

\[
AA^{-1}=A^{-1}A=I.
\]

Các điều kiện tương đương:

- \(\det A\neq 0\),
- \(\operatorname{rank}A=n\),
- \(\ker A=\{0\}\),
- \(A\) là song ánh \(\mathbb F^n\to\mathbb F^n\),
- \(Ax=0\) chỉ có nghiệm \(0\),
- \(Ax=b\) có nghiệm duy nhất với mọi \(b\),
- các cột của \(A\) lập thành cơ sở,
- các hàng của \(A\) lập thành cơ sở.

### 2.4. Hạng ma trận

Hạng \(\operatorname{rank}A\) là số chiều của không gian cột, cũng bằng số chiều của không gian hàng:

\[
\operatorname{rank}A=\dim\operatorname{Col}(A)=\dim\operatorname{Row}(A).
\]

Với ánh xạ \(T_A(x)=Ax\):

\[
\operatorname{rank}A=\dim\operatorname{im}T_A,
\]
\[
\dim\ker A=n-\operatorname{rank}A.
\]

Đây là **định lý hạng – số chiều**.

### 2.5. Phép khử Gauss và dạng bậc thang

Các phép biến đổi sơ cấp trên hàng:

1. Đổi chỗ hai hàng.
2. Nhân một hàng với vô hướng khác \(0\).
3. Cộng một bội của hàng này vào hàng khác.

Dùng để đưa ma trận về **dạng bậc thang** hoặc **dạng bậc thang rút gọn (RREF)**. RREF cho:

- hạng,
- không gian cột,
- nghiệm hệ phương trình,
- ma trận nghịch đảo bằng \([A\mid I]\to[I\mid A^{-1}]\).

---

## 3. Hệ phương trình tuyến tính

Hệ tổng quát:

\[
Ax=b,\qquad A\in M_{m\times n}(\mathbb F),\ b\in\mathbb F^m.
\]

### 3.1. Cấu trúc nghiệm

Nếu \(x_0\) là một nghiệm riêng của \(Ax=b\), thì mọi nghiệm là

\[
x=x_0+u,\qquad u\in\ker A.
\]

Vậy:

\[
\text{Nghiệm của }Ax=b
=
x_0+\ker A.
\]

Đây là một **không gian affine**.

Hệ thuần nhất \(Ax=0\) luôn có nghiệm \(0\), và tập nghiệm là \(\ker A\), có chiều \(n-\operatorname{rank}A\).

### 3.2. Điều kiện có nghiệm

Hệ \(Ax=b\) có nghiệm khi và chỉ khi

\[
\operatorname{rank}A=\operatorname{rank}[A\mid b].
\]

Nếu hạng bằng \(n\): nghiệm duy nhất. Nếu hạng nhỏ hơn \(n\): vô số nghiệm, tham số hóa bởi \(n-\operatorname{rank}A\) biến tự do.

### 3.3. Cramer

Nếu \(A\) vuông và \(\det A\neq0\):

\[
x_i=\frac{\det A_i}{\det A},
\]

trong đó \(A_i\) thay cột \(i\) của \(A\) bằng \(b\). Cramer chủ yếu có ý nghĩa lý thuyết; tính toán thực tế dùng Gauss/LU.

---

## 4. Ánh xạ tuyến tính

### 4.1. Định nghĩa

\(T:V\to W\) là tuyến tính nếu

\[
T(u+v)=T(u)+T(v),\qquad T(au)=aT(u)
\]

với mọi \(u,v\in V\), \(a\in\mathbb F\).

Tương đương:

\[
T(au+bv)=aT(u)+bT(v).
\]

### 4.2. Kernel và image

\[
\ker T=\{v\in V:T(v)=0\},
\]
\[
\operatorname{im}T=\{T(v):v\in V\}.
\]

\(\ker T\le V\), \(\operatorname{im}T\le W\). \(T\) đơn ánh khi và chỉ khi \(\ker T=\{0\}\). \(T\) toàn ánh khi và chỉ khi \(\operatorname{im}T=W\).

Định lý hạng – số chiều:

\[
\dim V=\dim\ker T+\dim\operatorname{im}T.
\]

Định lý đồng cấu:

\[
V/\ker T\cong \operatorname{im}T.
\]

### 4.3. Ma trận biểu diễn

Chọn cơ sở \(B=(b_1,\dots,b_n)\) của \(V\), \(C=(c_1,\dots,c_m)\) của \(W\). Ma trận của \(T\) trong cặp cơ sở \((B,C)\), ký hiệu \([T]_{C}^{B}\), có cột \(j\) là tọa độ của \(T(b_j)\) trong \(C\):

\[
[T(b_j)]_C = \text{cột }j\text{ của }[T]_C^B.
\]

Khi đó

\[
[T(v)]_C=[T]_C^B [v]_B.
\]

Nếu \(T:V\to V\) và dùng cùng cơ sở \(B\), ký hiệu \([T]_B\).

### 4.4. Đổi cơ sở

Nếu \(B,B'\) là hai cơ sở của \(V\), ma trận chuyển cơ sở \(P\) có cột là tọa độ của \(B'\) trong \(B\). Khi đó

\[
[v]_B=P[v]_{B'}.
\]

Với toán tử \(T:V\to V\):

\[
[T]_{B'}=P^{-1}[T]_B P.
\]

Hai ma trận \(A,B\) **đồng dạng** nếu \(B=P^{-1}AP\). Chúng biểu diễn cùng một toán tử trong hai cơ sở khác nhau.

### 4.5. Không gian các ánh xạ tuyến tính

\(\operatorname{Hom}(V,W)\) là tập các ánh xạ tuyến tính \(V\to W\), có cấu trúc không gian vectơ. Nếu \(\dim V=n,\dim W=m\):

\[
\dim\operatorname{Hom}(V,W)=mn.
\]

Đặc biệt \(V^*=\operatorname{Hom}(V,\mathbb F)\) là **không gian đối ngẫu**. Nếu \(B=(b_i)\) là cơ sở của \(V\), cơ sở đối ngẫu \(B^*=(b_i^*)\) thỏa

\[
b_i^*(b_j)=\delta_{ij}.
\]

Ma trận chuyển vị biểu diễn ánh xạ đối ngẫu \(T^*:W^*\to V^*\).

---

## 5. Định thức

### 5.1. Định nghĩa

Với \(A=(a_{ij})\in M_n(\mathbb F)\):

\[
\det A=\sum_{\sigma\in S_n}\operatorname{sgn}(\sigma)
a_{1\sigma(1)}a_{2\sigma(2)}\cdots a_{n\sigma(n)}.
\]

Cách hiểu trừu tượng: định thức là dạng \(n\)-tuyến tính thay phiên duy nhất trên \(V^n\) nhận giá trị \(1\) trên một cơ sở. Nó đo **thể tích có dấu** của hình hộp tạo bởi các cột/hàng.

### 5.2. Tính chất

- \(\det(AB)=\det A\det B\).
- \(\det(A^T)=\det A\).
- \(\det(cA)=c^n\det A\).
- Nếu đổi hai hàng/cột: đổi dấu.
- Nếu một hàng là tổ hợp tuyến tính của các hàng khác: \(\det=0\).
- Cộng bội một hàng vào hàng khác: không đổi định thức.
- \(A\) khả nghịch \(\iff \det A\neq0\).
- \(\det A^{-1}=1/\det A\).

Khai triển Laplace theo hàng/cột:

\[
\det A=\sum_{j=1}^n (-1)^{i+j}a_{ij}M_{ij},
\]

với \(M_{ij}\) là định thức con bỏ hàng \(i\), cột \(j\).

### 5.3. Ý nghĩa hình học

Trong \(\mathbb R^n\), \(|\det A|\) là hệ số thể tích của ánh xạ \(x\mapsto Ax\). Dấu cho biết định hướng. \(\det A=0\) nghĩa là ánh xạ làm suy biến chiều.

---

## 6. Trị riêng, vectơ riêng, chéo hóa

### 6.1. Trị riêng và vectơ riêng

Cho \(T:V\to V\). Vô hướng \(\lambda\in\mathbb F\) là **trị riêng** nếu tồn tại \(v\neq0\):

\[
T(v)=\lambda v.
\]

Khi đó \(v\) là vectơ riêng. Không gian riêng:

\[
E_\lambda=\ker(T-\lambda I).
\]

Với ma trận \(A\):

\[
Av=\lambda v.
\]

### 6.2. Đa thức đặc trưng

\[
p_A(\lambda)=\det(\lambda I-A).
\]

Nghiệm của \(p_A\) là trị riêng (trong trường đóng đại số hoặc sau khi mở rộng trường). Bậc \(n\), hệ số đầu \(1\). Hệ số của \(\lambda^{n-1}\) là \(-\operatorname{tr}A\), hệ số tự do là \((-1)^n\det A\).

**Định lý Cayley–Hamilton**:

\[
p_A(A)=0.
\]

Mọi ma trận thỏa đa thức đặc trưng của nó.

### 6.3. Bội đại số và bội hình học

- Bội đại số: bội của \(\lambda\) trong \(p_A\).
- Bội hình học: \(\dim E_\lambda=\dim\ker(A-\lambda I)\).

Luôn có

\[
1\le \dim E_\lambda\le \text{bội đại số của }\lambda.
\]

### 6.4. Chéo hóa

\(A\) chéo hóa được nếu tồn tại \(P\) khả nghịch sao cho

\[
P^{-1}AP=D
\]

với \(D\) chéo.

Điều kiện tương đương:

- \(A\) có \(n\) vectơ riêng độc lập tuyến tính,
- tổng các bội hình học bằng \(n\),
- với mỗi trị riêng, bội hình học bằng bội đại số,
- đa thức tối tiểu tách thành các nhân tử tuyến tính phân biệt.

Nếu \(A=PDP^{-1}\), thì cột của \(P\) là vectơ riêng, phần tử chéo của \(D\) là trị riêng.

### 6.5. Dạng Jordan

Nếu trường đóng đại số hoặc \(p_A\) tách hoàn toàn, mọi ma trận đồng dạng với **dạng Jordan**:

\[
J=\operatorname{diag}(J_{\lambda_1},\dots,J_{\lambda_k}),
\]

trong đó khối Jordan

\[
J_\lambda(m)=
\begin{pmatrix}
\lambda&1&&\\
&\lambda&\ddots&\\
&&\ddots&1\\
&&&\lambda
\end{pmatrix}_{m\times m}.
\]

Jordan là dạng chuẩn khi không chéo hóa được. Nó mô tả đầy đủ cấu trúc toán tử trên trường đóng đại số.

### 6.6. Đa thức tối tiểu và dạng chuẩn hữu tỉ

Đa thức tối tiểu \(m_A\) là đa thức monic bậc nhỏ nhất sao cho \(m_A(A)=0\). Nó chia \(p_A\) và có cùng tập nghiệm với \(p_A\). Trên trường không đóng đại số, dạng chuẩn tổng quát là **dạng chuẩn hữu tỉ (rational canonical form)**, dùng các khối companion.

---

## 7. Không gian có tích vô hướng

### 7.1. Tích vô hướng

Trên \(\mathbb R\): tích vô hướng là dạng song tuyến tính đối xứng xác định dương

\[
\langle u,v\rangle=\langle v,u\rangle,\quad
\langle au+bw,v\rangle=a\langle u,v\rangle+b\langle w,v\rangle,
\]
\[
\langle v,v\rangle\ge0,\quad \langle v,v\rangle=0\iff v=0.
\]

Trên \(\mathbb C\): Hermite, tuyến tính theo biến thứ nhất và liên hợp theo biến thứ hai:

\[
\langle au+bw,v\rangle=a\langle u,v\rangle+b\langle w,v\rangle,
\]
\[
\langle u,v\rangle=\overline{\langle v,u\rangle},
\]
\[
\langle v,v\rangle>0\quad(v\neq0).
\]

Chuẩn:

\[
\|v\|=\sqrt{\langle v,v\rangle}.
\]

Bất đẳng thức Cauchy–Schwarz:

\[
|\langle u,v\rangle|\le \|u\|\|v\|.
\]

### 7.2. Trực giao

\(u\perp v\) nếu \(\langle u,v\rangle=0\). Tập trực giao là tập mà các phần tử đôi một trực giao. Tập trực chuẩn nếu trực giao và mỗi vectơ có chuẩn \(1\).

Mọi tập trực giao khác \(0\) là độc lập tuyến tính.

### 7.3. Gram–Schmidt

Từ cơ sở \((v_1,\dots,v_n)\), tạo cơ sở trực chuẩn \((e_1,\dots,e_n)\):

\[
u_k=v_k-\sum_{j=1}^{k-1}\langle v_k,e_j\rangle e_j,
\qquad
e_k=\frac{u_k}{\|u_k\|}.
\]

Kết quả: phân rã QR \(A=QR\), với \(Q\) trực giao/unitari, \(R\) tam giác trên.

### 7.4. Chiếu trực giao và bình phương tối thiểu

Chiếu của \(v\) lên không gian con \(U\):

\[
\operatorname{proj}_U(v)=\sum_{i=1}^k \langle v,e_i\rangle e_i
\]

nếu \((e_i)\) là cơ sở trực chuẩn của \(U\). Phần dư \(v-\operatorname{proj}_U(v)\perp U\).

Bài toán bình phương tối thiểu:

\[
\min_x \|Ax-b\|_2.
\]

Nghiệm thỏa phương trình chuẩn:

\[
A^TAx=A^Tb.
\]

Nếu \(A\) có hạng đầy đủ theo cột, nghiệm duy nhất:

\[
x=(A^TA)^{-1}A^Tb.
\]

### 7.5. Ma trận trực giao/unitari

\(Q\in M_n(\mathbb R)\) trực giao nếu

\[
Q^TQ=QQ^T=I.
\]

\(U\in M_n(\mathbb C)\) unitari nếu

\[
U^*U=UU^*=I.
\]

Chúng bảo toàn tích vô hướng và chuẩn.

### 7.6. Toán tử tự liên hợp và định lý phổ

Trên \(\mathbb R\): \(A\) đối xứng nếu \(A^T=A\). Khi đó \(A\) chéo hóa trực giao:

\[
A=Q\Lambda Q^T,
\]

với \(Q\) trực giao, \(\Lambda\) chéo thực.

Trên \(\mathbb C\): \(A\) Hermite nếu \(A^*=A\). Khi đó

\[
A=U\Lambda U^*,
\]

với \(U\) unitari, \(\Lambda\) chéo thực.

Tổng quát hơn: ma trận **normal** \(A^*A=AA^*\) chéo hóa unitari. Ma trận đối xứng lệch/skew-Hermite có trị riêng thuần ảo; ma trận unitari có trị riêng trên đường tròn đơn vị.

---

## 8. Dạng song tuyến tính và dạng toàn phương

### 8.1. Dạng song tuyến tính

\(B:V\times V\to\mathbb F\) song tuyến tính nếu tuyến tính theo từng biến. Ma trận \(A\) của \(B\) trong cơ sở \(B_0\) thỏa

\[
B(x,y)=x^TAy.
\]

Đổi cơ sở \(x=Px'\), \(y=Py'\):

\[
A'=P^TAP.
\]

Hai ma trận **tương đẳng** nếu \(A'=P^TAP\).

### 8.2. Dạng toàn phương

Trên \(\mathbb R\), dạng toàn phương:

\[
q(x)=x^TAx,\qquad A=A^T.
\]

Phân loại:

- xác định dương: \(q(x)>0\) với \(x\neq0\),
- xác định âm: \(q(x)<0\),
- nửa xác định dương/âm,
- không xác định.

Tiêu chuẩn:

- \(A\) xác định dương \(\iff\) mọi trị riêng \(>0\),
- \(\iff\) mọi định thức con chính góc trên trái \(>0\) (Sylvester),
- \(\iff\) phân rã Cholesky \(A=LL^T\).

Định lý quán tính Sylvester: mọi dạng toàn phương thực tương đẳng với dạng chéo

\[
\operatorname{diag}(1,\dots,1,-1,\dots,-1,0,\dots,0).
\]

Số dấu dương, âm, không là bất biến.

---

## 9. SVD, giả nghịch đảo, xấp xỉ hạng thấp

### 9.1. Phân rã giá trị kỳ dị

Mọi \(A\in M_{m\times n}(\mathbb R)\) hoặc \(\mathbb C\) có phân rã

\[
A=U\Sigma V^*,
\]

với \(U,V\) trực giao/unitari, \(\Sigma\) chéo không âm, các phần tử \(\sigma_i\ge0\) là **giá trị kỳ dị**.

Liên hệ:

\[
\sigma_i(A)=\sqrt{\lambda_i(A^*A)}.
\]

SVD là dạng ổn định nhất về mặt số học. Nó cho:

- hạng số học,
- không gian cột/hàng,
- nghiệm bình phương tối thiểu,
- xấp xỉ hạng thấp.

### 9.2. Xấp xỉ hạng thấp

Định lý Eckart–Young:

\[
A_k=\sum_{i=1}^k \sigma_i u_i v_i^*
\]

là xấp xỉ hạng \(k\) tốt nhất theo chuẩn phổ/Frobenius. Ứng dụng: nén ảnh, PCA, khuyến nghị, giảm chiều.

### 9.3. Giả nghịch đảo Moore–Penrose

\[
A^+=V\Sigma^+ U^*,
\]

trong đó \(\Sigma^+\) nghịch đảo các giá trị kỳ dị dương và đặt \(0\) cho các giá trị \(0\). Nghiệm bình phương tối thiểu chuẩn:

\[
x=A^+b.
\]

---

## 10. Các chủ đề nâng cao và tổng quát hóa

### 10.1. Không gian đối ngẫu

\(V^*=\operatorname{Hom}(V,\mathbb F)\). Có cơ sở đối ngẫu. Ánh xạ chuyển vị \(T^*:W^*\to V^*\):

\[
(T^*f)(v)=f(Tv).
\]

Ma trận của \(T^*\) là chuyển vị của ma trận \(T\).

### 10.2. Tensor

Tích tensor \(V\otimes W\) là không gian vectơ thỏa tính chất phổ dụng cho các ánh xạ song tuyến tính. Nếu \(\dim V=n,\dim W=m\):

\[
\dim(V\otimes W)=nm.
\]

Tensor tổng quát mô tả dạng đa tuyến tính, tích Kronecker, cơ học lượng tử, hình học vi phân.

### 10.3. Đại số ngoài

\(\Lambda^k V\) mô tả các dạng phản đối xứng, định thức, thể tích, vi phân. Liên hệ với định thức: \(\det A\) là hệ số của \(\Lambda^n A\).

### 10.4. Module trên vành

Nếu thay trường \(\mathbb F\) bằng vành \(R\), ta được module. Nhiều định lý không còn đúng: module không nhất thiết có cơ sở, hạng có thể không xác định. Đại số tuyến tính là trường hợp riêng của lý thuyết module trên trường.

### 10.5. Vô hạn chiều

Không gian vectơ vô hạn chiều có cơ sở Hamel (cần tiên đề chọn). Toán tử tuyến tính liên tục trên không gian Banach/Hilbert thuộc giải tích hàm. Các khái niệm:

- phổ của toán tử,
- toán tử compact,
- định lý phổ cho toán tử tự liên hợp,
- phân tích phổ.

### 10.6. Dạng chuẩn khác

- Dạng Smith cho ma trận trên vành chính.
- Dạng Hermite.
- Phân rã Schur: \(A=QTQ^*\) với \(T\) tam giác trên.
- Phân rã LU, LDU, Cholesky, QR, SVD.
- Dạng Jordan, rational canonical form.

---

## 11. Thuật toán và tính toán số

Các thuật toán cốt lõi:

1. **Gauss elimination / LU**: giải hệ, tính hạng, định thức.
2. **QR**: ổn định, bình phương tối thiểu, trị riêng.
3. **Cholesky**: ma trận xác định dương.
4. **SVD**: ổn định nhất, hạng, giả nghịch đảo, PCA.
5. **Thuật toán lặp**: power iteration, Lanczos, Arnoldi, Jacobi.
6. **Giải hệ lặp**: Jacobi, Gauss–Seidel, CG, GMRES.

Khái niệm số quan trọng:

- **condition number** \(\kappa(A)=\|A\|\|A^{-1}\|\),
- ổn định tiến/lùi,
- chi phí \(O(n^3)\) cho khử Gauss,
- thưa thớt và cấu trúc.

Về lý thuyết, Cramer/Jordan không ổn định số; thực tế dùng LU/QR/SVD.

---

## 12. Ứng dụng

- Giải hệ tuyến tính, mô hình hóa.
- Hình học: phép quay, chiếu, biến đổi affine.
- Đồ họa: ma trận biến đổi 3D/4D.
- Tối ưu: hàm bậc hai, điều kiện KKT, least squares.
- Thống kê: hồi quy tuyến tính, PCA, covariance.
- Học máy: mạng nơron tuyến tính, embedding, SVD, eigendecomposition.
- Cơ học lượng tử: không gian Hilbert, toán tử Hermite, trị riêng.
- Phương trình vi phân: hệ tuyến tính, ma trận mũ \(e^{tA}\).
- Mạch điện, cơ học kết cấu, tín hiệu.

---

## 13. Lộ trình học đầy đủ

**Tầng 1 – Nền tảng**
- Không gian vectơ, cơ sở, chiều.
- Ma trận, hệ phương trình, Gauss, hạng.
- Ánh xạ tuyến tính, kernel/image, hạng–số chiều.

**Tầng 2 – Cấu trúc**
- Định thức.
- Trị riêng, chéo hóa, Cayley–Hamilton, Jordan.
- Không gian đối ngẫu, đổi cơ sở.

**Tầng 3 – Hình học**
- Tích vô hướng, chuẩn, trực giao, Gram–Schmidt, QR.
- Chiếu, least squares.
- Toán tử tự liên hợp, định lý phổ.
- Dạng toàn phương, Sylvester.

**Tầng 4 – Phân tích ma trận**
- SVD, giả nghịch đảo, xấp xỉ hạng thấp.
- Schur, LU, Cholesky.
- Condition number, ổn định số.

**Tầng 5 – Trừu tượng và mở rộng**
- Tensor, đại số ngoài.
- Module, dạng chuẩn.
- Không gian vô hạn chiều, phổ, giải tích hàm.

---

## 14. Tóm tắt bằng một sơ đồ tư duy

\[
\begin{array}{c}
\text{Không gian vectơ }V
\\
\downarrow \text{chọn cơ sở}
\\
\text{Tọa độ }\mathbb F^n
\\
\downarrow \text{ánh xạ tuyến tính}
\\
\text{Ma trận }A
\\
\downarrow \text{giải và phân tích}
\\
\text{Gauss, hạng, định thức, trị riêng, SVD}
\\
\downarrow \text{thêm hình học}
\\
\text{Tích vô hướng, trực giao, phổ}
\\
\downarrow \text{tổng quát hóa}
\\
\text{Tensor, module, vô hạn chiều}
\end{array}
\]

Đại số tuyến tính có ba trụ cột:

1. **Đại số trừu tượng**: không gian vectơ, ánh xạ tuyến tính, đối ngẫu, tensor.
2. **Tính toán ma trận**: Gauss, LU, QR, SVD, trị riêng.
3. **Hình học và giải tích**: tích vô hướng, chuẩn, phổ, least squares.

Nắm chắc ba trụ này là nắm được toàn bộ bức tranh tổng quát của Linear Algebra. Nếu bạn muốn, tôi có thể triển khai tiếp từng chương thành bài giảng chi tiết kèm chứng minh đầy đủ, ví dụ và bài tập.
