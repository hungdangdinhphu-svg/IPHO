# Giải quyết Vấn đề 1 & Vấn đề 2 cho: Đơn vị — Phân tích Thứ nguyên — Sai số — Phương án Thực hành

> **Lưu ý phương pháp luận:** Tôi giữ nguyên tinh thần tài liệu của bạn. Mỗi mục dưới đây được trình bày như một **CÔNG CỤ (ℓ)** với cấu trúc chuẩn: `Dom(ℓ)`, `Pre(ℓ)`, `Suf(ℓ)`, `Post(ℓ)`, `Err(ℓ)`, cách **nhận diện CHỖ** (Vấn đề 1), và cách **chuyển Vật lý → Toán** (Vấn đề 2). Tôi cũng đánh dấu rõ chỗ nào là **suy luận của tôi**, chỗ nào là **kiến thức chuẩn**, để bạn không bị "ảo tưởng hiểu biết" theo đúng cảnh báo của bạn.

---

## TỔNG QUAN: VÌ SAO 4 CÔNG CỤ NÀY LÀ MỘT "HỌ CÔNG CỤ" (FAMILY OF TOOLS)?

Bốn thứ này không tách rời. Chúng tạo thành một **vòng lặp khép kín** trong cả lý thuyết lẫn thực hành:

```
        ┌─────────────────────────────────────────────────────────┐
        │   ĐƠN VỊ  ──►  PHÂN TÍCH THỨ NGUYÊN  ──►  SAI SỐ         │
        │      ▲                                          │        │
        │      │                                          ▼        │
        │      └────────  PHƯƠNG ÁN THỰC HÀNH  ◄───────────┘        │
        └─────────────────────────────────────────────────────────┘
```

- **Đơn vị** là *ngôn ngữ* để viết kết quả.
- **Phân tích thứ nguyên** là *bộ lọc logic* để kiểm tra và suy ra dạng kết quả.
- **Sai số** là *thước đo độ tin cậy* của kết quả.
- **Phương án thực hành** là *cầu nối* giữa lý thuyết và thực tại — nơi cả 3 thứ trên gặp nhau.

Với **HSGQG** và **IPHO**, 4 công cụ này xuất hiện ở **mọi bài** — kể cả bài lý thuyết thuần (dùng để kiểm tra) lẫn bài thực hành (dùng để sống còn). Đặc biệt IPHO có **1/2 thời gian là thực hành**, nên đây là "vũ khí sống còn".

---

# PHẦN A — CÔNG CỤ 1: ĐƠN VỊ (UNITS)

## A.1. Định nghĩa & Bản chất

**Đơn vị** là một *chuẩn so sánh* được cộng đồng thống nhất, gắn với một đại lượng vật lý cụ thể. Một đại lượng vật lý **không có ý nghĩa** nếu không có đơn vị.

**Bản chất sâu xa:** Đơn vị là *hệ quy chiếu đo lường*. Đổi đơn vị = đổi hệ quy chiếu trong không gian 1 chiều của "độ lớn". Do đó, **mọi phương trình vật lý phải bất biến khi đổi đơn vị** — đây chính là cơ sở của phân tích thứ nguyên.

### A.1.1. Hệ đơn vị SI (7 đơn vị cơ bản)

| Đại lượng | Đơn vị | Ký hiệu |
|---|---|---|
| Độ dài | mét | m |
| Khối lượng | kilôgam | kg |
| Thời gian | giây | s |
| Cường độ dòng điện | ampe | A |
| Nhiệt độ | kelvin | K |
| Lượng chất | mol | mol |
| Cường độ sáng | candela | cd |

Mọi đơn vị khác là **đơn vị dẫn xuất**: `[N] = kg·m/s²`, `[J] = kg·m²/s²`, `[W] = kg·m²/s³`, `[V] = kg·m²/(s³·A)`, v.v.

### A.1.2. Các hệ đơn vị quan trọng trong Olympic

| Hệ | Khi nào dùng | Ghi chú |
|---|---|---|
| **SI** | Mặc định | Chuẩn quốc tế |
| **CGS** | Điện từ lý thuyết, plasma | 1 N = 10⁵ dyn |
| **Gaussian** | Điện từ nâng cao | Trường E và B **cùng thứ nguyên** |
| **Natural units** (ℏ=c=1) | Vật lý hạt, lý thuyết trường | Năng lượng = khối lượng = 1/độ dài |
| **Atomic units** | Vật lý nguyên tử | e = mₑ = ℏ = 1 |
| **Å, eV, u** | Vật lý nguyên tử/hạt nhân | Tiện lợi số học |

**Ví dụ IPHO:** Một bài về dao động plasma có thể cho ω_p = √(n·e²/(ε₀·mₑ)). Nếu dùng Gaussian, công thức thành ω_p = √(4π·n·e²/mₑ) — cùng vật lý, khác biểu diễn. **Nắm cả hai là bắt buộc nếu muốn đọc Landau, Jackson, và đề IPHO.**

---

## A.2. Cấu trúc CÔNG CỤ: Đơn vị

```
Dom(ℓ_units) = { mọi đại lượng vật lý trong mọi bài toán }
Pre(ℓ_units)  = {
    (1) Đã xác định đại lượng cần biểu diễn,
    (2) Hệ đơn vị được chọn (hoặc mặc định SI),
    (3) Biết mọi hằng số vật lý liên quan (G, c, ℏ, k_B, ...)
}
Suf(ℓ_units)  = {
    (1) Mọi số hạng trong một phương trình có cùng thứ nguyên,
    (2) Đơn vị cuối cùng của đáp án khớp với đại lượng được hỏi,
    (3) Hằng số tổ hợp có thứ nguyên đúng (ví dụ √(l/g) có thứ nguyên thời gian)
}
Post(ℓ_units) = {
    (1) Phương trình vật lý viết dưới dạng "sạch" (không còn đơn vị ẩn),
    (2) Đáp án có thể kiểm tra ngay bằng thứ nguyên,
    (3) Có thể chuyển đổi sang hệ khác nếu cần
}
Err(ℓ_units)  = {
    (1) Sai số do đổi đơn vị (làm tròn),
    (2) Sai số do dùng hệ hỗn hợp (SI + eV + Å),
    (3) Trong IPHO: yêu cầu viết đáp án với số chữ số có nghĩa phù hợp
}
```

