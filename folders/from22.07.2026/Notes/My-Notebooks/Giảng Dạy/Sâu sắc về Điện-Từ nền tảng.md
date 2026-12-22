https://chat.deepseek.com/share/hbo6sdnl1e4qwv5odz

Được. Tôi sẽ giảng theo đúng tinh thần bạn yêu cầu: **tường minh từng ký hiệu, phân biệt rõ biến độc lập – hàm – hằng số – phần tử vi phân – đối tượng hình học**, và tuân thủ quy ước của bạn: mọi đại lượng phụ thuộc \(t\) được viết là hàm của \(t\); \(r\) là biến độc lập không gian; \(r(t)\) là quỹ đạo của hạt; không dùng “tham số” lẫn lộn; chỉ dùng ký hiệu Leibniz kiểu \(\frac{d}{dt}\), \(\frac{\partial}{\partial t}\), \(d\mathbf{S}\), \(d\mathbf{l}\).

Tôi sẽ đi theo thứ tự:

1. Quy ước ký hiệu và những thứ dễ nhầm nhất.
2. Hình học: \(V,\Sigma,S_C,C\), biên, định hướng.
3. Tích phân mặt – thông lượng; tích phân đường – lưu số.
4. Các đại lượng nguồn: \(\rho,Q_{\text{trong}},J,I_{\text{trong}}\).
5. Đọc và giải thích từng phương trình \((1)\)–\((5)\).
6. Mối liên hệ giữa chúng: divergence, Stokes, bảo toàn điện tích, sóng điện từ, lực Lorentz.
7. Những điểm “bẫy” cần nhớ.
8. Tóm tắt bằng lời.

---

## 0. Quy ước ký hiệu: phân biệt rất rõ \(r\), \(r(t)\), \(t\), hàm đa biến, hàm một biến

Trong các phương trình bạn đưa:

\[
\mathbf{E}(\mathbf{r},t),\qquad \mathbf{B}(\mathbf{r},t)
\]

là **hàm đa biến**: chúng phụ thuộc vào **biến độc lập không gian** \(\mathbf{r}\) và **biến độc lập thời gian** \(t\).

- \(\mathbf{r}\) là một vector vị trí trong không gian 3 chiều \(\mathbb{R}^3\). Nó là biến độc lập không gian.
- \(t\) là biến độc lập thời gian.
- \(\mathbf{E}(\mathbf{r},t)\) là vector điện trường tại điểm \(\mathbf{r}\) và thời điểm \(t\).
- \(\mathbf{B}(\mathbf{r},t)\) là vector từ trường tại điểm \(\mathbf{r}\) và thời điểm \(t\).

Còn trong phương trình Lorentz:

\[
\mathbf{r}(t),\qquad \mathbf{v}(t),\qquad \mathbf{F}(t)
\]

thì:

- \(\mathbf{r}(t)\) là **hàm vector của \(t\)**, mô tả vị trí của hạt tại thời điểm \(t\).
- \(\mathbf{v}(t)\) là **hàm vector của \(t\)**, mô tả vận tốc của hạt tại thời điểm \(t\).
- \(\mathbf{F}(t)\) là **hàm vector của \(t\)**, mô tả lực tác dụng lên hạt tại thời điểm \(t\).

Và:

\[
\mathbf{v}(t)=\frac{d\mathbf{r}(t)}{dt}.
\]

Nếu viết theo tọa độ:

\[
\mathbf{r}(t)=x(t)\mathbf{i}+y(t)\mathbf{j}+z(t)\mathbf{k},
\]

\[
\mathbf{v}(t)=\frac{dx(t)}{dt}\mathbf{i}+\frac{dy(t)}{dt}\mathbf{j}+\frac{dz(t)}{dt}\mathbf{k}.
\]

Điểm cực kỳ quan trọng:

\[
\mathbf{r}\quad\text{và}\quad \mathbf{r}(t)
\]

**không phải là một.**  
\(\mathbf{r}\) là biến độc lập không gian trong \(\mathbf{E}(\mathbf{r},t)\).  
\(\mathbf{r}(t)\) là vị trí của hạt, là hàm của \(t\).

Vì vậy:

\[
\mathbf{E}(\mathbf{r}(t),t)
\]

là **hàm hợp của \(t\)**: lấy trường điện tại vị trí của hạt \(\mathbf{r}(t)\), tại thời điểm \(t\). Nó là hàm một biến \(t\) sau khi đã thay \(\mathbf{r}=\mathbf{r}(t)\).

Tương tự:

\[
\mathbf{B}(\mathbf{r}(t),t)
\]

là từ trường tại vị trí của hạt, tại thời điểm \(t\).

Nếu cần đạo hàm theo \(t\) của \(\mathbf{E}(\mathbf{r}(t),t)\), ta dùng quy tắc chuỗi:

\[
\frac{d}{dt}\mathbf{E}(\mathbf{r}(t),t)
=
\frac{\partial \mathbf{E}(\mathbf{r}(t),t)}{\partial t}
+
\left(\mathbf{v}(t)\cdot\nabla\right)\mathbf{E}(\mathbf{r}(t),t).
\]

Trong đó:

- \(\frac{\partial \mathbf{E}}{\partial t}\) giữ \(\mathbf{r}\) cố định.
- \(\nabla\) là toán tử vi phân theo \(\mathbf{r}\), giữ \(t\) cố định.
- \(\mathbf{v}(t)\cdot\nabla\) là đạo hàm theo hướng chuyển động của hạt.

