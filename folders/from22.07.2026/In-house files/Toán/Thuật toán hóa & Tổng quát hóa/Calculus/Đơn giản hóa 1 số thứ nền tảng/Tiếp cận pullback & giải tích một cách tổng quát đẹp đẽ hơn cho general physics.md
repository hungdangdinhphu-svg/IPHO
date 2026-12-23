# một hệ thống ký hiệu và quy tắc để biến tích phân trên mặt/đường/khối cong thành tích phân thường trên miền phẳng (u,v), đồng thời tự động xử lý dấu (hướng) và diện tích/thể tích

https://chat.deepseek.com/share/qkigguomh4mpcwmco9

---

# 0. Bạn đang trộn ba thứ khác nhau

Ba thứ này liên quan nhưng không phải một:

1. **2-form vi phân**
   \[
   \omega=P\,dy\wedge dz+Q\,dz\wedge dx+R\,dx\wedge dy.
   \]
   Đây là máy đo thông lượng, nhận 2 vector, trả về số.

2. **Vector diện tích có hướng**
   \[
   d\vec S=\mathbf n\,dS.
   \]
   Đây là vector, in đậm. Nó đổi dấu khi đổi phía mặt.

3. **Phần tử diện tích vô hướng**
   \[
   dS\ge 0.
   \]
   Đây là số dương, không hướng, không đổi dấu khi đổi phía mặt.

Trong vật lý, người ta hay viết \(dS\) cho cả hai, gây bẫy. Mình sẽ dùng:
\[
dS=\text{diện tích vô hướng},\qquad d\vec S=\text{vector diện tích có hướng}.
\]

---

# 1. Ôn lại thứ bạn đã biết: vi phân theo Leibniz

Bạn đã biết: nếu \(x=x(t)\) là hàm theo biến độc lập \(t\), thì
\[
dx(t)=x'(t)\,dt.
\]
Đây là ký hiệu Leibniz. Không cần hiểu \(dx\) là “số vô cùng nhỏ”; nó là vi phân của hàm \(x\).

Bây giờ, khi tham số hóa một mặt, ta có ba hàm hai biến:
\[
x=x(u,v),\qquad y=y(u,v),\qquad z=z(u,v).
\]
Ở đây \(u,v\) là **biến độc lập của ánh xạ tham số hóa**, không phải tham số vật lý. Chúng là tọa độ nội tại của mặt. Nếu mặt chuyển động theo thời gian, ta có thêm \(t\); nhưng khi tính tích phân mặt tại thời điểm \(t\) cố định, \(t\) chỉ là tham số ngoài, còn \(u,v\) là biến độc lập của mặt.

Theo Leibniz:
\[
dx=x_u\,du+x_v\,dv,
\]
\[
dy=y_u\,du+y_v\,dv,
\]
\[
dz=z_u\,du+z_v\,dv.
\]
Trong đó \(x_u=\partial x/\partial u\), \(x_v=\partial x/\partial v\), v.v.

Đây là toàn bộ “nguyên liệu” để tính pullback. Không có gì huyền bí.

---

# 2. Hàm vector, tích vô hướng, tích có hướng, định thức

Bạn học lớp 12 có thể chưa học tích có hướng. Mình giới thiệu ngắn.

Vector trong \(\mathbb R^3\):
\[
\mathbf a=(a_x,a_y,a_z),\qquad \mathbf b=(b_x,b_y,b_z).
\]

**Tích vô hướng**:
\[
\mathbf a\cdot\mathbf b=a_xb_x+a_yb_y+a_zb_z.
\]
Kết quả là một số.

**Tích có hướng**:
\[
\mathbf a\times\mathbf b
=
(a_yb_z-a_zb_y,\;
a_zb_x-a_xb_z,\;
a_xb_y-a_yb_x).
\]
Kết quả là một vector. Hình học: \(\mathbf a\times\mathbf b\) vuông góc với cả \(\mathbf a,\mathbf b\), độ lớn bằng diện tích hình bình hành tạo bởi \(\mathbf a,\mathbf b\). Hướng theo quy tắc bàn tay phải.

**Định thức 2x2**:
\[
\det\begin{pmatrix}a&b\\c&d\end{pmatrix}=ad-bc.
\]
Đây là diện tích có hướng của hình bình hành trong mặt phẳng.

**Định thức 3x3**:
\[
\det(\mathbf a,\mathbf b,\mathbf c)=\mathbf a\cdot(\mathbf b\times\mathbf c).
\]
Đây là thể tích có hướng của hộp tạo bởi ba vector.

Ba thứ này sẽ xuất hiện liên tục.

---

# 3. 1-form là gì?

Một **1-form** trong \(\mathbb R^3\) có dạng
\[
\alpha=P\,dx+Q\,dy+R\,dz.
\]
Nó là một “máy đo độ dời có hướng”: cho vào một vector \(\mathbf v=(v_x,v_y,v_z)\), nó trả về số
\[
\alpha(\mathbf v)=Pv_x+Qv_y+Rv_z.
\]
Nếu đặt \(\mathbf F=(P,Q,R)\), thì
\[
\alpha(\mathbf v)=\mathbf F\cdot\mathbf v.
\]
Vì thế 1-form \(\alpha\) tương ứng với trường vector \(\mathbf F\). Nhưng bản thân \(\alpha\) là máy đo, không phải vector.