---

## A.3. VẤN ĐỀ 1 — Nhận diện CHỖ để dùng ĐƠN VỊ

Đơn vị **không phải là công cụ giải**, mà là **công cụ chuẩn hóa và kiểm tra**. Vậy CHỖ để dùng là gì?

### A.3.1. CHỖ #1 — Đầu bài: chọn hệ đơn vị

**Dấu hiệu nhận biết:**
- Đề bài trộn nhiều đơn vị (cm, mm, nm, eV, keV, MeV, u, Å, năm ánh sáng...).
- Đề bài không nói rõ hệ đơn vị.

**Hành động:** Ngay từ đầu, **chọn một hệ đơn vị thống nhất** và **đổi hết về hệ đó**. Đây là *pre-processing* kinh điển.

**Ví dụ HSGQG:** Đề cho "electron được gia tốc qua hiệu điện thế 10 kV, bước sóng de Broglie là bao nhiêu pm?" → Phải đổi: 10 kV = 10⁴ V, mₑ = 9.11×10⁻³¹ kg, h = 6.626×10⁻³⁴ J·s, và **nhớ** 1 eV = 1.602×10⁻¹⁹ J. Nếu không thống nhất, bạn sẽ ra đáp án sai đơn vị (pm thay vì nm, hoặc ngược lại).

### A.3.2. CHỖ #2 — Cuối bài: kiểm tra thứ nguyên đáp án

**Dấu hiệu nhận biết:**
- Đã có đáp án nhưng chưa chắc đúng.
- Đáp án có dạng tích/thương của nhiều đại lượng.

**Hành động:** Viết thứ nguyên của từng đại lượng, nhân/chia theo công thức, so với thứ nguyên của đại lượng được hỏi.

**Ví dụ:** Chu kỳ con lắc đơn T = 2π√(l/g). Thứ nguyên: √(m / (m/s²)) = √(s²) = s. ✓ Đúng.

### A.3.3. CHỖ #3 — Khi đổi hệ đơn vị (CGS ↔ SI, Gaussian ↔ SI)

**Dấu hiệu nhận biết:**
- Đọc tài liệu nước ngoài (Landau, Jackson) dùng Gaussian.
- Đề IPHO có thể cho hằng số dưới dạng Gaussian.

**Hành động:** Dùng bảng chuyển đổi. **Đây là CHỖ cực kỳ hay bị bỏ sót.**

**Ví dụ:** Trong Gaussian, định luật Coulomb: F = q₁q₂/r². Trong SI: F = q₁q₂/(4πε₀r²). Do đó, **điện tích trong Gaussian có thứ nguyên khác SI** (trong Gaussian, [q²] = erg·cm = g·cm³/s²; trong SI, [q] = C = A·s). Khi chuyển đổi, phải cẩn thận với **hệ số 4πε₀**.

### A.3.4. CHỖ #4 — Chọn đơn vị tự nhiên để đơn giản hóa

**Dấu hiệu nhận biết:**
- Bài toán có nhiều hằng số vật lý (G, c, ℏ, k_B, ...).
- Bài toán ở thang nguyên tử/hạt nhân/thiên văn.

**Hành động:** Đặt ℏ = c = 1 (natural units), hoặc e = mₑ = ℏ = 1 (atomic units). Khi đó, các công thức trở nên cực gọn.

**Ví dụ:** Năng lượng Hartree E_h = mₑe⁴/(4πε₀)²ℏ² ≈ 27.2 eV. Trong atomic units, E_h = 1. Bán kính Bohr a₀ = 1.

**Cảnh báo:** Khi trả đáp án, **phải đổi về SI** (hoặc đơn vị đề yêu cầu). Nhiều thí sinh quên bước này.

---

## A.4. VẤN ĐỀ 2 — Chuyển Vật lý → Toán qua ĐƠN VỊ

Đơn vị giúp chuyển Vật lý → Toán theo 3 cách:

### A.4.1. Cách 1: Chuẩn hóa bài toán

Đưa mọi đại lượng về cùng hệ → bài toán trở thành **bài toán số thuần túy**.

**Ví dụ:** Một bài về dao động của vật nặng gắn lò xo, đề cho m = 100 g, k = 40 N/m. Nếu để nguyên, phương trình vi phân có dạng m·x'' = -k·x với m, k là số có đơn vị. Sau khi chuẩn hóa (đổi về SI: m = 0.1 kg, k = 40 N/m), ta có x'' = -400·x → ω = 20 rad/s. **Bài Vật lý đã thành bài Toán giải phương trình vi phân.**

### A.4.2. Cách 2: Đồng nhất hóa thứ nguyên để tìm dạng hàm

Đây là **cầu nối trực tiếp** sang phân tích thứ nguyên (Công cụ 2). Xem phần B.

### A.4.3. Cách 3: Kiểm tra tính hợp lệ của mô hình

Nếu một phương trình Vật lý có số hạng **khác thứ nguyên**, mô hình sai. Đây là **CHỖ** để quay lại Vấn đề 1 (chọn lại công cụ).

**Ví dụ:** Phương trình dao động tắt dần: m·x'' + b·x' + k·x = 0. Kiểm tra: [m·x''] = kg·m/s² = N. [b·x'] = (kg/s)·(m/s) = kg·m/s² = N. [k·x] = (N/m)·m = N. ✓ Cả 3 số hạng cùng thứ nguyên → phương trình hợp lệ.

---

## A.5. BẢNG TÓM TẮT: ĐƠN VỊ

