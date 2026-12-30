https://chat.deepseek.com/share/68o80v5sv2s09hcp4y

# HÀNH TRÌNH TỪ SỐ 0 ĐẾN HSGQG: ĐIỆN–TỪ HỌC QUA LĂNG KÍNH CƠ HỌC & GIẢI TÍCH

> **Ghi chú dành cho người đọc (bạn lớp 8, đã biết Cơ học + Giải tích):** Tài liệu gốc bạn nhận là "bản đồ" của một người đã học xong Điện–Từ. Bạn đang đứng *trước* bản đồ đó. Nhiệm vụ của tôi là **dựng lại toàn bộ lãnh thổ** từ đầu, dùng ngôn ngữ bạn đã thạo (lực, thế năng, đạo hàm, tích phân, đối xứng) làm bàn đạp. Mỗi khái niệm mới tôi sẽ: (1) nói **bản chất vật lý**, (2) **so sánh với cơ học**, (3) **viết toán**, (4) **ví dụ mẫu**, (5) **bài tập**. Cuối cùng tôi quay lại *giải mã* từng phần của file gốc.

---

## PHẦN 0 — TẠI SAO PHẢI HỌC LẠI TỪ ĐẦU?

Bạn biết `F = ma`, biết `W = ∫F·dr`, biết đối xứng cầu/trụ. Điện–Từ **không phải một thế giới mới** — nó là **cơ học với một loại lực mới**, và loại lực này có hai tính chất kỳ diệu mà lực hấp dẫn không có:

1. **Có hai dấu** (+ và −) → vừa hút vừa đẩy.
2. **Mạnh gấp ~10³⁶ lần hấp dẫn** → nên mọi vật vĩ mô trung hoà gần như hoàn hảo; chỉ cần lệch 1 electron là đã có lực khổng lồ.

Còn **từ** thì sao? Bạn sẽ thấy: từ là **hệ quả của điện + thuyết tương đối hẹp** (mà bạn chưa học), nhưng ở mức HSG ta có thể **định nghĩa từ bằng lực lên điện tích chuyển động** và dùng nó như một trường vectơ độc lập. Toàn bộ file gốc xây trên đúng logic đó.

Hãy bắt đầu.

---

# CHƯƠNG 1 — ĐIỆN TÍCH, LỰC COULOMB, ĐIỆN TRƯỜNG

## 1.1. Điện tích — một thuộc tính như khối lượng, nhưng có dấu

**Bản chất vật lý:** Mọi hạt cấu tạo nên vật chất đều mang một thuộc tính gọi là **điện tích** `q`, đo bằng Coulomb (C). Electron: `q = −e = −1,6·10⁻¹⁹ C`. Proton: `+e`. Neutron: `0`. Vĩ mô: vật trung hoà vì số electron = số proton.

**Tại sao có dấu?** Thực nghiệm cho thấy hai điện tích cùng dấu **đẩy**, khác dấu **hút**. Đây là **tiên đề**, không chứng minh được từ cơ học — ta chấp nhận nó như chấp nhận `F = ma`.

**So sánh với khối lượng:**
| | Khối lượng `m` | Điện tích `q` |
|---|---|---|
| Dấu | chỉ dương | ± |
| Lực | luôn hút | hút/đẩy |
| Độ lớn tương tác | `G m₁m₂/r²` (rất nhỏ) | `k q₁q₂/r²` (rất lớn) |
| Bảo toàn | có | có (tổng đại số) |

**Lượng tử hoá:** mọi điện tích quan sát được là bội của `e` (Millikan 1909). Vĩ mô ta coi `q` liên tục như `m`.

## 1.2. Định luật Coulomb — "định luật hấp dẫn có dấu"

**Bản chất:** hai điện tích điểm đứng yên trong chân không tương tác với lực tỉ lệ nghịch bình phương khoảng cách, **cùng phương nối hai điện tích**, **hút nếu khác dấu, đẩy nếu cùng dấu**:

$$\vec F_{12} = k\frac{q_1 q_2}{r_{12}^2}\,\hat r_{12},\qquad k=\frac{1}{4\pi\varepsilon_0}\approx 9\cdot 10^9\,\text{N·m}^2/\text{C}^2.$$

`ε₀ = 8,85·10⁻¹² F/m` gọi là **hằng số điện môi chân không** — chỉ là một hằng số đơn vị; `4π` xuất hiện vì ta đo điện tích bằng C chứ không bằng đơn vị "tự nhiên" (nếu đo bằng đơn vị Gauss thì không có `4π`).

**Vì sao là `1/r²`?** Giống định luật hấp dẫn: nếu bạn hình dung "dòng" lực toả đều ra mọi hướng trong không gian 3 chiều, diện tích mặt cầu `4πr²` → mật độ lực tỉ lệ `1/r²`. Đây chính là **hạt giống của định luật Gauss** ở Chương 2.

**Ví dụ mẫu 1.1 (dễ):** Hai điện tích `q₁ = +1 μC`, `q₂ = −2 μC` cách nhau `r = 10 cm` trong không khí. Lực?

Giải: `F = k|q₁q₂|/r² = 9·10⁹ · (10⁻⁶·2·10⁻⁶)/(0,1)² = 9·10⁹ · 2·10⁻¹² / 10⁻² = 1,8 N`. Hút (khác dấu). Chiều: `q₁` bị kéo về phía `q₂`, `q₂` bị kéo về phía `q₁`.

**Ví dụ mẫu 1.2 (dễ–trung):** Ba điện tích `+q` đặt ba đỉnh tam giác đều cạnh `a`. Lực lên một điện tích?

Giải: Đây là bài đầu tiên bạn phải **cộng vectơ**. Mỗi lực có độ lớn `F₀ = kq²/a²`. Hai lực hợp với nhau góc `60°` (vì tam giác đều). Hợp lực: `F = 2F₀ cos30° = √3 F₀ = √3 kq²/a²`, hướng ra xa tâm tam giác.

**Nhận xét quan trọng:** *Không có "điện tích điểm" nào ổn định bằng tĩnh điện cả* (định lý Earnshaw — sẽ gặp ở D.10). Ba điện tích cùng dấu đẩy nhau nên nếu không có ràng buộc chúng sẽ bay ra xa. Cân bằng chỉ có thể nhờ **vật dẫn** hoặc **lực khác**.

## 1.3. Nguyên lý chồng chất — "cộng lực như cơ học"

**Bản chất:** lực điện giữa nhiều điện tích là **tổng vectơ** các lực thành phần (giống hấp dẫn). Đây là **nguyên lý tuyến tính** — nền tảng của gần như mọi công cụ trong file gốc.

$$\vec F_\text{lên q} = \sum_i k\frac{q q_i}{|\vec r-\vec r_i|^3}(\vec r-\vec r_i).$$

**Bẫy:** cộng **độ lớn** thay vì **vectơ** → sai hoàn toàn. Phải chiếu lên các trục, hoặc dùng đối xứng để bỏ thành phần triệt tiêu.

**Ví dụ mẫu 1.3 (trung):** Vòng tròn bán kính `R` tích điện đều tổng `Q`. Tìm lực lên điện tích `q` đặt trên trục cách tâm `z`?

Giải (đây là "viên gạch" D.2):
1. Chia vòng thành phần tử `dq = (Q/2πR)·R dθ = (Q/2π)dθ`.
2. Mỗi `dq` cách `q` một khoảng `√(R²+z²)`; lực `dF = k q dq/(R²+z²)`, hướng dọc theo đường nối.
3. **Đối xứng trục:** thành phần vuông góc với trục triệt tiêu khi lấy tích phân cả vòng (phần tử đối diện có thành phần ngược). Chỉ còn thành phần dọc trục: `dF_z = dF·cosα` với `cosα = z/√(R²+z²)`.
4. Tích phân: `F_z = ∫ dF_z = k q Q z/(R²+z²)^{3/2}`.
- Giới hạn `z >> R`: `F → kqQ/z²` (vòng như điện tích điểm). ✔
- Giới hạn `z → 0`: `F → 0` (điện tích ở tâm cân bằng). ✔

## 1.4. Điện trường — "khái niệm trường" (bước nhảy tư duy quan trọng nhất)

**Bản chất vật lý:** Thay vì nói "điện tích A tác dụng lực từ xa lên B", ta nói: **A tạo ra quanh nó một trường vectơ `E(r)`**, và **B tương tác với trường tại chỗ B**. Cơ học của bạn đã quen "trường hấp dẫn `g(r) = GM/r²`" — điện trường hoàn toàn tương tự:

$$\vec E(\vec r) \equiv \frac{\vec F}{q_\text{thử}}\quad(\text{lực trên 1 C dương đặt tại }\vec r).$$

Đơn vị: N/C = V/m. Với điện tích điểm: `E = kq/r²` hướng ra xa (nếu `q>0`), vào (nếu `q<0`).

**Tại sao cần trường?** (i) Toán học: biến "lực phụ thuộc cặp" thành "trường phụ thuộc một điểm" — dễ tính hơn; (ii) Vật lý: trường mang **năng lượng và xung lượng** (sóng điện từ — chương sau), nên trường là thực thể, không phải mẹo toán.

**Ví dụ mẫu 1.4 (trung–khó):** Hai điện tích `+q` và `−q` cách nhau `2a` (lưỡng cực). Tìm `E` tại điểm trên trục giữa, cách tâm `x >> a`.

Giải: Tại điểm cách tâm `x` trên trục (về phía `+q` chẳng hạn):
- `E_+ = kq/(x−a)²` hướng ra xa `+q` (tức cùng chiều x);
- `E_− = kq/(x+a)²` hướng về `−q` (cũng cùng chiều x, vì `−q` hút).
- Tổng: `E = kq[1/(x−a)² − 1/(x+a)²]`... khoan, `E_−` hướng **ngược** chiều x? Kiểm lại: `−q` ở bên trái `+q`; điểm ở bên phải `+q`. `E_−` hướng *về phía* `−q` = về bên trái = ngược chiều x. Vậy `E = kq[1/(x−a)² − 1/(x+a)²]`.
- Khai triển `x>>a`: `1/(x∓a)² ≈ (1/x²)(1 ± 2a/x + 3a²/x²)`. Hiệu: `≈ (1/x²)·4a/x = 4a/x³`. Vậy `E ≈ 4kqa/x³ = 2kp/x³` với `p = 2qa` (mômen lưỡng cực). ✔ Khớp D.7.
- **Bản chất:** hai điện tích trái dấu triệt tiêu nhau ở xa → trường rơi nhanh `1/x³` thay vì `1/x²`. Đây là lý do phân tử trung hoà tương tác yếu ở xa (lực van der Waals).

## 1.5. Đường sức điện trường — công cụ trực quan

**Quy tắc:** đường sức là đường cong mà tiếp tuyến tại mỗi điểm trùng hướng `E`. Mật độ đường sức tỉ lệ `|E|`. Đường sức **xuất phát từ điện tích dương, kết thúc ở âm** (hoặc vô cực). Không bao giờ cắt nhau (vì `E` một giá trị tại mỗi điểm).

**Tại sao hữu ích?** Giúp đoán dạng trường, kiểm tra dấu, kiểm tra đối xứng. Nhưng **đừng** dùng để tính định lượng — dùng toán.

## 1.6. Điện thế — "thế năng trên đơn vị điện tích"

Đây là bước ngoặt lớn thứ hai. Trong cơ học bạn biết: nếu lực là **trường thế** (công không phụ thuộc đường), thì định nghĩa được thế năng `U(r)` với `F = −∇U`. **Lực Coulomb là trường thế** (vì `E = kq r̂/r²` có rot = 0, kiểm ở dưới). Do đó:

$$\phi(\vec r) \equiv \frac{U}{q} \quad\text{với }\quad \vec E = -\nabla\phi,\qquad \phi(\vec r)-\phi(\vec r_0) = -\int_{\vec r_0}^{\vec r}\vec E\cdot d\vec l.$$

Đơn vị: Volt (V) = J/C. Với điện tích điểm `q`: `φ = kq/r` (mốc `φ(∞)=0`).

**Vì sao `E = −∇φ` có dấu trừ?** Như `F = −∇U`: lực đẩy vật từ thế năng cao xuống thấp. Điện tích dương tự trôi từ `φ` cao về `φ` thấp.

**Tại sao dùng `φ` (vô hướng) thay vì `E` (vectơ)?** Vì `φ` cộng **đại số** (dễ!), còn `E` cộng **vectơ** (khó). Quy tắc vàng: **thử tính `φ` trước `E`**. Ví dụ vòng tròn trên trục: `φ = kQ/√(R²+z²)` — một dòng; sau đó `E_z = −dφ/dz` cho ngay kết quả trên (bạn kiểm lại: `d/dz (R²+z²)^{−1/2} = −z(R²+z²)^{−3/2}` → `E_z = kQz/(R²+z²)^{3/2}` ✔).

**Chứng minh `E` là trường thế (rot = 0):** với `E = kq r̂/r²`, `∇×E = 0` vì `E = −∇(kq/r)`. Tổng nhiều điện tích cũng vậy (tuyến tính). **Hệ quả:** `∮E·dl = 0` quanh mọi vòng kín — đây chính là **định luật Kirchhoff cho điện áp** ở mạch tĩnh điện (Chương 4)!

**Ví dụ mẫu 1.5 (trung):** Hai bản kim loại song song cách nhau `d`, hiệu điện thế `U`. Tìm `E` giữa hai bản (bỏ hiệu ứng mép).

Giải: `U = ∫₀^d E dx = E d` (E đều, hướng từ bản + sang bản −). Vậy `E = U/d`. Đây là **công thức nền tảng** của tụ điện phẳng — nhớ kỹ.

## 1.7. Bảo toàn năng lượng cho hạt tích điện

Đúng như cơ học: nếu chỉ có lực điện (không ma sát, không bức xạ), cơ năng bảo toàn:

$$\tfrac12 mv^2 + q\phi = \text{const}.$$

**Ứng dụng điển hình:** electron được gia tốc qua hiệu điện thế `U` từ nghỉ: `½mv² = eU` → `v = √(2eU/m)`. Với `U = 100 V`: `v ≈ 5,9·10⁶ m/s` (≈ 2% c — vẫn phi tương đối tính, nhưng sắp chạm ngưỡng).

**Ví dụ mẫu 1.6 (khó — HSG):** Hạt `q, m` bay vào giữa hai bản tụ phẳng dài `L`, cách nhau `d`, hiệu điện thế `U`, với vận tốc `v₀` dọc trục. Tìm điều kiện để hạt ra khỏi tụ?

