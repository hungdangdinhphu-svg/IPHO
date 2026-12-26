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


---

https://chat.deepseek.com/share/1u1ey6ixwlg2b1egau

---

Dưới đây là bài giảng chi tiết, đầy đủ, tuân thủ tuyệt đối quy ước của bạn: **chỉ dùng biến độc lập (input gốc) và hàm số phụ thuộc; không dùng tham số mơ hồ; chỉ dùng ký hiệu Leibniz; phân biệt rạch ròi hàm đa biến, hàm hợp, và dùng nền tảng Non-standard Analysis (NSA / Hyperreal \(\mathbb{R}^*\)) để giải quyết tận gốc những cái bẫy ký hiệu của Giải tích cổ điển.**

---

# Mở đầu (Định nghĩa chuẩn mực theo quy ước tự luận)

Gọi \(t\) là biến độc lập (biến đầu vào gốc) mô tả thời gian trong Vật lý. Khi xét trường vật lý trong không gian – thời gian, các biến độc lập gốc là \((x,y,z,t)\), trong đó \(x,y,z\) là các tọa độ độc lập không gian tại thời điểm \(t\).

Gọi \(\mathbf{r}(u,v)\) là hàm vectơ vị trí (ánh xạ tham số hóa bề mặt \(S\)), trong đó \(u,v\) là các **biến độc lập** của ánh xạ bề mặt (không gọi là "tham số" để tránh nhầm lẫn với hằng số). Khi đó:
\[
x(u,v), \quad y(u,v), \quad z(u,v)
\]
là các **hàm tọa độ phụ thuộc** vào hai biến độc lập \(u,v\).

Nếu bề mặt chuyển động theo thời gian, ta viết \(\mathbf{r}(u,v,t)\) với \(x(u,v,t), y(u,v,t), z(u,v,t)\) là các hàm phụ thuộc vào ba biến độc lập \(u,v,t\).

Gọi \(f(x,y,z,t)\) là hàm vô hướng (trường vô hướng) và \(\mathbf{F}(x,y,z,t)\) là hàm vectơ (trường vectơ), nhận các biến độc lập gốc \(x,y,z,t\). Khi hạn chế lên bề mặt \(S\), ta thu được **hàm hợp**:
\[
f_S(u,v,t) = f(x(u,v,t), y(u,v,t), z(u,v,t), t)
\]
\[
\mathbf{F}_S(u,v,t) = \mathbf{F}(x(u,v,t), y(u,v,t), z(u,v,t), t)
\]
Ở đây \(f_S, \mathbf{F}_S\) là các hàm phụ thuộc vào \(u,v,t\). Theo quy tắc chuỗi đa biến, đạo hàm của hàm hợp này theo \(u\) hay \(v\) phải dùng đạo hàm riêng \(\frac{\partial}{\partial u}, \frac{\partial}{\partial v}\).

---

# Phần 0: Nền tảng NSA (Hyperreal \(\mathbb{R}^*\)) và ý nghĩa của \(dS, d\vec{S}\)

Trước khi chứng minh 4 bài, ta giải quyết vấn đề gốc rễ mà bạn đã nêu:

1. **Tại sao điểm \((x_0,y_0,z_0)\) không hề "trống rỗng" và không mâu thuẫn với divergence?**
   Trong \(\mathbb{R}\) chuẩn (Standard Analysis), một điểm là thuần túy không có kích thước. Nếu lấy lân cận \((x_0 - dx, x_0 + dx)\), người ta bị bẫy bởi chữ "vô cùng nhỏ".
   Trong \(\mathbb{R}^*\) (NSA), tồn tại các số **vô cùng bé dương** \(dx, dy, dz, du, dv > 0\) sao cho:
   \[
   0 < dx < r \quad \forall r \in \mathbb{R}, r>0.
   \]
   Mọi điểm chuẩn \((x_0,y_0,z_0)\) có một **monad** (lân cận vô cùng bé) gồm các điểm hyperreal \((x_0 + \alpha dx, y_0 + \beta dy, z_0 + \gamma dz)\). Trường vectơ \(\mathbf{E}(x,y,z,t)\) được xác định tại **mọi điểm hyperreal** này. Do đó không có chuyện "điểm không có vectơ".