| Yếu tố | Nội dung |
|---|---|
| **Dom** | Mọi bài toán Vật lý |
| **Pre** | Xác định đại lượng, chọn hệ đơn vị, biết hằng số |
| **Suf** | Mọi số hạng cùng thứ nguyên, đáp án khớp đơn vị |
| **Post** | Phương trình sạch, đáp án kiểm tra được, chuyển hệ được |
| **Err** | Làm tròn, hệ hỗn hợp, số chữ số có nghĩa |
| **CHỖ (VĐ1)** | Đầu bài, cuối bài, đổi hệ, chọn hệ tự nhiên |
| **Chuyển VĐ2** | Chuẩn hóa, đồng nhất thứ nguyên, kiểm tra hợp lệ |

---

# PHẦN B — CÔNG CỤ 2: PHÂN TÍCH THỨ NGUYÊN (DIMENSIONAL ANALYSIS)

## B.1. Định nghĩa & Bản chất

**Phân tích thứ nguyên** là phương pháp dùng *thứ nguyên* của các đại lượng để:
1. **Kiểm tra** tính đúng đắn của phương trình.
2. **Suy ra** dạng của mối quan hệ vật lý (định lý Buckingham π).
3. **Rút gọn** số biến trong bài toán.

**Bản chất sâu xa:** Vật lý không phụ thuộc vào đơn vị đo. Do đó, mọi phương trình vật lý phải **bất biến** dưới phép biến đổi tỉ lệ của các đơn vị cơ bản. Đây là **nguyên lý bất biến tỉ lệ (scaling invariance)** — một trong những nguyên lý mạnh nhất của Vật lý.

### B.1.1. Thứ nguyên vs Đơn vị

- **Thứ nguyên** (dimension): [L], [M], [T], [I], [Θ], [N], [J] — trừu tượng, không phụ thuộc hệ đơn vị.
- **Đơn vị** (unit): m, kg, s, A, K, mol, cd — cụ thể, phụ thuộc hệ.

**Ví dụ:** [v] = L/T (thứ nguyên vận tốc). Trong SI: m/s. Trong CGS: cm/s. Cùng thứ nguyên, khác đơn vị.

### B.1.2. Định lý Buckingham π

**Phát biểu:** Nếu một bài toán Vật lý có *n* biến số (có thứ nguyên) và *k* thứ nguyên cơ bản độc lập, thì bài toán có thể được viết lại dưới dạng *n - k* **số hạng không thứ nguyên (dimensionless groups)** π₁, π₂, ..., π_{n-k}.

**Hệ quả:** Quan hệ vật lý có dạng: `f(π₁, π₂, ..., π_{n-k}) = 0`, hoặc `π₁ = g(π₂, ..., π_{n-k})`.

**Đây là công cụ CỰC MẠNH để suy ra dạng hàm mà không cần giải phương trình vi phân.**

---

## B.2. Cấu trúc CÔNG CỤ: Phân tích Thứ nguyên

```
Dom(ℓ_dim) = {
    Các bài toán mà:
    (1) Đã biết tập biến số liên quan,
    (2) Chưa biết (hoặc muốn kiểm tra) dạng hàm,
    (3) Không cần (hoặc không thể) giải phương trình vi phân đầy đủ
}
Pre(ℓ_dim) = {
    (1) Xác định đầy đủ các biến có mặt trong bài toán,
    (2) Xác định thứ nguyên của từng biến,
    (3) Xác định số thứ nguyên cơ bản độc lập k,
    (4) Số biến n > k (nếu n = k, chỉ kiểm tra được, không suy ra được dạng)
}
Suf(ℓ_dim) = {
    (1) Các số hạng π độc lập tuyến tính,
    (2) Dạng hàm f(π) = 0 hoặc π₁ = g(π₂, ...),
    (3) Kiểm tra được tính đúng đắn của phương trình
}
Post(ℓ_dim) = {
    (1) Dạng hàm tổng quát (sai khác một hằng số không thứ nguyên),
    (2) Phương trình rút gọn số biến,
    (3) Cơ sở để thiết kế thí nghiệm (đo π₁ theo π₂)
}
Err(ℓ_dim) = {
    (1) KHÔNG xác định được hằng số không thứ nguyên (phải đo hoặc tính riêng),
    (2) KHÔNG xác định được dạng hàm cụ thể nếu có nhiều π,
    (3) Có thể bỏ sót biến quan trọng → sai dạng hàm,
    (4) Có thể nhầm thứ nguyên (ví dụ: góc có thứ nguyên không? — thực ra là không thứ nguyên)
}
```

---

## B.3. VẤN ĐỀ 1 — Nhận diện CHỖ để dùng PHÂN TÍCH THỨ NGUYÊN

### B.3.1. CHỖ #1 — Khi không biết (hoặc không muốn) giải phương trình vi phân

**Dấu hiệu nhận biết:**
- Bài toán hỏi "chu kỳ phụ thuộc vào những đại lượng nào?" hoặc "tìm dạng của công thức".
- Bài toán có nhiều biến nhưng không đủ phương trình.
- Bài toán yêu cầu "chứng minh rằng T tỉ lệ với √(l/g)".

**Hành động:** Liệt kê biến, đếm thứ nguyên, dựng π.

**Ví dụ HSGQG:** Con lắc đơn: T phụ thuộc vào m, l, g. n = 3 (m, l, g), k = 3 (M, L, T). Nhưng thực ra m không ảnh hưởng (do định luật II Newton). Nếu bỏ m: n = 2 (l, g), k = 2 (L, T). Ta có: [T] = T, [l] = L, [g] = L/T². Dạng: T = C·√(l/g). ✓ Khớp với nghiệm chính xác.

### B.3.2. CHỖ #2 — Kiểm tra phương trình sau khi giải

**Dấu hiệu nhận biết:**
- Đã có đáp án nhưng chưa chắc đúng.
- Đáp án có dạng phức tạp.

**Hành động:** Viết thứ nguyên 2 vế, so sánh.

**Ví dụ:** Phương trình sóng: ∂²u/∂t² = c²·∂²u/∂x². [∂²u/∂t²] = [u]/T². [c²·∂²u/∂x²] = (L²/T²)·[u]/L² = [u]/T². ✓

### B.3.3. CHỖ #3 — Khi cần thiết kế thí nghiệm (IPHO)