Ví dụ vật lý: công vi phân
\[
dW=\mathbf F\cdot d\mathbf r=F_x\,dx+F_y\,dy+F_z\,dz
\]
là 1-form. Tích phân của nó dọc đường cho công:
\[
\int_C \alpha=\int_C \mathbf F\cdot d\mathbf r.
\]
Đây là tích phân đường có hướng. Đổi chiều đường thì đổi dấu.

---

# 4. 2-form là gì?

Một **2-form** là máy đo nhận vào **hai vector** và trả về một số, tuyến tính trong từng vector, và phản xứng:
\[
\omega(\mathbf a,\mathbf b)=-\omega(\mathbf b,\mathbf a).
\]
Phản xứng nghĩa là đổi thứ tự hai vector thì đổi dấu. Đây là tính chất của “diện tích có hướng”.

Trong \(\mathbb R^3\), các 2-form cơ bản là
\[
dy\wedge dz,\qquad dz\wedge dx,\qquad dx\wedge dy.
\]
Ký hiệu \(\wedge\) là wedge product. Quy tắc:
\[
dx\wedge dx=0,\qquad dy\wedge dy=0,\qquad dz\wedge dz=0,
\]
\[
dx\wedge dy=-dy\wedge dx,
\]
và tương tự. Đây là phép nhân phản xứng, không phải phép nhân thường.

Định nghĩa thực hành: với hai vector \(\mathbf a=(a_x,a_y,a_z)\), \(\mathbf b=(b_x,b_y,b_z)\),
\[
dy\wedge dz(\mathbf a,\mathbf b)
=
a_yb_z-a_zb_y.
\]
Đây chính là thành phần \(x\) của \(\mathbf a\times\mathbf b\). Tương tự:
\[
dz\wedge dx(\mathbf a,\mathbf b)=a_zb_x-a_xb_z,
\]
\[
dx\wedge dy(\mathbf a,\mathbf b)=a_xb_y-a_yb_x.
\]
Vậy bộ ba
\[
\bigl(dy\wedge dz(\mathbf a,\mathbf b),\;
dz\wedge dx(\mathbf a,\mathbf b),\;
dx\wedge dy(\mathbf a,\mathbf b)\bigr)
\]
chính là vector \(\mathbf a\times\mathbf b\).

Đây là điểm mấu chốt:

> **2-form \(dy\wedge dz\) đo thành phần \(x\) của vector diện tích.**
> **Tổ hợp \(P\,dy\wedge dz+Q\,dz\wedge dx+R\,dx\wedge dy\) đo thông lượng của trường \(\mathbf F=(P,Q,R)\) qua hình bình hành tạo bởi \(\mathbf a,\mathbf b\).**

Cụ thể:
\[
\omega(\mathbf a,\mathbf b)
=
P(a_yb_z-a_zb_y)
+
Q(a_zb_x-a_xb_z)
+
R(a_xb_y-a_yb_x)
\]
\[
=
(P,Q,R)\cdot(\mathbf a\times\mathbf b)
=
\mathbf F\cdot(\mathbf a\times\mathbf b).
\]
Vế phải là một số. Vì thế \(\omega(\mathbf a,\mathbf b)\) là số vô hướng.

Còn \(\mathbf a\times\mathbf b\) là vector diện tích, in đậm. Đừng nhầm hai thứ.

---

# 5. Vì sao \(dy\wedge dz+dz\wedge dx+dx\wedge dy\) không phải “một mặt phẳng”?

Nó là tổng của ba máy đo diện tích chiếu:
- \(dy\wedge dz\): đo diện tích chiếu lên mặt phẳng \(yz\);
- \(dz\wedge dx\): đo diện tích chiếu lên mặt phẳng \(zx\);
- \(dx\wedge dy\): đo diện tích chiếu lên mặt phẳng \(xy\).

Khi cho nó ăn hai vector \(\mathbf a,\mathbf b\), nó trả về
\[
(1,1,1)\cdot(\mathbf a\times\mathbf b),
\]
tức thông lượng của trường hằng \(\mathbf F=(1,1,1)\) qua hình bình hành tạo bởi \(\mathbf a,\mathbf b\).

Hình bình hành có hướng tạo bởi \(\mathbf a,\mathbf b\) được đặc trưng bởi **bivector** \(\mathbf a\wedge\mathbf b\), trong \(\mathbb R^3\) tương ứng với vector \(\mathbf a\times\mathbf b\). Còn 2-form là **đối ngẫu** của bivector: nó là máy đo, không phải vật được đo.

Vì thế câu “\(dy\wedge dz+dz\wedge dx+dx\wedge dy\) là một mặt phẳng có hướng” là nói lắt léo. Chính xác hơn:

- \(\mathbf a\wedge\mathbf b\leftrightarrow \mathbf a\times\mathbf b\): vật được đo, vector diện tích.
- \(\omega\): máy đo thông lượng qua vật đó.
- Trong \(\mathbb R^3\), nhờ Hodge star, ta có thể “dịch” qua lại giữa máy đo và vector, nhưng phải biết mình đang làm gì.