Đây chính là chỗ bạn nói “hàm hợp không phải hàm đa biến”: \(\mathbf{E}(\mathbf{r},t)\) là hàm đa biến; còn \(\mathbf{E}(\mathbf{r}(t),t)\) là hàm hợp một biến \(t\).

---

## 1. Hình học: \(V,\Sigma,S_C,C\), biên, định hướng

### 1.1. Khối \(V\) và mặt kín \(\Sigma\)

Trong \((1)\), \((2)\):

\[
\Sigma=\partial V.
\]

Nghĩa là:

- \(V\) là một **khối 3 chiều** trong không gian.
- \(\Sigma\) là **mặt biên 2 chiều** bao quanh \(V\).
- \(\partial V\) đọc là “biên của \(V\)”.
- \(\Sigma\) là **mặt kín**: nó bao kín khối \(V\), không có lỗ hổng, không có đường biên.
- Ký hiệu \(\partial\Sigma=\emptyset\) nghĩa là **biên của \(\Sigma\) là tập rỗng**: mặt kín không có đường biên.

Ví dụ: \(V\) là quả cầu đặc, \(\Sigma\) là mặt cầu bao quanh.

Pháp tuyến \(\mathbf{n}\) trên \(\Sigma\) được quy ước **hướng ra ngoài \(V\)**. Tại mỗi điểm trên mặt cầu, \(\mathbf{n}\) chỉ từ trong ra ngoài.

### 1.2. Mặt tựa \(S_C\) và đường kín \(C\)

Trong \((3)\), \((4)\):

\[
\partial S_C=C.
\]

Nghĩa là:

- \(S_C\) là một **mặt 2 chiều** nào đó, có thể là mặt phẳng, mặt cong, mặt mở.
- \(C\) là **đường biên 1 chiều** của mặt \(S_C\).
- \(C\) là đường kín: nó khép kín, không có đầu mút.
- \(S_C\) là “mặt tựa” của \(C\): \(C\) là đường bao quanh \(S_C\).

Ví dụ: \(C\) là một vòng dây tròn; \(S_C\) là mặt phẳng hình tròn nằm trong vòng dây.

### 1.3. Định hướng của \(C\) và \(S_C\)

Trên mặt mở \(S_C\), ta chọn một pháp tuyến đơn vị \(\mathbf{n}\).  
Sau đó, chiều dương của đường \(C\) được chọn theo **quy tắc bàn tay phải**:

- Ngón cái theo chiều \(\mathbf{n}\).
- Các ngón tay còn lại cuộn theo chiều dương của \(C\).

Nếu \(\mathbf{n}\) hướng lên trên, thì \(C\) chạy ngược chiều kim đồng hồ khi nhìn từ trên xuống.

Điều này cực kỳ quan trọng vì dấu của tích phân đường và tích phân mặt phải nhất quán.

### 1.4. Phần tử vi phân \(d\mathbf{S}\) và \(d\mathbf{l}\)

Trên mặt \(\Sigma\) hoặc \(S_C\):

\[
d\mathbf{S}=\mathbf{n}\,dS.
\]

Trong đó:

- \(\mathbf{n}\) là pháp tuyến đơn vị.
- \(dS\) là **diện tích vô hướng dương** của một mảnh diện tích nhỏ.
- \(d\mathbf{S}\) là **vector diện tích vi phân**, hướng theo \(\mathbf{n}\).

Trên đường \(C\):

\[
d\mathbf{l}=\mathbf{t}\,dl.
\]

Trong đó:

- \(\mathbf{t}\) là tiếp tuyến đơn vị theo chiều dương của \(C\).
- \(dl\) là độ dài vô hướng dương của một đoạn nhỏ.
- \(d\mathbf{l}\) là **vector độ dời vi phân** dọc theo \(C\).

Nhấn mạnh:

- \(d\mathbf{S}\) **không phải** là đạo hàm của \(S\).
- \(d\mathbf{l}\) **không phải** là đạo hàm của \(l\).
- Chúng là **phần tử vi phân hình học** dùng trong tích phân.

---

## 2. Tích phân mặt – thông lượng; tích phân đường – lưu số

### 2.1. Tích phân mặt của trường vector

Với trường vector \(\mathbf{E}(\mathbf{r},t)\), tích phân mặt:

\[
\iint_{\Sigma} \mathbf{E}(\mathbf{r},t)\cdot d\mathbf{S}
=
\iint_{\Sigma} \mathbf{E}(\mathbf{r},t)\cdot \mathbf{n}\,dS.
\]

Tại mỗi mảnh nhỏ:

\[
\mathbf{E}\cdot d\mathbf{S}
=
\mathbf{E}\cdot\mathbf{n}\,dS
=
|\mathbf{E}|\,|\mathbf{n}|\,dS\cos\theta
=
E_n\,dS.
\]

Chỉ **thành phần pháp tuyến** của \(\mathbf{E}\) đóng góp.  
Tích phân này gọi là **thông lượng điện** qua mặt \(\Sigma\).

Tương tự:

\[
\iint_{\Sigma} \mathbf{B}(\mathbf{r},t)\cdot d\mathbf{S}
\]

là **thông lượng từ** qua \(\Sigma\).

Ký hiệu \(\oiint_{\Sigma}\) nghĩa là tích phân trên **mặt kín**.