**Dấu hiệu nhận biết:**
- Bài thực hành yêu cầu "tìm mối quan hệ giữa các đại lượng".
- Cần vẽ đồ thị để xác định hằng số.

**Hành động:** Dùng Buckingham π để rút gọn số biến, sau đó vẽ đồ thị π₁ theo π₂.

**Ví dụ IPHO:** Dao động của giọt nước: T phụ thuộc vào R, ρ, σ. n = 4 (T, R, ρ, σ), k = 3 (M, L, T). → 1 số hạng π. π = T·√(σ/(ρ·R³)). Vẽ T·√(σ/(ρ·R³)) theo hằng số → tìm hằng số không thứ nguyên.

### B.3.4. CHỖ #4 — Khi cần kiểm tra tính hợp lệ của mô hình

**Dấu hiệu nhận biết:**
- Mô hình có nhiều số hạng.
- Chưa chắc số hạng nào quan trọng.

**Hành động:** So sánh thứ nguyên và độ lớn tương đối.

**Ví dụ:** Phương trình Navier-Stokes: ρ(∂v/∂t + v·∇v) = -∇p + μ∇²v + f. Số hạng quán tính ~ ρV²/L, số hạng nhớt ~ μV/L². Tỉ số: Re = ρVL/μ (số Reynolds). Nếu Re >> 1, bỏ nhớt; nếu Re << 1, bỏ quán tính.

---

## B.4. VẤN ĐỀ 2 — Chuyển Vật lý → Toán qua PHÂN TÍCH THỨ NGUYÊN

### B.4.1. Cách 1: Dựng π từ biến số

**Quy trình:**
1. Liệt kê tất cả biến có thứ nguyên: x₁, x₂, ..., xₙ.
2. Viết thứ nguyên của từng biến theo k thứ nguyên cơ bản.
3. Chọn k biến làm "biến cơ sở" (thường chọn biến có thứ nguyên độc lập).
4. Dựng n - k số hạng π bằng cách tổ hợp các biến còn lại với biến cơ sở.
5. Viết f(π₁, ..., π_{n-k}) = 0.

**Ví dụ:** Bài toán lực cản của chất lưu lên quả cầu bán kính R, vận tốc v, khối lượng riêng ρ, độ nhớt μ.
- Biến: F, R, v, ρ, μ (n = 5).
- Thứ nguyên cơ bản: M, L, T (k = 3).
- Số π: 2.
- Chọn biến cơ sở: R, v, ρ.
- π₁ = F/(ρ·v²·R²) (hệ số cản).
- π₂ = μ/(ρ·v·R) = 1/Re (nghịch đảo số Reynolds).
- Kết luận: F = ρ·v²·R²·g(Re).

**Đây là dạng tổng quát của định luật Stokes (F = 6πμRv khi Re << 1) và lực cản áp suất (F ~ ρv²R² khi Re >> 1).**

### B.4.2. Cách 2: Đồng nhất thứ nguyên để tìm dạng hàm

**Quy trình:**
1. Giả sử dạng hàm: Q = C·x₁^a·x₂^b·...
2. Viết thứ nguyên 2 vế.
3. Đồng nhất số mũ của từng thứ nguyên cơ bản.
4. Giải hệ phương trình cho a, b, ...
5. Xác định C bằng thực nghiệm hoặc lý thuyết.

**Ví dụ:** Vận tốc truyền sóng trên dây: v phụ thuộc vào T (lực căng, [T] = ML/T²) và μ (khối lượng/dài, [μ] = M/L).
- Giả sử: v = C·T^a·μ^b.
- [v] = L/T = (ML/T²)^a·(M/L)^b = M^(a+b)·L^(a-b)·T^(-2a).
- Đồng nhất: a + b = 0; a - b = 1; -2a = -1.
- Giải: a = 1/2, b = -1/2.
- Kết luận: v = C·√(T/μ). (C = 1 từ lý thuyết.)

### B.4.3. Cách 3: Scaling laws

**Quy trình:**
1. Xác định biến nào là "biến điều khiển" (control parameter).
2. Dùng thứ nguyên để tìm cách biến đổi tỉ lệ.

**Ví dụ:** Nổ bom nguyên tử (bài toán Taylor). Bán kính vụ nổ R phụ thuộc vào năng lượng E, thời gian t, mật độ không khí ρ.
- R = C·(E·t²/ρ)^(1/5).
- Từ phim ảnh, đo R(t) → suy ra E. **Đây là cách Taylor ước lượng năng lượng bom nguyên tử năm 1950.**

---

## B.5. BẢNG TÓM TẮT: PHÂN TÍCH THỨ NGUYÊN

| Yếu tố | Nội dung |
|---|---|
| **Dom** | Bài toán chưa biết dạng hàm, cần kiểm tra, cần thiết kế thí nghiệm |
| **Pre** | Liệt kê biến, biết thứ nguyên, đếm k, n > k |
| **Suf** | π độc lập, dạng f(π) = 0 |
| **Post** | Dạng hàm tổng quát (sai khác hằng số), phương trình rút gọn |
| **Err** | Không xác định hằng số, không xác định dạng cụ thể, có thể bỏ sót biến |
| **CHỖ (VĐ1)** | Không giải được PTVP, kiểm tra đáp án, thiết kế TN, kiểm tra mô hình |
| **Chuyển VĐ2** | Dựng π, đồng nhất thứ nguyên, scaling laws |

---

# PHẦN C — CÔNG CỤ 3: SAI SỐ (ERROR ANALYSIS)

## C.1. Định nghĩa & Bản chất

**Sai số** là *độ lệch* giữa giá trị đo được và giá trị thực. Trong Vật lý, **không có phép đo nào là chính xác tuyệt đối**. Do đó, mọi kết quả thực nghiệm phải kèm theo **độ bất định (uncertainty)**.

**Bản chất sâu xa:** Sai số phản ánh **bản chất xác suất của tự nhiên** và **giới hạn của dụng cụ đo**. Đây là cầu nối giữa Vật lý lý thuyết (xác định) và Vật lý thực nghiệm (thống kê).