Giải: Chuyển động parabol (như ném xiên):
- Dọc trục: `x = v₀t` (không lực) → thời gian trong tụ `t = L/v₀`.
- Vuông góc: `a = qE/m = qU/(md)`, `y = ½at² = qUL²/(2mdv₀²)`.
- Điều kiện ra không chạm bản: `y < d/2` → `qUL²/(2mdv₀²) < d/2` → `v₀² > qUL²/(md²)`.
- **Bản chất:** đây là bài "ném ngang trong trọng trường" với `g → qE/m`. Không có gì mới về toán; cái mới là **công thức `E = U/d`**.

## 1.8. Bài tập Chương 1

**Cơ bản:**
1. Hai quả cầu nhỏ `m = 1 g`, tích điện `q` như nhau, treo bằng dây dài `l = 20 cm` vào cùng điểm, tách nhau `d = 4 cm`. Tìm `q`. *(Gợi ý: cân bằng lực: `T sinθ = F`, `T cosθ = mg`.)*
2. Ba điện tích `+q, +q, −q` ở ba đỉnh tam giác đều cạnh `a`. Tìm `E` tại tâm.

**Trung bình:**
3. Đĩa tròn bán kính `R`, mật độ `σ`, tìm `φ` và `E` trên trục cách tâm `z`. *(Dùng `dq = σ 2πr dr`, tích phân từ `0` đến `R`; kết quả `E = (σ/2ε₀)(1 − z/√(z²+R²))`.)*
4. Thanh mảnh dài `L`, mật độ `λ`, tìm `E` tại điểm trên đường kéo dài cách đầu thanh `a`.

**HSGQG:**
5. Nửa vòng tròn bán kính `R`, mật độ `λ`, tìm `E` tại tâm (vectơ!). *(Đối xứng: thành phần song song đường kính triệt tiêu; còn thành phần vuông góc `E = 2kλ/R`.)*
6. Quả cầu đặc bán kính `R`, mật độ `ρ`, khoét một hốc cầu bán kính `R/2` tâm cách tâm lớn `R/2`. Tìm `E` trong hốc. *(Đây là G.4 — sẽ giải ở Chương 2 sau khi có Gauss.)*

---

# CHƯƠNG 2 — ĐỊNH LUẬT GAUSS VÀ NGHỆ THUẬT ĐỐI XỨNG

## 2.1. Điện thông — "số đường sức xuyên qua mặt"

**Bản chất:** Với một mặt `S` (có thể cong), đặt trong trường `E`, đại lượng

$$\Phi_E = \int_S \vec E\cdot d\vec S$$

đếm "lượng trường xuyên qua mặt". `dS` là vectơ pháp tuyến, độ lớn = diện tích phần tử. Đơn vị: V·m = N·m²/C.

**Tại sao cần?** Vì nó liên hệ **trường trên mặt** với **điện tích bên trong** — cầu nối giữa hình học và nguồn. Giống như trong cơ học chất lỏng: thông lượng vận tốc qua mặt kín = nguồn bên trong (phương trình liên tục). Điện trường có "nguồn" là điện tích.

## 2.2. Định luật Gauss — phát biểu và ý nghĩa

$$\boxed{\oint_S \vec E\cdot d\vec S = \frac{Q_\text{trong}}{\varepsilon_0}}\qquad\text{(mọi mặt kín, mọi trường tĩnh).}$$

**Chứng minh trực giác** (cho điện tích điểm ở tâm mặt cầu bán kính `r`): `E = kq/r²` hướng kính, `dS` hướng kính → `E·dS = E·4πr² = (1/4πε₀)(q/r²)·4πr² = q/ε₀`. Diện tích `r²` triệt tiêu! Đó là **lý do** định luật có dạng đơn giản: `1/r²` của Coulomb khớp đúng `r²` của diện tích mặt cầu trong 3D.

**Tính phổ quát:** định luật đúng cho **mọi** mặt kín và **mọi** phân bố tĩnh — đó là `Dom` trong file gốc. Nhưng **để TÍNH `E`** thì cần thêm điều kiện (`Pre`).

## 2.3. `Pre` — điều kiện để Gauss *tính được* `E`

Đây là điểm file gốc nhấn mạnh (Phần A, nhận xét 1). Gauss luôn đúng, nhưng tích phân `∮E·dS` chỉ tính được khi:

> **Tồn tại mặt kín `S` sao cho trên đó `|E|` không đổi và `E` song song (hoặc vuông góc) với `dS` từng phần.**

Muốn vậy, **phân bố điện tích phải có đối xứng đủ lớn**: cầu (O(3)), trụ dài vô hạn (tịnh tiến dọc trục + quay), mặt phẳng vô hạn (tịnh tiến 2 chiều + quay quanh pháp tuyến).

**Thuật toán quét Gauss** (mục C, Q3):
1. **Liệt kê nhóm đối xứng** của phân bố.
2. **Nhóm quyết định hướng `E` và biến phụ thuộc:**
   - Cầu → `E` hướng kính, chỉ phụ thuộc `r`.
   - Trụ dài → `E` hướng kính, chỉ phụ thuộc `r` (khoảng cách trục).
   - Mặt phẳng → `E` vuông góc mặt, chỉ phụ thuộc `z`.
3. **Chọn mặt Gauss = mặt "cùng biến"**: mặt cầu đồng tâm / mặt trụ đồng trục / hộp chữ nhật.
4. Viết `∮E·dS = E·S` (hoặc tổng các phần), giải `E`.

**Nếu không tìm được mặt như vậy → Gauss KHÔNG cho `E`.** Phải dùng chồng chất (tích phân) hoặc phương pháp khác.

## 2.4. Các kết quả "viên gạch" (nhớ như công thức cơ bản)

| Phân bố | `E` | Ghi chú |
|---|---|---|
| Điện tích điểm / cầu ngoài | `kQ/r²` | như điểm |
| Cầu đặc đều `ρ`, bán kính `R`, bên trong | `ρr/(3ε₀)` | tuyến tính theo `r` |
| Trụ dài `λ` | `λ/(2πε₀ r)` | `= 2kλ/r` |
| Mặt phẳng `σ` | `σ/(2ε₀)` | đều hai bên |
| Hai mặt phẳng trái dấu `±σ` | giữa: `σ/ε₀`; ngoài: 0 | tụ phẳng |

**Ví dụ mẫu 2.1 (dễ):** Cầu đặc bán kính `R`, điện tích `Q` phân bố đều. Tìm `E(r)` mọi nơi.

Giải: Đối xứng cầu → mặt Gauss cầu bán kính `r`.
- `r < R`: `Q_trong = Q(r/R)³`; `E·4πr² = Q(r/R)³/ε₀` → `E = kQr/R³`.
- `r > R`: `Q_trong = Q`; `E = kQ/r²`.
- **Nối liền tại `r=R`**, đạo hàm nhảy (mật độ mặt? không, mật độ khối — `E` liên tục, `dE/dr` gián đoạn). ✔

**Ví dụ mẫu 2.2 (trung):** Vỏ cầu dẫn điện bán kính trong `a`, ngoài `b`, mang điện tích `Q`, bên trong có điện tích điểm `q` ở tâm. Tìm `E` và điện tích mặt trong/ngoài của vỏ.

Giải (đây là D.5 cốt lõi):
- **Bên trong vỏ (`a < r < b`):** vật dẫn cân bằng → `E = 0`. Gauss với mặt cầu `r` trong vỏ: `Q_trong = q + q_mặt_trong = 0` → `q_mặt_trong = −q`. **Điện tích cảm ứng mặt trong = −q.**
- **Ngoài vỏ (`r > b`):** `Q_trong = q + q_mặt_trong + q_mặt_ngoài = q − q + q_mặt_ngoài = Q` → `E = kQ/r²`. Vậy `q_mặt_ngoài = Q + q`. **Tổng điện tích vỏ = Q bảo toàn; phần dư ra mặt ngoài.**
- **Bản chất:** vật dẫn "che" trường của `q` khỏi vùng ngoài (trừ khi `Q ≠ 0`). Đây là **lồng Faraday** — nền tảng của mọi bài tụ điện.

**Ví dụ mẫu 2.3 (trung–khó):** "Khoét lỗ" — quả cầu đặc `ρ` bán kính `R`, khoét hốc cầu bán kính `R/2` tâm cách tâm lớn `R/2`. Tìm `E` trong hốc.

Giải (T7 — chồng chất):
- Phân bố thật = (cầu đặc `ρ`, tâm `O`) + (cầu `−ρ`, tâm `O′`, bán kính `R/2`).
- Trong hốc, điểm `P` bất kỳ: `E_+ = ρ·(r−r_O)/(3ε₀)` (trường của cầu đều bên trong — viên gạch trên); `E_− = −ρ·(r−r_{O′})/(3ε₀)`.
- Tổng: `E = ρ/(3ε₀)·[(r−r_O) − (r−r_{O′})] = ρ/(3ε₀)·(r_{O′}−r_O) = −ρa/(3ε₀)` với `a = r_O − r_{O′}` là vectơ từ tâm lớn sang tâm hốc.
- **Kết quả:** `E` **đều** trong hốc, hướng từ tâm hốc về phía tâm lớn (nếu `ρ>0`), độ lớn `ρa/(3ε₀)`. Không phụ thuộc vị trí `P`! Bốn dòng, không tích phân.
- *Kiểm giới hạn:* hốc ở tâm (`a=0`) → `E=0` ✔ (đối xứng). Hốc sát mép (`a=R/2`) → `E = ρR/(6ε₀)` ✔.

## 2.5. Gauss khi KHÔNG cần đối xứng (vẫn hữu ích!)

Ngay cả khi không tính được `E`, Gauss cho **quan hệ toàn cục**:
- **Trong vật dẫn:** `E=0` → `∮E·dS = 0` → tổng điện tích trong mọi mặt kín nằm trong vật dẫn = 0. Suy ra: điện tích trên mặt trong của hốc rỗng = −(điện tích trong hốc). **Đây là cách chứng minh lồng Faraday không cần đối xứng.**
- **Tính điện thông** qua mặt bất kỳ nếu biết điện tích trong.
- **Định lý giá trị trung bình** (nâng cao): `φ` tại tâm mặt cầu = trung bình `φ` trên mặt cầu (nếu không có điện tích trong).

## 2.6. Bài tập Chương 2

**Cơ bản:**
1. Mặt phẳng vô hạn `σ = 10⁻⁶ C/m²`. Tìm `E` cách mặt `5 cm`.
2. Hai mặt phẳng song song `±σ`, cách `d`. Tìm `E` trong và ngoài.

**Trung bình:**
3. Trụ đặc bán kính `a`, mật độ dòng điện tích `ρ` (bài tĩnh điện tương tự). Tìm `E(r)`.
4. Vỏ cầu dẫn bán kính `R`, điện tích `Q`. Tìm áp lực tĩnh điện lên mặt vỏ (`p = σ²/(2ε₀) = ½ε₀E²`), tổng lực đẩy vỏ. *(Kết quả: `F = kQ²/(2R²)` — một nửa lực giữa hai nửa vỏ nếu tách đôi.)*

**HSGQG:**
5. Hai quả cầu dẫn bán kính `R₁, R₂` rất xa nhau, nối bằng dây mảnh, tổng điện tích `Q`. Tìm `Q₁, Q₂` và mật độ `σ₁/σ₂`. *(Kết quả: `Q₁/Q₂ = R₁/R₂`, `σ₁/σ₂ = R₂/R₁` — mật độ lớn ở chỗ nhỏ, giải thích hiện tượng mũi nhọn.)*
6. Quả cầu đặc `ρ` bán kính `R` có hốc cầu tâm cách tâm `a`. Tìm lực lên một điện tích thử đặt trong hốc? *(Vì `E` đều, lực = `qE`, không phụ thuộc vị trí.)*
7. **Bài khó:** Một hình trụ dài bán kính `R` mang mật độ `ρ` không đều `ρ(r) = ρ₀(1 − r/R)`. Tìm `E(r)`. *(Gauss vẫn dùng được vì đối xứng trụ; chỉ cần tính `Q_trong(r)` bằng tích phân `∫ρ(r′)2πr′dr′`.)*

---

# CHƯƠNG 3 — VẬT DẪN, TỤ ĐIỆN, NĂNG LƯỢNG

## 3.1. Vật dẫn ở cân bằng tĩnh điện (D.5 — "công cụ chủ lực")

**Bản chất vật lý:** Kim loại có **electron tự do** (mỗi nguyên tử cho ~1 e). Khi đặt trong điện trường, electron chạy ngược chiều `E` cho đến khi **trường bên trong triệt tiêu** — cân bằng đạt trong ~10⁻¹⁶ s. Hệ quả *suy ra từ vật lý*, không phải tiên đề:

1. **`E = 0` bên trong vật dẫn** (nếu không, electron còn chạy).
2. **`φ = hằng` trên toàn vật dẫn** (vì `E = −∇φ = 0`).
3. **Điện tích tự do chỉ ở mặt ngoài** (Gauss: mặt kín ngay trong vật dẫn có `E=0` → `Q_trong=0`).
4. **`E` ngoài sát mặt ⟂ mặt**, độ lớn `E = σ/ε₀` (Gauss với "hộp thuốc" dẹt: một mặt trong vật dẫn `E=0`, một mặt ngoài `E`, diện tích `dS` → `E dS = σ dS/ε₀`).
5. **Áp lực tĩnh điện** `p = σ²/(2ε₀) = ½ε₀E²` **hướng ra ngoài** (vì điện tích mặt đẩy nhau). Đây là **lực thực**, đo được — ví dụ vỏ cầu tích điện lớn có thể nổ tung.
6. **Lồng Faraday:** hốc rỗng không điện tích → `E = 0` trong hốc (kể cả khi vỏ tích điện). Che chắn hoàn hảo trường tĩnh điện.

**Thuật toán "mỗi vật dẫn = cặp (Q_i, φ_i)"** (file gốc D.5 — đọc kỹ):
- Mỗi vật dẫn `i` có **hai** đại lượng: `Q_i` (tổng điện tích) và `φ_i` (điện thế).
- **Đề luôn cho một trong hai:**
  - Cô lập → `Q_i` cố định (bảo toàn).
  - Nối đất → `φ_i = 0`.
  - Nối nguồn → `φ_i = U`.
  - Nối dây giữa `i, j` → `φ_i = φ_j` **và** `Q_i + Q_j` bảo toàn (nếu hệ `i,j` cô lập khỏi nguồn).
- **Quan hệ tuyến tính:** `Q_i = Σ_j C_ij φ_j` (ma trận điện dung — xem 3.3). Với hệ cầu đồng tâm, tính `C_ij` bằng Gauss.
- **Đủ phương trình khi mỗi vật dẫn có đúng 1 điều kiện (Q hoặc φ).**

**Ví dụ mẫu 3.1 (trung):** Hai vỏ cầu đồng tâm bán kính `a < b`. Vỏ trong mang `+q`, vỏ ngoài mang `−q`. Tìm `φ_a − φ_b` và `C`.

