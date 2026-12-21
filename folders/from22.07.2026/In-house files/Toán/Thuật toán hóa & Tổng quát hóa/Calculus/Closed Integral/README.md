https://chat.deepseek.com/share/slt8lln4sy3l0rgm5s


# Tích phân kín (Closed Integral) — Tích phân đường kín và Tích phân mặt kín

Dưới đây là trình bày đầy đủ, chi tiết và nghiêm ngặt về **tích phân kín** — bao gồm tích phân đường kín, tích phân mặt kín, ý nghĩa hình học–vật lý, các định lý liên kết, và những cạm bẫy thường gặp. Toàn bộ nội dung tuân thủ quy ước của bạn: **chỉ dùng ký hiệu Leibniz**, **không dùng tham số**, mọi đại lượng phụ thuộc đều được viết dưới dạng hàm của biến độc lập \(t\).

---

## 1. Khái niệm "kín" (closed) — nền tảng trước khi tích phân

Trước khi nói về tích phân kín, phải làm rõ: **"kín" là thuộc tính của miền tích phân, không phải của hàm được tích phân.**

### 1.1. Đường cong kín (closed curve)

Một đường cong \(C\) được gọi là **kín** nếu nó không có điểm đầu và điểm cuối phân biệt — tức là nó tự khép lại thành một vòng. Nếu đường cong được tham số hóa bởi hàm \(\vec{r}(t)\) với \(t\) chạy từ \(t_1\) đến \(t_2\), thì tính kín có nghĩa là:

\[
\vec{r}(t_1) = \vec{r}(t_2).
\tag{1}
\]

Một đường cong kín còn được gọi là **đường cong khép kín** hoặc **vòng** (loop). Trong không gian 2 chiều, nó là một đường bao quanh một miền; trong không gian 3 chiều, nó là một sợi dây khép kín (có thể thắt nút hoặc không).

**Lưu ý quan trọng:** Tính kín là thuộc tính hình học của đường cong. Nó không liên quan gì đến việc hàm được tích phân có "tuần hoàn" hay không. Một đường tròn là kín; một đoạn thẳng từ \(A\) đến \(B\) rồi quay lại \(A\) cũng là kín (dù có thể suy biến); một parabol không kín.

### 1.2. Mặt kín (closed surface)

Một mặt \(S\) trong không gian 3 chiều được gọi là **kín** nếu nó bao quanh một thể tích hữu hạn và không có biên (boundary). Nói cách khác, mặt kín là **biên của một miền thể tích** \(V\):

\[
S = \partial V.
\tag{2}
\]

Ví dụ: mặt cầu, mặt hộp chữ nhật, mặt hình trụ có nắp hai đầu, mặt của một vật thể bất kỳ. Mặt phẳng vô hạn **không kín**; một mảnh mặt cầu hở (không có nắp) **không kín**.

Tính kín của mặt có nghĩa là: nếu bạn đi theo bất kỳ đường cong nào trên mặt, bạn không bao giờ "rơi ra ngoài biên" — vì không có biên. Đây là điểm khác biệt căn bản giữa mặt kín và mặt hở (mặt có biên).

### 1.3. Ký hiệu tích phân kín

Trong ký hiệu toán học, tích phân trên miền kín được đánh dấu bằng một **vòng tròn nhỏ** đặt trên dấu tích phân:

- **Tích phân đường kín:** \(\displaystyle \oint_C\)
- **Tích phân mặt kín:** \(\displaystyle \oiint_S\) (hoặc \(\displaystyle \oint_S\) tùy tài liệu, nhưng \(\oiint\) rõ ràng hơn)

Ký hiệu \(\oint\) **không phải** là một phép toán mới. Nó chỉ là \(\int\) với một quy ước: "miền tích phân là kín". Bản chất giải tích của phép tính hoàn toàn giống tích phân thường — chỉ khác ở **miền** và ở **ý nghĩa** mà ta gán cho kết quả.

---

## 2. Tích phân đường kín (Closed Line Integral)