2. **Ý nghĩa hình học của \(dx\) trong NSA (giải đáp chỗ "dị hợm"):**
   Giữa \(x_0\) và \(x_0 + dx\) không có số thực chuẩn nào, nhưng có vô số số hyperreal như \(x_0 + \frac{dx}{2}, x_0 + \frac{dx}{100}\). Vì thế \(dx\) không phải là "khoảng cách ngắn nhất", mà là **đơn vị pixel vô cùng bé** ở thang vi mô. Bề mặt trơn \(S\) được lát kín bởi vô hạn (hyperfinite) các "pixel" hình bình hành vô cùng bé.

3. **Hai loại vi phân diện tích:**
   - **\(dS\) (vô hướng):** Diện tích của pixel bề mặt, luôn dương: \(dS > 0\).
   - **\(d\vec{S}\) (vectơ có hướng):** \(d\vec{S} = \mathbf{n} \, dS\), trong đó \(\mathbf{n}\) là hàm vectơ pháp tuyến đơn vị, phụ thuộc vào lựa chọn hướng của mặt \(S\) (ký hiệu dấu định hướng \(\varepsilon \in \{+1,-1\}\)).

4. **Vi phân bề mặt từ hàm \(\mathbf{r}(u,v)\):**
   Với các gia số vô cùng bé \(du, dv > 0\), ta có vi phân vectơ vị trí:
   \[
   d\mathbf{r}(u,v) = \frac{\partial \mathbf{r}(u,v)}{\partial u} du + \frac{\partial \mathbf{r}(u,v)}{\partial v} dv.
   \]
   Hai cạnh của pixel bề mặt là:
   \[
   \mathbf{a} = \frac{\partial \mathbf{r}(u,v)}{\partial u} du, \qquad \mathbf{b} = \frac{\partial \mathbf{r}(u,v)}{\partial v} dv.
   \]
   Tích có hướng (diện tích có hướng của pixel):
   \[
   \mathbf{a} \times \mathbf{b} = \left( \frac{\partial \mathbf{r}(u,v)}{\partial u} \times \frac{\partial \mathbf{r}(u,v)}{\partial v} \right) du \, dv.
   \]
   Độ lớn (diện tích vô hướng pixel):
   \[
   dS(u,v) = \left| \frac{\partial \mathbf{r}(u,v)}{\partial u} \times \frac{\partial \mathbf{r}(u,v)}{\partial v} \right| du \, dv > 0.
   \]
   Vectơ pháp tuyến có hướng:
   \[
   d\vec{S}(u,v) = \varepsilon \left( \frac{\partial \mathbf{r}(u,v)}{\partial u} \times \frac{\partial \mathbf{r}(u,v)}{\partial v} \right) du \, dv = \mathbf{n}(u,v) \, dS(u,v),
   \]
   với \(\varepsilon = \pm 1\) là dấu định hướng đã chọn, và \(\mathbf{n}(u,v)\) là hàm pháp tuyến đơn vị.

---

# Bài 1: Hàm vô hướng \(f\), diện tích vô hướng \(dS\)

\[
\int_S f \, dS
\]

### 1. Bản chất và cách hiểu
- \(f(x,y,z,t)\) là hàm vô hướng (trả về một số tại mỗi điểm).
- \(dS\) là vi phân diện tích vô hướng (luôn dương).
- Tích \(f \, dS\) là một số vô hướng vô cùng bé. Tổng hyperfinite các số này cho ra một **số vô hướng**.
- Vì \(dS\) không chứa pháp tuyến \(\mathbf{n}\), việc lật hướng mặt \(S\) (\(\mathbf{n} \to -\mathbf{n}\)) không làm thay đổi \(dS\). Do đó kết quả **không phụ thuộc hướng**. Đây là **tích phân mặt loại 1**.

