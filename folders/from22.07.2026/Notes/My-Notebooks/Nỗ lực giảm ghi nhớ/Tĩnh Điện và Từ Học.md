
# BỘ GỐC TỐI THIỂU — SUY RA TOÀN BỘ THƯ VIỆN ĐIỆN–TỪ TỪ ~10 Ý TƯỞNG

*Mục tiêu: không nhớ ~150 công thức trong file lớn. Nhớ bộ gốc dưới đây (có thể viết trên 1 mặt giấy), rồi **suy luận ra** mọi công thức khi cần. Mỗi mục có: tiên đề → tại sao nó sinh ra cả họ công thức → ví dụ tái tạo.*

---

## TẦNG 0 — 5 PHƯƠNG TRÌNH LÀ TOÀN BỘ VẬT LÝ (mọi thứ khác là hệ quả)

```
(1) ∮ E·dS = Q_trong/ε₀                      [Gauss]
(2) ∮ B·dS = 0                                [không có từ tích]
(3) ∮ E·dl = −dΦ_B/dt                         [Faraday]
(4) ∮ B·dl = μ₀I_trong + μ₀ε₀ dΦ_E/dt          [Ampère–Maxwell]
(5) F = q(E + v×B)                            [Lorentz]
```

Toàn bộ 300+ dòng trong file lớn — Coulomb, Biot–Savart, tụ, cuộn, mạch điện, cảm ứng, lực — **không phải kiến thức mới**, mà là (1)–(5) được:
- áp vào **hình học đặc biệt** (điểm, dây, mặt, cầu, trụ) → ra Coulomb, Biot–Savart;
- áp vào **mạch gộp thông số** (bỏ qua kích thước) → ra Ohm, KCL, KVL, L, C;
- lấy **đạo hàm/tích phân theo thời gian hoặc không gian** → ra cảm ứng, năng lượng, lực.

**Cách nhớ (5) sinh ra mọi "lực"**: điện tích đứng yên → chỉ còn qE (Coulomb); điện tích chuyển động trong B → qv×B (mọi bài quỹ đạo, Hall, lực lên dây IL×B).

**Coulomb & Biot–Savart không phải tiên đề riêng** — chúng là *nghiệm điểm* (hàm Green) của (1) và (4):
- Giải (1) cho 1 điện tích điểm, đối xứng cầu ⇒ E = kq/r² tự động hiện ra.
- Giải (4) vi phân cho 1 đoạn dòng ⇒ dB = (μ₀/4π) I dl×r̂/r² tự động hiện ra.
⇒ Bạn **không cần nhớ hai công thức này tách biệt**, chỉ cần nhớ (1),(4) + kỹ thuật ở Tầng 1.

---

## TẦNG 1 — 4 "MÁY SUY LUẬN" (meta-nguyên lý biến 5 PT thành công thức cụ thể)

Đây là phần quan trọng nhất: file lớn gọi nó là "công cụ", thực chất chỉ có **4 thao tác toán học** lặp đi lặp lại.

### 1. ĐỐI XỨNG — biến PT tích phân thành đại số
Nếu phân bố nguồn bất biến dưới một nhóm biến đổi (quay, tịnh tiến, phản xạ) thì **trường cũng phải bất biến dưới nhóm đó**. Hệ quả:
- Đối xứng đủ lớn (cầu/trụ/phẳng vô hạn) ⇒ |E| hoặc |B| hằng trên 1 mặt/đường ⇒ (1),(4) từ tích phân thành **đại số 1 dòng** (đây là toàn bộ nội dung mục D.3, M.2 của file lớn).
- Phản xạ gương: E là vector cực (đổi dấu khi đảo nguồn), B là giả vector (không đổi dấu kiểu đó vì sinh ra từ v×B hoặc I×dl — tích có hướng của 2 vector cực) ⇒ hai bảng "E nằm trong gương / B vuông góc gương" trong file lớn **không cần học thuộc**, tự suy ra bằng cách hỏi: phân bố nguồn soi gương có giống hệt không, rồi áp quy tắc "vector cực vs giả vector".
- Không có đối xứng đủ lớn ⇒ Gauss/Ampère **vô dụng để tính trường**, phải dùng máy #2.