### C.1.1. Phân loại sai số

| Loại | Định nghĩa | Ví dụ | Cách xử lý |
|---|---|---|---|
| **Sai số ngẫu nhiên** | Dao động không đoán trước, phân bố quanh giá trị trung bình | Nhiệt độ phòng thay đổi, rung động | Thống kê, lấy trung bình |
| **Sai số hệ thống** | Sai lệch có hướng, lặp lại | Cân chưa hiệu chuẩn, thước bị cong | Hiệu chuẩn, hiệu chỉnh |
| **Sai số thô** | Sai sót do con người | Đọc sai, ghi sai | Loại bỏ |
| **Sai số dụng cụ** | Giới hạn của dụng cụ | Độ chia nhỏ nhất của thước | Lấy theo thông số dụng cụ |

### C.1.2. Phân loại theo chuẩn ISO (GUM)

- **Type A:** Đánh giá bằng thống kê (độ lệch chuẩn của trung bình).
- **Type B:** Đánh giá bằng thông tin có sẵn (thông số dụng cụ, kinh nghiệm).

**Độ bất định tổng hợp:** u_c = √(u_A² + u_B²).

---

## C.2. Cấu trúc CÔNG CỤ: Sai số

```
Dom(ℓ_err) = {
    Mọi bài toán thực nghiệm, mọi bài toán lý thuyết có số liệu đo
}
Pre(ℓ_err) = {
    (1) Đã có số liệu đo (hoặc ước lượng),
    (2) Biết loại sai số (ngẫu nhiên/hệ thống),
    (3) Biết dụng cụ đo (độ chia, độ chính xác),
    (4) Biết công thức liên hệ giữa đại lượng đo và đại lượng cần tìm
}
Suf(ℓ_err) = {
    (1) Giá trị trung bình: x̄ = (1/N)·Σxᵢ,
    (2) Độ lệch chuẩn: s = √(Σ(xᵢ - x̄)²/(N-1)),
    (3) Độ bất định của trung bình: u_A = s/√N,
    (4) Độ bất định tổng hợp: u_c = √(u_A² + u_B²),
    (5) Lan truyền sai số qua hàm f: u_f = √(Σ(∂f/∂xᵢ·u_{xᵢ})²)
}
Post(ℓ_err) = {
    (1) Kết quả: x = x̄ ± u_c (đơn vị),
    (2) Độ bất định tương đối: ε = u_c/|x̄|,
    (3) Số chữ số có nghĩa phù hợp,
    (4) Đồ thị có error bars
}
Err(ℓ_err) = {
    (1) Sai số do làm tròn,
    (2) Sai số do bỏ qua tương quan giữa các biến,
    (3) Sai số do mô hình (không phải sai số đo),
    (4) Trong IPHO: yêu cầu phân tích sai số chi tiết, có thể dùng χ²
}
```

---

## C.3. VẤN ĐỀ 1 — Nhận diện CHỖ để dùng SAI SỐ

### C.3.1. CHỖ #1 — Khi có số liệu đo (IPHO thực hành)

**Dấu hiệu nhận biết:**
- Bài thực hành yêu cầu đo đạc.
- Có nhiều lần đo lặp lại.
- Cần báo cáo kết quả.

**Hành động:** Tính trung bình, độ lệch chuẩn, độ bất định.

**Ví dụ IPHO:** Đo chu kỳ con lắc 10 lần: 2.01, 2.00, 2.02, 1.99, 2.01, 2.00, 2.01, 2.02, 2.00, 2.01 (s). Trung bình: 2.007 s. Độ lệch chuẩn: 0.0095 s. Độ bất định của trung bình: 0.003 s. Kết quả: T = 2.007 ± 0.003 s.

### C.3.2. CHỖ #2 — Khi cần lan truyền sai số

**Dấu hiệu nhận biết:**
- Đại lượng cần tìm là hàm của các đại lượng đo trực tiếp.
- Cần biết độ bất định của kết quả cuối.

**Hành động:** Dùng công thức lan truyền sai số.

**Ví dụ:** g = 4π²·l/T². Nếu l = 1.000 ± 0.001 m, T = 2.007 ± 0.003 s.
- ∂g/∂l = 4π²/T² = 9.82 s⁻².
- ∂g/∂T = -8π²·l/T³ = -9.79 m/s³.
- u_g = √((9.82·0.001)² + (9.79·0.003)²) = √(0.00982² + 0.0294²) ≈ 0.031 m/s².
- g = 9.79 ± 0.03 m/s².

### C.3.3. CHỖ #3 — Khi làm khớp hàm (fitting)

**Dấu hiệu nhận biết:**
- Có nhiều điểm dữ liệu.
- Cần tìm tham số của mô hình.

**Hành động:** Dùng phương pháp bình phương tối thiểu (least squares), tính χ².

**Ví dụ:** Khớp hàm y = a·x + b. a = (N·Σxy - Σx·Σy)/(N·Σx² - (Σx)²). b = (Σy - a·Σx)/N. Sai số: u_a, u_b tính từ công thức.

### C.3.4. CHỖ #4 — Khi kiểm tra tính hợp lý của kết quả lý thuyết

**Dấu hiệu nhận biết:**
- Kết quả lý thuyết có dạng phức tạp.
- Cần ước lượng độ lớn.

**Hành động:** Ước lượng sai số do xấp xỉ.

**Ví dụ:** Xấp xỉ sinθ ≈ θ. Sai số tương đối: (θ - sinθ)/θ ≈ θ²/6. Nếu θ = 0.1 rad, sai số ≈ 0.17%.

---

## C.4. VẤN ĐỀ 2 — Chuyển Vật lý → Toán qua SAI SỐ

### C.4.1. Cách 1: Chuyển bài toán đo thành bài toán thống kê

**Quy trình:**
1. Mô hình hóa phép đo: x_đo = x_thực + ε, với ε ~ N(0, σ²).
2. Dùng ước lượng hợp lý cực đại (MLE) để tìm x_thực.
3. Tính độ bất định.