### 2. Chứng minh công thức
Chia miền biến độc lập \(D \subset \mathbb{R}^2\) của \((u,v)\) thành các hình chữ nhật vô cùng bé \(du \times dv\). Ứng với mỗi ô là một pixel bề mặt có diện tích:
\[
dS(u,v) = \left| \frac{\partial \mathbf{r}(u,v)}{\partial u} \times \frac{\partial \mathbf{r}(u,v)}{\partial v} \right| du \, dv.
\]
Tại pixel đó, giá trị hàm vô hướng là hàm hợp:
\[
f(\mathbf{r}(u,v), t) = f(x(u,v), y(u,v), z(u,v), t).
\]
Tổng hyperfinite (định nghĩa tích phân trong NSA):
\[
\sum_D f(\mathbf{r}(u,v), t) \, dS(u,v) = \sum_D f(\mathbf{r}(u,v), t) \left| \frac{\partial \mathbf{r}(u,v)}{\partial u} \times \frac{\partial \mathbf{r}(u,v)}{\partial v} \right| du \, dv.
\]
Lấy phần chuẩn (standard part), thu được tích phân 2 lớp trên miền \(D\):
\[
\boxed{\int_S f \, dS = \iint_D f(\mathbf{r}(u,v), t) \left| \frac{\partial \mathbf{r}(u,v)}{\partial u} \times \frac{\partial \mathbf{r}(u,v)}{\partial v} \right| du \, dv.}
\]
Nếu bề mặt tĩnh (không phụ thuộc \(t\)), bỏ \(t\) trong ký hiệu hàm.

---

# Bài 2: Trường vectơ \(\mathbf{F}\), nhân với \(dS\) vô hướng

\[
\int_S \mathbf{F} \, dS
\]

### 1. Bản chất và cách hiểu
- \(\mathbf{F}(x,y,z,t) = \left( F_x(x,y,z,t), F_y(x,y,z,t), F_z(x,y,z,t) \right)\) là hàm vectơ.
- Nhân một vectơ với một số vô hướng dương \(dS\) cho một vectơ vô cùng bé cùng phương \(\mathbf{F}\), độ lớn gấp \(dS\) lần.
- Kết quả là một **vectơ** (tổng các vectơ vô cùng bé). Vì \(dS\) vô hướng, không dùng \(\mathbf{n}\), nên kết quả **không phụ thuộc hướng mặt**.
- **Cảnh báo:** Đây **không phải thông lượng** (flux). Thông lượng phải là tích vô hướng \(\mathbf{F} \cdot d\vec{S}\) (Bài 3). Bài 2 đôi khi gọi là tích phân "mật độ vectơ trên diện tích vô hướng", xuất hiện trong cơ học khi tính mômen diện tích, trọng tâm mặt, hoặc lực phân bố không qua pháp tuyến.

### 2. Chứng minh công thức
Tích phân vectơ được định nghĩa theo từng thành phần (linearity). Trong NSA, tổng hyperfinite:
\[
\sum_D \mathbf{F}(\mathbf{r}(u,v), t) \, dS(u,v) = \left( \sum_D F_x \, dS, \; \sum_D F_y \, dS, \; \sum_D F_z \, dS \right).
\]
Thay \(dS(u,v)\):
\[
\sum_D \mathbf{F}(\mathbf{r}(u,v), t) \left| \frac{\partial \mathbf{r}(u,v)}{\partial u} \times \frac{\partial \mathbf{r}(u,v)}{\partial v} \right| du \, dv.
\]
Lấy phần chuẩn:
\[
\boxed{\int_S \mathbf{F} \, dS = \iint_D \mathbf{F}(\mathbf{r}(u,v), t) \left| \frac{\partial \mathbf{r}(u,v)}{\partial u} \times \frac{\partial \mathbf{r}(u,v)}{\partial v} \right| du \, dv,}
\]
và viết theo thành phần:
\[
\int_S \mathbf{F} \, dS = \left( \int_S F_x \, dS, \; \int_S F_y \, dS, \; \int_S F_z \, dS \right).
\]
**Ứng dụng vật lý:** Khối tâm của một mặt \(S\) có hàm mật độ khối lượng mặt \(\sigma(x,y,z)\):
\[
\mathbf{r}_{CM} = \frac{\int_S \sigma(\mathbf{r}) \mathbf{r} \, dS}{\int_S \sigma(\mathbf{r}) \, dS},
\]
trong đó \(\sigma(\mathbf{r}) \mathbf{r}\) là tích hàm vô hướng với hàm vectơ vị trí, tích phân theo \(dS\) vô hướng (thuộc dạng Bài 2 hoặc Bài 1 tùy cách nhóm).