### 2. CHỒNG CHẤT (tuyến tính) — biến hình phức tạp thành tổng hình đơn giản
(1)–(4) đều tuyến tính trong nguồn ⇒ trường của (A+B) = trường(A) + trường(B), kể cả khi "B" là nguồn **âm** (dùng để khoét lỗ). Đây là lý do:
- Tích phân Coulomb/Biot–Savart (dq, dl) chỉ là chồng chất liên tục.
- "Khoét lỗ" (cầu/trụ có hốc) chỉ là: trường(đặc) − trường(phần bị khoét) — không cần công thức riêng, tự viết lại bất cứ lúc nào.
- Mạch tuyến tính: chồng chất nguồn (triệt từng nguồn) = Thevenin/Norton chỉ là một cách gói ghém của chồng chất.

### 3. TÍNH DUY NHẤT NGHIỆM — cho phép "đoán rồi kiểm tra"
Nếu tìm được **một** hàm thoả mãn PT trường (Laplace/Poisson, tức hệ quả vi phân của (1)) **và** đúng điều kiện biên, thì đó là nghiệm duy nhất. Hệ quả:
- Phương pháp ảnh điện: không cần "giải" bài toán vật dẫn — chỉ cần *đoán* một điện tích ảo sao cho mặt vật dẫn thành mặt đẳng thế đúng yêu cầu, rồi nghiệm đó tự động đúng trong miền thực. (Không cần nhớ riêng từng công thức ảnh cho cầu/phẳng — chỉ cần nhớ **chiến lược "đoán ảnh sao cho biên đúng"**, công thức ảnh tự suy ra bằng hình học).
- Lý do công cô lập q khi đưa vào gần vật dẫn chỉ bằng *nửa* năng lượng tương tác thật–ảnh: vì ảnh không phải điện tích thật, nó chỉ là "đạo cụ toán học" — năng lượng thật phải tính bằng ∫F·dx với F thật (= lực Coulomb từ ảnh, nhưng tích phân dọc đường đi thật).

### 4. BẢO TOÀN — nguyên lý "đóng kín hệ phương trình"
Mọi đại lượng mà hệ không trao đổi với bên ngoài thì không đổi theo thời gian/qua biến đổi: điện tích tổng (nhất là trên "đảo" cô lập), năng lượng (nếu không ma sát/bức xạ), từ thông qua mạch siêu dẫn, mômen động lượng (khi lực xuyên tâm hoặc đối xứng trục). Đây chính là lý do:
- Mạch tụ dùng "bảo toàn Q trên đảo" thay vì phải giải PT vi phân.
- Bài va chạm ngắn dùng xung lượng (mΔv = qΔr×B) thay vì giải phương trình chuyển động đầy đủ.
- Khi bế tắc (thiếu phương trình để đóng hệ) → **luôn hỏi: có đại lượng bảo toàn nào tôi chưa dùng?**

---

## TẦNG 2 — TỪ TRƯỜNG LIÊN TỤC SANG MẠCH RỜI RẠC (lumped-element)

File lớn có hàng chục công thức mạch (R, L, C, KCL, KVL, Ohm toàn mạch...). Tất cả chỉ là (1)–(5) dưới **một phép gần đúng duy nhất: kích thước mạch << thời gian đặc trưng × c** (quasi-static), cộng với định nghĩa:

| Đại lượng gộp | Định nghĩa từ trường liên tục | Vì sao công thức hình học ra như vậy |
|---|---|---|
| R | R = ρ∫dl/S(l), tức tích phân E/J dọc dòng | Ohm vi mô J=σE tích phân theo đường dòng chảy |
| C | C = Q/U = Q/∫E·dl | (1) cho trường giữa 2 vật dẫn, U là tích phân E |
| L | L = Φ/I = ∫B·dS/I | (4)/Biot–Savart cho B rồi lấy thông lượng qua chính mạch |
| KCL | ∇·J = 0 (dòng dừng, không tích luỹ điện tích) tích phân trên 1 nút | Hệ quả bảo toàn điện tích (Tầng 1.4) |
| KVL | ∮E·dl = −dΦ/dt ≈ 0 khi quasi-static (Φ của riêng vòng mạch nhỏ) | (3) với Φ≈0 trong gần đúng thông số dồn; khi có cuộn cảm, Φ không bỏ qua ⇒ chính là số hạng L dI/dt |