### 2.1. Định nghĩa

Cho một đường cong kín \(C\) trong không gian (2D hoặc 3D), và một trường vector \(\vec{F}(t)\) được định nghĩa dọc theo \(C\). Tích phân đường kín của \(\vec{F}(t)\) dọc theo \(C\) là:

\[
\oint_C \vec{F}(t) \cdot d\vec{r}(t),
\tag{3}
\]

trong đó \(d\vec{r}(t) = \vec{v}(t)\,dt\) là vi phân dịch chuyển dọc theo đường cong, với \(\vec{v}(t) = \frac{d\vec{r}(t)}{dt}\) là vector vận tốc của điểm chạy trên đường cong.

Nếu viết tường minh theo \(t\):

\[
\oint_C \vec{F}(t) \cdot d\vec{r}(t) = \int_{t_1}^{t_2} \vec{F}(t) \cdot \frac{d\vec{r}(t)}{dt}\,dt,
\tag{4}
\]

với điều kiện \(\vec{r}(t_1) = \vec{r}(t_2)\).

**Điểm mấu chốt:** Dấu \(\oint\) nhắc ta rằng tích phân được lấy trên **một vòng khép kín**, không phải trên một đoạn hở. Điều này có hệ quả sâu sắc: kết quả **không phụ thuộc vào điểm khởi đầu** trên vòng (vì vòng không có đầu cuối), và nó đo một đại lượng **toàn cục** (global) của trường dọc theo vòng đó.

### 2.2. Dạng vi phân của tích phân đường kín

Trong ngôn ngữ dạng vi phân, tích phân đường kín là tích phân của một **1-dạng** \(\omega\) trên một **1-chu trình kín** (closed 1-chain):

\[
\oint_C \omega, \qquad \omega = F_x(t)\,dx(t) + F_y(t)\,dy(t) + F_z(t)\,dz(t).
\tag{5}
\]

Ở đây \(F_x(t)\) là hàm của \(t\) thông qua \(\vec{r}(t)\) — tức là \(F_x\) được đánh giá tại điểm \(\vec{r}(t)\) trên đường cong. Cách viết này tuân thủ quy ước: không tham số, mọi thứ là hàm của \(t\).

### 2.3. Ý nghĩa vật lý: Hoàn lưu (Circulation)

Tích phân đường kín của trường vector \(\vec{F}(t)\) dọc theo \(C\) được gọi là **hoàn lưu** của \(\vec{F}\) dọc theo \(C\):

\[
\Gamma_C[\vec{F}] = \oint_C \vec{F}(t) \cdot d\vec{r}(t).
\tag{6}
\]

Hoàn lưu đo **xu hướng của trường xoáy quanh vòng \(C\)**. Nếu \(\vec{F}\) là trường vận tốc của chất lưu, hoàn lưu dọc theo một vòng kín đo tổng "độ xoáy" của chất lưu quanh vòng đó. Nếu \(\vec{F}\) là trường lực, hoàn lưu đo công của lực khi ta đi một vòng kín và trở về điểm xuất phát.

**Ví dụ 1 — Trường xoáy đều:** Cho \(\vec{F}(t) = \omega\,(-y(t),\, x(t),\, 0)\) (trường quay quanh trục \(z\) với tốc độ góc \(\omega\)), và \(C\) là đường tròn bán kính \(R\) trong mặt phẳng \(xy\), tham số hóa bởi \(\vec{r}(t) = (R\cos\theta(t),\, R\sin\theta(t),\, 0)\) với \(\theta(t)\) chạy từ \(0\) đến \(2\pi\). Khi đó:

\[
\oint_C \vec{F}(t) \cdot d\vec{r}(t) = \int_0^{2\pi} \omega R^2 \, d\theta(t) = 2\pi \omega R^2.
\tag{7}
\]

Kết quả này khác 0 — trường có xoáy. Nếu \(\vec{F}\) là trường bảo toàn (gradient của một thế năng), hoàn lưu sẽ bằng 0 (xem mục 2.5).