---

# Bài 3: Trường vectơ \(\mathbf{E}\), dùng \(d\vec{S}\) có hướng

\[
\int_S \mathbf{E} \cdot d\vec{S} = \int_S \mathbf{E} \cdot \mathbf{n} \, dS
\]

### 1. Bản chất và cách hiểu
- \(\mathbf{E}(x,y,z,t)\) là hàm vectơ (ví dụ điện trường).
- \(d\vec{S} = \mathbf{n} \, dS\) là vi phân diện tích có hướng.
- Tích vô hướng \(\mathbf{E} \cdot d\vec{S} = |\mathbf{E}| \cos\theta \, dS\) là **một số vô hướng vô cùng bé** (có thể âm hoặc dương tùy góc giữa \(\mathbf{E}\) và \(\mathbf{n}\)).
- Tổng lại cho **kết quả vô hướng**, nhưng **có hướng** theo nghĩa: nếu đổi hướng pháp tuyến \(\mathbf{n} \to -\mathbf{n}\) (tức \(\varepsilon \to -\varepsilon\)), kết quả đổi dấu. Đây là **thông lượng (flux)** của trường \(\mathbf{E}\) qua mặt \(S\).

### 2. Chứng minh công thức
Tại pixel \((u,v)\), diện tích có hướng là:
\[
d\vec{S}(u,v) = \varepsilon \left( \frac{\partial \mathbf{r}(u,v)}{\partial u} \times \frac{\partial \mathbf{r}(u,v)}{\partial v} \right) du \, dv.
\]
Tích vô hướng với trường \(\mathbf{E}\) tại điểm \(\mathbf{r}(u,v)\):
\[
\mathbf{E}(\mathbf{r}(u,v), t) \cdot d\vec{S}(u,v) = \mathbf{E}(\mathbf{r}(u,v), t) \cdot \left[ \varepsilon \left( \frac{\partial \mathbf{r}(u,v)}{\partial u} \times \frac{\partial \mathbf{r}(u,v)}{\partial v} \right) \right] du \, dv.
\]
Tổng hyperfinite và lấy phần chuẩn:
\[
\boxed{\int_S \mathbf{E} \cdot d\vec{S} = \iint_D \mathbf{E}(\mathbf{r}(u,v), t) \cdot \left( \varepsilon \frac{\partial \mathbf{r}(u,v)}{\partial u} \times \frac{\partial \mathbf{r}(u,v)}{\partial v} \right) du \, dv.}
\]
Mặt khác, vì \(d\vec{S} = \mathbf{n} \, dS\) với \(\mathbf{n}\) là hàm pháp tuyến đơn vị, ta cũng có:
\[
\int_S \mathbf{E} \cdot d\vec{S} = \int_S \mathbf{E} \cdot \mathbf{n} \, dS = \iint_D \mathbf{E}(\mathbf{r}(u,v), t) \cdot \mathbf{n}(u,v) \left| \frac{\partial \mathbf{r}(u,v)}{\partial u} \times \frac{\partial \mathbf{r}(u,v)}{\partial v} \right| du \, dv.
\]

### 3. Ngôn ngữ dạng vi phân (2-form) — tránh bẫy ký hiệu Giải tích
Trong hình học vi phân, tại mỗi điểm, ta có các dạng 1-form cơ sở \(dx, dy, dz\). Ở đây \(dx, dy, dz\) **không phải** là biến độc lập, mà là các hàm tuyến tính trên vectơ tiếp tuyến vô cùng bé (đo hình chiếu của chuyển động lên các trục).