**Hệ quả quan trọng**: bạn không cần nhớ "KVL" như một luật riêng — nó **là** định luật Faraday (3) trong giới hạn tĩnh. Số hạng "L dI/dt" trong KVL chính là phần Φ mà bạn "quên bỏ qua" ở bước quasi-static. Vì vậy:
- Mạch thuần trở: Φ≈0 hoàn toàn ⇒ Σ(IR) = Σε (D.14, D.15).
- Mạch có cuộn: Φ của chính cuộn không bỏ qua được ⇒ thêm L dI/dt (M.5).
- Mạch có tụ: tụ là nơi tích Q ⇒ KCL tại bản tụ cho q = ∫I dt, không phải "ngoại lệ" mà vẫn là bảo toàn điện tích tại 1 nút/đảo (Tầng 1.4).

**Dòng xoay chiều (M.6) không phải kiến thức mới**: chỉ là nghiệm riêng dạng e^{jωt} của cùng hệ phương trình vi phân tuyến tính ở trên ⇒ R,L,C → R, jωL, 1/jωC là **đạo hàm/tích phân viết lại bằng số phức**, rồi áp y hệt luật mạch 1 chiều (Tầng 2). Không học riêng "quy tắc AC".

---

## TẦNG 3 — NĂNG LƯỢNG: MỘT TÍCH PHÂN SINH RA MỌI CÔNG THỨC NĂNG LƯỢNG + LỰC

**Gốc duy nhất:**
```
W = ∫ (½ε₀E² + B²/2μ₀) dV        (mật độ năng lượng trường)
```
Mọi công thức năng lượng trong file lớn (vỏ cầu kQ²/2R, cầu đặc 3kQ²/5R, tụ CU²/2, cuộn LI²/2...) là **tích phân trên của E hoặc B cụ thể** — không phải công thức độc lập cần nhớ. Muốn kiểm tra công thức nào trong file lớn, chỉ cần: viết E(r) (từ Tầng 1.1), bình phương, nhân ½ε₀, tích phân dV.

**Lực từ năng lượng (nguyên lý công ảo) — chỉ một ý tưởng, hai cách diễn đạt do đổi biến:**
- Nếu **cô lập điện tích/từ thông** (không có nguồn bơm thêm năng lượng): F = −∂W/∂x (hệ tự giảm năng lượng để sinh công cơ).
- Nếu **giữ cố định điện áp/dòng** (nguồn nối sẵn, nguồn phải bơm thêm năng lượng khi hệ dịch chuyển): F = +∂W/∂x.
Đây **không phải hai công thức khác nhau** — chỉ là Legendre transform giữa hai biến (Q hay U). Bẫy "nhầm giữ Q với giữ U" trong file lớn (D.9, D.17) biến mất nếu bạn luôn tự hỏi: *lúc dịch chuyển, nguồn có đang nối không?* — nối ⇒ dùng dấu +; cắt nguồn/cô lập ⇒ dùng dấu −.

**Nhiệt toả khi chuyển mạch (nối 2 tụ, nạp tụ qua nguồn...)**: luôn = năng lượng mất đi so với bảo toàn Q (Tầng 1.4), không phụ thuộc R — vì R chỉ quyết định *tốc độ* toả nhiệt, không quyết định *tổng* nhiệt (tích phân I²R dt không đổi khi đổi R vì cả I(t) và thời gian đều đổi bù trừ, miễn trạng thái đầu–cuối như nhau).

---

## TẦNG 4 — CẢM ỨNG ĐIỆN TỪ: CHỈ LÀ (3) ÁP DỤNG ĐÚNG MIỀN TÍCH PHÂN

Toàn bộ mục M.4 (file lớn) quy về: (3) đúng cho **một đường cong C cố định trong không gian** tại mỗi thời điểm, Φ tính qua mặt tựa lên C đó. Khi vật liệu (dây) chuyển động, phải tách:
```
ε_tổng = -dΦ/dt  (Cách A, dùng khi vòng mạch vẽ qua không gian dễ tính Φ(t))
        = ∮(v×B)·dl trên phần tử di chuyển (Cách B, trực tiếp từ Lorentz (5))
```
Hai cách này **luôn cho cùng kết quả** vì cùng là hệ quả của (3)+(5) — file lớn dùng cả hai chỉ để kiểm tra chéo, không phải hai định luật khác nhau. Mọi công thức "thanh trượt", "đĩa Faraday", "thanh quay" (M.4) chỉ là Cách B với hình học khác nhau (v khác nhau theo bán kính với vật quay ⇒ tích phân ra ωR²/2).