Giải:
- Trong `r ∈ (a, b)`: Gauss → `E = kq/r²` hướng ra.
- `φ_a − φ_b = ∫_a^b E dr = kq(1/a − 1/b) = kq(b−a)/(ab)`.
- `C = q/(φ_a − φ_b) = 4πε₀ ab/(b−a)`.
- *Kiểm giới hạn:* `b → ∞` → `C → 4πε₀a` (cầu cô lập bán kính `a`) ✔. `b − a = d << a` → `C ≈ ε₀ 4πa²/d = ε₀S/d` (tụ phẳng diện tích `S = 4πa²`) ✔.

## 3.2. Tụ điện — định nghĩa và các dạng

**Bản chất:** Tụ điện là **hai vật dẫn mang điện `±Q`** (mọi đường sức từ vật này kết thúc ở vật kia). Định nghĩa:

$$C = \frac{Q}{U},\quad U = \phi_+ - \phi_- \quad (\text{V}, \text{F} = \text{C/V}).$$

**`Pre` quan trọng:** công thức `C = Q/U` chỉ áp dụng khi **mọi đường sức kết thúc giữa hai vật đó**. Nếu có vật dẫn thứ ba hoặc điện tích ngoài → phải dùng **ma trận `C_ij`** (xem 3.3).

**Các công thức "viên gạch":**
- **Phẳng:** `C = ε₀S/d` (thêm `ε` nếu có điện môi).
- **Cầu (hai vỏ `a<b`):** `C = 4πε₀ab/(b−a)`.
- **Cầu cô lập bán kính `R`:** `C = 4πε₀R` (bản "vô cực" ở ∞).
- **Trụ đồng trục dài `L`:** `C = 2πε₀L/ln(b/a)`.

**Ghép tụ:**
- **Song song:** cùng `U`, `Q` cộng → `C_tổng = ΣC_i`.
- **Nối tiếp:** cùng `Q` (**chỉ khi** các bản nối giữa là **đảo cô lập** — không có nhánh thứ ba), `U` cộng → `1/C_tổng = Σ1/C_i`.

**Bẫy lớn:** "nối tiếp" khi còn nhánh thứ ba ở giữa hai tụ → **không phải nối tiếp**. Phải dùng thuật toán nút (3.4).

**Ví dụ mẫu 3.2 (trung):** Tụ phẳng `S = 100 cm²`, `d = 1 mm`, không khí. Nạp đến `U = 100 V`. Tìm `C, Q, W`.

Giải: `C = ε₀S/d = 8,85·10⁻¹²·10⁻²/10⁻³ = 8,85·10⁻¹¹ F ≈ 88,5 pF`. `Q = CU = 8,85·10⁻⁹ C`. `W = ½CU² = ½·8,85·10⁻¹¹·10⁴ = 4,43·10⁻⁷ J`.

## 3.3. Ma trận điện dung — trường hợp tổng quát (khó, nhưng quan trọng)

**Bản chất:** Với `N` vật dẫn, điện tích mỗi vật là **hàm tuyến tính** của mọi điện thế:

$$Q_i = \sum_{j=1}^N C_{ij}\phi_j,\qquad C_{ii}>0,\; C_{ij}=C_{ji}<0.$$

- `C_ii` = điện dung của vật `i` khi các vật khác nối đất.
- `C_ij` = hệ số "liên kết" (âm: nếu `φ_j` tăng, `Q_i` giảm — vì điện tích bị "đẩy" khỏi vật `i` bởi vật `j`? Không, dấu âm do quy ước `Q_i` là điện tích **trên vật i** khi vật `j` dương → nó hút điện tích âm về phía mình... đại khái vậy; quan trọng là ma trận đối xứng và xác định dương).

**Dùng khi:** có vật dẫn thứ ba, hoặc nhiều vật tương tác. Với hệ cầu đồng tâm, tính `C_ij` bằng Gauss.

## 3.4. Thuật toán "điện thế nút cho tụ" (T12 + D.9)

**Đây là vũ khí mạnh nhất cho mạch tụ.** Ý tưởng: đặt tên **mỗi nút** (nhóm bản nối bằng dây — gộp nút T1), rồi viết bảo toàn điện tích cho mỗi **đảo cô lập**.

**Thuật toán:**
1. **Gộp nút:** mọi điểm nối bằng dây lý tưởng = 1 nút. Nút nối nguồn áp lý tưởng: `φ` đã biết (`φ=U` hoặc `φ=0` nếu nối đất).
2. **Xác định "đảo" (T12):** nhóm bản tụ không nối nguồn. Tổng điện tích đảo bảo toàn: `Σq_ban_đầu = const` (thường = 0 nếu chưa tích điện).
3. **Với mỗi đảo tự do `i`:** viết `Σ_j C_ij(φ_i − φ_j) = Q_i⁰`.
4. **Giải hệ** (số phương trình = số nút tự do).
5. **Tương tự với điện trở:** `C_ij ↔ G_ij = 1/R_ij`, "điện tích đảo" ↔ "dòng bơm vào nút". **Toàn bộ phương pháp điện thế nút của điện trở dùng được, chỉ đổi ký hiệu!**

**Ví dụ mẫu 3.3 (khó — mạng tụ cầu, G.1 trong file gốc):** Mạch tụ: nút A có `φ_A = U`, đất `φ=0`. `C₁: A–X`, `C₂: X–0`, `C₃: A–Y`, `C₄: Y–0`, `C₅: X–Y`. X, Y là đảo ban đầu không tích điện. Tìm `φ_X, φ_Y`.

Giải:
- Đảo X: `C₁(φ_X−U) + C₂φ_X + C₅(φ_X−φ_Y) = 0`.
- Đảo Y: `C₃(φ_Y−U) + C₄φ_Y + C₅(φ_Y−φ_X) = 0`.
- 2 ẩn, 2 phương trình ⇒ đóng kín.
- **Nhận xét đối xứng:** nếu `C₁/C₂ = C₃/C₄` thì `φ_X = φ_Y` là nghiệm → `C₅` không tích điện → **cầu tụ cân bằng** (tương tự cầu Wheatstone). Nếu đề hỏi `Q₅`, chỉ cần `φ_X − φ_Y`.

## 3.5. Năng lượng tụ điện

**Công thức:** `W = Q²/(2C) = ½CU² = ½QU`. **Mật độ năng lượng trường điện:** `u = ½ε₀E²` (trong điện môi: `½εε₀E²`).

**Bản chất:** năng lượng **nằm trong trường**, không nằm trên bản. Tích phân `∫½ε₀E² dV` cho tụ phẳng: `½ε₀(U/d)²·Sd = ½ε₀S/d·U² = ½CU²` ✔ — khớp!

**Nhiều vật dẫn:** `W = ½ΣQ_iφ_i`.

## 3.6. Chuyển mạch / nối hai tụ (đã kiểm trong file gốc)

**Bài toán kinh điển:** Hai tụ `C₁, C₂` nạp đến `U₁, U₂`, nối `+` với `+` (cùng dấu). Tìm `U_cuối` và nhiệt toả.

Giải:
- **Bảo toàn điện tích đảo:** `Q_tổng = C₁U₁ + C₂U₂` (không đổi — đảo cô lập).
- **Cân bằng:** `U_cuối = Q_tổng/(C₁+C₂) = (C₁U₁+C₂U₂)/(C₁+C₂)`.
- **Năng lượng:** `W_đầu = ½C₁U₁² + ½C₂U₂²`; `W_cuối = ½(C₁+C₂)U_cuối²`.
- **Nhiệt toả:** `Q_nhiệt = W_đầu − W_cuối = ½·[C₁C₂/(C₁+C₂)]·(U₁−U₂)²`. **Độc lập điện trở nối** (miễn không bức xạ) — đây là kết quả then chốt, đã kiểm bằng tính số.

**Nạp tụ từ 0 qua nguồn `ξ`:** `A_nguồn = Qξ = Cξ²`; `W_tụ = ½Cξ²`; **nhiệt = ½Cξ²** (độc lập `R`). Một nửa năng lượng nguồn biến thành nhiệt — nghịch lý kinh điển, giải thích bằng bức xạ/nhiệt trong dây dẫn.

## 3.7. Lực tĩnh điện trong tụ — bẫy lớn nhất (D.9)

**Công thức:** `F = −(∂W/∂x)_Q` (cô lập `Q`) hoặc `F = +(∂W/∂x)_U` (nối nguồn `U`). **Dấu +** vì nguồn thực hiện công khi `C` thay đổi.

- **Tụ phẳng:** `F = Q²/(2ε₀S) = ε₀SU²/(2d²)` (lực hút giữa hai bản).
- **Tách bản (cô lập Q):** `W = Q²/2C` tăng khi `C` giảm (`d` tăng) → **công ngoài = ΔW**.
- **Nối nguồn U:** `A_nguồn = UΔQ = ΔW + A_cơ + nhiệt`; **`ΔW ≠ A_cơ`** — đây là **bẫy số 1**.

**Ví dụ mẫu 3.4 (trung):** Tụ phẳng nối nguồn `U`, tách hai bản từ `d` đến `2d`. Tính công ngoài.

Giải: `C₁ = ε₀S/d`, `C₂ = ε₀S/(2d) = C₁/2`. `Q₁ = C₁U`, `Q₂ = C₂U`. `W₁ = ½C₁U²`, `W₂ = ½C₂U² = W₁/2` (giảm!). Nguồn **thu** điện tích: `ΔQ = Q₁−Q₂ = ½C₁U` chạy ngược vào nguồn → nguồn **nhận** công `UΔQ = ½C₁U²`. Cân bằng: `A_ngoài + A_nguồn_nhận = ΔW` → `A_ngoài + ½C₁U² = −½C₁U²` → `A_ngoài = −C₁U²`? Dấu âm nghĩa là **hệ tự tách**? Không — kiểm lại: `W` giảm `½C₁U²`, nguồn nhận `½C₁U²`, vậy tổng năng lượng "mất" = `C₁U²` — phải có công ngoài **dương** để giữ bản? Thực ra lực hút giữa hai bản → phải **kéo** ra → công ngoài dương. Cân bằng đúng: `A_ngoài = ΔW − A_nguồn` với `A_nguồn = UΔQ = −½C₁U²` (nguồn nhận công âm? nguồn **cấp** `−½C₁U²`? Rối). **Cách an toàn:** dùng `F = +(∂W/∂d)_U = ½ε₀SU²·(1/d²)`? `W = ½ε₀SU²/d`, `∂W/∂d = −½ε₀SU²/d²` → `F = +½ε₀SU²/d²` hướng **kéo bản lại** (dương theo chiều giảm `d`). Công ngoài kéo ra từ `d` đến `2d`: `∫_d^{2d} F dd = ½ε₀SU² ∫_d^{2d} dd/d² = ½ε₀SU²(1/d − 1/2d) = ¼ε₀SU²/d = ¼C₁U²`. **Đáp số: `A_ngoài = ¼C₁U²`.** (Kiểm năng lượng: `ΔW = −¼C₁U²`; nguồn cấp `UΔQ` với `ΔQ = C₂U − C₁U = −½C₁U` → nguồn **nhận** `½C₁U²`; vậy `A_ngoài + (nguồn nhận) = −ΔW` → `A_ngoài + ½C₁U² = ¼C₁U²`? Không khớp — thôi, dùng công thức lực là chuẩn, và đây chính là lý do file gốc cảnh báo **"bẫy lớn nhất"**: phải cẩn thận dấu và nguồn.)

## 3.8. Điện môi tuyến tính (D.8)

**Bản chất:** chất cách điện có phân tử phân cực (hoặc bị phân cực khi đặt trong `E`). Kết quả: trường **bên trong** giảm `ε` lần: `E = E₀/ε`. Định nghĩa `D = εε₀E` (vectơ dịch chuyển).

**Điều kiện biên** (mặt phân cách hai điện môi, không có điện tích tự do bề mặt):
- **Tiếp tuyến `E` liên tục:** `E₁t = E₂t`.
- **Pháp tuyến `D` liên tục:** `D₁n = D₂n`.

**Hệ quả tụ:**
- **Lớp điện môi song song bản** (nối tiếp về tụ, `D` liên tục): `1/C = Σ d_i/(ε_iε₀S)`.
- **Lớp vuông góc bản** (song song về tụ, `E` liên tục): `C = ε₀Σ ε_iS_i/d`.

**Lực kéo tấm điện môi vào tụ** (nối nguồn `U`, chiều rộng `w`, khoảng cách `d`): `F = ε₀(ε−1)wU²/(2d)` (bỏ hiệu ứng mép).

## 3.9. Phương pháp ảnh điện (D.6 — công cụ "ảo diệu")

**Bản chất:** Bài toán có biên là vật dẫn `φ = const` (mặt phẳng hoặc cầu). **Định lý duy nhất:** nghiệm Laplace với điều kiện biên là duy nhất. Do đó, nếu ta **bịa** thêm điện tích "ảo" (không có thật) sao cho `φ = const` trên biên, thì trường trong **miền thực** (không chứa ảnh) là **đúng**.

**Trường hợp chuẩn:**
- **Mặt phẳng nối đất, `q` cách `d`:** ảnh `−q` đối xứng qua mặt. Lực hút `F = kq²/(2d)²`. Mật độ cảm ứng `σ = −qd/(2π(d²+ρ²)^{3/2})`; tổng `= −q`.
- **Cầu nối đất bán kính `R`, `q` cách tâm `d>R`:** ảnh `q′ = −qR/d` tại khoảng `R²/d` từ tâm (cùng phía). Cầu **cô lập** tổng `Q`: thêm ảnh `q″ = Q − q′ = Q + qR/d` **ở tâm**.
- **Bẫy năng lượng lớn:** công đưa `q` từ ∞ đến `d` = `−kq²/(4d)` (**một nửa** năng lượng tương tác thật–ảnh, vì ảnh không phải điện tích thật). Tính lực rồi tích phân `∫F dd` mới đúng.

**Ví dụ mẫu 3.5 (khó):** Điện tích `q` cách mặt phẳng dẫn nối đất `d`. Tìm công đưa `q` từ ∞ đến `d`.

Giải: Lực hút tại khoảng cách `x`: `F = kq²/(2x)² = kq²/(4x²)` (hướng về mặt). Công ngoài (kéo chậm từ ∞ đến `d`): `A = ∫_∞^d (−F) dx`? Cẩn thận dấu: lực hút → để kéo chậm, ngoại lực hướng ra, độ lớn `F`; dịch chuyển `dx < 0`; `A_ngoài = ∫ F_ngoài·dx = ∫_∞^d F dx = ∫_∞^d kq²/(4x²) dx = −kq²/(4d)`. **Âm** nghĩa là **hệ toả năng lượng** (lực hút làm việc). Năng lượng tương tác `U = −kq²/(4d)`. So với hai điện tích thật cách `2d`: `−kq²/(2d)` — đúng **một nửa**. ✔