Dạng 2-form thông lượng của \(\mathbf{E}\):
\[
\omega_{\mathbf{E}} = E_x(x,y,z,t) \, dy \wedge dz + E_y(x,y,z,t) \, dz \wedge dx + E_z(x,y,z,t) \, dx \wedge dy.
\]
Tích phân của 2-form trên mặt có hướng \(S\) chính là thông lượng:
\[
\boxed{\int_S \omega_{\mathbf{E}} = \int_S \mathbf{E} \cdot d\vec{S}.}
\]
**Chứng minh tương đương:** Trên pixel bề mặt, hai vectơ tiếp tuyến vô cùng bé là \(d\mathbf{r}_u = \frac{\partial \mathbf{r}}{\partial u}du\) và \(d\mathbf{r}_v = \frac{\partial \mathbf{r}}{\partial v}dv\). Khi ngoại diện (exterior product) \(dy \wedge dz\) tác động lên cặp \((d\mathbf{r}_u, d\mathbf{r}_v)\), nó cho \(dy_u dz_v - dy_v dz_u\), chính là thành phần \(x\) của tích có hướng \(\left(\frac{\partial \mathbf{r}}{\partial u} \times \frac{\partial \mathbf{r}}{\partial v}\right)_x du\,dv\). Nhân với \(E_x\) và cộng ba thành phần chính là \(\mathbf{E} \cdot (\dots)\).

### 4. Mặt kín và Định lý Gauss (Divergence Theorem)
Với mặt kín \(\partial V\) bao quanh thể tích \(V\), ta chọn pháp tuyến \(\mathbf{n}\) hướng ra ngoài (\(\varepsilon\) tương ứng). Khi đó:
\[
\oint_{\partial V} \mathbf{E} \cdot d\vec{S} = \iiint_V \operatorname{div} \mathbf{E} \, dV,
\]
trong đó (viết chuẩn Leibniz, không viết tắt \(\partial_x\)):
\[
\operatorname{div} \mathbf{E}(x,y,z,t) = \frac{\partial E_x(x,y,z,t)}{\partial x} + \frac{\partial E_y(x,y,z,t)}{\partial y} + \frac{\partial E_z(x,y,z,t)}{\partial z}.
\]
**Trong ngôn ngữ dạng vi phân:**
\[
d\omega_{\mathbf{E}} = \left( \frac{\partial E_x}{\partial x} + \frac{\partial E_y}{\partial y} + \frac{\partial E_z}{\partial z} \right) dx \wedge dy \wedge dz,
\]
và định lý Stokes tổng quát cho đa tạp có biên:
\[
\int_{\partial V} \omega_{\mathbf{E}} = \int_V d\omega_{\mathbf{E}}.
\]

### 5. Chứng minh định lý Gauss bằng NSA (và giải quyết bẫy divergence vs derivative)
Xét một hộp lập phương vô cùng bé tại điểm \((x_0,y_0,z_0)\) với các cạnh \(dx, dy, dz > 0\):
\[
V_{\text{hộp}} = dx \, dy \, dz.
\]
Thông lượng ra khỏi hộp gồm 6 mặt:
- Hai mặt vuông góc trục \(x\): tại \(x_0 + dx\) và \(x_0\).
  Thông lượng qua mặt phải: \(+ E_x(x_0+dx, y_0, z_0, t) \, dy \, dz\).
  Thông lượng qua mặt trái: \(- E_x(x_0, y_0, z_0, t) \, dy \, dz\).
  Hiệu: \(\left[ E_x(x_0+dx, y_0, z_0, t) - E_x(x_0, y_0, z_0, t) \right] dy \, dz = \frac{\partial E_x}{\partial x} dx \, dy \, dz + o(dx)dy\,dz\).
  Trong \(\mathbb{R}^*\), nếu \(dx\) là vô cùng bé, phần dư \(o(dx)\) có thể bỏ qua khi lấy phần chuẩn (hoặc dùng đạo hàm hyperreal: \(\frac{E_x(x_0+dx)-E_x(x_0)}{dx} \approx \frac{\partial E_x}{\partial x}\)).
- Tương tự cho hai mặt \(y\) và \(z\).