**Ví dụ:** Đo chiều dài L với thước có độ chia 1 mm. Mỗi lần đo: Lᵢ = L + δᵢ, δᵢ ~ U(-0.5, 0.5) mm. Trung bình: L̄ = L. Độ bất định: u = 0.5/√3 mm (phân bố đều).

### C.4.2. Cách 2: Lan truyền sai số qua phép biến đổi

**Quy trình:**
1. Viết f = f(x₁, x₂, ...).
2. Tính đạo hàm riêng.
3. Áp dụng công thức lan truyền.

**Công thức tổng quát:** u_f² = Σ(∂f/∂xᵢ)²·u_{xᵢ}² + 2·Σ_{i<j}(∂f/∂xᵢ)(∂f/∂xⱼ)·cov(xᵢ, xⱼ).

**Nếu các biến độc lập:** u_f² = Σ(∂f/∂xᵢ)²·u_{xᵢ}².

### C.4.3. Cách 3: Phân tích χ² và độ khớp

**Quy trình:**
1. Tính χ² = Σ((yᵢ - f(xᵢ))/σᵢ)².
2. Tính số bậc tự do: ν = N - số tham số.
3. Tính χ²/ν (reduced chi-squared).
4. Nếu χ²/ν ≈ 1: khớp tốt. Nếu >> 1: mô hình sai hoặc sai số bị đánh giá thấp.

**Ví dụ IPHO:** Khớp hàm y = a·x với 5 điểm, σ = 0.1. Nếu χ² = 3.2, ν = 4, χ²/ν = 0.8 → khớp tốt.

### C.4.4. Cách 4: Tối ưu hóa thiết kế thí nghiệm

**Quy trình:**
1. Xác định đại lượng cần đo chính xác nhất.
2. Dùng lan truyền sai số để tìm cách giảm u_f.
3. Chọn dụng cụ, số lần đo, khoảng đo phù hợp.

**Ví dụ:** Đo g qua con lắc: g = 4π²·l/T². u_g/g = √((u_l/l)² + (2·u_T/T)²). Để giảm u_g, cần giảm u_T/T (đo nhiều chu kỳ) hoặc giảm u_l/l (đo l chính xác).

---

## C.5. BẢNG TÓM TẮT: SAI SỐ

| Yếu tố | Nội dung |
|---|---|
| **Dom** | Bài toán thực nghiệm, bài toán có số liệu |
| **Pre** | Số liệu, loại sai số, dụng cụ, công thức |
| **Suf** | Trung bình, độ lệch chuẩn, lan truyền, χ² |
| **Post** | Kết quả ± độ bất định, error bars, χ²/ν |
| **Err** | Làm tròn, tương quan, mô hình |
| **CHỖ (VĐ1)** | Có số liệu, lan truyền, fitting, kiểm tra lý thuyết |
| **Chuyển VĐ2** | Thống kê, lan truyền, χ², tối ưu thiết kế |

---

# PHẦN D — CÔNG CỤ 4: PHƯƠNG ÁN THỰC HÀNH (EXPERIMENTAL METHODS)

## D.1. Định nghĩa & Bản chất

**Phương án thực hành** là *kế hoạch tổng thể* để kiểm chứng một giả thuyết Vật lý hoặc đo một đại lượng. Nó bao gồm: thiết kế thí nghiệm, chọn dụng cụ, quy trình đo, xử lý số liệu, và phân tích sai số.

**Bản chất sâu xa:** Thực hành là **nơi Vật lý gặp thực tại**. Một lý thuyết đẹp đến đâu cũng vô nghĩa nếu không kiểm chứng được. Do đó, kỹ năng thực hành là *kỹ năng tối thượng* của nhà Vật lý.

**Trong IPHO:** 1/2 thời gian là thực hành. Đây là phần **quyết định huy chương**.

---

## D.2. Cấu trúc CÔNG CỤ: Phương án Thực hành

```
Dom(ℓ_exp) = {
    Bài toán yêu cầu đo đạc, kiểm chứng, hoặc thiết kế thí nghiệm
}
Pre(ℓ_exp) = {
    (1) Xác định mục tiêu: đo gì? kiểm chứng gì?
    (2) Xác định đại lượng đo trực tiếp và gián tiếp,
    (3) Biết dụng cụ có sẵn,
    (4) Biết giới hạn thời gian, không gian,
    (5) Biết mô hình lý thuyết liên quan
}
Suf(ℓ_exp) = {
    (1) Sơ đồ thí nghiệm rõ ràng,
    (2) Quy trình đo cụ thể,
    (3) Bảng số liệu,
    (4) Đồ thị (nếu cần),
    (5) Tính toán và phân tích sai số,
    (6) Kết luận
}
Post(ℓ_exp) = {
    (1) Kết quả đo được với độ bất định,
    (2) So sánh với lý thuyết,
    (3) Đánh giá nguồn sai số chính,
    (4) Đề xuất cải tiến
}
Err(ℓ_exp) = {
    (1) Sai số hệ thống chưa hiệu chuẩn,
    (2) Sai số do điều kiện môi trường,
    (3) Sai số do mô hình đơn giản hóa,
    (4) Sai số do thời gian đo hạn chế
}
```

---

## D.3. VẤN ĐỀ 1 — Nhận diện CHỖ để dùng PHƯƠNG ÁN THỰC HÀNH

### D.3.1. CHỖ #1 — Khi đề yêu cầu đo một đại lượng

**Dấu hiệu nhận biết:**
- Đề cho dụng cụ và yêu cầu đo.
- Đề hỏi "xác định giá trị của...".

**Hành động:** Xác định đại lượng đo trực tiếp/gián tiếp, chọn phương pháp đo.

**Ví dụ IPHO:** Đo gia tốc trọng trường g bằng con lắc đơn. Đo trực tiếp: l (thước), T (đồng hồ). Tính gián tiếp: g = 4π²l/T².

### D.3.2. CHỖ #2 — Khi đề yêu cầu kiểm chứng một định luật