---

# 6. Hodge star: phép dịch giữa form và vector

Trong \(\mathbb R^3\) với metric Euclid và hướng chuẩn \((x,y,z)\), có phép \(\star\) (Hodge star) biến \(k\)-form thành \((3-k)\)-form:
\[
\star 1=dx\wedge dy\wedge dz,
\]
\[
\star dx=dy\wedge dz,\qquad
\star dy=dz\wedge dx,\qquad
\star dz=dx\wedge dy,
\]
\[
\star(dy\wedge dz)=dx,\qquad
\star(dz\wedge dx)=dy,\qquad
\star(dx\wedge dy)=dz,
\]
\[
\star(dx\wedge dy\wedge dz)=1.
\]
\(\star\) tuyến tính. Vì thế
\[
\omega=P\,dy\wedge dz+Q\,dz\wedge dx+R\,dx\wedge dy
=
\star(P\,dx+Q\,dy+R\,dz).
\]
Nói cách khác, 2-form \(\omega\) là “bản dịch” của 1-form \(\alpha=P\,dx+Q\,dy+R\,dz\), tức của trường vector \(\mathbf F=(P,Q,R)\).

Nhưng hãy nhớ:

- \(\star\) phụ thuộc metric và hướng. Trong \(\mathbb R^3\) chuẩn, bảng trên đúng.
- Pullback của form **không cần metric**. Nó là phép toán thuần đại số.
- Diện tích vô hướng \(dS\) **cần metric**, vì cần độ lớn \(|\mathbf N|\). Đó là lý do bài toán 1, 2 tách khỏi ngôn ngữ form thuần túy.

Tên gọi:
- 1-form \(\mathbf F\cdot d\mathbf r\): **dạng xoáy** (circulation form), đo lưu thông dọc đường.
- 2-form \(\omega_{\mathbf F}\): **dạng thông lượng** (flux form), đo thông lượng qua mặt.
- 3-form \(f\,dx\wedge dy\wedge dz\): **dạng mật độ**, đo tích phân khối.
- 0-form: hàm \(f\).

Trong vật lý:
- \(\mathbf E\cdot d\mathbf r\) là 1-form.
- \(\mathbf B\cdot d\vec S\) là 2-form.
- \(\rho\,dV\) là 3-form.
- Điện thế \(V\) là 0-form.

---

# 7. Pullback: kéo máy đo về miền tham số

Đây là phần quan trọng nhất.

Cho mặt \(S\) được tham số hóa bởi ánh xạ
\[
\mathbf r(u,v)=(x(u,v),y(u,v),z(u,v)),\qquad (u,v)\in D.
\]
Hiểu đơn giản: \(D\) là miền phẳng trong mặt phẳng \((u,v)\); ánh xạ \(\mathbf r\) biến miền phẳng đó thành mặt cong \(S\).

Cho một 2-form \(\omega\) trên \(\mathbb R^3\). **Pullback** của \(\omega\) qua \(\mathbf r\), ký hiệu \(\mathbf r^*\omega\), là 2-form trên miền \(D\), định nghĩa bởi:
\[
(\mathbf r^*\omega)_{(u,v)}(\mathbf a,\mathbf b)
=
\omega_{\mathbf r(u,v)}\bigl(d\mathbf r(\mathbf a),d\mathbf r(\mathbf b)\bigr).
\]
Nói trực quan:

> Đo diện tích/thông lượng trên miền tham số \(D\) bằng dạng kéo về = đo trên ảnh \(S\) bằng dạng gốc.

Trong tọa độ, \(d\mathbf r\) biến vector \(\partial_u\) thành \(\mathbf r_u\), biến \(\partial_v\) thành \(\mathbf r_v\). Vì thế:
\[
\mathbf r^*\omega
=
\omega(\mathbf r_u,\mathbf r_v)\,du\wedge dv.
\]
Đây là công thức cốt lõi.

## Cách tính cơ học

Bạn không cần nhớ công thức trừu tượng. Làm như sau:

1. Viết \(\omega\) dưới dạng tổ hợp \(dx,dy,dz\) với wedge.
2. Thay
   \[
   dx=x_u\,du+x_v\,dv,\quad
   dy=y_u\,du+y_v\,dv,\quad
   dz=z_u\,du+z_v\,dv.
   \]
3. Nhân wedge, dùng \(du\wedge du=0\), \(dv\wedge dv=0\), \(dv\wedge du=-du\wedge dv\).
4. Rút gọn về \(g(u,v)\,du\wedge dv\).
5. Tích phân \(g\) trên \(D\).

Ví dụ với \(\omega=P\,dy\wedge dz+Q\,dz\wedge dx+R\,dx\wedge dy\):