**Ví dụ 2 — Trường điện xoáy (cảm ứng Faraday):** Định luật Faraday dạng tích phân nói rằng:

\[
\oint_C \vec{E}(t) \cdot d\vec{r}(t) = -\frac{d}{dt}\iint_S \vec{B}(t) \cdot d\vec{A},
\tag{8}
\]

trong đó \(S\) là một mặt có biên là \(C\). Vế trái là hoàn lưu của điện trường dọc theo vòng kín \(C\); vế phải là tốc độ biến thiên của thông lượng từ trường qua mặt \(S\). Đây là một trong bốn phương trình Maxwell, và nó **bắt buộc** phải viết dưới dạng tích phân kín — vì bản chất của hiện tượng cảm ứng là sự liên kết giữa một vòng kín và mặt được bao bởi vòng đó.

### 2.4. Tích phân đường kín của trường vô hướng

Nếu \(f(t)\) là một trường vô hướng (ví dụ mật độ, nhiệt độ), ta có thể định nghĩa tích phân đường kín của \(f(t)\) theo **độ dài cung**:

\[
\oint_C f(t)\,ds(t),
\tag{9}
\]

trong đó \(ds(t) = |\vec{v}(t)|\,dt\) là vi phân độ dài cung. Tích phân này **không** có ý nghĩa "hoàn lưu" — nó chỉ là tổng giá trị của \(f\) dọc theo vòng, có trọng số bởi độ dài. Nó luôn dương nếu \(f > 0\), và không liên quan đến tính bảo toàn của trường.

**Phân biệt quan trọng:**
- \(\oint_C \vec{F}(t) \cdot d\vec{r}(t)\) — tích phân **1-dạng**, đo hoàn lưu, có thể âm, dương, hoặc bằng 0.
- \(\oint_C f(t)\,ds(t)\) — tích phân **theo độ dài cung**, đo tổng giá trị vô hướng, luôn không âm nếu \(f \ge 0\).

Hai loại này thường bị nhầm lẫn trong tài liệu. Ký hiệu \(\oint\) không phân biệt chúng — ta phải đọc **vi phân** (\(d\vec{r}\) hay \(ds\)) để biết loại nào.

### 2.5. Trường bảo toàn và tích phân đường kín bằng 0

Một trường vector \(\vec{F}(t)\) được gọi là **bảo toàn** (conservative) trên một miền nếu tồn tại một hàm vô hướng \(U(t)\) (gọi là **thế năng**) sao cho:

\[
\vec{F}(t) = -\nabla U(t).
\tag{10}
\]

**Định lý cơ bản:** \(\vec{F}\) bảo toàn trên một miền **đơn liên** (simply connected — mọi vòng kín trong miền đều co được về một điểm) khi và chỉ khi:

\[
\oint_C \vec{F}(t) \cdot d\vec{r}(t) = 0 \quad \text{với mọi đường cong kín } C \text{ trong miền.}
\tag{11}
\]

Chứng minh ngắn: nếu \(\vec{F} = -\nabla U\), thì \(\vec{F}(t)\cdot d\vec{r}(t) = -dU(t)\), và tích phân của một vi phân toàn phần trên vòng kín bằng 0 vì \(U\) trở về giá trị ban đầu:

\[
\oint_C \vec{F}(t)\cdot d\vec{r}(t) = -\oint_C dU(t) = -(U(t_2) - U(t_1)) = 0,
\tag{12}
\]

do \(t_2\) và \(t_1\) cho cùng một điểm (\(\vec{r}(t_1) = \vec{r}(t_2)\)).