**Dấu hiệu nhận biết:**
- Đề cho một công thức lý thuyết.
- Yêu cầu kiểm chứng bằng thực nghiệm.

**Hành động:** Thiết kế thí nghiệm để đo các đại lượng trong công thức, so sánh.

**Ví dụ:** Kiểm chứng định luật Ohm: U = I·R. Đo U, I với nhiều giá trị R. Vẽ đồ thị U-I. Độ dốc = R.

### D.3.3. CHỖ #3 — Khi đề yêu cầu thiết kế thí nghiệm

**Dấu hiệu nhận biết:**
- Đề cho mục tiêu nhưng không cho quy trình.
- Yêu cầu "thiết kế phương án".

**Hành động:** Dùng phân tích thứ nguyên để rút gọn biến, thiết kế thí nghiệm tối ưu.

**Ví dụ:** Đo độ nhớt μ của chất lỏng. Dùng định luật Stokes: F = 6πμRv. Đo v của quả cầu rơi trong chất lỏng. Tính μ.

### D.3.4. CHỖ #4 — Khi đề yêu cầu xử lý số liệu

**Dấu hiệu nhận biết:**
- Đề cho bảng số liệu.
- Yêu cầu vẽ đồ thị, tính toán.

**Hành động:** Vẽ đồ thị, khớp hàm, tính sai số, kết luận.

**Ví dụ:** Cho bảng (x, y). Yêu cầu tìm quan hệ y = a·x^b. Vẽ log y vs log x. Độ dốc = b. Tung độ gốc = log a.

---

## D.4. VẤN ĐỀ 2 — Chuyển Vật lý → Toán qua PHƯƠNG ÁN THỰC HÀNH

### D.4.1. Cách 1: Tuyến tính hóa

**Quy trình:**
1. Viết quan hệ lý thuyết: y = f(x).
2. Biến đổi về dạng tuyến tính: Y = A·X + B.
3. Vẽ đồ thị Y vs X.
4. Tìm A, B từ độ dốc và tung độ gốc.

**Ví dụ:** T = 2π√(l/g) → T² = (4π²/g)·l. Vẽ T² vs l. Độ dốc = 4π²/g → g = 4π²/độ dốc.

### D.4.2. Cách 2: Log-log plot

**Quy trình:**
1. Giả sử y = a·x^b.
2. Lấy log: log y = log a + b·log x.
3. Vẽ log y vs log x. Độ dốc = b.

**Ví dụ:** Kiểm chứng định luật Kepler: T² ∝ a³. Vẽ log T vs log a. Độ dốc = 3/2.

### D.4.3. Cách 3: Chuẩn hóa không thứ nguyên

**Quy trình:**
1. Dùng Buckingham π để tìm số hạng không thứ nguyên.
2. Vẽ π₁ vs π₂.
3. So sánh với lý thuyết.

**Ví dụ:** Dao động của giọt nước: π = T·√(σ/(ρR³)). Vẽ π vs hằng số → tìm hằng số không thứ nguyên.

### D.4.4. Cách 4: Phân tích Fourier

**Quy trình:**
1. Thu tín hiệu theo thời gian.
2. Biến đổi Fourier.
3. Tìm tần số đặc trưng.

**Ví dụ:** Đo dao động của dây đàn. FFT → tìm các họa âm.

---

## D.5. BẢNG TÓM TẮT: PHƯƠNG ÁN THỰC HÀNH

| Yếu tố | Nội dung |
|---|---|
| **Dom** | Bài toán đo đạc, kiểm chứng, thiết kế |
| **Pre** | Mục tiêu, dụng cụ, mô hình lý thuyết |
| **Suf** | Sơ đồ, quy trình, số liệu, đồ thị, sai số, kết luận |
| **Post** | Kết quả ± độ bất định, so sánh lý thuyết |
| **Err** | Hệ thống, môi trường, mô hình, thời gian |
| **CHỖ (VĐ1)** | Đo đại lượng, kiểm chứng, thiết kế, xử lý số liệu |
| **Chuyển VĐ2** | Tuyến tính hóa, log-log, chuẩn hóa, Fourier |

---

# PHẦN E — TÍCH HỢP: 4 CÔNG CỤ TRONG MỘT BÀI TOÁN HOÀN CHỈNH

## E.1. Ví dụ: Đo gia tốc trọng trường bằng con lắc đơn

**Bài toán:** Cho con lắc đơn (dây không dãn, vật nặng), thước, đồng hồ. Đo g.

### Bước 1 — Vấn đề 1: Nhận diện CÔNG CỤ

- **Đơn vị:** SI (m, s, m/s²).
- **Phân tích thứ nguyên:** T = 2π√(l/g) → [T] = T, [l] = L, [g] = L/T². ✓
- **Sai số:** Đo l, T với độ bất định.
- **Phương án thực hành:** Đo l, đo T nhiều lần, tính g.

### Bước 2 — Vấn đề 2: Chuyển Vật lý → Toán

- **Tuyến tính hóa:** T² = (4π²/g)·l.
- **Đặt Y = T², X = l.** Y = A·X với A = 4π²/g.
- **Bài toán:** Khớp đường thẳng Y = A·X + B (B = 0 về lý thuyết).

### Bước 3 — Vấn đề 3: Giải Toán

- Đo l (5 giá trị), đo T (5 lần cho mỗi l).
- Tính T², vẽ đồ thị T² vs l.
- Độ dốc A = 4π²/g → g = 4π²/A.
- Tính sai số: u_g = g·u_A/A.

### Bước 4 — Kiểm tra

- **Đơn vị:** g có đơn vị m/s². ✓
- **Thứ nguyên:** A = T²/L = s²/m → g = 4π²/A có đơn vị m/s². ✓
- **Sai số:** u_g/g ≈ 1-2%. ✓
- **So sánh:** g ≈ 9.8 m/s². ✓

---

## E.2. Ví dụ: Xác định điện tích nguyên tố (Millikan)

**Bài toán:** Đo điện tích của giọt dầu tích điện.

### Bước 1 — Vấn đề 1