**Điện trường xoáy không có thế** (E_φ trong vùng B biến thiên) chính là vì ∮E·dl ≠ 0 — mâu thuẫn trực tiếp với định nghĩa "có thế" (∮E·dl=0 luôn đúng). Không cần nhớ là "ngoại lệ", chỉ cần nhớ: **thế φ chỉ tồn tại khi (3) có vế phải = 0** (tĩnh).

---

## TẦNG 5 — QUY TRÌNH GIẢI (không đổi, chỉ là áp Tầng 0–4 theo thứ tự)

1. Liệt kê nguồn, vật dẫn/đảo, đại lượng cần tìm.
2. Hỏi: có đối xứng đủ lớn? → dùng máy #1 (Gauss/Ampère đại số).
3. Không đủ đối xứng → chồng chất (máy #2): chia nhỏ, tích phân, hoặc đoán nghiệm + tính duy nhất (máy #3, cho vật dẫn).
4. Mạch gộp (kích thước << thời gian/c) → chuyển sang Tầng 2 (R, L, C, KCL, KVL).
5. Cần lực/nhiệt/năng lượng → Tầng 3 (tích phân W, rồi đạo hàm đúng biến cố định).
6. Có chuyển động + từ trường → Tầng 4 (chọn Cách A hoặc B, dùng cách nào tính Φ(t) hoặc v×B dễ hơn).
7. Thiếu phương trình để đóng hệ → quay lại máy #4 (bảo toàn: Q, năng lượng, động lượng, mômen, từ thông).
8. Kiểm tra: thứ nguyên, giới hạn đặc biệt, dấu (nguồn có đang nối không?), số ẩn = số phương trình.

---

## TẦNG 6 — TÁI TẠO THỬ 5 CÔNG THỨC TRONG FILE LỚN (để tự kiểm tra bộ gốc có đủ không)

1. **E đĩa tròn trên trục** (D.2): chồng chất (máy #2) các vòng tròn mỏng dR, mỗi vòng dùng công thức vòng tròn (chính nó suy từ Coulomb + đối xứng trục) → tích phân theo R.
2. **R_tương đương khối lập phương** (D.15): không có công thức riêng — chỉ là KCL (= Tầng 1.4) tại từng đỉnh + đối xứng (máy #1: các đỉnh đối xứng qua đường chéo khối có cùng điện thế) để gộp nút, rồi Ohm nối tiếp/song song (Tầng 2).
3. **Lực kéo điện môi vào tụ nối nguồn U** (D.8): Tầng 3 — viết C(x) hình học, W(x,U)=CU²/2, dùng F=+∂W/∂x vì nguồn đang nối.
4. **Bất biến đoạn nhiệt / mômen động lượng chính tắc trong B không đều** (M.3): hệ quả của đối xứng trục (máy #1: không có lực theo φ) ⇒ mômen động lượng theo trục đó bảo toàn (máy #4) sau khi cộng thêm phần "động lượng từ" qΦ/2π do thế vector — không phải công thức riêng, là bảo toàn góc tổng quát hoá khi có từ trường.
5. **Nhiệt ½Cξ² khi nạp tụ qua nguồn** (D.9): Tầng 3 — năng lượng nguồn cấp = Qξ = Cξ² (nguồn giữ U cố định, công thức Tầng 2 Q=CU); năng lượng tụ nhận = ½Cξ² (Tầng 3); phần còn lại ½Cξ² bắt buộc thành nhiệt theo bảo toàn năng lượng (máy #4) — không phụ thuộc R vì R không xuất hiện trong hai số hạng trên.

---

## TÓM TẮT 1 CÂU

> **5 phương trình (Maxwell tích phân + Lorentz) + 4 máy suy luận (đối xứng, chồng chất, tính duy nhất, bảo toàn) + 1 tích phân năng lượng + phép gần đúng "gộp thông số" = toàn bộ file lớn.** Mọi công thức cụ thể là một lần áp dụng có chủ đích của bộ gốc này vào một hình học/điều kiện cụ thể — hãy luyện suy lại chứ đừng thuộc lòng.