**Cạm bẫy — miền không đơn liên:** Nếu miền có "lỗ" (ví dụ \(\mathbb{R}^2 \setminus \{0\}\)), thì \(\nabla \times \vec{F} = 0\) **không** đủ để kết luận \(\vec{F}\) bảo toàn. Ví dụ kinh điển: trường \(\vec{F}(t) = \frac{1}{x(t)^2 + y(t)^2}(-y(t),\, x(t),\, 0)\) có \(\nabla \times \vec{F} = 0\) ở mọi nơi trừ gốc tọa độ, nhưng hoàn lưu dọc theo đường tròn quanh gốc bằng \(2\pi \neq 0\). Lý do: miền \(\mathbb{R}^2 \setminus \{0\}\) không đơn liên — vòng tròn quanh gốc không co được về một điểm mà không đi qua gốc. Đây là lý do tại sao **tính đơn liên** là giả thiết không thể bỏ.

### 2.6. Định lý Stokes — cầu nối giữa tích phân đường kín và tích phân mặt

Định lý Stokes phát biểu: cho một mặt \(S\) có biên là đường cong kín \(C = \partial S\), và \(\vec{F}(t)\) là trường vector trơn trên \(S\), thì:

\[
\oint_C \vec{F}(t) \cdot d\vec{r}(t) = \iint_S \left(\nabla \times \vec{F}(t)\right) \cdot d\vec{A}.
\tag{13}
\]

**Ý nghĩa:** Hoàn lưu của \(\vec{F}\) dọc theo vòng kín \(C\) bằng thông lượng của **rot** (curl) của \(\vec{F}\) qua mặt \(S\) được bao bởi \(C\). Đây là phiên bản 3D của định lý Green, và là trường hợp đặc biệt của định lý Stokes tổng quát \(\int_{\partial M}\omega = \int_M d\omega\).

**Hệ quả quan trọng:** Nếu \(\nabla \times \vec{F} = 0\) trên \(S\) (và \(S\) đơn liên), thì \(\oint_C \vec{F}\cdot d\vec{r} = 0\) với mọi vòng \(C\) trên \(S\). Đây là một cách kiểm tra tính bảo toàn của trường.

**Chú ý về hướng:** Định lý Stokes yêu cầu **hướng của \(C\)** phải phù hợp với **hướng của pháp tuyến \(\vec{n}\)** trên \(S\) theo quy tắc bàn tay phải. Nếu đổi hướng \(C\), vế trái đổi dấu; nếu đổi hướng \(\vec{n}\), vế phải đổi dấu. Sự nhất quán này là điều kiện để định lý đúng.

---

## 3. Tích phân mặt kín (Closed Surface Integral)

### 3.1. Định nghĩa

Cho một mặt kín \(S = \partial V\) bao quanh thể tích \(V\), và một trường vector \(\vec{F}(t)\) được định nghĩa trên \(S\). Tích phân mặt kín của \(\vec{F}(t)\) qua \(S\) là:

\[
\oiint_S \vec{F}(t) \cdot d\vec{A}(t),
\tag{14}
\]

trong đó \(d\vec{A}(t) = \vec{n}(t)\,dA(t)\), với \(\vec{n}(t)\) là **pháp tuyến đơn vị hướng ra ngoài** tại điểm trên mặt, và \(dA(t)\) là vi phân diện tích.

**Quy ước hướng:** Với mặt kín, pháp tuyến \(\vec{n}\) **luôn được chọn hướng ra ngoài** (outward normal). Đây là quy ước chuẩn trong Vật lý và Giải tích vector. Nếu chọn hướng vào trong, kết quả sẽ đổi dấu — và điều này thường gây nhầm lẫn. Ký hiệu \(\oiint\) ngầm hiểu pháp tuyến hướng ra ngoài.

### 3.2. Ý nghĩa vật lý: Thông lượng (Flux)

Tích phân mặt kín của \(\vec{F}(t)\) qua \(S\) được gọi là **thông lượng** của \(\vec{F}\) qua mặt kín \(S\):

\[
\Phi_S[\vec{F}] = \oiint_S \vec{F}(t) \cdot d\vec{A}(t).
\tag{15}
\]

Thông lượng đo **lượng "chảy ra" của trường qua mặt kín**. Nếu \(\vec{F}\) là trường vận tốc chất lưu, thông lượng qua mặt kín đo tổng lượng chất lưu chảy ra khỏi thể tích \(V\) trong một đơn vị thời gian (trừ đi lượng chảy vào). Nếu \(\vec{F}\) là trường điện, thông lượng điện qua mặt kín tỉ lệ với tổng điện tích chứa bên trong (định luật Gauss).