Tổng thông lượng hộp:
\[
\oint_{\text{hộp}} \mathbf{E} \cdot d\vec{S} = \left( \frac{\partial E_x}{\partial x} + \frac{\partial E_y}{\partial y} + \frac{\partial E_z}{\partial z} \right) dx \, dy \, dz.
\]
Chia cho thể tích hộp \(dx\,dy\,dz\), ta được chính xác biểu thức divergence tại \((x_0,y_0,z_0)\). Cộng hyperfinite trên toàn \(V\), các phần mặt trong triệt tiêu nhau từng đôi (do pháp tuyến ngược dấu), chỉ còn mặt ngoài \(\partial V\). Lấy phần chuẩn thu được định lý Gauss. **Điều này chứng tỏ divergence không mâu thuẫn với đạo hàm: nó là giới hạn (phần chuẩn) của tỷ số thông lượng hộp vô cùng bé trên thể tích hộp.**

---

# Bài 4: Hàm vô hướng \(f\), dùng \(d\vec{S}\) có hướng

\[
\int_S f \, d\vec{S} = \int_S f \mathbf{n} \, dS
\]

### 1. Bản chất và cách hiểu
- \(f(x,y,z,t)\) là hàm vô hướng.
- \(d\vec{S} = \mathbf{n} \, dS\) là vectơ vi phân diện tích có hướng.
- Nhân số vô hướng \(f\) với vectơ \(d\vec{S}\) cho một **vectơ vô cùng bé** \(f \mathbf{n} \, dS\).
- Tổng lại là một **vectơ**, và **có hướng** (đổi dấu nếu đổi \(\varepsilon \to -\varepsilon\)).
- Đây là **dạng 2-form nhận giá trị vectơ (vector-valued 2-form)**: bản chất mỗi thành phần là một 2-form vô hướng như Bài 3, sau đó ghép bộ ba thành vectơ.

### 2. Chứng minh công thức
Tại pixel \((u,v)\):
\[
d\vec{S}(u,v) = \varepsilon \left( \frac{\partial \mathbf{r}(u,v)}{\partial u} \times \frac{\partial \mathbf{r}(u,v)}{\partial v} \right) du \, dv.
\]
Nhân với hàm vô hướng \(f(\mathbf{r}(u,v),t)\):
\[
f(\mathbf{r}(u,v),t) \, d\vec{S}(u,v) = f(\mathbf{r}(u,v),t) \, \varepsilon \left( \frac{\partial \mathbf{r}(u,v)}{\partial u} \times \frac{\partial \mathbf{r}(u,v)}{\partial v} \right) du \, dv.
\]
Tổng hyperfinite và lấy phần chuẩn:
\[
\boxed{\int_S f \, d\vec{S} = \iint_D f(\mathbf{r}(u,v),t) \, \varepsilon \left( \frac{\partial \mathbf{r}(u,v)}{\partial u} \times \frac{\partial \mathbf{r}(u,v)}{\partial v} \right) du \, dv.}
\]
Viết theo thành phần 2-form:
\[
\boxed{\int_S f \, d\vec{S} = \left( \int_S f \, dy \wedge dz, \; \int_S f \, dz \wedge dx, \; \int_S f \, dx \wedge dy \right).}
\]
Chứng minh: Chiếu lên trục \(x\), vectơ \(d\vec{S}\) có thành phần \(x\) là \(\varepsilon \left(\frac{\partial \mathbf{r}}{\partial u} \times \frac{\partial \mathbf{r}}{\partial v}\right)_x du\,dv = dy \wedge dz\), hoàn toàn tương tự Bài 3 nhưng thay \(\mathbf{E}\) bằng \((f,0,0)\) cho từng thành phần.

### 3. Ứng dụng vật lý: Lực áp suất thủy tĩnh / khí động học
Gọi \(p(x,y,z,t)\) là hàm áp suất (vô hướng) của chất lưu tại điểm \((x,y,z)\) thời điểm \(t\). Áp suất luôn tác dụng lực **vuông góc hướng vào trong** bề mặt vật thể. Nếu \(d\vec{S}\) được chọn hướng ra ngoài (pháp tuyến ngoài \(\mathbf{n}\)), thì lực áp suất vô cùng bé tác dụng lên pixel là:
\[
d\mathbf{F}_{\text{áp suất}} = - p \, d\vec{S} = - p \mathbf{n} \, dS.
\]
Tổng lực áp suất lên toàn mặt kín \(S = \partial V\):
\[
\boxed{\mathbf{F}_{\text{áp suất}} = - \oint_{\partial V} p \, d\vec{S}.}
\]