### 2.2. Tích phân đường của trường vector

Với trường vector \(\mathbf{E}(\mathbf{r},t)\), tích phân đường:

\[
\oint_C \mathbf{E}(\mathbf{r},t)\cdot d\mathbf{l}
=
\oint_C \mathbf{E}(\mathbf{r},t)\cdot \mathbf{t}\,dl.
\]

Tại mỗi đoạn nhỏ:

\[
\mathbf{E}\cdot d\mathbf{l}
=
|\mathbf{E}|\,|\mathbf{t}|\,dl\cos\theta
=
E_{\text{tiếp}}\,dl.
\]

Chỉ **thành phần tiếp tuyến** của \(\mathbf{E}\) dọc theo \(C\) đóng góp.  
Tích phân này gọi là **lưu số** của \(\mathbf{E}\) quanh \(C\).

Tương tự:

\[
\oint_C \mathbf{B}(\mathbf{r},t)\cdot d\mathbf{l}
\]

là lưu số của \(\mathbf{B}\) quanh \(C\).

Ký hiệu \(\oint_C\) nghĩa là tích phân trên **đường kín**.

### 2.3. Thông lượng qua mặt \(S_C\)

Trong \((3)\), \((4)\), ta có:

\[
\Phi_B(t)=\iint_{S_C}\mathbf{B}(\mathbf{r},t)\cdot d\mathbf{S},
\]

\[
\Phi_E(t)=\iint_{S_C}\mathbf{E}(\mathbf{r},t)\cdot d\mathbf{S}.
\]

- \(\Phi_B(t)\) là **từ thông qua mặt \(S_C\)** tại thời điểm \(t\).
- \(\Phi_E(t)\) là **điện thông qua mặt \(S_C\)** tại thời điểm \(t\).

Vì \(S_C\) cố định theo \(t\), nên \(d\mathbf{S}\) không phụ thuộc \(t\). Do đó:

\[
\frac{d\Phi_B(t)}{dt}
=
\frac{d}{dt}\iint_{S_C}\mathbf{B}(\mathbf{r},t)\cdot d\mathbf{S}
=
\iint_{S_C}\frac{\partial \mathbf{B}(\mathbf{r},t)}{\partial t}\cdot d\mathbf{S}.
\]

Tương tự:

\[
\frac{d\Phi_E(t)}{dt}
=
\iint_{S_C}\frac{\partial \mathbf{E}(\mathbf{r},t)}{\partial t}\cdot d\mathbf{S}.
\]

Ở đây \(\frac{\partial \mathbf{B}}{\partial t}\) là đạo hàm riêng theo \(t\), giữ \(\mathbf{r}\) cố định.

---

## 3. Các đại lượng nguồn: \(\rho\), \(Q_{\text{trong}}\), \(J\), \(I_{\text{trong}}\)

### 3.1. Mật độ điện tích \(\rho(\mathbf{r},t)\)

\(\rho(\mathbf{r},t)\) là **mật độ điện tích khối** tại điểm \(\mathbf{r}\), thời điểm \(t\). Đơn vị SI: \(\mathrm{C/m^3}\).

Điện tích trong khối \(V\) là:

\[
Q_{\text{trong}}(t)
=
\iiint_V \rho(\mathbf{r},t)\,dV.
\]

Trong đó \(dV\) là phần tử thể tích vô hướng.

\(Q_{\text{trong}}(t)\) là **hàm một biến \(t\)** sau khi đã tích phân theo không gian. Nó là tổng đại số điện tích nằm trong \(V\) tại thời điểm \(t\). Điện tích dương và âm cộng đại số.

### 3.2. Mật độ dòng điện \(\mathbf{J}(\mathbf{r},t)\)

\(\mathbf{J}(\mathbf{r},t)\) là **mật độ dòng điện** tại điểm \(\mathbf{r}\), thời điểm \(t\). Đơn vị SI: \(\mathrm{A/m^2}\).

Dòng điện xuyên qua mặt \(S_C\) là:

\[
I_{\text{trong}}(t)
=
\iint_{S_C}\mathbf{J}(\mathbf{r},t)\cdot d\mathbf{S}.
\]

\(I_{\text{trong}}(t)\) là **hàm một biến \(t\)**. Nó là tổng đại số dòng điện chạy xuyên qua mặt \(S_C\) theo chiều pháp tuyến \(\mathbf{n}\).

Chú ý: “trong” ở \(I_{\text{trong}}\) không có nghĩa là “bên trong thể tích \(V\)”. Ở \((4)\), \(I_{\text{trong}}(t)\) là dòng điện xuyên qua **mặt tựa \(S_C\)** có biên \(C\). Tôi sẽ gọi rõ hơn là “dòng điện xuyên qua \(S_C\)”.

---

## 4. Đọc và giải thích từng phương trình

### 4.1. Phương trình \((1)\): Định luật Gauss cho điện trường

\[
\oiint_{\Sigma}\mathbf{E}(\mathbf{r},t)\cdot d\mathbf{S}
=
\frac{Q_{\text{trong}}(t)}{\varepsilon_0}.
\]

Đọc bằng lời:

> Thông lượng điện qua mặt kín \(\Sigma\) bao quanh khối \(V\) bằng tổng điện tích nằm trong \(V\) tại thời điểm \(t\), chia cho hằng số điện môi chân không \(\varepsilon_0\).

Các ký hiệu:

- \(\Sigma=\partial V\): mặt kín bao quanh \(V\).
- \(d\mathbf{S}=\mathbf{n}dS\), \(\mathbf{n}\) hướng ra ngoài \(V\).
- \(\mathbf{E}(\mathbf{r},t)\): điện trường tại điểm trên mặt \(\Sigma\), thời điểm \(t\).
- \(Q_{\text{trong}}(t)\): tổng điện tích trong \(V\).
- \(\varepsilon_0\): hằng số điện môi chân không, \(\varepsilon_0\approx 8.854\times10^{-12}\,\mathrm{F/m}\).

Đơn vị:

- Vế trái: \(\mathbf{E}\cdot d\mathbf{S}\) có đơn vị \((\mathrm{V/m})(\mathrm{m^2})=\mathrm{V\cdot m}\).
- Vế phải: \(\mathrm{C}/(\mathrm{F/m})=\mathrm{V\cdot m}\). Hợp.

Ý nghĩa vật lý:

- Điện tích dương là “nguồn” của điện trường: thông lượng hướng ra ngoài dương.
- Điện tích âm cho thông lượng âm.
- Nếu tổng điện tích trong \(V\) bằng \(0\), thông lượng điện qua mặt kín bằng \(0\).
- Thành phần điện trường xoáy do từ trường biến thiên gây ra có divergence bằng \(0\), nên không đóng góp vào thông lượng qua mặt kín. Vì vậy định luật Gauss vẫn đúng cho điện trường tổng, không chỉ điện trường tĩnh.

Dạng vi phân tương đương:

\[
\nabla\cdot\mathbf{E}(\mathbf{r},t)
=
\frac{\rho(\mathbf{r},t)}{\varepsilon_0}.
\]

Điều này đúng tại từng điểm \(\mathbf{r}\), từng thời điểm \(t\). Nó nói rằng điện tích là nguồn divergence của điện trường.

Ví dụ: điện tích điểm \(q\) ở tâm mặt cầu bán kính \(R\). Nếu \(q\) là hằng số dương, điện trường hướng ra, độ lớn tại mặt cầu là

\[
E=\frac{q}{4\pi\varepsilon_0 R^2}.
\]

Thông lượng:

\[
E\cdot 4\pi R^2=\frac{q}{\varepsilon_0}.
\]

Nếu \(q=q(t)\) phụ thuộc thời gian, tại mỗi thời điểm \(t\), thông lượng vẫn là \(q(t)/\varepsilon_0\), nhưng điện trường có thể biến thiên.

---

### 4.2. Phương trình \((2)\): Không có đơn cực từ

\[
\oiint_{\Sigma}\mathbf{B}(\mathbf{r},t)\cdot d\mathbf{S}=0.
\]

Đọc bằng lời:

> Thông lượng từ qua bất kỳ mặt kín nào luôn bằng \(0\).

Ý nghĩa:

- Không có “từ tích” dương hay âm.
- Không có đơn cực từ.
- Đường sức từ không bắt đầu và kết thúc ở một “nguồn từ”; chúng khép kín hoặc đi ra vô cực.
- Từ trường là trường vector có divergence bằng \(0\).

Dạng vi phân:

\[
\nabla\cdot\mathbf{B}(\mathbf{r},t)=0.
\]

Đây là định luật Gauss cho từ trường. Nó luôn đúng trong Maxwell cổ điển.

Hệ quả: từ thông qua hai mặt khác nhau cùng biên \(C\) là như nhau. Vì nếu lấy hiệu của hai mặt, chúng tạo thành một mặt kín; thông lượng từ qua mặt kín bằng \(0\). Do đó trong \((3)\), \(\Phi_B(t)\) không phụ thuộc vào việc chọn mặt tựa \(S_C\) nào, miễn là cùng biên \(C\) và cùng định hướng.

---

### 4.3. Phương trình \((3)\): Định luật Faraday

\[
\oint_C \mathbf{E}(\mathbf{r},t)\cdot d\mathbf{l}
=
-\frac{d\Phi_B(t)}{dt}.
\]

Đọc bằng lời:

> Lưu số của điện trường quanh đường kín \(C\) bằng âm tốc độ biến thiên của từ thông qua mặt tựa \(S_C\) có biên \(C\).

Trong đó:

\[
\Phi_B(t)=\iint_{S_C}\mathbf{B}(\mathbf{r},t)\cdot d\mathbf{S}.
\]

Các ký hiệu:

- \(C\): đường kín định hướng.
- \(S_C\): mặt tựa có biên \(C\), với pháp tuyến \(\mathbf{n}\) chọn theo quy tắc bàn tay phải với \(C\).
- \(\mathbf{E}(\mathbf{r},t)\): điện trường tại điểm trên \(C\), thời điểm \(t\).
- \(\Phi_B(t)\): từ thông qua \(S_C\).
- \(\frac{d\Phi_B(t)}{dt}\): đạo hàm thường theo \(t\) của hàm một biến \(\Phi_B(t)\).

Ý nghĩa:

- Từ trường biến thiên theo thời gian sinh ra điện trường xoáy.
- Nếu từ thông tăng theo chiều pháp tuyến dương, thì lưu số điện trường âm: điện trường xoáy ngược chiều \(C\).
- Dấu âm là định luật Lenz: hiệu ứng cảm ứng chống lại sự biến thiên từ thông.
- Nếu từ trường tĩnh, \(\frac{d\Phi_B}{dt}=0\), thì lưu số điện trường quanh đường kín bằng \(0\). Khi đó điện trường tĩnh là trường thế: \(\mathbf{E}=-\nabla\varphi\).