**Ví dụ 3 — Định luật Gauss cho điện trường:** Cho mặt kín \(S\) bao quanh thể tích \(V\) chứa tổng điện tích \(Q\). Định luật Gauss phát biểu:

\[
\oiint_S \vec{E}(t) \cdot d\vec{A} = \frac{Q}{\varepsilon_0}.
\tag{16}
\]

Vế trái là thông lượng điện qua mặt kín \(S\); vế phải chỉ phụ thuộc vào **tổng điện tích bên trong**, không phụ thuộc vào hình dạng của \(S\) hay vị trí của các điện tích bên trong. Đây là một trong những định luật đẹp nhất của Vật lý, và nó **bắt buộc** phải viết dưới dạng tích phân mặt kín — vì bản chất của định luật là sự liên kết giữa một mặt kín và lượng điện tích chứa bên trong nó.

**Ví dụ 4 — Định luật Gauss cho từ trường:** Không có từ tích (magnetic monopole), nên:

\[
\oiint_S \vec{B}(t) \cdot d\vec{A} = 0
\tag{17}
\]

với mọi mặt kín \(S\). Đây là phương trình Maxwell thứ hai: thông lượng từ qua mọi mặt kín luôn bằng 0. Đường sức từ không có điểm bắt đầu hay kết thúc — chúng luôn khép kín.

**Ví dụ 5 — Định luật Gauss cho trọng trường:** Tương tự điện trường, thông lượng trọng trường qua mặt kín tỉ lệ với khối lượng chứa bên trong:

\[
\oiint_S \vec{g}(t) \cdot d\vec{A} = -4\pi G M_{\text{inside}}.
\tag{18}
\]

### 3.3. Tích phân mặt kín của trường vô hướng

Tương tự tích phân đường, ta có thể định nghĩa tích phân mặt kín của một trường vô hướng \(f(t)\) theo **diện tích**:

\[
\oiint_S f(t)\,dA(t).
\tag{19}
\]

Tích phân này đo tổng giá trị của \(f\) trên toàn bộ mặt kín, có trọng số bởi diện tích. Nó không phải là "thông lượng" — không có hướng, không có dấu. Ví dụ: nếu \(f\) là mật độ điện tích mặt \(\sigma(t)\) trên một mặt kín, thì \(\oiint_S \sigma(t)\,dA(t)\) là tổng điện tích trên mặt.

### 3.4. Định lý Gauss (Divergence Theorem) — cầu nối giữa tích phân mặt kín và tích phân khối

Định lý Gauss phát biểu: cho một thể tích \(V\) với biên kín \(S = \partial V\), và \(\vec{F}(t)\) là trường vector trơn trên \(V\), thì:

\[
\oiint_S \vec{F}(t) \cdot d\vec{A} = \iiint_V \nabla \cdot \vec{F}(t) \, dV.
\tag{20}
\]

**Ý nghĩa:** Thông lượng của \(\vec{F}\) qua mặt kín \(S\) bằng tích phân của **divergence** của \(\vec{F}\) trên toàn bộ thể tích \(V\) được bao bởi \(S\). Đây là "phiên bản 3D" của định lý cơ bản của giải tích: tích phân trên biên bằng tích phân của đạo hàm trên miền.

**Hệ quả quan trọng:** Nếu \(\nabla \cdot \vec{F} = 0\) khắp \(V\) (trường **không phân kỳ**, divergence-free), thì thông lượng qua \(S\) bằng 0. Điều này có nghĩa: không có "nguồn" hay "sink" của trường bên trong \(V\) — mọi đường sức đi vào \(V\) đều phải đi ra. Ví dụ: từ trường có \(\nabla \cdot \vec{B} = 0\), nên thông lượng từ qua mọi mặt kín bằng 0 (phương trình Maxwell thứ hai).