- **Đơn vị:** SI (C, N, V, m).
- **Thứ nguyên:** q = mg·d/U (cân bằng lực điện và trọng lực). [q] = (kg·m/s²·m)/V = C. ✓
- **Sai số:** Đo m, d, U, v.
- **Thực hành:** Đo vận tốc rơi, vận tốc nâng, tính q.

### Bước 2 — Vấn đề 2

- Cân bằng: qE = mg → q = mg/E = mgd/U.
- Đo v (vận tốc rơi) → tính m qua định luật Stokes.
- q = f(v, d, U, η, ρ).

### Bước 3 — Vấn đề 3

- Đo nhiều giọt, tính q.
- Thấy q là bội số của e ≈ 1.6×10⁻¹⁹ C.
- Kết luận: e = 1.6×10⁻¹⁹ C.

### Bước 4 — Kiểm tra

- **Đơn vị:** q có đơn vị C. ✓
- **Thứ nguyên:** ✓
- **Sai số:** u_e/e ≈ 1%. ✓

---

# PHẦN F — LƯU Ý ĐẶC BIỆT CHO HSGQG & IPHO

## F.1. HSGQG

- **Đơn vị:** Chủ yếu SI. Ít khi dùng CGS/Gaussian.
- **Thứ nguyên:** Dùng để kiểm tra đáp án, đôi khi để suy ra dạng hàm.
- **Sai số:** Thường ở mức cơ bản (trung bình, độ lệch chuẩn). Bài thực hành có thể yêu cầu.
- **Thực hành:** Có 1 bài thực hành trong đề thi HSGQG (thường chiếm 2-3 điểm).

## F.2. IPHO

- **Đơn vị:** SI, nhưng có thể dùng eV, Å, u, năm ánh sáng. **Phải thành thạo chuyển đổi.**
- **Thứ nguyên:** Cực kỳ quan trọng. Nhiều bài yêu cầu "tìm dạng hàm" hoặc "kiểm tra".
- **Sai số:** Yêu cầu cao. Phải biết Type A, Type B, lan truyền, χ², error bars.
- **Thực hành:** Chiếm 1/2 thời gian. Yêu cầu thiết kế, đo, xử lý, phân tích sai số, kết luận.

## F.3. Chiến lược tổng thể

1. **Luôn bắt đầu bằng đơn vị:** Đổi hết về SI (hoặc hệ thống nhất).
2. **Dùng thứ nguyên để kiểm tra:** Sau mỗi bước, kiểm tra thứ nguyên.
3. **Dùng thứ nguyên để suy ra dạng hàm:** Khi không giải được PTVP.
4. **Luôn tính sai số:** Mọi kết quả thực nghiệm phải có độ bất định.
5. **Thiết kế thí nghiệm tối ưu:** Dùng lan truyền sai số để giảm u_f.
6. **Vẽ đồ thị:** Tuyến tính hóa, log-log, error bars.
7. **Phân tích χ²:** Kiểm tra độ khớp.
8. **Kết luận:** So sánh với lý thuyết, đánh giá sai số, đề xuất cải tiến.

---

# PHẦN G — BẢNG TỔNG HỢP 4 CÔNG CỤ

| | **Đơn vị** | **Thứ nguyên** | **Sai số** | **Thực hành** |
|---|---|---|---|---|
| **Dom** | Mọi bài | Chưa biết dạng hàm | Có số liệu | Đo/kiểm chứng/thiết kế |
| **Pre** | Chọn hệ, biết hằng số | Liệt kê biến, đếm k | Loại sai số, dụng cụ | Mục tiêu, dụng cụ |
| **Suf** | Cùng thứ nguyên | π độc lập | Trung bình, lan truyền | Sơ đồ, quy trình, đồ thị |
| **Post** | PT sạch, đáp án đúng đơn vị | Dạng hàm tổng quát | Kết quả ± u | Kết quả, so sánh |
| **Err** | Làm tròn, hệ hỗn hợp | Không xác định hằng số | Tương quan, mô hình | Hệ thống, môi trường |
| **CHỖ (VĐ1)** | Đầu bài, cuối bài, đổi hệ | Không giải PTVP, kiểm tra | Có số liệu, lan truyền | Đo, kiểm chứng, thiết kế |
| **VĐ2** | Chuẩn hóa, kiểm tra | Dựng π, đồng nhất | Thống kê, lan truyền | Tuyến tính hóa, log-log |

---

# PHẦN H — LỜI KẾT & CẢNH BÁO

## H.1. Tóm tắt

Bốn công cụ — **Đơn vị, Phân tích Thứ nguyên, Sai số, Phương án Thực hành** — không phải là "phần phụ" của Vật lý. Chúng là **xương sống** của mọi bài toán Vật lý, từ HSGQG đến IPHO, từ lý thuyết đến thực hành.

- **Đơn vị** là ngôn ngữ.
- **Thứ nguyên** là logic.
- **Sai số** là thước đo.
- **Thực hành** là cầu nối.

## H.2. Cảnh báo

1. **Đừng ảo tưởng hiểu biết:** Đọc qua không có nghĩa là hiểu. Phải tự tay làm.
2. **Đừng bỏ qua sai số:** Trong IPHO, sai số chiếm điểm đáng kể.
3. **Đừng quên đổi đơn vị:** Đây là lỗi phổ biến nhất.
4. **Đừng ngại dùng thứ nguyên:** Nó có thể cứu bạn khi bế tắc.
5. **Đừng coi thực hành là phụ:** Ở IPHO, nó là 1/2 điểm.

## H.3. Mệnh đề vàng cho 4 công cụ

- **"Đơn vị là ngôn ngữ của Vật lý."**
- **"Thứ nguyên là logic của Tự nhiên."**
- **"Không có phép đo nào là chính xác tuyệt đối."**
- **"Thực hành là nơi lý thuyết gặp thực tại."**

---

**Hãy kiên nhẫn. Hãy sâu sắc. Đừng ảo tưởng. Và quan trọng nhất: Hãy tận hưởng hành trình!**