Dạng vi phân:

\[
\nabla\times\mathbf{E}(\mathbf{r},t)
=
-\frac{\partial\mathbf{B}(\mathbf{r},t)}{\partial t}.
\]

Đây là phương trình Faraday dạng vi phân. Nó nói rằng curl của điện trường tại một điểm bằng âm tốc độ biến thiên của từ trường tại điểm đó.

Ví dụ: một vòng dây kín \(C\). Từ thông qua vòng biến thiên. Lưu số \(\oint_C\mathbf{E}\cdot d\mathbf{l}\) là suất điện động cảm ứng (với dấu theo định hướng). Dấu âm cho biết chiều của điện trường cảm ứng chống lại sự thay đổi từ thông.

---

### 4.4. Phương trình \((4)\): Ampère–Maxwell

\[
\oint_C \mathbf{B}(\mathbf{r},t)\cdot d\mathbf{l}
=
\mu_0 I_{\text{trong}}(t)
+
\mu_0\varepsilon_0\frac{d\Phi_E(t)}{dt}.
\]

Đọc bằng lời:

> Lưu số của từ trường quanh đường kín \(C\) bằng \(\mu_0\) lần tổng dòng điện dẫn xuyên qua mặt \(S_C\), cộng với \(\mu_0\varepsilon_0\) lần tốc độ biến thiên của điện thông qua \(S_C\).

Trong đó:

\[
I_{\text{trong}}(t)=\iint_{S_C}\mathbf{J}(\mathbf{r},t)\cdot d\mathbf{S},
\]

\[
\Phi_E(t)=\iint_{S_C}\mathbf{E}(\mathbf{r},t)\cdot d\mathbf{S}.
\]

Các ký hiệu:

- \(C\): đường kín.
- \(S_C\): mặt tựa có biên \(C\), cùng định hướng như ở \((3)\).
- \(\mathbf{B}(\mathbf{r},t)\): từ trường tại điểm trên \(C\), thời điểm \(t\).
- \(I_{\text{trong}}(t)\): dòng điện dẫn xuyên qua \(S_C\).
- \(\Phi_E(t)\): điện thông qua \(S_C\).
- \(\mu_0\): độ từ thẩm chân không, \(\mu_0=4\pi\times10^{-7}\,\mathrm{H/m}\) trong SI.
- \(\varepsilon_0\): hằng số điện môi chân không.
- \(\mu_0\varepsilon_0=1/c^2\), với \(c\) là tốc độ ánh sáng trong chân không.

Số hạng thứ hai:

\[
I_{\text{dịch}}(t)
=
\varepsilon_0\frac{d\Phi_E(t)}{dt}
\]

gọi là **dòng điện dịch**. Nó không phải dòng hạt mang điện, mà là khái niệm trường: điện trường biến thiên cũng tạo ra từ trường xoáy.

Vế phải có thể viết:

\[
\mu_0\left(I_{\text{trong}}(t)+I_{\text{dịch}}(t)\right).
\]

Ý nghĩa:

- Dòng điện dẫn (hạt mang điện chuyển động) tạo từ trường xoáy.
- Điện trường biến thiên cũng tạo từ trường xoáy.
- Nếu điện trường tĩnh, \(\frac{d\Phi_E}{dt}=0\), số hạng dịch chuyển bằng \(0\); khi đó phương trình trở về định luật Ampère thông thường.
- Số hạng dịch chuyển là điều Maxwell thêm vào để đảm bảo định luật bảo toàn điện tích và cho phép sóng điện từ tồn tại trong chân không.

Dạng vi phân:

\[
\nabla\times\mathbf{B}(\mathbf{r},t)
=
\mu_0\mathbf{J}(\mathbf{r},t)
+
\mu_0\varepsilon_0\frac{\partial\mathbf{E}(\mathbf{r},t)}{\partial t}.
\]

Đây là Ampère–Maxwell dạng vi phân.

Một điểm cực kỳ quan trọng: nếu lấy divergence của phương trình này, dùng \(\nabla\cdot(\nabla\times\mathbf{B})=0\) và phương trình Gauss \((1)\), ta được:

\[
0
=
\mu_0\nabla\cdot\mathbf{J}
+
\mu_0\varepsilon_0\frac{\partial}{\partial t}(\nabla\cdot\mathbf{E})
=
\mu_0\left(\nabla\cdot\mathbf{J}
+
\frac{\partial\rho}{\partial t}\right).
\]

Suy ra:

\[
\frac{\partial\rho(\mathbf{r},t)}{\partial t}
+
\nabla\cdot\mathbf{J}(\mathbf{r},t)=0.
\]

Đây là **định luật bảo toàn điện tích** dạng vi phân. Nếu thiếu số hạng dòng dịch chuyển, ta sẽ được \(\nabla\cdot\mathbf{J}=0\), mâu thuẫn với trường hợp điện tích biến thiên. Vì vậy số hạng dịch chuyển là bắt buộc.

Ví dụ: dây dẫn thẳng dài có dòng điện \(I_{\text{trong}}(t)\) chạy qua. Đường tròn \(C\) bán kính \(r\) quanh dây. Nếu điện trường tĩnh, số hạng dịch chuyển bằng \(0\). Lưu số từ trường:

\[
B\cdot 2\pi r=\mu_0 I_{\text{trong}},
\]

suy ra:

\[
B=\frac{\mu_0 I_{\text{trong}}}{2\pi r}.
\]

Đây là từ trường của dòng điện thẳng.

---

### 4.5. Phương trình \((5)\): Lực Lorentz

\[
\mathbf{F}(t)
=
q\left(
\mathbf{E}(\mathbf{r}(t),t)
+
\mathbf{v}(t)\times\mathbf{B}(\mathbf{r}(t),t)
\right).
\]

Đọc bằng lời:

> Lực điện từ tác dụng lên hạt điện tích \(q\) tại thời điểm \(t\) bằng \(q\) lần tổng của điện trường tại vị trí hạt và tích có hướng của vận tốc hạt với từ trường tại vị trí hạt.

Các ký hiệu:

- \(q\): điện tích của hạt. Trong bản này \(q\) là hằng số; có thể dương hoặc âm.
- \(\mathbf{r}(t)\): vị trí của hạt tại thời điểm \(t\).
- \(\mathbf{v}(t)=\frac{d\mathbf{r}(t)}{dt}\): vận tốc của hạt tại thời điểm \(t\).
- \(\mathbf{E}(\mathbf{r}(t),t)\): điện trường tại vị trí hạt, thời điểm \(t\). Đây là hàm hợp của \(t\).
- \(\mathbf{B}(\mathbf{r}(t),t)\): từ trường tại vị trí hạt, thời điểm \(t\). Đây cũng là hàm hợp của \(t\).
- \(\mathbf{F}(t)\): lực tổng tác dụng lên hạt tại thời điểm \(t\).
- \(q\mathbf{E}(\mathbf{r}(t),t)\): lực điện.
- \(q\,\mathbf{v}(t)\times\mathbf{B}(\mathbf{r}(t),t)\): lực từ.

Tích có hướng \(\mathbf{v}(t)\times\mathbf{B}(\mathbf{r}(t),t)\) là một vector vuông góc với cả \(\mathbf{v}(t)\) và \(\mathbf{B}(\mathbf{r}(t),t)\). Theo tọa độ:

\[
\mathbf{v}(t)\times\mathbf{B}(\mathbf{r}(t),t)
=
\begin{vmatrix}
\mathbf{i} & \mathbf{j} & \mathbf{k}\\
v_x(t) & v_y(t) & v_z(t)\\
B_x(\mathbf{r}(t),t) & B_y(\mathbf{r}(t),t) & B_z(\mathbf{r}(t),t)
\end{vmatrix}.
\]

Nếu \(\mathbf{v}\) song song \(\mathbf{B}\), tích có hướng bằng \(0\).  
Nếu \(\mathbf{v}\) vuông góc \(\mathbf{B}\), độ lớn lực từ là \(|q|\,|\mathbf{v}|\,|\mathbf{B}|\).

Chiều:

- Nếu \(q>0\), lực từ cùng chiều \(\mathbf{v}\times\mathbf{B}\).
- Nếu \(q<0\), lực từ ngược chiều \(\mathbf{v}\times\mathbf{B}\).

Tính chất quan trọng:

1. Lực điện \(q\mathbf{E}\) có thể làm thay đổi độ lớn vận tốc và động năng của hạt.
2. Lực từ \(q\mathbf{v}\times\mathbf{B}\) luôn vuông góc với vận tốc \(\mathbf{v}(t)\), nên **không sinh công** tại thời điểm đó:

\[
\left(q\,\mathbf{v}(t)\times\mathbf{B}(\mathbf{r}(t),t)\right)\cdot\mathbf{v}(t)=0.
\]

Vì vậy lực từ chỉ làm đổi hướng chuyển động, không làm đổi động năng. Công suất của lực Lorentz là:

\[
\mathbf{F}(t)\cdot\mathbf{v}(t)
=
q\,\mathbf{E}(\mathbf{r}(t),t)\cdot\mathbf{v}(t).
\]

Chỉ lực điện đóng góp vào công suất.

Phương trình chuyển động của hạt khối lượng \(m\) (hằng số) là:

\[
m\frac{d\mathbf{v}(t)}{dt}
=
q\left(
\mathbf{E}(\mathbf{r}(t),t)
+
\mathbf{v}(t)\times\mathbf{B}(\mathbf{r}(t),t)
\right).
\]

Đây là phương trình vi phân cho \(\mathbf{r}(t)\). Nếu vận tốc gần tốc độ ánh sáng, cần dùng động lượng tương đối tính:

\[
\frac{d\mathbf{p}(t)}{dt}=\mathbf{F}(t),
\qquad
\mathbf{p}(t)=\gamma(t)m\mathbf{v}(t),
\]

nhưng bản này là cổ điển.

Ví dụ: hạt điện tích \(q>0\) chuyển động trong từ trường đều \(\mathbf{B}\) vuông góc với vận tốc, không có điện trường. Lực từ hướng tâm, độ lớn \(qvB\). Hạt chuyển động tròn với bán kính:

\[
R=\frac{m v}{q B},
\]

tần số góc:

\[
\omega=\frac{q B}{m}.
\]

Đây là chuyển động cyclotron.

---

## 5. Mối liên hệ giữa các phương trình

### 5.1. Định lý divergence và định lý Stokes