**Chú ý về hướng:** Định lý Gauss yêu cầu pháp tuyến \(\vec{n}\) trên \(S\) hướng ra ngoài. Nếu chọn hướng vào trong, cả hai vế đổi dấu — nhưng điều này thường được chuẩn hóa bằng quy ước "outward normal" cho mặt kín.

### 3.5. Tích phân mặt kín và tính "không biên" của mặt kín

Một điểm triết học–toán học đáng lưu ý: mặt kín \(S\) **không có biên** (\(\partial S = \emptyset\)). Do đó, không có khái niệm "tích phân đường kín trên biên của mặt kín" — vì không có biên. Đây là lý do tại sao định lý Stokes (\(\oint_C = \iint_S\)) **không áp dụng trực tiếp** cho mặt kín: Stokes cần một đường cong kín \(C\) làm biên của một mặt **hở** \(S\). Với mặt kín, ta dùng định lý Gauss thay thế.

**Phân biệt:**
- **Mặt hở** \(S\) có biên \(C = \partial S\): dùng định lý Stokes để liên kết \(\oint_C\) với \(\iint_S\).
- **Mặt kín** \(S = \partial V\) không có biên: dùng định lý Gauss để liên kết \(\oiint_S\) với \(\iiint_V\).

---

## 4. So sánh và tổng hợp: Ba loại tích phân kín

| Loại | Ký hiệu | Miền | Vi phân | Đại lượng đo | Định lý liên kết |
|---|---|---|---|---|---|
| Đường kín (trường vector) | \(\oint_C \vec{F}\cdot d\vec{r}\) | Đường cong kín \(C\) | \(d\vec{r}(t)\) | Hoàn lưu | Stokes: \(\oint_C = \iint_S (\nabla\times\vec{F})\cdot d\vec{A}\) |
| Đường kín (trường vô hướng) | \(\oint_C f\,ds\) | Đường cong kín \(C\) | \(ds(t)\) | Tổng giá trị vô hướng | Không có định lý "đẹp" tương đương |
| Mặt kín (trường vector) | \(\oiint_S \vec{F}\cdot d\vec{A}\) | Mặt kín \(S = \partial V\) | \(d\vec{A}(t)\) | Thông lượng | Gauss: \(\oiint_S = \iiint_V \nabla\cdot\vec{F}\,dV\) |
| Mặt kín (trường vô hướng) | \(\oiint_S f\,dA\) | Mặt kín \(S\) | \(dA(t)\) | Tổng giá trị vô hướng | Không có định lý "đẹp" tương đương |

**Nhận xét:** Chỉ có hai loại tích phân kín **có định lý liên kết mạnh** là tích phân đường kín của trường vector (Stokes) và tích phân mặt kín của trường vector (Gauss). Hai loại còn lại (trường vô hướng) ít quan trọng trong Vật lý lý thuyết, dù vẫn xuất hiện trong các bài toán cụ thể (ví dụ tính tổng điện tích trên mặt).

---

## 5. Những cạm bẫy thường gặp

### 5.1. Nhầm lẫn giữa \(\oint\) và \(\int\)

Ký hiệu \(\oint\) **không** có nghĩa là "tích phân đặc biệt" hay "tích phân có tính chất khác". Nó chỉ là \(\int\) trên miền kín. Mọi quy tắc tính tích phân thông thường vẫn áp dụng. Cạm bẫy là: nhiều tài liệu viết \(\oint\) mà không nói rõ miền kín là gì, dẫn đến người đọc tưởng \(\oint\) là một phép toán mới.

### 5.2. Nhầm lẫn giữa "kín" và "bảo toàn"

Một đường cong kín **không** có nghĩa là trường được tích phân là bảo toàn. Tích phân đường kín của một trường **không bảo toàn** vẫn có thể khác 0 (đó chính là hoàn lưu). Ngược lại, tích phân đường kín của trường bảo toàn luôn bằng 0 — nhưng điều này là **hệ quả** của tính bảo toàn, không phải định nghĩa của "kín".