\[
dy\wedge dz
=
(y_u\,du+y_v\,dv)\wedge(z_u\,du+z_v\,dv)
=
(y_uz_v-y_vz_u)\,du\wedge dv.
\]
Đặt
\[
N_x=y_uz_v-y_vz_u.
\]
Tương tự:
\[
dz\wedge dx=(z_ux_v-z_vx_u)\,du\wedge dv=N_y\,du\wedge dv,
\]
\[
dx\wedge dy=(x_uy_v-x_vy_u)\,du\wedge dv=N_z\,du\wedge dv.
\]
Vậy
\[
\mathbf r^*\omega
=
(PN_x+QN_y+RN_z)\,du\wedge dv.
\]
Nhưng
\[
\mathbf N=\mathbf r_u\times\mathbf r_v=(N_x,N_y,N_z),
\]
nên
\[
\mathbf r^*\omega
=
\mathbf F\cdot\mathbf N\;du\wedge dv,
\qquad \mathbf F=(P,Q,R).
\]
Đây là toàn bộ phép tính. Không có gì thêm.

---

# 8. Tích phân form và tích phân mật độ

## 8.1. Tích phân form có hướng

Nếu trên miền \(D\) ta có 2-form
\[
\mathbf r^*\omega=g(u,v)\,du\wedge dv,
\]
thì
\[
\int_S\omega=\int_D\mathbf r^*\omega
=
\iint_D g(u,v)\,du\,dv.
\]
Dấu \(du\wedge dv\) biến mất khi tích phân theo hướng chuẩn của \(D\). Nếu đổi thứ tự tham số \((u,v)\to(v,u)\), thì \(du\wedge dv\to-dv\wedge du\), kết quả đổi dấu. Đó là **hướng của mặt**.

Với \(\omega=\omega_{\mathbf F}\), ta có
\[
\boxed{
\int_S\omega_{\mathbf F}
=
\iint_D \mathbf F(\mathbf r(u,v))\cdot\mathbf N\,du\,dv
}
\]
nếu chọn hướng \(\mathbf n=\mathbf N/|\mathbf N|\). Đây là thông lượng của \(\mathbf F\) qua \(S\):
\[
\int_S\mathbf F\cdot d\vec S.
\]
Nếu chọn hướng ngược lại, thay \(\mathbf N\) bằng \(-\mathbf N\), kết quả đổi dấu.

## 8.2. Tích phân mật độ vô hướng

Diện tích vô hướng của mảnh tham số nhỏ là độ lớn của vector diện tích:
\[
dS=|\mathbf r_u\times\mathbf r_v|\,du\,dv=|\mathbf N|\,du\,dv.
\]
Vì thế
\[
\boxed{
\int_S f\,dS
=
\iint_D f(\mathbf r(u,v))\,|\mathbf N|\,du\,dv
}
\]
Đây là tích phân mặt loại 1. Nó **không phụ thuộc hướng**: đổi thứ tự tham số thì \(\mathbf N\to-\mathbf N\), nhưng \(|\mathbf N|\) không đổi.

## 8.3. Vector diện tích

Vector diện tích vi phân:
\[
d\vec S=\mathbf n\,dS=\varepsilon\,\mathbf N\,du\,dv,
\qquad \varepsilon=\pm1.
\]
\(\varepsilon=+1\) nếu chọn hướng \(\mathbf N\); \(\varepsilon=-1\) nếu chọn hướng ngược. Mặt kín thì chọn \(\mathbf n\) hướng ra ngoài.

---

# 9. Bốn bài toán của bạn

Giờ trả lời trực tiếp.

## Bài 1: Hàm vô hướng \(f\), diện tích vô hướng \(dS\)

\[
\int_S f\,dS.
\]
Công thức:
\[
\boxed{
\int_S f\,dS
=
\iint_D f(\mathbf r(u,v))\,|\mathbf r_u\times\mathbf r_v|\,du\,dv
}
\]
Kết quả: **vô hướng**. Không phụ thuộc hướng. Đây là tích phân mặt loại 1.

Ví dụ: \(f=1\) cho diện tích mặt; \(f\) là mật độ khối lượng mặt cho khối lượng mặt.

## Bài 2: Trường vector \(\mathbf F\), nhân với \(dS\) vô hướng

\[
\int_S \mathbf F\,dS.
\]
Hiểu theo từng thành phần:
\[
\int_S \mathbf F\,dS
=
\left(
\int_S F_x\,dS,\,
\int_S F_y\,dS,\,
\int_S F_z\,dS
\right).
\]
Công thức:
\[
\boxed{
\int_S \mathbf F\,dS
=
\iint_D \mathbf F(\mathbf r(u,v))\,|\mathbf r_u\times\mathbf r_v|\,du\,dv
}
\]
Kết quả: **vector**. Không phụ thuộc hướng.

Đây **không phải thông lượng**. Thông lượng phải có dấu chấm \(\mathbf F\cdot d\vec S\). Bài 2 là “tích phân mật độ vector”; ít gặp hơn trong giải tích, nhưng gặp trong cơ học (mômen diện tích, trọng tâm mặt, v.v.).

## Bài 3: Trường vector \(\mathbf E\), dùng \(d\vec S\)

\[
\int_S \mathbf E\cdot d\vec S
=
\int_S \mathbf E\cdot\mathbf n\,dS.
\]
Công thức:
\[
\boxed{
\int_S \mathbf E\cdot d\vec S
=
\iint_D
\mathbf E(\mathbf r(u,v),t)\cdot
\bigl(\varepsilon\,\mathbf r_u\times\mathbf r_v\bigr)\,du\,dv
}
\]
Kết quả: **vô hướng**. **Có hướng**. Đây là thông lượng. Đây chính là tích phân của 2-form
\[
\omega_{\mathbf E}
=
E_x\,dy\wedge dz+E_y\,dz\wedge dx+E_z\,dx\wedge dy.
\]
Tức:
\[
\boxed{
\int_S\omega_{\mathbf E}
=
\int_S\mathbf E\cdot d\vec S
}
\]
với hướng mặt đã chọn.