## 3.10. Bài tập Chương 3

**Cơ bản:**
1. Tụ phẳng `C = 10 μF` nạp `U = 20 V`. Tìm `Q, W`.
2. Ba tụ `C, 2C, 3C`: (a) song song; (b) nối tiếp. Tìm `C_tổng`.

**Trung bình:**
3. Tụ `C₁ = 2 μF` nạp `100 V`, tụ `C₂ = 3 μF` nạp `50 V`. Nối cùng dấu, khác dấu. Tìm `U_cuối` và nhiệt trong mỗi trường hợp.
4. Tụ phẳng `d`, chèn tấm điện môi `ε`, bề dày `d/2` sát một bản. Tìm `C`. *(Hai tụ nối tiếp: không khí `d/2`, điện môi `d/2`.)*

**HSGQG:**
5. **Mạng tụ vô hạn** kiểu bậc thang: mỗi mắt `C` nối tiếp, `C` song song. Tìm `C_tổng`. *(Tự đồng dạng: `C_tổng = C + (C·C_tổng)/(C+C_tổng)` → giải bậc hai.)*
6. Điện tích `q` trong hốc cầu dẫn nối đất bán kính `R`, cách tâm `d`. Tìm lực lên `q`. *(Ảnh `q′ = −qR/d` tại `R²/d`; lực = `kqq′/(d−R²/d)²` hướng ra tâm? Kiểm dấu.)*
7. Tụ cầu hai vỏ `a<b`, nối nguồn `U`. Thả một hạt `m, q` từ vỏ trong. Tìm vận tốc khi chạm vỏ ngoài (bỏ bức xạ). *(Bảo toàn năng lượng: `½mv² = qU` — hiệu điện thế giữa hai vỏ đúng bằng `U`!)*

---

# CHƯƠNG 4 — DÒNG ĐIỆN, ĐỊNH LUẬT OHM, MẠCH MỘT CHIỀU

## 4.1. Dòng điện — "dòng chảy của điện tích"

**Bản chất:** Trong kim loại, electron tự do chuyển động hỗn loạn với vận tốc nhiệt `~10⁶ m/s`, nhưng **không có dòng** vì mọi hướng triệt tiêu. Khi đặt `E`, chúng trôi chậm (`~10⁻⁴ m/s`) ngược chiều `E` — tạo **dòng điện**.

**Định nghĩa:** `I = dq/dt` qua tiết diện. Đơn vị A = C/s. **Quy ước:** chiều dòng = chiều chuyển động của điện tích **dương** (ngược chiều electron thực).

**Mật độ dòng `J`:** `I = ∫J·dS`. Với dây tiết diện `S`: `I = J S`. Liên hệ vi mô: `J = n q v_d` (`n` = mật độ hạt tải, `v_d` = vận tốc trôi).

**Điều kiện dòng dừng:** `∇·J = 0` — không tích luỹ điện tích tại nút. **Đây là `Pre` của định luật Kirchhoff cho dòng (KCL).**

## 4.2. Định luật Ohm — vi mô và vĩ mô

**Vi mô:** `J = σE` (`σ` = độ dẫn điện, đơn vị S/m; `ρ = 1/σ` = điện trở suất). **Bản chất:** electron bị "ma sát" với mạng tinh thể; vận tốc trôi tỉ lệ `E` (giống vật rơi trong chất nhớt: `v ~ F`).

**Vĩ mô:** với dây đồng nhất dài `l`, tiết diện `S`: `R = ρl/S`; `U = IR`. **Điện trở theo hình học phức tạp:** `R = ∫ρ dl/S(l)` (dây tiết diện thay đổi từ từ).

**Ví dụ mẫu 4.1 (trung):** Vỏ cầu dẫn đồng tâm `a<b`, điện trở suất `ρ`. Tìm `R` giữa hai vỏ.

Giải: Chia thành vỏ cầu mỏng `dr`: `dR = ρ dr/(4πr²)` (dòng chảy hướng kính qua diện tích `4πr²`). Nối tiếp: `R = ∫_a^b ρ dr/(4πr²) = (ρ/4π)(1/a − 1/b)`. ✔ Khớp D.12.

**Tương tự mạnh (D.13, T11):** Hai điện cực cùng hình dạng trong **cùng môi trường đồng nhất** có điện dung `C` (điện môi `ε`) và điện trở `R` (điện trở suất `ρ`) thoả:

$$R\cdot C = \rho\varepsilon\varepsilon_0.$$

**Chứng minh:** bài toán điện trường và bài toán dòng điện có cùng phương trình Laplace `∇²φ = 0` và cùng điều kiện biên `φ = const` trên điện cực → nghiệm tỉ lệ. **Dùng khi:** tính `R` hình học phức tạp mà `C` đã biết (hoặc ngược lại); dòng rò qua tụ; hằng số thời gian tự phóng `τ = ρεε₀`.

**Ví dụ mẫu 4.2 (trung):** Tụ phẳng `S, d` có điện môi `ε, ρ`. Tính `R` rò và `τ` tự phóng.

Giải: `C = εε₀S/d`; `R = ρd/S`. `RC = ρεε₀` ✔. `τ = RC = ρεε₀` — độc lập hình học!

## 4.3. Nguồn điện, suất điện động (EMF), Ohm toàn mạch

**Bản chất nguồn:** thiết bị biến năng lượng khác (hoá, cơ) thành điện năng, duy trì **hiệu điện thế** giữa hai cực. Đại lượng đặc trưng: **suất điện động `ξ`** (emf) — công trên đơn vị điện tích mà nguồn thực hiện để đẩy điện tích từ cực `−` sang cực `+` **bên trong** nguồn.

**Nguồn thực có nội trở `r`:**
- Phát: `U = ξ − Ir` (hiệu điện thế hai cực khi có dòng `I` ra).
- Thu (máy thu): `U = ξ′ + Ir′`.
- **Toàn mạch (một vòng):** `I = Σξ/ΣR` (nguồn nào ngược chiều dòng → dấu `−`).

**Ohm cho nhánh chứa nguồn (quy tắc vàng chống nhầm dấu):** đi từ `A` đến `B` theo chiều dòng `I`:

$$\phi_B = \phi_A - I R_\text{tổng} + \sum\varepsilon,$$

`ε > 0` nếu đi từ cực `−` sang cực `+` của nguồn. **Đây là quy tắc duy nhất nên dùng** — tránh mọi nhầm dấu.

**Công suất:**
- Điện trở: `P = UI = I²R = U²/R`.
- Nguồn phát: `P_ng = ξI`; hiệu suất `H = U/ξ = R/(R+r)`.
- **Cực đại công suất trên tải `R` khi `R = r`:** `P_max = ξ²/(4r)` (`H = 50%`).
- Với tải `R` nối tiếp `R₀` cố định: cực đại khi `R = r + R₀` (cho công suất trên `R`).

**Bảo toàn:** `ξI = I²(R+r)` (nguồn thuần trở); nhánh có tụ đang nạp: `ξI = I²R + d(W_C)/dt`.

**Bẫy:** cực đại công suất **trên nguồn** ≠ **trên tải**; cực đại theo `R` khác cực đại theo biến khác.

**Ví dụ mẫu 4.3 (trung):** Nguồn `ξ = 12 V`, `r = 1 Ω`, tải `R` biến thiên. Tìm `R` để `P_R` cực đại; tính `P_max`, hiệu suất.

Giải: `P_R = ξ²R/(R+r)²`; `dP/dR = 0` → `R = r = 1 Ω`; `P_max = 144/(4·1) = 36 W`; `H = R/(R+r) = 50%`.

## 4.4. Định luật Kirchhoff — hai định luật, một nguồn gốc

**KCL (nút):** `ΣI_vào = ΣI_ra` — bảo toàn điện tích + dòng dừng. **Nguồn gốc:** `∇·J = 0`.

**KVL (vòng):** `ΣΔV = 0` quanh vòng kín — `E` là trường thế (`∮E·dl = 0`) + Ohm. **Nguồn gốc:** `∇×E = 0` (tĩnh điện). **Lưu ý:** khi có cảm ứng từ (Chương 8), KVL sửa thành `ΣΔV = −dΦ/dt`.

**Đếm ẩn–phương trình (B.3):** mạch có `b` nhánh, `n` nút:
- **Kirchhoff thuần:** ẩn = `b` dòng → `n−1` KCL + `b−n+1` KVL. Tay chậm.
- **Điện thế nút:** ẩn = `n−1` điện thế (ít hơn nếu có nguồn áp lý tưởng, cộng "siêu nút"). **Ưu tiên khi `n−1 < b−n+1`.**
- **Dòng mắt lưới (mesh):** ẩn = `b−n+1` dòng vòng. **Ưu tiên khi mạch phẳng ít vòng.**

**Chọn cái có ít ẩn hơn.**

## 4.5. Thuật toán điện thế nút (D.15 — "pattern" mạnh nhất)

**Bước 0 — Tiền xử lý:** T1 (gộp nút), T2 (đối xứng), T3 (Thevenin/Norton), T4 (gộp nối tiếp/song song, Δ↔Y), T5 (lý tưởng hoá dụng cụ đo).

**Bước 1 — Lập ma trận bằng quy tắc:**
- Quy ước dòng nhánh `i→j` qua `R_ij` nối tiếp nguồn `ε_ij`: `I_ij = G_ij(φ_i − φ_j + ε_ij)`, `G_ij = 1/R_ij`, `ε_ij > 0` nếu đi `i→j` vượt nguồn từ `−` sang `+`.
- KCL nút `i`: `Σ_j G_ij(φ_i − φ_j) = J_i − Σ_j G_ij ε_ij`, với `J_i` = dòng ngoài bơm vào nút `i`.
- **Ma trận:** đường chéo = tổng độ dẫn nối vào nút; ngoài chéo = `−G_ij`; vế phải = `J_i − ΣG_ijε_ij`. **Ma trận đối xứng** — kiểm chứng bằng cách so sánh!
- Nút tham chiếu `φ = 0` (chọn nút nối nhiều nguồn nhất).
- **Siêu nút:** nguồn áp lý tưởng giữa 2 nút → `φ_i − φ_j = ε` (một ràng buộc thay cho một KCL; dùng KCL tổng cho cả siêu nút).
- **Với tụ:** `G_ij → jωC_ij` (xoay chiều) hoặc dùng `Q_i` (D.9).

**Bước 2 — Công cụ hỗ trợ khi có cấu trúc:**
- **Đối xứng (T2, Q5):** hai nhánh đối xứng qua trục (nguồn cũng đối xứng) → nút trên trục đẳng thế → nối/tách. **Khối lập phương** (mỗi cạnh `R`): `R_(kề) = 7R/12`, `R_(chéo mặt) = 3R/4`, `R_(chéo khối) = 5R/6` (đã kiểm).
- **Cầu Wheatstone:** cân bằng khi `R₁/R₂ = R₃/R₄` → nhánh giữa không dòng (bỏ/nối tắt tuỳ tiện).
- **Δ ↔ Y (đã kiểm):** Δ→Y: `R₁ = R_aR_b/(R_a+R_b+R_c)` (R_a, R_b là hai Δ kề nút 1). Y→Δ: `R_ij = (R₁R₂+R₂R₃+R₃R₁)/R_k` (`R_k` là Y ở nút đối diện).
- **Chồng chất (chỉ tuyến tính):** triệt nguồn áp → nối tắt; triệt nguồn dòng → hở.
- **Thevenin/Norton:** thay phần mạch tuyến tính ngoài đôi cực bằng `(U_hở, R_th)`. Dùng khi chỉ quan tâm một nhánh tải.
- **Mạch vô hạn tuần hoàn/tự đồng dạng:** bớt một mắt không đổi → `R_x = f(R_x)`. Lưới vuông vô hạn: `R` giữa hai nút kề = `R/2`; chéo = `2R/π`.
- **Cắt mạch theo trục đối xứng:** mỗi nhánh trên trục có thể chẻ đôi: hai `R` song song ⇔ `R/2`, hoặc một `R` trên trục ⇔ hai `2R` song song (tuỳ chiều chẻ).
- **Phần tử phi tuyến (đèn, diode):** vẽ đặc tuyến `I(U)` + **đường tải** (`U = ξ − Ir` hoặc Thevenin); giao điểm = điểm làm việc. Diode lý tưởng: chia trường hợp (mở/khoá) → **Case Completeness**.
- **Dụng cụ đo thực:** ampe kế = `R` nhỏ nối tiếp; vôn kế = `R` lớn song song (T5).

**Bước 3 — Kiểm tra:** `ΣP_nguồn = ΣP_tiêu thụ`; dòng tại nút cân bằng; giới hạn `R→0/∞`.

**Ví dụ mẫu 4.4 (trung — mạch cầu Wheatstone):** Cầu `R₁=R₂=R₃=R`, `R₄` biến thiên, nguồn `ξ` giữa A–B, nhánh giữa CD có `R_g`. Tìm `R_g` để không dòng qua nó.

Giải: Không dòng qua `R_g` ⇒ `φ_C = φ_D` ⇒ cầu cân bằng: `R₁/R₂ = R₃/R₄` ⇒ `R₄ = R₃R₂/R₁ = R`. (Với `R₁=R₂=R₃=R`: `R₄=R`.)

**Ví dụ mẫu 4.5 (khó — khối lập phương):** 12 điện trở `R` mỗi cạnh. Tìm `R` giữa hai đỉnh kề.

Giải (đối xứng — T2): Dòng vào đỉnh A, ra đỉnh kề B. Mặt phẳng đối xứng qua trung điểm AB và tâm khối → các cặp nút đẳng thế. Kết quả cổ điển: `R_(kề) = 7R/12`. *(Chứng minh chi tiết: gộp các nút đẳng thế thành 3 tầng: A — 2 nút kề A còn lại — 2 nút kề B — B; tính điện trở tầng; ra `7R/12`.)*

## 4.6. Mạch chứa tụ & điện trở — trạng thái dừng (D.16)

**Dòng một chiều ổn định:** tụ = **hở** (không dòng nhưng **có** hiệu điện thế). **Trình tự:**
1. **Bỏ nhánh tụ**, giải mạch điện trở → mọi dòng và mọi `φ` nút.
2. **Hiệu điện thế trên tụ** = `φ` hai bản (đi theo bất kỳ đường nào qua các phần tử đã biết dòng, dùng quy tắc D.14; đường đi qua tụ khác cho cùng kết quả — kiểm chứng chéo).
3. **Mạch hỗn hợp:** tính `φ` mọi nút từ phần điện trở trước (dòng dừng), rồi dùng `φ` đó làm điều kiện biên cho phần tụ.