### 5.3. Nhầm lẫn giữa \(\oiint\) và \(\iint\)

\(\oiint\) chỉ dùng cho mặt kín. Nếu mặt có biên (hở), phải dùng \(\iint\). Viết \(\oiint\) cho một mặt hở là sai về ký hiệu, và có thể dẫn đến hiểu nhầm về định lý được áp dụng (Stokes vs Gauss).

### 5.4. Quên hướng pháp tuyến

Với mặt kín, pháp tuyến **phải hướng ra ngoài**. Nếu quên quy ước này, kết quả có thể sai dấu. Với mặt hở, hướng pháp tuyến phải nhất quán với hướng của biên theo quy tắc bàn tay phải (cho Stokes).

### 5.5. Nhầm lẫn giữa tích phân đường kín của \(\vec{F}\cdot d\vec{r}\) và của \(f\,ds\)

Hai loại này có ký hiệu gần giống nhau (\(\oint_C\)) nhưng bản chất khác nhau:
- \(\oint_C \vec{F}\cdot d\vec{r}\): tích phân 1-dạng, có thể âm/dương/0, đo hoàn lưu.
- \(\oint_C f\,ds\): tích phân theo độ dài cung, luôn không âm nếu \(f\ge 0\), đo tổng giá trị vô hướng.

Luôn đọc **vi phân** (\(d\vec{r}\) hay \(ds\)) để phân biệt.

### 5.6. Điều kiện đơn liên trong định lý Stokes

Định lý Stokes \(\oint_C \vec{F}\cdot d\vec{r} = \iint_S (\nabla\times\vec{F})\cdot d\vec{A}\) đúng khi \(S\) là mặt **đơn liên** (không có lỗ) và \(C = \partial S\). Nếu \(S\) có lỗ (ví dụ hình xuyến), định lý vẫn đúng nhưng phải cẩn thận với hướng và với việc \(C\) có thể gồm nhiều thành phần. Trong Vật lý Đại cương, ta thường giả thiết \(S\) đơn liên, nhưng cần biết giả thiết này.

### 5.7. Tích phân kín và "tính bất biến dưới phép đổi biến"

Tích phân kín **không** bất biến dưới mọi phép đổi biến tùy ý — nó chỉ bất biến dưới các phép đổi biến **bảo toàn hướng** (orientation-preserving). Nếu đổi biến làm đảo hướng (ví dụ đổi từ \(t\) sang \(-t\)), tích phân đường kín đổi dấu. Đây là lý do tại sao hướng của đường cong và hướng của pháp tuyến phải được theo dõi cẩn thận.

---

## 6. Tổng kết

Tích phân kín là tích phân trên một miền **không có biên** (đường cong kín hoặc mặt kín). Nó có ba đặc điểm cốt lõi:

1. **Ký hiệu \(\oint\) / \(\oiint\)** chỉ là \(\int\) với miền kín — không phải phép toán mới.
2. **Ý nghĩa vật lý:** tích phân đường kín của trường vector đo **hoàn lưu** (circulation); tích phân mặt kín của trường vector đo **thông lượng** (flux).
3. **Hai định lý liên kết:** Stokes (\(\oint_C = \iint_S \nabla\times\vec{F}\cdot d\vec{A}\)) và Gauss (\(\oiint_S = \iiint_V \nabla\cdot\vec{F}\,dV\)) — là cầu nối giữa tích phân trên biên và tích phân trên miền.

Trong Vật lý Đại cương, tích phân kín xuất hiện chủ yếu trong **bốn phương trình Maxwell dạng tích phân** (Faraday, Ampère–Maxwell, Gauss điện, Gauss từ), trong các bài toán **công của lực bảo toàn** (hoàn lưu bằng 0), và trong các bài toán **thông lượng** (điện, từ, chất lưu). Hiểu đúng bản chất "kín" của miền là chìa khóa để không bị nhầm lẫn giữa các loại tích phân và giữa các định lý liên kết chúng.