Mặt kín: chọn \(\mathbf n\) ra ngoài; khi đó Gauss:
\[
\oint_{\partial V}\mathbf E\cdot d\vec S
=
\iiint_V \operatorname{div}\mathbf E\,dV.
\]
Trong ngôn ngữ form:
\[
d\omega_{\mathbf E}
=
(\partial_xE_x+\partial_yE_y+\partial_zE_z)\,
dx\wedge dy\wedge dz.
\]

## Bài 4: Hàm vô hướng \(f\), dùng \(d\vec S\)

\[
\int_S f\,d\vec S
=
\int_S f\,\mathbf n\,dS.
\]
Công thức:
\[
\boxed{
\int_S f\,d\vec S
=
\iint_D
f(\mathbf r(u,v))\,
\bigl(\varepsilon\,\mathbf r_u\times\mathbf r_v\bigr)\,du\,dv
}
\]
Kết quả: **vector**. **Có hướng**. Đây là vector-valued 2-form:
\[
\boxed{
\int_S f\,d\vec S
=
\left(
\int_S f\,dy\wedge dz,\,
\int_S f\,dz\wedge dx,\,
\int_S f\,dx\wedge dy
\right)
}
\]
theo hướng đã chọn. Bản thân một 2-form đơn lẻ luôn cho số; muốn ra vector thì ghép ba 2-form.

Ứng dụng vật lý: lực áp suất
\[
\mathbf F_{\text{áp suất}}=-\oint_S p\,d\vec S.
\]
Nếu \(p\) hằng trên mặt kín, kết quả \(0\). Nếu \(p\) biến thiên, có lực. Với chất lỏng tĩnh \(p=\rho gz\), định lý gradient cho lực nổi Archimedes.

---

# 10. Bảng tổng kết 4 bài toán

| Bài | Ký hiệu | Hướng? | Kết quả | Công thức tham số |
|---|---|---|---|---|
| 1 | \(\displaystyle \int_S f\,dS\) | Không | Vô hướng | \(\displaystyle \iint_D f\,|\mathbf N|\,du\,dv\) |
| 2 | \(\displaystyle \int_S \mathbf F\,dS\) | Không | Vector | \(\displaystyle \iint_D \mathbf F\,|\mathbf N|\,du\,dv\) |
| 3 | \(\displaystyle \int_S \mathbf E\cdot d\vec S\) | Có | Vô hướng | \(\displaystyle \iint_D \mathbf E\cdot(\varepsilon\mathbf N)\,du\,dv\) |
| 4 | \(\displaystyle \int_S f\,d\vec S\) | Có | Vector | \(\displaystyle \iint_D f\,(\varepsilon\mathbf N)\,du\,dv\) |

Trong đó
\[
\mathbf N=\mathbf r_u\times\mathbf r_v,\qquad
dS=|\mathbf N|\,du\,dv,\qquad
d\vec S=\varepsilon\mathbf N\,du\,dv.
\]

Mẹo nhớ:

- **Có dấu chấm \(\cdot\)** → kết quả vô hướng (bài 3).
- **Không dấu chấm, nhân \(d\vec S\)** → vector (bài 4).
- **Nhân \(dS\) vô hướng** → không hướng; hàm vô hướng → vô hướng (bài 1); trường vector → vector (bài 2).

---

# 11. Tích phân đường và tích phân khối

## 11.1. Tích phân đường

Đường cong tham số hóa:
\[
\mathbf r(t)=(x(t),y(t),z(t)),\qquad a\le t\le b.
\]
Ở đây \(t\) là biến độc lập của đường cong. Nếu \(t\) là thời gian vật lý, càng tốt.

**Tích phân đường có hướng** của trường \(\mathbf F\):
\[
\int_C \mathbf F\cdot d\mathbf r
=
\int_a^b \mathbf F(\mathbf r(t))\cdot\mathbf r'(t)\,dt.
\]
Đây là pullback của 1-form \(\alpha=F_xdx+F_ydy+F_zdz\):
\[
\mathbf r^*\alpha
=
\mathbf F(\mathbf r(t))\cdot\mathbf r'(t)\,dt.
\]
Đổi chiều đường thì đổi dấu.