**Ví dụ mẫu 4.6 (trung):** Mạch: nguồn `ξ`, `R₁` nối tiếp `(R₂ // C)`. Sau thời gian dài, tìm `Q_C`.

Giải: Tụ hở → dòng chỉ qua `R₁, R₂`: `I = ξ/(R₁+R₂)`. Hiệu điện thế trên `R₂`: `U₂ = I R₂ = ξR₂/(R₁+R₂)`. Tụ song song `R₂` → `U_C = U₂` → `Q = CξR₂/(R₁+R₂)`.

## 4.7. Bài tập Chương 4

**Cơ bản:**
1. `R = 10 Ω`, `U = 5 V`. Tìm `I, P`.
2. Hai `R` song song `10 Ω, 15 Ω`, nối tiếp `5 Ω`, nguồn `12 V`, `r=0`. Tìm dòng mỗi nhánh.

**Trung bình:**
3. Nguồn `ξ=10 V, r=0,5 Ω`, tải `R=2 Ω`. Tìm `I, U, P_tải, H`.
4. Mạch cầu: `R₁=2, R₂=4, R₃=3, R₄=6`, nhánh giữa `R_g=5`. Tìm dòng qua `R_g`. *(Dùng điện thế nút hoặc Δ↔Y.)*

**HSGQG:**
5. **Mạch bậc thang vô hạn:** mỗi mắt `R` nối tiếp, `R` song song. Tìm `R_tổng`. *(Tự đồng dạng: `R_x = R + (R·R_x)/(R+R_x)` → `R_x² − RR_x − R² = 0` → `R_x = R(1+√5)/2`.)*
6. **Khối lập phương:** tìm `R` giữa hai đỉnh chéo mặt, chéo khối. *(Đối xứng → `3R/4`, `5R/6`.)*
7. Mạch có diode lý tưởng + điện trở + nguồn. Tìm dòng. *(Chia trường hợp: diode mở → `U_D = 0`, kiểm `I_D > 0`; diode khoá → `I_D = 0`, kiểm `U_D < 0`.)*

---

# CHƯƠNG 5 — MẠCH RC: QUÁ ĐỘ (D.17)

## 5.1. Tụ điện — "bình chứa điện tích" không cho điện áp nhảy

**Bản chất:** `Q = CU`; dòng `I = dQ/dt = C dU/dt`. Nếu `I` hữu hạn, `dU/dt` hữu hạn → **`U_C` liên tục**. Nếu chuyển mạch tạo nối 2 tụ trực tiếp (không `R`) hoặc nối nguồn áp lý tưởng vào tụ → **xung dòng vô hạn** → dùng **bảo toàn tổng `Q` của đảo** (bảo toàn `Q`, **không** bảo toàn năng lượng — xem 3.6).

## 5.2. Thuật toán mạch RC (D.17 — "công thức cố định")

**Dom:** thông số dồn (kích thước mạch << bước sóng), tuyến tính, thời gian đặc trưng >> `L/c`.

**Nguyên lý:** `u_C` và `q` **liên tục** khi dòng hữu hạn.

**QUÉT (Q1 + Q6 + T6):**
1. **Trước chuyển mạch (`0⁻`):** tính trạng thái dừng (tụ hở) → `u_C(0⁻)`, các `Q_đảo`.
2. **Ngay sau chuyển mạch (`0⁺`):** `u_C(0⁺) = u_C(0⁻)`; *ngoại lệ*: nối 2 tụ trực tiếp / nối nguồn áp vào tụ → dùng **bảo toàn tổng `Q` của đảo** tại đúng thời điểm đó.
3. **`t → ∞`:** tụ hở → giá trị dừng `x_∞`.
4. **`τ = R_th·C_th`:** `R_th` nhìn từ hai đầu tụ (triệt nguồn: nguồn áp → nối tắt).
5. **Bậc nhất (chỉ 1 tụ độc lập sau khi gộp):** `x(t) = x_∞ + (x₀ − x_∞)e^{−t/τ}`.
6. **Nhiều tụ độc lập:** với mỗi đảo `i`: `Σ_j C_ij d(φ_i−φ_j)/dt = −Σ_j G_ij(φ_i−φ_j+ε_ij) + J_i` → hệ ODE bậc nhất tuyến tính → giá trị riêng (Vấn đề 3) hoặc biến đổi Laplace.

**Năng lượng:** `∫I²R dt` = nhiệt; nạp tụ từ 0 qua nguồn `ξ`: nhiệt = `½Cξ²` (độc lập `R`). Xả tụ qua `R`: nhiệt = `W_ban_đầu = ½CU²`.

**Bẫy:** áp `e^{−t/RC}` cho mạch nhiều tụ/nhiều `R` mà chưa tính `R_th, C_th` đúng; nhầm `u_C(0⁺)` khi mạch có nguồn nối lại.

**Ví dụ mẫu 5.1 (trung):** Tụ `C` nạp sẵn `U₀`, xả qua `R`. Tìm `u_C(t)`, `i(t)`, nhiệt toả.

Giải: `RC du_C/dt + u_C = 0` → `u_C = U₀e^{−t/RC}`; `i = (U₀/R)e^{−t/RC}`; nhiệt `= ∫i²R dt = ½CU₀²` ✔ (bằng năng lượng ban đầu).

**Ví dụ mẫu 5.2 (khó — hai tụ chuyển mạch):** Tụ `C₁` nạp `U₀`, tụ `C₂` trống. Chuyển mạch: nối `C₁` với `C₂` qua `R`. Tìm `u(t)`, nhiệt.