### 4. Chứng minh các tính chất và định lý Archimedes

#### a) Nếu \(p = p_0\) hằng số trên mặt kín thì lực bằng \(\mathbf{0}\)
Ta có:
\[
\mathbf{F}_{\text{áp suất}} = - p_0 \oint_{\partial V} d\vec{S}.
\]
Xét thành phần \(x\): \(\oint_{\partial V} dy \wedge dz\). Áp dụng định lý Gauss cho trường vectơ hằng \(\mathbf{c} = (1,0,0)\):
\[
\oint_{\partial V} \mathbf{c} \cdot d\vec{S} = \iiint_V \operatorname{div} \mathbf{c} \, dV.
\]
Nhưng \(\operatorname{div} \mathbf{c} = \frac{\partial 1}{\partial x} + \frac{\partial 0}{\partial y} + \frac{\partial 0}{\partial z} = 0\). Do đó \(\oint_{\partial V} dy \wedge dz = 0\). Tương tự cho hai thành phần kia. Vậy \(\oint_{\partial V} d\vec{S} = \mathbf{0}\), suy ra \(\mathbf{F}_{\text{áp suất}} = \mathbf{0}\). Vật chìm trong chất lưu có áp suất đều bốn phía thì hợp lực bằng 0.

#### b) Nếu \(p\) biến thiên: Định lý Gradient cho lực đẩy Archimedes
Giả sử áp suất là hàm của độ sâu \(z\) (chọn trục \(z\) hướng xuống dưới), chất lỏng tĩnh có khối lượng riêng \(\rho\) hằng:
\[
p = p(z) = \rho g z + p_0.
\]
Đạo hàm của hàm \(p(z)\) theo biến độc lập \(z\):
\[
\frac{dp(z)}{dz} = \rho g.
\]
Ta chứng minh công thức tổng quát cho lực áp suất trên mặt kín \(\partial V\):
\[
-\oint_{\partial V} p \, d\vec{S} = - \iiint_V \nabla p \, dV.
\]
**Chứng minh:** Lấy một hàm vectơ hằng bất kỳ \(\mathbf{c} = (c_x, c_y, c_z)\). Xét trường vectơ \(\mathbf{G}(x,y,z,t) = p(x,y,z,t) \mathbf{c}\). Divergence của nó:
\[
\operatorname{div} \mathbf{G} = \frac{\partial (p c_x)}{\partial x} + \frac{\partial (p c_y)}{\partial y} + \frac{\partial (p c_z)}{\partial z} = c_x \frac{\partial p}{\partial x} + c_y \frac{\partial p}{\partial y} + c_z \frac{\partial p}{\partial z} = \mathbf{c} \cdot \nabla p.
\]
Áp dụng định lý Gauss:
\[
\oint_{\partial V} \mathbf{G} \cdot d\vec{S} = \iiint_V \operatorname{div} \mathbf{G} \, dV
\]
\[
\implies \mathbf{c} \cdot \oint_{\partial V} p \, d\vec{S} = \mathbf{c} \cdot \iiint_V \nabla p \, dV.
\]
Vì \(\mathbf{c}\) là vectơ hằng bất kỳ, ta rút ra đẳng thức vectơ:
\[
\oint_{\partial V} p \, d\vec{S} = \iiint_V \nabla p \, dV.
\]
Với \(p = \rho g z + p_0\), gradient (hàm vectơ của các biến độc lập \(x,y,z\)) là:
\[
\nabla p = \left( \frac{\partial p}{\partial x}, \frac{\partial p}{\partial y}, \frac{\partial p}{\partial z} \right) = (0, 0, \rho g).
\]
Do đó:
\[
\mathbf{F}_{\text{áp suất}} = - \oint_{\partial V} p \, d\vec{S} = - \iiint_V (0, 0, \rho g) \, dV = (0, 0, -\rho g V),
\]
hướng ngược chiều dương trục \(z\) (tức hướng lên trên), độ lớn \(\rho g V\) — chính là **lực đẩy Archimedes**. Nếu vật chiếm thể tích \(V\) trong chất lưu, đó là trọng lượng phần chất lưu bị chiếm chỗ.