**Tích phân đường vô hướng**:
\[
\int_C f\,ds
=
\int_a^b f(\mathbf r(t))\,|\mathbf r'(t)|\,dt.
\]
Không hướng. \(ds=|\mathbf r'(t)|dt\) là độ dài vi phân.

## 11.2. Tích phân khối

Khối \(V\) tham số hóa:
\[
\mathbf r(u,v,w)=(x(u,v,w),y(u,v,w),z(u,v,w)),\qquad (u,v,w)\in D.
\]
Đặt
\[
J=\det(\mathbf r_u,\mathbf r_v,\mathbf r_w)
=
\mathbf r_u\cdot(\mathbf r_v\times\mathbf r_w).
\]
Đây là định thức Jacobian 3x3.

**Tích phân khối vô hướng**:
\[
\boxed{
\iiint_V f\,dV
=
\iiint_D f(\mathbf r(u,v,w))\,|J|\,du\,dv\,dw
}
\]
Vì \(dV=|J|\,du\,dv\,dw\). Đây là pullback của 3-form \(f\,dx\wedge dy\wedge dz\), rồi lấy trị tuyệt đối cho mật độ vô hướng.

**Tích phân khối vector**:
\[
\iiint_V \mathbf F\,dV
=
\iiint_D \mathbf F(\mathbf r)\,|J|\,du\,dv\,dw
\]
từng thành phần.

Ví dụ tọa độ cầu:
\[
x=r\sin\theta\cos\phi,\quad
y=r\sin\theta\sin\phi,\quad
z=r\cos\theta.
\]
Khi đó
\[
J=r^2\sin\theta,
\]
nên
\[
dV=r^2\sin\theta\,dr\,d\theta\,d\phi.
\]
Thể tích cầu bán kính \(R\):
\[
\int_0^{2\pi}\int_0^\pi\int_0^R r^2\sin\theta\,dr\,d\theta\,d\phi
=
\frac{4\pi R^3}{3}.
\]

Tọa độ trụ:
\[
x=r\cos\theta,\quad y=r\sin\theta,\quad z=z,
\]
thì
\[
dV=r\,dr\,d\theta\,dz.
\]

---

# 12. Định lý Stokes tổng quát: vì sao form là ngôn ngữ tự nhiên

Công thức duy nhất:
\[
\boxed{
\int_M d\omega=\int_{\partial M}\omega
}
\]
với \(M\) là miền \(k\) chiều, \(\partial M\) là biên \((k-1)\) chiều, \(\omega\) là \((k-1)\)-form.

Trong \(\mathbb R^3\):

1. \(M\) là đoạn thẳng, \(\omega=f\) (0-form):
   \[
   \int_a^b df=f(b)-f(a).
   \]
   Đây là Newton–Leibniz.

2. \(M\) là mặt \(S\), \(\omega=\alpha=\mathbf F\cdot d\mathbf r\) (1-form):
   \[
   \int_S d\alpha=\oint_{\partial S}\alpha.
   \]
   Đây là Stokes:
   \[
   \iint_S(\operatorname{curl}\mathbf F)\cdot d\vec S
   =
   \oint_{\partial S}\mathbf F\cdot d\mathbf r.
   \]

3. \(M\) là khối \(V\), \(\omega=\omega_{\mathbf F}\) (2-form):
   \[
   \int_V d\omega_{\mathbf F}=\oint_{\partial V}\omega_{\mathbf F}.
   \]
   Đây là Gauss:
   \[
   \iiint_V\operatorname{div}\mathbf F\,dV
   =
   \oint_{\partial V}\mathbf F\cdot d\vec S.
   \]

Trong ngôn ngữ form:
\[
d\omega_{\mathbf F}
=
(\partial_xF_x+\partial_yF_y+\partial_zF_z)\,
dx\wedge dy\wedge dz.
\]
Còn với \(\alpha=\mathbf F\cdot d\mathbf r\):
\[
d\alpha
=
(\partial_yF_z-\partial_zF_y)\,dy\wedge dz
+
(\partial_zF_x-\partial_xF_z)\,dz\wedge dx
+
(\partial_xF_y-\partial_yF_x)\,dx\wedge dy,
\]
tức \(d\alpha=\star(\operatorname{curl}\mathbf F)\).

Đây là lý do:
- **grad** = \(d\) trên 0-form;
- **curl** = \(\star d\) trên 1-form;
- **div** = \(\star d\star\) trên 1-form, hoặc \(d\) trên 2-form.

Và \(d^2=0\) cho các đồng nhất thức:
\[
\operatorname{curl}(\operatorname{grad}f)=0,\qquad
\operatorname{div}(\operatorname{curl}\mathbf F)=0.
\]

Đây là “bí mật” của giải tích vector. Bạn không cần học thuộc; chỉ cần biết bảng dịch.

---

# 13. Ví dụ tính toán đầy đủ: mặt cầu

Cho mặt cầu bán kính \(R\):
\[
S:\ x^2+y^2+z^2=R^2.
\]
Tham số hóa:
\[
\mathbf r(\theta,\phi)
=
R(\sin\theta\cos\phi,\;
\sin\theta\sin\phi,\;
\cos\theta),
\]
với \(0\le\theta\le\pi\), \(0\le\phi\le 2\pi\).

Tính:
\[
\mathbf r_\theta
=
R(\cos\theta\cos\phi,\cos\theta\sin\phi,-\sin\theta),
\]
\[
\mathbf r_\phi
=
R(-\sin\theta\sin\phi,\sin\theta\cos\phi,0).
\]
Tích có hướng:
\[
\mathbf N=\mathbf r_\theta\times\mathbf r_\phi
=
R^2\sin\theta\,
(\sin\theta\cos\phi,\sin\theta\sin\phi,\cos\theta).
\]
Độ lớn:
\[
|\mathbf N|=R^2\sin\theta.
\]
Hướng: \(\mathbf N\) hướng ra ngoài (kiểm tra tại \(\theta=\pi/2,\phi=0\): \(\mathbf N=(R^2,0,0)\), cùng hướng với điểm \((R,0,0)\)).

Do đó:
\[
dS=R^2\sin\theta\,d\theta\,d\phi,
\]
\[
d\vec S=\mathbf N\,d\theta\,d\phi
=
R^2\sin\theta\,
(\sin\theta\cos\phi,\sin\theta\sin\phi,\cos\theta)\,
d\theta\,d\phi.
\]

## Bài 1: Diện tích mặt cầu
\[
\int_S 1\,dS
=
\int_0^{2\pi}\int_0^\pi R^2\sin\theta\,d\theta\,d\phi
=
4\pi R^2.
\]

## Bài 3: Thông lượng của \(\mathbf F(\mathbf r)=\mathbf r\)
Trên mặt cầu, \(\mathbf F=R\mathbf n\). Do đó
\[
\mathbf F\cdot\mathbf N
=
R\cdot R^2\sin\theta
=
R^3\sin\theta.
\]
Tích phân:
\[
\int_S\mathbf F\cdot d\vec S
=
\int_0^{2\pi}\int_0^\pi R^3\sin\theta\,d\theta\,d\phi
=
4\pi R^3.
\]
Kiểm tra Gauss: \(\operatorname{div}\mathbf F=3\), thể tích \(4\pi R^3/3\), nên thông lượng \(=3\cdot 4\pi R^3/3=4\pi R^3\). Đúng.

## Bài 4: \(\int_S z\,d\vec S\)
Ta có
\[
\int_S z\,d\vec S
=
\int_S z\,\mathbf N\,d\theta\,d\phi.
\]
Do đối xứng, thành phần \(x,y\) bằng \(0\). Thành phần \(z\):
\[
\int_0^{2\pi}\int_0^\pi
(R\cos\theta)\,
(R^2\sin\theta\cos\theta)\,
d\theta\,d\phi
=
R^3\cdot 2\pi\cdot \int_0^\pi \cos^2\theta\sin\theta\,d\theta.
\]
Tích phân \(\int_0^\pi \cos^2\theta\sin\theta\,d\theta=2/3\). Vậy
\[
\int_S z\,d\vec S
=
(0,0,\frac{4\pi R^3}{3})
=
V\,\mathbf e_z.
\]
Kiểm tra định lý gradient: với \(f=z\), \(\operatorname{grad}f=\mathbf e_z\),
\[
\oint_S f\,d\vec S
=
\iiint_V \operatorname{grad}f\,dV
=
V\mathbf e_z.
\]
Đúng.

## Bài 2: \(\int_S \mathbf F\,dS\) với \(\mathbf F=\mathbf r\)
\[
\int_S \mathbf r\,dS
=
\int_S R\mathbf n\,dS
=
R\int_S \mathbf n\,dS.
\]
Do đối xứng, \(\int_S \mathbf n\,dS=0\). Vậy kết quả \(0\). Nếu \(\mathbf F\) hằng, kết quả là \(\mathbf F\cdot 4\pi R^2\).

---

# 14. Quy trình tổng quát để giải mọi tích phân

## Bước 1: Phân loại

Xác định:
- Vô hướng hay vector?
- Có hướng hay không hướng?
- Dùng \(dS\) vô hướng hay \(d\vec S\) có hướng?
- Là 1-form, 2-form, 3-form, hay mật độ?

## Bước 2: Tham số hóa

- Đường: \(\mathbf r(t)\), \(t\in[a,b]\).
- Mặt: \(\mathbf r(u,v)\), \((u,v)\in D\).
- Khối: \(\mathbf r(u,v,w)\), \((u,v,w)\in D\).
- Mặt kín: chia mảnh; hoặc dùng tọa độ cầu/trụ; hoặc dùng Gauss nếu có.

## Bước 3: Tính Jacobian

- Đường: \(\mathbf r'(t)\), \(ds=|\mathbf r'|dt\).
- Mặt: \(\mathbf N=\mathbf r_u\times\mathbf r_v\), \(dS=|\mathbf N|du\,dv\), \(d\vec S=\varepsilon\mathbf N du\,dv\).
- Khối: \(J=\det(\mathbf r_u,\mathbf r_v,\mathbf r_w)\), \(dV=|J|du\,dv\,dw\).

## Bước 4: Pullback hoặc nhân mật độ

- Nếu là form có hướng: thay \(dx,dy,dz\), nhân wedge, rút gọn.
- Nếu là mật độ vô hướng: nhân với \(|J|\).
- Nếu vector-valued: làm từng thành phần.

## Bước 5: Tích phân thường

Đưa về tích phân 1, 2, 3 lớp trên miền phẳng \(D\). Tính.

## Bước 6: Kiểm tra dấu và hướng

- Mặt kín: pháp tuyến ra ngoài.
- Mặt mở: theo đề.
- Nếu có thể, kiểm tra bằng Gauss/Stokes hoặc đối xứng.
- Nếu sai dấu, kiểm tra orientation, đừng hoảng.

---

# 15. Cách viết theo quy ước của bạn

Khi viết bài giải tự luận, mở đầu bằng định nghĩa rõ ràng. Ví dụ:

> “Gọi \(\mathbf r(u,v)\) là ánh xạ tham số hóa mặt \(S\), trong đó \(u,v\) là hai biến độc lập nội tại của mặt. Tại thời điểm \(t\) cố định, trường \(\mathbf E=\mathbf E(x,y,z,t)\) là hàm của ba biến không gian \(x,y,z\).”

Chú ý:
- \(t\) là biến độc lập vật lý.
- \(u,v\) là biến độc lập của ánh xạ tham số hóa mặt, không phải tham số vật lý theo nghĩa xấu. Mọi mặt 2D đều cần 2 biến nội tại; không có cách nào khác.
- Khi viết đạo hàm, dùng Leibniz: \(dx=x_u du+x_v dv\), \(\mathbf r_u=\partial\mathbf r/\partial u\), v.v.
- Khi viết tích phân mặt, ghi rõ \(dS\) vô hướng hay \(d\vec S\) vector.
- Khi viết 2-form, có thể bỏ \(\wedge\) theo thói quen sách cũ, nhưng phải biết đó là wedge. Ví dụ \(P\,dy\,dz\) thực chất là \(P\,dy\wedge dz\). Đổi thứ tự thì đổi dấu.

---

# 16. Về Non-standard Analysis và chữ \(dx\)

Bạn thích NSA. Mình nói ngắn:

- Trong NSA, \(dx\) có thể là số vô cùng nhỏ dương; giữa \(x\) và \(x+dx\) không có số thực nào. Trực giác của bạn đúng với hyperreal.
- Nhưng trong ngôn ngữ form, \(dx\) không phải số vô cùng nhỏ; nó là **vi phân của hàm tọa độ**, tức 1-form \(dx\). Khi pullback, \(dx=x_u du+x_v dv\).
- Hai cách nhìn có thể cùng tồn tại, nhưng đừng trộn khi tính toán. Form là đại số tuyến tính phản xứng; nó không cần “số vô cùng nhỏ”. Pullback là phép thay thế + wedge.
- Trực giác “tích phân giống pixel” của bạn ổn: tích phân là cộng các mảnh nhỏ. Nhưng mảnh nhỏ trong form được đo bằng wedge, và wedge tự sinh Jacobian.

Tóm lại: NSA giúp trực giác về vi phân; form giúp tính toán và tổng quát hóa. Đừng để một cái làm rối cái kia.

---

# 17. Tóm tắt một trang

- 2-form \(\omega=P\,dy\wedge dz+Q\,dz\wedge dx+R\,dx\wedge dy\) là **máy đo thông lượng** của \(\mathbf F=(P,Q,R)\).
- Nó không phải vector. Nó nhận 2 vector, trả về số:
  \[
  \omega(\mathbf a,\mathbf b)=\mathbf F\cdot(\mathbf a\times\mathbf b).
  \]
- \(dy\wedge dz(\mathbf r_u,\mathbf r_v)=N_x\) là **số**, thành phần \(x\) của \(\mathbf N=\mathbf r_u\times\mathbf r_v\). Vector là \(\mathbf N\), in đậm.
- Hodge star \(\star\) là phép dịch 2-form ↔ vector trong \(\mathbb R^3\). Nó phụ thuộc metric và hướng.
- Pullback \(\mathbf r^*\omega\) là kéo máy đo về miền tham số:
  \[
  \mathbf r^*\omega=\omega(\mathbf r_u,\mathbf r_v)\,du\wedge dv.
  \]
- Với \(\omega_{\mathbf F}\), pullback cho
  \[
  \mathbf F\cdot\mathbf N\,du\wedge dv.
  \]
  Tích phân cho thông lượng.
- \(dS=|\mathbf N|du\,dv\) là mật độ diện tích vô hướng; cần metric, không phải form thuần túy.
- \(d\vec S=\varepsilon\mathbf N du\,dv\) là vector diện tích có hướng.
- Bốn bài toán:
  \[
  \int f\,dS=\iint f|\mathbf N|du\,dv,
  \]
  \[
  \int \mathbf F\,dS=\iint \mathbf F|\mathbf N|du\,dv,
  \]
  \[
  \int \mathbf E\cdot d\vec S=\iint \mathbf E\cdot(\varepsilon\mathbf N)du\,dv,
  \]
  \[
  \int f\,d\vec S=\iint f(\varepsilon\mathbf N)du\,dv.
  \]
- Tích phân đường: 1-form \(\mathbf F\cdot d\mathbf r\); mật độ \(f\,ds\).
- Tích phân khối: 3-form \(f\,dx\wedge dy\wedge dz\); mật độ \(f\,dV\) với \(dV=|J|du\,dv\,dw\).
- Stokes tổng quát:
  \[
  \int_M d\omega=\int_{\partial M}\omega.
  \]
  Nó cho Newton–Leibniz, Stokes curl, Gauss div.
- Quy trình: phân loại → tham số hóa → tính Jacobian → pullback hoặc nhân mật độ → tích phân thường → kiểm tra dấu.

---

Bạn cứ nói chỗ nào còn cấn; mình sẽ khoanh đúng chỗ đó và làm chậm lại.