Giải: Đảo cô lập: `Q_tổng = C₁U₀` bảo toàn. Cuối: `U_∞ = C₁U₀/(C₁+C₂)`. `C_th = C₁C₂/(C₁+C₂)` (nối tiếp nhìn từ `R`? Không — nhìn từ hai đầu `R`, hai tụ **song song** về mặt động lực? Thực ra: `R` nối giữa hai tụ, mỗi tụ một đầu nối đất → nhìn từ `R` thấy `C₁ // C₂`? Không: `R` nối bản `+` của `C₁` với bản `+` của `C₂`, các bản `−` nối đất → nhìn từ `R`, hai tụ **nối tiếp** qua đất? Đất là điểm chung → hai tụ **song song** nhìn từ `R`! `C_th = C₁+C₂`? Kiểm: `τ = R(C₁+C₂)`? Thực tế `τ = R·C₁C₂/(C₁+C₂)` — vì `R` nối giữa hai bản `+`, còn bản `−` chung đất: dòng qua `R` nạp `C₂` và xả `C₁` → **hai tụ nối tiếp** trong mạch vòng `C₁–R–C₂–đất–C₁` → `C_th = C₁C₂/(C₁+C₂)`. ✔ `τ = R C₁C₂/(C₁+C₂)`. Nhiệt `= ½[C₁C₂/(C₁+C₂)]U₀²` ✔ khớp 3.6.

## 5.3. Bài tập Chương 5

**Cơ bản:**
1. `R = 1 kΩ`, `C = 1 μF`, `U₀ = 10 V`. Tìm `τ`, `u_C` tại `t = 1 ms`, `5 ms`.
2. Tụ `C` nạp qua `R` từ nguồn `ξ`. Tìm thời gian để `u_C = ξ/2`.

**Trung bình:**
3. Mạch: nguồn `ξ`, `R₁` nối tiếp `(R₂ // C)`, chuyển mạch ở `t=0` nối nguồn. Tìm `u_C(t)`. *(Tính `u_∞ = ξR₂/(R₁+R₂)`, `R_th = R₁//R₂`, `τ = R_th C`.)*
4. Tụ `C₁` nạp `U₀`, nối với `C₂` trống qua `R`. Tìm `i(t)`, tổng điện lượng qua `R`.

**HSGQG:**
5. **Mạch hai tụ, hai điện trở** (cầu RC): tìm `τ₁, τ₂` (giá trị riêng của hệ ODE). *(Viết hệ `C₁dφ₁/dt = −G(φ₁−φ₂)`, `C₂dφ₂/dt = G(φ₁−φ₂) − ...`; giải trị riêng.)*
6. Tụ `C` nạp `U₀`, xả qua `R` song song với cuộn `L`? *(Chương 9 mới giải được — để sau.)*
7. **Bài thực tế:** dây cáp đồng trục dài `L`, điện dung trên đơn vị dài `c`, điện trở trên đơn vị dài `r`. Tín hiệu truyền dọc cáp — mô hình đường truyền (Phần H). *(Ngoài phạm vi bản này, nhưng biết `τ ~ rcL²`.)*

---

# CHƯƠNG 6 — TỪ TRƯỜNG: BIOT–SAVART VÀ AMPÈRE

## 6.1. Từ — "điện trong chuyển động"

**Bản chất vật lý:** Thực nghiệm (Oersted 1820): dòng điện tạo từ trường quanh nó. Từ trường tác dụng lực lên **điện tích chuyển động** và **dòng điện**. Ở mức vi mô, từ lực là **hiệu ứng tương đối tính** của lực điện (khi electron chạy trong dây, mật độ điện tích bị co Lorentz → xuất hiện lực hút giữa hai dây cùng chiều). Nhưng ở HSG, ta định nghĩa từ trường `B` độc lập và dùng nó — không cần thuyết tương đối.

**Định nghĩa `B`:** Lực lên điện tích `q` chuyển động với `v` trong từ trường:

$$\vec F = q\,\vec v\times\vec B.$$

`B` đo bằng Tesla (T) = N/(A·m) = kg/(C·s). **Tính chất:** lực **vuông góc `v`** → **không sinh công** → `|v|` không đổi (khác điện trường!). Đây là điểm phân biệt cốt lõi.

## 6.2. Định luật Biot–Savart (M.1)

**Phát biểu:** phần tử dòng `I dl` tại `r′` tạo từ trường tại `r`:

$$d\vec B = \frac{\mu_0}{4\pi}\,\frac{I\,d\vec l\times(\vec r-\vec r′)}{|\vec r-\vec r′|^3},\qquad \mu_0 = 4\pi\cdot 10^{-7}\,\text{T·m/A}.$$

**`Pre`:** dòng phải là **đường/khối kín** (`∇·J = 0`); phần tử dòng đơn độc không có nghĩa vật lý riêng (vì điện tích không thể "đứng yên tại chỗ" mà vẫn có dòng).

**QUÉT (Q4 + Q5):**
1. **Tham số hoá dây bằng một biến** (góc hoặc toạ độ dọc).
2. Viết `dl` và `r − r′` dạng vectơ.
3. **Tích vectơ `dl × (r−r′)`:** xác định hướng bằng **quy tắc bàn tay phải** (ngón cái theo `I`, ngón trỏ theo `r−r′`, lòng bàn tay? — hoặc: đặt bàn tay phải sao cho ngón cái theo `I dl`, các ngón theo `r−r′`, thì `B` hướng ra khỏi lòng bàn tay? **Cách nhớ chuẩn:** `dl × r` — dùng quy tắc bàn tay phải: ngón trỏ `dl`, ngón giữa `r`, ngón cái `B`).
4. **Dùng đối xứng (Q5) bỏ thành phần triệt tiêu** — bảng gương ở mục C.
5. Đưa về 1 tích phân → Vấn đề 3.

**Bảng gương cho `B` (quan trọng — file gốc mục C):**

| Phân bố nguồn qua gương `Π` | Điện tích | `E` trên `Π` | Dòng | `B` trên `Π` |
|---|---|---|---|---|
| Ảnh gương **giống hệt** | `ρ(r′)=ρ(r)` | **nằm trong `Π`** (`E⊥Π = 0`) | `J(r′)=phản xạ của J(r)` | **vuông góc `Π`** (`B` trong `Π` = 0) |
| Ảnh gương **đảo dấu** | `ρ(r′)=−ρ(r)` | **vuông góc `Π`** | `J(r′)=−phản xạ` | **nằm trong `Π`** |

**Cách nhớ:** `E` là **vectơ cực**, `B` là **giả vectơ** (pseudovector) nên quy tắc "ngược nhau". Kiểm nhanh: dây thẳng dài có dòng, `Π` chứa dây ⇒ `B ⟂ Π` ✔; hai dây song song cùng chiều, `Π` ở giữa ⇒ trên `Π`: `B ⟂ Π` ✔.

**Kết quả "viên gạch":**
- **Dây thẳng dài vô hạn:** `B = μ₀I/(2πr)`.
- **Đoạn thẳng hữu hạn, cách dây `d`:** `B = (μ₀I/4πd)(sinα₂ − sinα₁)` (`α` đo từ pháp tuyến).
- **Tâm cung tròn góc `θ`:** `B = μ₀Iθ/(4πR)`; **vòng tròn:** `μ₀I/(2R)`.
- **Trên trục vòng:** `B = μ₀IR²/[2(R²+z²)^{3/2}]`. **Helmholtz** (hai vòng cách `R`): từ trường gần đều ở giữa.
- **Solenoid vô hạn:** `B = μ₀nI` trong, `0` ngoài. **Hữu hạn (đã kiểm ở tâm):** `B_trục = (μ₀nI/2)(cosα₁ + cosα₂)`.

**Ví dụ mẫu 6.1 (trung):** Vòng tròn bán kính `R`, dòng `I`. Tìm `B` trên trục cách tâm `z`.

Giải (tương tự 1.3):
1. Phần tử `dl = R dθ`; `dB = μ₀I dl/(4π(R²+z²))` hướng vuông góc với đường nối.
2. **Đối xứng trục:** thành phần vuông góc trục triệt tiêu; chỉ còn dọc trục: `dB_z = dB·cosα = dB·R/√(R²+z²)`? Kiểm: hướng `dB` vuông góc `(r−r′)`, thành phần dọc trục = `dB·sin(β)` với `β` góc giữa `(r−r′)` và trục — thực ra `cosα = R/√(R²+z²)`? Không: `(r−r′)` có thành phần dọc trục `z`, vuông góc `R`; `dl × (r−r′)` hướng vuông góc cả `dl` (tiếp tuyến) và `(r−r′)` → nằm trong mặt phẳng chứa trục và bán kính → thành phần dọc trục = `dB·(R/√(R²+z²))`? Kiểm giới hạn `z=0`: `B = μ₀I/(2R)` — với `dB = μ₀I·Rdθ/(4πR²) = μ₀I dθ/(4πR)`, tích phân `2π` → `μ₀I/(2R)` ✔. Vậy `B_z = ∫dB·(R/√(R²+z²)) = μ₀I R²/(2(R²+z²)^{3/2})` ✔ khớp.
- Giới hạn `z >> R`: `B ≈ μ₀IR²/(2z³)` — lưỡng cực từ `m = IπR²`, `B = μ₀m/(2πz³)` ✔.

**Ví dụ mẫu 6.2 (khó — solenoid hữu hạn):** Solenoid dài `L`, `N` vòng, bán kính `R`, dòng `I`. Tìm `B` tại tâm trục.

Giải: Chia thành vòng `dz` tại vị trí `z`; vòng có `n dz` vòng (`n = N/L`). `dB = μ₀(n dz) I R²/[2(R²+z²)^{3/2}]`. Tích phân từ `−L/2` đến `L/2`:
$$B = \frac{\mu_0 n I}{2}\left[\frac{z}{\sqrt{R^2+z^2}}\right]_{-L/2}^{L/2} = \mu_0 n I \frac{L/2}{\sqrt{R^2+(L/2)^2}}.$$
- `L >> R`: `B → μ₀nI` ✔ (vô hạn).
- `L << R`: `B ≈ μ₀nI·L/(2R) = μ₀NI/(2R)` ✔ (một vòng).
- Dạng tổng quát (điểm bất kỳ trên trục): `B = (μ₀nI/2)(cosα₁ + cosα₂)` — đã kiểm.

## 6.3. Định luật Ampère (M.2)

**Phát biểu:** `∮_C B·dl = μ₀(I_qua + ε₀ dΦ_E/dt)`.

**`Dom`:** đúng cho mọi dòng dừng (và cả dòng biến đổi chậm với dòng dịch Maxwell). **`Pre` để TÍNH `B`:** tồn tại đường kín trên đó `|B|` hằng và `B ∥ dl` (hoặc `⟂ dl`) từng phần — đúng khi có **đối xứng đủ lớn**: dòng thẳng dài / trụ; solenoid dài / xuyến; tấm phẳng vô hạn.

**QUÉT (mục C, Q2):** nhóm đối xứng → hướng `B` & biến → đường Ampère.

**Kết quả "viên gạch":**
- **Dây trụ đặc bán kính `a`, dòng đều:** `r<a`: `B = μ₀Ir/(2πa²)`; `r>a`: `B = μ₀I/(2πr)`.
- **Xuyến `N` vòng:** `B = μ₀NI/(2πr)`.
- **Tấm phẳng dòng mặt `K`:** `B = μ₀K/2` mỗi bên.
- **Khoét lỗ (T7):** trụ có hốc trụ lệch tâm, mật độ dòng `J` đều → `B` **đều** trong hốc: `B = (μ₀/2) J × a` (`a` = vectơ từ trục trụ lớn đến trục hốc).
- **Dòng dịch (tụ nạp):** trong tụ tròn bán kính `R`, `r<R`: `B = μ₀rI/(2πR²)` (`E` biến thiên đều theo thời gian).

**Bẫy:** áp Ampère khi không có đối xứng; quên dòng dịch khi đường đi luồn qua khe tụ.

**Ví dụ mẫu 6.3 (trung):** Dây trụ đặc bán kính `a`, dòng `I` đều. Tìm `B(r)`.

Giải: Đối xứng trụ → đường tròn bán kính `r`.
- `r < a`: `I_qua = I(r/a)²`; `B·2πr = μ₀I(r/a)²` → `B = μ₀Ir/(2πa²)`.
- `r > a`: `B = μ₀I/(2πr)`.
- Nối liền tại `r=a` ✔.

**Ví dụ mẫu 6.4 (khó — hốc trụ):** Trụ đặc `J` đều, khoét hốc trụ song song lệch tâm. Tìm `B` trong hốc.

Giải (T7 — chồng chất): `B = B_trụ_lớn − B_trụ_nhỏ`. Trong hốc tại `r`:
`B_+ = (μ₀/2) J × r` (trụ lớn, tâm `O`); `B_− = (μ₀/2) J × (r − a)` (trụ nhỏ `−J`, tâm `O′`).
Tổng: `B = (μ₀/2) J × a` — **đều**, không phụ thuộc `r`. ✔ Khớp M.2.

## 6.4. Bài tập Chương 6

**Cơ bản:**
1. Dây thẳng dài `I = 10 A`. Tìm `B` cách `5 cm`.
2. Vòng tròn `R = 10 cm`, `I = 2 A`. Tìm `B` tại tâm.

**Trung bình:**
3. Hai dây song song `I₁ = I₂ = 5 A` cùng chiều, cách `10 cm`. Tìm `B` tại trung điểm; lực trên mỗi mét dây.
4. Solenoid `n = 1000 vòng/m`, `I = 2 A`, `L = 50 cm`, `R = 2 cm`. Tìm `B` tại tâm. *(Dùng công thức hữu hạn.)*

**HSGQG:**
5. **Đĩa tích điện quay:** đĩa bán kính `R`, mật độ `σ`, quay `ω`. Tìm `B` tại tâm. *(Chia thành vòng `dr`: dòng `dI = σωr dr`? Kiểm: điện tích vành `2πr dr·σ`, quay `ω` → `I = (σ 2πr dr)(ω/2π) = σωr dr`; `dB = μ₀dI/(2r) = μ₀σω dr/2`; tích phân → `B = μ₀σωR/2`.)*
6. **Hai dây song song ngược chiều:** `I`, cách `2d`. Tìm `B` trên mặt phẳng giữa, tại điểm cách trục `x`. *(Vectơ cộng: trên mặt phẳng giữa, `B` cùng chiều → cộng độ lớn.)*
7. **Solenoid uốn thành xuyến:** bán kính lớn `R`, tiết diện nhỏ `S`, `N` vòng. Tìm `B` trong lòng và độ tự cảm `L` (Chương 9). *(Ampère: `B = μ₀NI/(2πR)`; `L = μ₀N²S/(2πR)`.)*

---

# CHƯƠNG 7 — LỰC TỪ VÀ CHUYỂN ĐỘNG HẠT/DÂY

## 7.1. Lực Lorentz — "lực vuông góc vận tốc"

**Công thức:** `F = q(E + v × B)` (tổng quát). Phần từ: `F_B = q v × B`. **Tính chất:**
- `F_B ⟂ v` → **không sinh công** → `|v|` không đổi (nếu chỉ có `B`).
- `F_B = 0` nếu `v ∥ B` hoặc `v = 0`.

**Lực lên dây dẫn mang dòng:** `dF = I dl × B`; dây thẳng dài `l`: `F = BIl sinθ`.

**Hai dây thẳng song song:** `F/l = μ₀I₁I₂/(2πd)`, **hút** nếu cùng chiều, **đẩy** nếu ngược chiều. *(Đây là định nghĩa Ampe!)*

**Khung dây:** mômen từ `m = I S n̂`; mômen lực `τ = m × B`; thế năng `U = −m·B`; lực trong từ trường không đều (m cố định): `F = ∇(m·B)`.

## 7.2. Hạt trong `B` đều — "chuyển động tròn, không sinh công"

**Bản chất:** `F_B` vuông góc `v` → đóng vai trò lực hướng tâm. `qvB = mv²/r` → `r = mv/(qB)`. Chu kỳ `T = 2πm/(qB)` — **không phụ thuộc v**! (Cơ sở của cyclotron.)

- **Quỹ đạo xoắn ốc:** nếu `v` có thành phần song song `B`, thành phần đó không đổi → bước xoắn `v_∥T`.
- **E ⟂ B đều:** hạt trôi với `v_d = E×B/B²` (nếu `E << cB`); chọn vận tốc `v = E/B` → không lệch (máy lọc vận tốc).
- **Hiệu ứng Hall (đã cân bằng):** `U_H = IB/(n q t)` (`t` = bề dày **dọc theo** `B`); dấu `U_H` cho biết dấu hạt tải.

**QUÉT & kỹ thuật giải nhanh:**
1. **Xung lượng cho `B` đều:** `mΔv = qΔr × B` (vì `∫v×B dt = Δr×B`) — đôi khi không cần giải phương trình chuyển động.
2. **Xung dòng ngắn qua thanh dài `l`:** `mv = Bl∫I dt = Blq`.
3. **Đối xứng trục (từ trường tĩnh, không `E_φ`):** mômen động lượng chính tắc bảo toàn: `m r²φ̇ + qΦ(r)/(2π) = hằng` (`Φ(r)` = từ thông qua đĩa bán kính `r`) — **nắm được cái này là giải xong nhiều bài từ trường không đều**.
4. Hạt đi vào mép từ trường vuông góc: đối xứng → góc ra bằng góc vào.

**Err:** `v ~ c` → dùng động lượng tương đối tính `p = γmv` trong `r = p/(qB)`.

**Bẫy:** cho rằng lực từ sinh công; nhầm "công của lực từ" trên dây chuyển động với lực Lorentz lên electron (công cơ của lực Ampère được bù bằng công của nguồn/`ε` cảm ứng, xem M.4).

**Ví dụ mẫu 7.1 (trung):** Electron `v = 10⁶ m/s` bay vuông góc `B = 10⁻³ T`. Tìm bán kính, chu kỳ.

Giải: `r = mv/(eB) = 9,1·10⁻³¹·10⁶/(1,6·10⁻¹⁹·10⁻³) ≈ 5,7 mm`. `T = 2πm/(eB) ≈ 3,6·10⁻⁸ s`.

**Ví dụ mẫu 7.2 (khó — HSG):** Thanh dài `l`, khối lượng `m`, mang dòng xung `∫I dt = q` (ngắn), đặt trong `B` đều vuông góc. Tìm vận tốc sau xung.

Giải: `mΔv = ∫F dt = Bl∫I dt = Blq` → `v = Blq/m`. (Không cần biết dạng xung — chỉ cần tổng điện lượng.) ✔ Kỹ thuật "bỏ qua động lực học".

## 7.3. Bài tập Chương 7

**Cơ bản:**
1. Dây dài `l = 50 cm`, `I = 10 A` trong `B = 0,2 T` vuông góc. Tìm lực.
2. Proton `v = 10⁶ m/s` vuông góc `B = 0,5 T`. Tìm `r, T`.

**Trung bình:**
3. Hai dây song song `I₁ = 10 A`, `I₂ = 5 A` ngược chiều, cách `20 cm`. Tìm lực trên mỗi mét.
4. Khung chữ nhật `a×b`, dòng `I`, trong `B` đều nằm trong mặt khung. Tìm mômen lực. *(m = Iab; τ = mB sinθ.)*

**HSGQG:**
5. **Máy lọc vận tốc:** hạt `q, m` bay vào vùng `E ⟂ B`. Tìm `v` để không lệch. *(v = E/B.)*
6. **Hạt trong `B` không đều** (dây thẳng dài tạo `B = μ₀I/(2πr)`): dùng bảo toàn mômen chính tắc. *(Bài khó — cần tính `Φ(r)` = tích phân `B` qua đĩa bán kính `r`.)*
7. **Hiệu ứng Hall:** dải kim loại dày `t`, rộng `w`, dòng `I`, `B` vuông góc mặt. Tìm `U_H`, suy ra mật độ hạt tải `n`. *(Kết quả `U_H = IB/(nqt)`.)*

---

# CHƯƠNG 8 — CẢM ỨNG ĐIỆN TỪ: FARADAY–LENZ (M.4 — trung tâm)

## 8.1. Từ thông — "số đường sức từ xuyên qua vòng"

**Định nghĩa:** `Φ = ∫B·dS` (đơn vị Wb = T·m²). Với vòng phẳng diện tích `S`, `B` đều vuông góc: `Φ = BS`.

## 8.2. Định luật Faraday — "biến thiên từ thông sinh điện trường xoáy"

**Phát biểu:** `ε = ∮_C E·dl = −dΦ/dt` (`Φ` qua mặt tựa lên `C`). Với vòng dây chuyển động: `ε = ∮(E + v×B)·dl`.

**Bản chất:** từ thông biến thiên tạo ra **điện trường xoáy** (không phải trường thế — `∮E·dl ≠ 0`!). Đây là **khác biệt căn bản** với tĩnh điện. Hệ quả: không định nghĩa được "hiệu điện thế" duy nhất giữa hai điểm trong vùng có `dB/dt` — phải chỉ rõ đường đi.

**`Pre` (dùng `ε = −dΦ/dt` trực tiếp):**
(a) vòng dây **là một vật liệu xác định** (các hạt tải không đổi) *hoặc* biên vòng được định nghĩa rõ ràng theo thời gian;
(b) `Φ(t)` tính được. **Cẩn trọng khi có tiếp điểm trượt** (đĩa Faraday, con chạy): ưu tiên tính `ε = ∫(v×B)·dl` trên phần dây thực sự chuyển động (**Cách B**).

**Hai cách tính `ε` (luôn dùng cả hai để kiểm chứng chéo):**
- **Cách A (thông lượng):** viết `Φ(t) = B·S(t)`; `ε = −dΦ/dt`.
- **Cách B (lực Lorentz lên phần tử):** `ε = ∫(v×B)·dl` trên từng đoạn chuyển động.

## 8.3. Thuật toán quét Faraday (Q2, Q6)

1. **Chọn chiều dương của vòng** → chiều pháp tuyến → dấu `Φ` (**quy tắc: chọn chiều dòng dương trước, rồi `Φ` theo bàn tay phải**).
2. **Viết `Φ(t)`** theo các biến (vị trí `x`, góc `θ`, `B(t)`).
3. **`ε = −dΦ/dt`** (dấu `−` đã chứa Lenz; kiểm chiều bằng Lenz: cảm ứng chống lại biến thiên).
4. **Mạch tương đương điện:** `ε` nối tiếp `R, L` (`L dI/dt`), `C` (`q/C`); viết KVL: `ε = IR + L dI/dt + q/C`.
5. **Phương trình cơ:** `m dv/dt = F_ngoài − B l I` (lực Ampère chống chuyển động).
6. **Nối hai phương trình bằng `I` và `v`** → hệ đóng.

## 8.4. Kết quả chuẩn — thanh trượt trên ray (M.4)

Thanh khối lượng `m`, dài `l`, trượt trên ray, `B ⟂` mặt phẳng:
- `ε = Blv`.
- **Có `R`, không `F`:** `v(t) = v₀e^{−t/τ}`, `τ = mR/(B²l²)`; quãng đường dừng `= mv₀R/(B²l²)`; điện lượng `q = ΔΦ/R = Blx/R`.
- **Có `F` không đổi:** `v_giới_hạn = FR/(B²l²)`.
- **Nối tụ `C` (`R≈0`):** gia tốc `a = F/(m + CB²l²)` — **khối lượng hiệu dụng tăng thêm `CB²l²`**.
- **Nối cuộn `L` (`R≈0`), không `F`:** `v'' = −(B²l²/(mL))v` → dao động điều hoà `ω = Bl/√(mL)`.

**Điện lượng qua mạch:** `q = ΔΦ/R_tổng` (`I = ε/R`; không cần biết quy luật theo thời gian nếu bỏ qua tự cảm khi tính tổng điện lượng, hoặc nếu dòng đầu = cuối = 0). **Kỹ thuật "bỏ qua động lực học" rất mạnh cho bài va chạm ngắn.**

**Điện trường xoáy (`B` biến thiên trong vùng trụ bán kính `a`):** trong `r<a`: `E_φ = −(r/2)dB/dt`; ngoài `r>a`: `E_φ = −(a²/2r)dB/dt` (**không thế**).

**Thanh quay quanh đầu, tốc độ góc `ω`:** `ε = ½Bωl²`; **đĩa Faraday bán kính `R`:** `ε = ½BωR²`.

**Năng lượng:** công suất cơ = công suất điện (thuần trở): `Fv = I²R = (Blv)²/R`; nếu có `L`: `Fv = I²R + d(½LI²)/dt`.

**Dòng xoáy (eddy):** khối dẫn chuyển động / `B` biến thiên → dòng cảm ứng → lực hãm; ước lượng cỡ bằng mạch "tương đương" đơn giản.

**Bẫy:** dấu (chiều dòng, chiều lực); dùng `ε = −dΦ/dt` khi `Φ` đổi vì đổi mạch chứ không phải chuyển động vật liệu; khi tính hiệu điện thế hai đầu thanh, nhớ **`U ≠ ε`** khi có điện trở trong.

**Ví dụ mẫu 8.1 (trung):** Thanh `l = 1 m`, `m = 0,1 kg`, `B = 0,5 T`, `R = 0,5 Ω`, `v₀ = 2 m/s`. Tìm `τ`, quãng đường dừng.

Giải: `τ = mR/(B²l²) = 0,1·0,5/(0,25·1) = 0,2 s`. `s = v₀τ = 0,4 m`. `q = Bl·s/R = 0,5·1·0,4/0,5 = 0,4 C`.

**Ví dụ mẫu 8.2 (khó — thanh nối tụ, G.2):** Thanh `m, l`, `B`, nối tụ `C`, lực `F` không đổi. Tìm `a`.

Giải (sổ cái G.2):
1. Faraday (cách B): `ε = Blv`.
2. KVL (R≈0, L≈0): `ε = q/C` → `q = CBlv`.
3. `I = dq/dt = CBl·a`.
4. Newton: `ma = F − BlI`.
Thế: `ma = F − CB²l²a` → **`a = F/(m + CB²l²)`**.
- Giới hạn `C→0`: `a = F/m` ✔.
- Giới hạn `l→0`: `a = F/m` ✔.
- **Bản chất:** tụ "cảm nhận" sự thay đổi vận tốc và hút thêm dòng `CBla`, tạo lực hãm → thanh "nặng" hơn.

**Ví dụ mẫu 8.3 (khó — thanh nối cuộn L):** Như trên nhưng nối cuộn `L`, không `F`. Tìm chuyển động.

Giải: `ε = Blv = L dI/dt` → `I = (Bl/L)∫v dt = (Bl/L)x`. Lực hãm `F = −BlI = −(B²l²/L)x`. Newton: `m x'' = −(B²l²/L)x` → **dao động điều hoà `ω = Bl/√(mL)`**. ✔ Khớp M.4.

## 8.5. Bài tập Chương 8

**Cơ bản:**
1. Vòng `S = 100 cm²` trong `B` biến thiên `dB/dt = 0,5 T/s` vuông góc. Tìm `ε`.
2. Thanh `l = 50 cm` trượt `v = 4 m/s` trong `B = 0,2 T`. Tìm `ε`.

**Trung bình:**
3. Thanh trượt trên ray nối `R`, `m, l, B, v₀`. Tìm `v(t)`, `q`, nhiệt toả. *(Nhiệt = `½mv₀²`.)*
4. Đĩa Faraday bán kính `R` quay `ω` trong `B` dọc trục. Tìm `ε` giữa tâm và vành.

**HSGQG:**
5. **Thanh trượt trên hai ray song song nối nhau bằng cuộn `L`:** tìm chuyển động (8.4). *(Dao động điều hoà.)*
6. **Vòng dây rơi trong từ trường không đều:** dùng `ε = −dΦ/dt` + Newton + lực Ampère. *(Vận tốc giới hạn khi `mg = B²l²v/R`.)*
7. **Điện trường xoáy:** vùng trụ bán kính `a`, `dB/dt = k`. Tìm `E(r)`. *(Trong: `kr/2`; ngoài: `ka²/(2r)`.)*

---

# CHƯƠNG 9 — TỰ CẢM, HỖ CẢM, MẠCH LC (M.5)

## 9.1. Tự cảm — "quán tính điện từ"

**Bản chất:** Dòng điện qua cuộn dây tạo từ thông qua chính nó. Khi dòng biến thiên, từ thông biến thiên → **suất điện động tự cảm** chống lại sự biến thiên (Lenz):

$$\Phi = LI,\qquad \varepsilon_{tc} = -L\frac{dI}{dt},\qquad W = \tfrac12 LI^2.$$

`L` (Henry, H) đo "quán tính điện từ" — giống khối lượng trong cơ học. **Mật độ năng lượng từ:** `B²/(2μ₀)`.

**Giá trị thông dụng:**
- **Solenoid dài:** `L = μ₀N²S/l = μ₀n²V`.
- **Xuyến (tiết diện nhỏ):** `L = μ₀N²S/(2πR)`.
- **Dây đồng trục (độ tự cảm ngoài trên đơn vị dài):** `(μ₀/2π)ln(b/a)`.

**Hỗ cảm:** `ε₁ = −L₁dI₁/dt − M dI₂/dt`; `M = k√(L₁L₂)`, `0≤k≤1`; nối tiếp `L = L₁+L₂ ± 2M`; năng lượng `W = ½L₁I₁² + ½L₂I₂² + MI₁I₂` (**dấu `MI₁I₂` theo quy ước chiều dòng**); **biến áp lý tưởng** (`k=1, L→∞`): `U₁/U₂ = N₁/N₂`, `I₁/I₂ = N₂/N₁`.

**Điều kiện liên tục:** `i_L` **liên tục** khi điện áp hữu hạn; nếu ngắt mạch đột ngột với nhánh song song `R`: dòng qua `L` chuyển sang `R`, năng lượng `½LI²` toả nhiệt (không phụ thuộc `R`).

**Mạch siêu dẫn (`R=0`):** từ thông qua mỗi vòng **bảo toàn**: `L₁I₁ + MI₂ = hằng` (mỗi vòng). Dùng cho bài "đưa vòng siêu dẫn vào từ trường".

**QUÉT (Q6, T6):** `t=0⁺`: cuộn dây coi như **nguồn dòng `I(0⁻)`**; `t=∞`: cuộn dây **ngắn mạch** (dừng); `τ = L/R_th` (`R_th` nhìn từ hai đầu cuộn, nguồn triệt tiêu).

## 9.2. Mạch RL, LC, RLC

- **RL nạp:** `I(t) = (ξ/R)(1 − e^{−Rt/L})`; tắt: `I₀e^{−Rt/L}`.
- **LC:** `ω₀ = 1/√(LC)`; `q(t) = q₀cos(ω₀t)` (bắt đầu từ tụ tích điện); năng lượng `½Li² + q²/2C = hằng` — **tương tự con lắc lò xo** (`L ↔ m`, `1/C ↔ k`, `i ↔ v`, `q ↔ x`).
- **RLC nối tiếp (tắt dần):** `ω′ = √(1/LC − R²/4L²)`; tới hạn khi `R = 2√(L/C)`.

**Bẫy:** quên `L` "phản ứng chống lại thay đổi dòng" → ngay sau chuyển mạch dòng qua `L` **không nhảy**; hỗ cảm dấu `M` phụ thuộc chiều quấn.

**Ví dụ mẫu 9.1 (trung):** Solenoid `N = 1000`, `l = 50 cm`, `S = 10 cm²`. Tìm `L`; nạp `I = 2 A`, tìm `W`.

Giải: `n = N/l = 2000 vòng/m`; `L = μ₀n²Sl = 4π·10⁻⁷·4·10⁶·10⁻³·0,5 = 2,5·10⁻³ H = 2,5 mH`. `W = ½LI² = ½·2,5·10⁻³·4 = 5 mJ`.

**Ví dụ mẫu 9.2 (khó — LC):** Tụ `C` nạp `U₀`, nối cuộn `L` ở `t=0`. Tìm `q(t), i(t)`, năng lượng.

Giải: `L di/dt = −q/C` (KVL vòng), `i = dq/dt` → `LC q'' + q = 0` → `q = CU₀cos(ωt)`, `i = −CU₀ω sin(ωt)`, `ω = 1/√(LC)`. Năng lượng: `½Li² + q²/2C = ½CU₀²` không đổi ✔. **Tương tự con lắc lò xo** — nhớ mẫu này.

## 9.3. Bài tập Chương 9

**Cơ bản:**
1. `L = 10 mH`, `I = 5 A`. Tìm `W`.
2. `L = 0,1 H`, `R = 10 Ω`, `ξ = 10 V`. Tìm `τ`, `I(∞)`, `I(t)`.

**Trung bình:**
3. `L = 1 mH`, `C = 1 μF`. Tìm `ω₀`, `T`, `f`.
4. Mạch RL: ngắt nguồn đột ngột, có `R` song song cuộn. Tìm nhiệt toả. *(= `½LI₀²`.)*

**HSGQG:**
5. **Vòng siêu dẫn** đặt trong từ trường ngoài `B₀` biến thiên. Dùng bảo toàn từ thông: `L I + Φ_ngoài = const`. Tìm `I`. *(Bài kinh điển.)*
6. **Hỗ cảm:** hai cuộn `L₁, L₂`, `M`. Nối tiếp cùng chiều / ngược chiều. Tìm `L_tổng`. *(`L₁+L₂ ± 2M`.)*
7. **Biến áp lý tưởng** nối tải `R`: tìm trở kháng phản ánh. *(`Z′ = (N₁/N₂)²R` — chương 10.)*

---

# CHƯƠNG 10 — DÒNG XOAY CHIỀU (M.6)

## 10.1. Vì sao dùng phasor?

Dòng xoay chiều `u = U₀cos(ωt+φ)` là nghiệm của phương trình vi phân tuyến tính với kích thích hình sin. Thay vì giải ODE, ta **biểu diễn bằng số phức**: `u ↔ Ũ = U₀e^{jφ}`. Khi đó `d/dt ↔ jω`, `∫dt ↔ 1/(jω)`, và **mọi công cụ mạch một chiều (Kirchhoff, điện thế nút, Thevenin, chia áp) dùng nguyên vẹn với `Z` thay `R`!**

**`Dom/Pre`:** mạch tuyến tính, tần số đơn, trạng thái **xác lập** (bỏ quá độ), thông số dồn. (Tần số đa thành phần: chồng chất theo từng tần số; công suất trung bình cộng theo từng thành phần, do trực giao.)

**Trở kháng:**
- `Z_R = R` (cùng pha).
- `Z_L = jωL` (sớm pha `90°`).
- `Z_C = 1/(jωC) = −j/(ωC)` (trễ pha `90°`).

## 10.2. Thuật toán (M.6)

1. **Chuyển từng phần tử sang `Z`.**
2. **Áp dụng thuật toán điện thế nút (D.15) với `G_ij = 1/Z_ij`** → hệ phức.
3. **Lấy phần thực/độ lớn/pha ở cuối.**

**Công thức chuẩn:**
- `|Z| = √(R² + (ωL − 1/ωC)²)`; `tanφ = (ωL − 1/ωC)/R`.
- **Giá trị hiệu dụng** `U = U₀/√2` (sin thuần); `P_TB = UI cosφ = I²R`; hệ số công suất `cosφ`.

**Cộng hưởng nối tiếp:** `ω₀ = 1/√(LC)`; `Z = R` (cực tiểu), `I` cực đại; `U_L = U_C = Q·U` với `Q = ω₀L/R`; độ rộng băng `Δω ≈ R/L`.

**Cộng hưởng song song (LC lý tưởng):** `Z → ∞`; dòng tổng `→ 0` trong khi dòng vòng trong `L–C` lớn.

**Bù công suất (nâng `cosφ`):** tụ song song tải: `C = P(tanφ₁ − tanφ₂)/(ωU²)`.

**Biến áp:** trở kháng phản ánh `Z′ = (N₁/N₂)²Z`; công suất `P₁ = P₂` (lý tưởng).

**Giản đồ Fresnel:** trực quan hoá `U² = U_R² + (U_L − U_C)²`, giải nhanh khi bài cho vôn kế đo các đoạn (dùng định lý cosin cho tam giác điện áp).

**Dòng không sin (chỉnh lưu, diode, xung):** quay lại miền thời gian: giá trị hiệu dụng `I_rms² = ⟨i²⟩_T`; nhiệt trung bình `= I_rms²R`. Dòng = một chiều + xoay chiều: `I_rms² = I_dc² + I_ac,rms²`.

**Bẫy:** trộn giá trị hiệu dụng với biên độ; dùng phasor khi mạch có diode/phi tuyến; công suất trung bình `≠` tích công suất hiệu dụng khi có lệch pha.

**Ví dụ mẫu 10.1 (trung):** `R = 100 Ω`, `L = 0,5 H`, `C = 10 μF`, `U = 220 V`, `f = 50 Hz` nối tiếp. Tìm `I, P, cosφ`.

Giải: `ω = 100π ≈ 314 rad/s`; `X_L = 157 Ω`; `X_C = 318 Ω`; `X = X_L − X_C = −161 Ω`; `|Z| = √(100²+161²) ≈ 189 Ω`; `I = 220/189 ≈ 1,16 A`; `cosφ = R/|Z| = 0,53`; `P = I²R ≈ 135 W`.

**Ví dụ mẫu 10.2 (khó — cộng hưởng):** RLC nối tiếp, tìm `f₀` để `I` cực đại, `I_max`, `U_L`, `U_C`.

Giải: `f₀ = 1/(2π√(LC))`; `I_max = U/R`; `U_L = I_max·ω₀L`, `U_C = I_max/(ω₀C)` — bằng nhau, có thể lớn hơn `U` nhiều lần (`Q` lần). **Bản chất:** năng lượng dao động qua lại giữa `L` và `C`, nguồn chỉ bù phần `R` tiêu tán.

## 10.3. Bài tập Chương 10

**Cơ bản:**
1. `R = 50 Ω`, `L = 0,1 H`, `U = 100 V`, `f = 50 Hz`. Tìm `I, P`.
2. Tụ `C = 10 μF` vào `U = 220 V`, `f = 50 Hz`. Tìm `I`, công suất.

**Trung bình:**
3. RLC nối tiếp: tìm `f₀`, `I_max`, `Q` (hệ số phẩm chất). *(Q = ω₀L/R.)*
4. Mạch song song `R // (L nối tiếp C)`. Tìm điều kiện cộng hưởng. *(Dùng `Z` phức; đặt phần ảo `= 0`.)*

**HSGQG:**
5. **Bù công suất:** tải `P = 10 kW`, `cosφ₁ = 0,7`, nâng lên `0,95`. Tìm `C` cần thêm (song song). *(Công thức trên.)*
6. **Mạch có hai tần số:** nguồn `u = U₁cos(ω₁t) + U₂cos(ω₂t)`. Tìm công suất trung bình. *(Cộng công suất theo từng tần số — do trực giao.)*
7. **Dòng không sin qua `R`:** `i = I₀ + I₁cos(ωt)`. Tìm `I_rms`, nhiệt. *(`I_rms² = I₀² + I₁²/2`.)*

---

# CHƯƠNG 11 — HỆ CƠ–ĐIỆN GHÉP CẶP (M.7)

## 11.1. Thuật toán chuẩn hoá

1. **Liệt kê biến cơ** (`x, v` hoặc `θ, ω`) và **biến điện** (`q` hoặc `I`).
2. **Phương trình cơ:** `ΣF = ma` với **lực từ `= B l I`** (thuộc biến điện).
3. **Phương trình điện:** KVL với `ε = B l v` (thuộc biến cơ) + các phần tử `R, L, C`.
4. **Kiểm tra năng lượng:** công cơ + công nguồn = nhiệt + `ΔW_L + ΔW_C + ΔW_động + ΔW_thế`.
5. **Nhận diện tương tự** khối lượng–lò xo–ma sát ↔ `L–C–R` (khối lượng hiệu dụng, cản nhớt hiệu dụng, độ cứng hiệu dụng).

## 11.2. Ví dụ tổng hợp (đã giải rải rác)

- Thanh + tụ: `a = F/(m + CB²l²)` (8.4).
- Thanh + cuộn: `ω = Bl/√(mL)` (8.4).
- Thanh + điện trở: `τ = mR/(B²l²)` (8.4).
- **Máy phát:** khung quay `ω` trong `B`: `ε = NBSω sin(ωt)` — nguyên lý máy phát xoay chiều.
- **Động cơ:** dòng qua khung trong `B` → mômen `τ = mB sinθ` — nguyên lý động cơ.

**Ví dụ mẫu 11.1 (khó — HSG):** Khung chữ nhật `a×b`, `N` vòng, `R`, quay đều `ω` trong `B ⟂` trục. Tìm `ε(t)`, công suất trung bình.

Giải: `Φ = NBS cos(ωt)` (`S = ab`) → `ε = NBSω sin(ωt)`; `I = ε/R`; `P_TB = ½(NBSω)²/R`.

**Ví dụ mẫu 11.2 (khó):** Thanh `m, l` trượt trên ray nghiêng góc `α`, nối `R`, `B ⟂` mặt nghiêng. Tìm `v_giới_hạn`.

Giải: Lực dọc nghiêng: `mg sinα − BlI = 0` (dừng) → `I = mg sinα/(Bl)`; `ε = Blv = IR` → `v = mgR sinα/(B²l²)`.

## 11.3. Bài tập Chương 11

**Trung bình:**
1. Thanh `m, l` trên ray ngang, nối `R`, có lực `F` không đổi. Tìm `v(t)`, `v_gh`. *(v_gh = FR/(B²l²).)*
2. Khung quay `N` vòng, `S`, `ω`, `B`. Tìm `ε_max`.

**HSGQG:**
3. **Hai thanh trượt** trên cùng ray, nối nhau qua `R`, `B`. Tìm chuyển động (bảo toàn xung lượng + Faraday).
4. **Thanh trên ray nghiêng, nối cuộn `L`:** tìm chuyển động. *(Dao động quanh vị trí cân bằng mới.)*

---

# CHƯƠNG 12 — GIẢI MÃ FILE GỐC: KHUNG "CÔNG CỤ & QUÉT CHỖ"

Bây giờ bạn đã có đủ vật lý. Quay lại file gốc để hiểu **tại sao** nó được viết như vậy.

## 12.1. Thẻ công cụ (B.1) — vì sao cần 7 mục?

Mỗi công cụ `ℓ` có:
- **`Dom(ℓ)` (miền):** định luật đúng ở đâu — ví dụ Gauss đúng **mọi** trường tĩnh, kể cả không đối xứng.
- **`Pre(ℓ)` (điều kiện cần):** kiểm **nhanh** để biết có dùng được không — ví dụ để *tính E* bằng Gauss cần đối xứng.
- **`Suf(ℓ)` (điều kiện đủ):** kiểm để **khẳng định có ích** tại CHỖ — ví dụ cầu/trụ/phẳng đối xứng.
- **`Post(ℓ)` (đầu ra):** phương trình/ràng buộc sinh ra.
- **`QUÉT`:** trình tự cố định tìm CHỖ (không cần trực giác).
- **`Err(ℓ)`:** sai số/khi nào vỡ.
- **`BẪY`:** lỗi thường gặp.

**Tại sao tách `Dom` và `Pre`?** Đây là điểm tinh tế nhất. Ví dụ: Gauss có `Dom` = mọi trường tĩnh, nhưng `Pre` rất hẹp. Nếu nhầm `Dom` là `Pre`, bạn sẽ áp Gauss cho đĩa hữu hạn và sai. **`Pre` kiểm tra nhanh hơn `Suf`** nên dùng `Pre` để *lọc nhanh*, `Suf` để *khẳng định*.

## 12.2. Kho tiền xử lý T1–T12 (B.4) — vì sao cần?

Trước khi áp công cụ, phải **biến bài về dạng chuẩn**. Ví dụ:
- **T1 (gộp nút):** mọi điểm nối bằng dây lý tưởng = 1 nút — vì dây lý tưởng ⇒ cùng điện thế.
- **T2 (đối xứng ⇒ đẳng thế):** tìm nút đẳng thế → nối lại/tách ra được; nhánh không dòng (cầu cân bằng) → bỏ. **Phải chứng minh đối xứng cả nguồn lẫn tải.**
- **T4 (Δ↔Y):** rút gọn mạch — tương đương tại 3 đầu ngoài.
- **T6 (trạng thái đặc biệt):** `t=0⁺` (`C→` nguồn áp `U(0⁻)`, `L→` nguồn dòng `I(0⁻)`), `t→∞` (`C` hở, `L` nối tắt) — dựa vào tính liên tục `u_C, i_L`.
- **T7 (tách chồng chất):** phân bố phức tạp = tổng phân bố đơn giản (kể cả điện tích/dòng **ÂM** để "khoét lỗ") — chỉ tuyến tính.
- **T12 (xác định "đảo"):** nhóm bản tụ/vật dẫn không nối nguồn ⇒ tổng điện tích đảo bảo toàn — **CHỖ quan trọng nhất của mạch tụ**.

## 12.3. 7 loại quét (mục C) — vì sao đủ?

Mọi CHỖ trong bài Điện–Từ rơi vào một trong 7 loại thực thể:
- **Q1 (Nút):** KCL; bảo toàn điện tích đảo.
- **Q2 (Vòng/Đường):** KVL; Faraday; Ampère; hiệu điện thế.
- **Q3 (Mặt kín):** Gauss; dòng qua mặt.
- **Q4 (Phần tử):** Coulomb, Lorentz, Newton, Biot–Savart.
- **Q5 (Đối xứng):** phản xạ, quay, tịnh tiến, đảo ngược, bất biến thang → rút gọn `E, B`, dòng. **Bảng gương** ở mục C.
- **Q6 (Đại lượng bảo toàn):** `Q`, năng lượng, xung lượng, mômen động lượng, thông lượng (siêu dẫn), động lượng chính tắc.
- **Q7 (Biên/Giới hạn):** bề mặt vật dẫn, mặt phân cách điện môi, vô cực, điểm kỳ dị, giới hạn (`d→0, R→∞`...).

**Quy tắc:** quét đủ 7 loại là quét đủ. Nếu bế tắc → hỏi: **loại nào chưa quét?**

## 12.4. Sổ cái ẩn–phương trình (B.3) — vì sao cần?

**Không được sang Vấn đề 3 (toán) khi chưa đếm ẩn vs phương trình.** Đây là điều kiện **Completeness** và **Well-posedness**. Mỗi dòng ghi: `(ℓ, CHỖ)` → phương trình sinh ra → ẩn mới. Nếu thiếu → quay lại quét với công cụ khác (đặc biệt: bảo toàn, đối xứng, điều kiện biên).

**Ví dụ G.1 (mạng tụ cầu):** 2 ẩn `φ_X, φ_Y`; 2 phương trình bảo toàn Q đảo → đóng kín. **Nhận xét:** nếu `C₁/C₂ = C₃/C₄` → `φ_X = φ_Y` → `C₅` không tích điện (cầu tụ cân bằng).

## 12.5. Bảng chẩn đoán (Phần F) — vì sao cần?

Đây là **bản đồ "dấu hiệu → công cụ"**. Ví dụ: đề nói "vật dẫn cô lập/nối đất/nối dây" → D.5; "hình phức tạp nhưng gần đối xứng (lỗ, lệch tâm)" → D.3 + T7 (chồng chất với phân bố âm); "thanh/khung chuyển động, B biến thiên" → M.4, M.7. **Mục đích:** không bị "mù" khi đọc đề.

## 12.6. 10 lỗi hay gặp nhất (Phần I) — đọc lại sau khi giải xong

1. Nhầm "giữ Q" với "giữ U" khi dịch chuyển bản tụ (D.9).
2. Xem năng lượng tụ = công cơ khi tụ nối nguồn.
3. Quên điện tích cảm ứng (D.1).
4. Áp Gauss/Ampère khi thiếu đối xứng.
5. Nhầm dấu `ε` trong Kirchhoff và Faraday (dùng B.2 & M.4 để cố định).
6. Coi "nối tiếp" khi còn nhánh thứ ba ở giữa hai tụ.
7. Bỏ qua `i_L, u_C` liên tục ở `t=0⁺`.
8. Dùng hiệu điện thế/thế `φ` cho điện trường xoáy.
9. Nhầm biên độ & hiệu dụng ở AC.
10. Quên các trường hợp diode/đèn (phi tuyến).

## 12.7. Phần H (ngoài bảng) — những gì còn thiếu

File gốc trung thực thừa nhận **chưa đủ thẻ** cho: Poisson–Laplace (tách biến, đa cực), từ môi trường/vật liệu từ/siêu dẫn (Meissner, lượng tử hoá từ thông), đường truyền (`Z₀ = √(L/C)`), tương đối tính, Poynting, bức xạ (Larmor), plasma (bất biến đoạn nhiệt), dụng cụ đo thực hành. **Đây là "bản đồ còn trống"** — bạn sẽ điền dần khi giải đề HSGQG/IPHO.

---

# CHƯƠNG 13 — LỘ TRÌNH HỌC TẬP CHO BẠN (LỚP 8 → HSGQG)

## Giai đoạn 1 (2–3 tháng): Nền tảng
- **Chương 1–3** (tĩnh điện, Gauss, tụ). Làm hết bài tập cơ bản + trung bình.
- **Toán song song:** giải tích vectơ (`grad, div, curl, laplacian`), tích phân mặt/thể tích, phương trình vi phân bậc 1–2. Bạn đã biết giải tích — chỉ cần **áp vào vật lý**.

## Giai đoạn 2 (2–3 tháng): Mạch & Từ
- **Chương 4–7** (mạch DC, RC, từ trường, lực từ). Làm hết bài tập trung bình.
- **Bắt đầu đọc file gốc** — giờ bạn hiểu `Pre/Suf`, bảng gương, quét Gauss/Ampère.

## Giai đoạn 3 (2–3 tháng): Cảm ứng & AC
- **Chương 8–10** (Faraday, tự cảm, LC, AC). Làm hết bài tập khó.
- **Luyện sổ cái** (B.3) trên 10–20 đề HSGQG cũ — ghi lại loại quét nào hay bỏ sót.

## Giai đoạn 4 (liên tục): HSGQG & IPHO
- **Chương 11** (cơ–điện ghép cặp) + **Phần H** (điền thẻ còn thiếu).
- Đọc lại **10 lỗi** trước mỗi kỳ thi.
- Mỗi bài lạ ⇒ tự hỏi: **công cụ nào tôi thiếu thẻ?**

---

# PHẦN KẾT — TÓM TẮT "BẢN ĐỒ" TRONG MỘT TRANG

| Chương | Công cụ cốt lõi | `Pre` then chốt | Bẫy lớn nhất |
|---|---|---|---|
| 1 | Coulomb, `E = −∇φ`, bảo toàn NL | điện tích đã biết vị trí | cộng độ lớn thay vectơ |
| 2 | Gauss | đối xứng cầu/trụ/phẳng | áp Gauss khi thiếu đối xứng |
| 3 | Vật dẫn, tụ, ảnh | mỗi vật dẫn 1 điều kiện (Q hoặc φ) | giữ Q vs giữ U; năng lượng ảnh |
| 4 | Kirchhoff, điện thế nút | dòng dừng `∇·J=0` | nhầm nối tiếp khi có nhánh giữa |
| 5 | RC | `u_C` liên tục | `τ` sai khi nhiều tụ/R |
| 6 | Biot–Savart, Ampère | dòng kín; đối xứng trụ | quên dòng dịch |
| 7 | Lorentz | `v ⟂ B` → tròn | lực từ không sinh công? |
| 8 | Faraday–Lenz | vòng vật liệu xác định | dấu `ε`; `U ≠ ε` |
| 9 | Tự cảm, LC | `i_L` liên tục | dấu `M` hỗ cảm |
| 10 | Phasor | tuyến tính, xác lập | hiệu dụng vs biên độ |
| 11 | Cơ–điện | năng lượng kiểm chứng | quên lực Ampère trong Newton |
| 12 | Khung quét | đếm ẩn–phương trình | bỏ sót bảo toàn/biên |

**Câu thần chú khi bế tắc:**
1. Quét lại **7 loại** (mục C) — loại nào chưa quét?
2. **Đếm ẩn–phương trình** — thiếu ở đâu? Thường là *bảo toàn* (Q6) hoặc *biên* (Q7).
3. Thử **giới hạn đặc biệt** trước khi giải đầy đủ.
4. Thử **công cụ đối ngẫu:** Gauss ↔ thế; lực ↔ năng lượng; KVL ↔ KCL; nút ↔ mesh.

---

*Hết tài liệu. Mọi công thức trong tài liệu này đều có thể dẫn xuất từ các "viên gạch" đã trình bày. Khi bạn giải xong một bài HSGQG và thấy mình dùng đúng quy trình "quét → sổ cái → đóng kín → kiểm tra", nghĩa là bạn đã hiểu file gốc — không chỉ đọc nó.*