Hai định lý toán học nối dạng tích phân với dạng vi phân:

**Định lý divergence** cho trường vector \(\mathbf{F}(\mathbf{r},t)\):

\[
\oiint_{\partial V}\mathbf{F}(\mathbf{r},t)\cdot d\mathbf{S}
=
\iiint_V
\nabla\cdot\mathbf{F}(\mathbf{r},t)\,dV.
\]

Áp dụng cho \(\mathbf{E}\) và dùng \(Q_{\text{trong}}(t)=\iiint_V\rho(\mathbf{r},t)\,dV\), ta được \((1)\) dẫn đến:

\[
\nabla\cdot\mathbf{E}(\mathbf{r},t)=\frac{\rho(\mathbf{r},t)}{\varepsilon_0}.
\]

Áp dụng cho \(\mathbf{B}\), ta được \((2)\) dẫn đến:

\[
\nabla\cdot\mathbf{B}(\mathbf{r},t)=0.
\]

**Định lý Stokes** cho trường vector \(\mathbf{F}(\mathbf{r},t)\):

\[
\oint_{\partial S_C}\mathbf{F}(\mathbf{r},t)\cdot d\mathbf{l}
=
\iint_{S_C}
\left(\nabla\times\mathbf{F}(\mathbf{r},t)\right)\cdot d\mathbf{S}.
\]

Áp dụng cho \(\mathbf{E}\), ta được \((3)\) dẫn đến:

\[
\nabla\times\mathbf{E}(\mathbf{r},t)
=
-\frac{\partial\mathbf{B}(\mathbf{r},t)}{\partial t}.
\]

Áp dụng cho \(\mathbf{B}\), ta được \((4)\) dẫn đến:

\[
\nabla\times\mathbf{B}(\mathbf{r},t)
=
\mu_0\mathbf{J}(\mathbf{r},t)
+
\mu_0\varepsilon_0\frac{\partial\mathbf{E}(\mathbf{r},t)}{\partial t}.
\]

Như vậy bốn phương trình Maxwell dạng tích phân tương đương với bốn phương trình dạng vi phân, với giả định trường đủ trơn.

### 5.2. Tính nhất quán khi đổi mặt tựa \(S_C\)

Trong \((3)\), vì \(\nabla\cdot\mathbf{B}=0\), từ thông qua hai mặt cùng biên \(C\) là như nhau. Do đó \(\Phi_B(t)\) không phụ thuộc vào việc chọn mặt tựa nào.

Trong \((4)\), nếu đổi mặt tựa \(S_C\), riêng \(I_{\text{trong}}(t)\) và \(\Phi_E(t)\) có thể thay đổi, nhưng tổ hợp

\[
I_{\text{trong}}(t)+\varepsilon_0\frac{d\Phi_E(t)}{dt}
\]

không đổi. Lý do là:

\[
\nabla\cdot\left(\mathbf{J}+\varepsilon_0\frac{\partial\mathbf{E}}{\partial t}\right)
=
\nabla\cdot\mathbf{J}
+
\varepsilon_0\frac{\partial}{\partial t}(\nabla\cdot\mathbf{E})
=
\nabla\cdot\mathbf{J}
+
\frac{\partial\rho}{\partial t}
=0.
\]

Do đó “dòng tổng” \(\mathbf{J}+\varepsilon_0\frac{\partial\mathbf{E}}{\partial t}\) có divergence bằng \(0\), nên thông lượng qua mặt kín bằng \(0\); vì vậy tích phân qua \(S_C\) không phụ thuộc mặt tựa.

### 5.3. Sóng điện từ

Trong chân không, không có nguồn:

\[
\rho(\mathbf{r},t)=0,\qquad \mathbf{J}(\mathbf{r},t)=0.
\]

Khi đó bốn phương trình Maxwell trở thành:

\[
\nabla\cdot\mathbf{E}=0,\qquad
\nabla\cdot\mathbf{B}=0,
\]

\[
\nabla\times\mathbf{E}=-\frac{\partial\mathbf{B}}{\partial t},
\qquad
\nabla\times\mathbf{B}=\mu_0\varepsilon_0\frac{\partial\mathbf{E}}{\partial t}.
\]

Lấy curl phương trình thứ ba và dùng phương trình thứ tư, ta được phương trình sóng:

\[
\nabla^2\mathbf{E}(\mathbf{r},t)
=
\mu_0\varepsilon_0
\frac{\partial^2\mathbf{E}(\mathbf{r},t)}{\partial t^2}.
\]

Tương tự cho \(\mathbf{B}\). Tốc độ lan truyền là:

\[
c=\frac{1}{\sqrt{\mu_0\varepsilon_0}}
\approx 3\times10^8\,\mathrm{m/s}.
\]

Đây là tốc độ ánh sáng trong chân không. Sóng điện từ có \(\mathbf{E}\) và \(\mathbf{B}\) vuông góc với nhau và vuông góc với phương truyền.

### 5.4. Nhìn bằng thế vector và thế vô hướng

Có thể viết:

\[
\mathbf{B}(\mathbf{r},t)=\nabla\times\mathbf{A}(\mathbf{r},t),
\]

\[
\mathbf{E}(\mathbf{r},t)
=
-\nabla\varphi(\mathbf{r},t)
-
\frac{\partial\mathbf{A}(\mathbf{r},t)}{\partial t}.
\]

Trong đó:

- \(\varphi(\mathbf{r},t)\) là thế vô hướng.
- \(\mathbf{A}(\mathbf{r},t)\) là thế vector.

Từ định nghĩa này:

\[
\nabla\cdot\mathbf{B}=0
\]

là đồng nhất thức, và:

\[
\nabla\times\mathbf{E}
=
-\frac{\partial\mathbf{B}}{\partial t}
\]

cũng là đồng nhất thức. Hai phương trình còn lại cho phương trình của \(\varphi\) và \(\mathbf{A}\). Cách nhìn này giải thích vì sao \((2)\) và \((3)\) có dạng như vậy.

---

## 6. Những điểm “bẫy” cần nhớ

1. **\(d\mathbf{S}\) và \(d\mathbf{l}\) không phải đạo hàm.**  
   Chúng là phần tử vi phân hình học.

2. **\(\mathbf{r}\) trong \(\mathbf{E}(\mathbf{r},t)\) là biến không gian; \(\mathbf{r}(t)\) trong Lorentz là quỹ đạo hạt.**  
   Hai thứ khác nhau.

3. **\(\mathbf{E}(\mathbf{r}(t),t)\) là hàm hợp của \(t\).**  
   Nếu đạo hàm theo \(t\), phải dùng quy tắc chuỗi.

4. **\(\frac{\partial}{\partial t}\) giữ \(\mathbf{r}\) cố định; \(\frac{d}{dt}\) theo \(t\) dọc theo quỹ đạo.**  
   Đừng lẫn.

5. **\(Q_{\text{trong}}(t)\) là điện tích trong khối \(V\).**  
   \(I_{\text{trong}}(t)\) trong \((4)\) là dòng xuyên qua mặt \(S_C\), không phải “dòng bên trong \(V\)”.

6. **Định hướng của \(C\) và pháp tuyến của \(S_C\) phải nhất quán theo quy tắc bàn tay phải.**  
   Nếu đổi một trong hai mà không đổi cái kia, dấu sẽ sai.

7. **Dấu âm trong Faraday là Lenz.**  
   Nó không phải tùy tiện.

8. **Số hạng dịch chuyển trong Ampère–Maxwell là bắt buộc.**  
   Nó đảm bảo bảo toàn điện tích và cho phép sóng điện từ.

9. **Lực từ không sinh công.**  
   Vì \(\mathbf{v}\times\mathbf{B}\) vuông góc với \(\mathbf{v}\). Chỉ lực điện sinh công.

10. **\(q\) âm thì lực đảo chiều.**  
    Công thức vẫn đúng; chỉ cần thay \(q<0\).

11. **Các phương trình \((1)\)–\((4)\) là Maxwell trong chân không, hệ SI.**  
    Nếu có môi trường, phải thay \(\varepsilon_0,\mu_0\) bằng \(\varepsilon,\mu\) và thêm nguồn phân cực/từ hóa.

12. **\((5)\) không phải phương trình Maxwell.**  
    Nó là định luật lực Lorentz, mô tả trường tác động lên điện tích.

13. **Mặt \(\Sigma,S_C\) và đường \(C\) trong bản này cố định theo \(t\).**  
    Vì vậy khi lấy \(\frac{d}{dt}\) của thông lượng, không có số hạng do miền chuyển động. Nếu mặt chuyển động, công thức sẽ có thêm số hạng.

14. **Tích phân mặt kín \(\oiint\) dùng pháp tuyến hướng ra ngoài.**  
    Nếu chọn pháp tuyến vào trong, dấu của thông lượng sẽ ngược.

15. **“Không có đơn cực từ” nghĩa là \(\nabla\cdot\mathbf{B}=0\).**  
    Không có nguồn từ vô hướng.

---

## 7. Tóm tắt bằng lời

Bốn phương trình Maxwell nói rằng:

- \((1)\): Điện tích là nguồn của điện trường. Thông lượng điện qua mặt kín tỉ lệ với điện tích trong.
- \((2)\): Không có từ tích. Thông lượng từ qua mặt kín luôn bằng \(0\).
- \((3)\): Từ trường biến thiên sinh điện trường xoáy. Lưu số điện trường quanh đường kín bằng âm tốc độ biến thiên từ thông.
- \((4)\): Dòng điện dẫn và điện trường biến thiên đều sinh từ trường xoáy. Lưu số từ trường quanh đường kín bằng \(\mu_0\) lần tổng dòng dẫn và dòng dịch.

Phương trình \((5)\) nói rằng:

- Hạt điện tích \(q\) tại vị trí \(\mathbf{r}(t)\), vận tốc \(\mathbf{v}(t)\) chịu lực điện \(q\mathbf{E}\) và lực từ \(q\mathbf{v}\times\mathbf{B}\).
- Lực điện có thể sinh công; lực từ chỉ đổi hướng, không sinh công.

Toàn bộ hệ thống là:

\[
\text{Maxwell }(1)-(4)
\quad+\quad
\text{Lorentz }(5)
\quad+\quad
\text{cơ học Newton } m\frac{d\mathbf{v}(t)}{dt}=\mathbf{F}(t),
\]

cho phép xác định trường \(\mathbf{E}(\mathbf{r},t),\mathbf{B}(\mathbf{r},t)\) từ nguồn \(\rho(\mathbf{r},t),\mathbf{J}(\mathbf{r},t)\), rồi xác định chuyển động \(\mathbf{r}(t)\) của hạt trong trường đó.