---

# Tổng kết bảng phân biệt 4 loại tích phân

| Bài | Tích phân | Hàm nhân | Vi phân | Kiểu dữ liệu kết quả | Phụ thuộc hướng mặt? | Ý nghĩa / Dạng vi phân |
|---|---|---|---|---|---|---|
| 1 | \(\int_S f \, dS\) | Vô hướng \(f\) | Vô hướng \(dS>0\) | Vô hướng (số) | Không | Tích phân mặt loại 1 / mật độ vô hướng |
| 2 | \(\int_S \mathbf{F} \, dS\) | Vectơ \(\mathbf{F}\) | Vô hướng \(dS>0\) | Vectơ | Không | Mật độ vectơ trên diện tích vô hướng |
| 3 | \(\int_S \mathbf{E} \cdot d\vec{S}\) | Vectơ \(\mathbf{E}\) | Vectơ \(d\vec{S}\) | Vô hướng (số) | Có (đổi dấu) | Thông lượng / 2-form vô hướng \(\omega_{\mathbf{E}}\) |
| 4 | \(\int_S f \, d\vec{S}\) | Vô hướng \(f\) | Vectơ \(d\vec{S}\) | Vectơ | Có (đổi dấu) | 2-form nhận giá trị vectơ / lực áp suất |

---

# Giải mã triệt để mối liên hệ với NSA và quy tắc hàm số

1. **Không có "điểm trống" trong trường vectơ:** Trong \(\mathbb{R}^*\), mỗi điểm chuẩn có monad vô cùng bé. Các đạo hàm riêng \(\frac{\partial E_x(x,y,z,t)}{\partial x}\) thực chất là tỷ số sai phân hyperreal giữa hai điểm trong monad. Divergence là tổng các tỷ số đó, hoàn toàn nhất quán.
2. **\(dx, dy, dz\) trong dạng vi phân:** Khi viết \(dx \wedge dy\), \(dx\) là dạng 1-form đo hình chiếu của vectơ tiếp tuyến lên trục \(x\). Khi thay vectơ tiếp tuyến bằng \(d\mathbf{r}_u = \frac{\partial \mathbf{r}}{\partial u}du\), nó cho \(dx_u = \frac{\partial x(u,v)}{\partial u}du\), tuân thủ đúng ký hiệu Leibniz \(\frac{\partial x(u,v)}{\partial u}du\).
3. **Không dùng tham số:** \(u,v\) được gọi là biến độc lập của ánh xạ bề mặt; \(x(u,v), y(u,v), z(u,v)\) là hàm phụ thuộc. Khi đưa trường \(\mathbf{E}(x,y,z,t)\) lên mặt, ta dùng hàm hợp \(\mathbf{E}(x(u,v),y(u,v),z(u,v),t)\). Nếu cần đạo hàm theo \(t\) khi bề mặt chuyển động, ta dùng quy tắc chuỗi đa biến:
\[
\frac{d}{dt}\left[ f(x(u,v,t), y(u,v,t), z(u,v,t), t) \right] = \frac{\partial f}{\partial x}\frac{\partial x(u,v,t)}{\partial t} + \frac{\partial f}{\partial y}\frac{\partial y(u,v,t)}{\partial t} + \frac{\partial f}{\partial z}\frac{\partial z(u,v,t)}{\partial t} + \frac{\partial f}{\partial t}.
\]
Tất cả đều chỉ dùng biến độc lập và hàm phụ thuộc, chỉ dùng ký hiệu Leibniz, loại bỏ hoàn toàn mọi mơ hồ của lối viết tắt Giải tích cổ điển.
