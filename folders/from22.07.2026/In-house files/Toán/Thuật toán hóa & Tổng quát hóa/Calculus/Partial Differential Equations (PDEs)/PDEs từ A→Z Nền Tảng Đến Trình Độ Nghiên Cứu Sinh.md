# PDEs từ A→Z: Nền Tảng Đến Trình Độ Nghiên Cứu Sinh

Nov 29, 2026 · soạn cho @Hưng

## 1. Lời nói đầu & Quy ước ký hiệu

**Cam kết trước khi bắt đầu:** Tài liệu này sẽ cố gắng trình bày PDE (Phương trình đạo hàm riêng) một cách nghiêm túc, đúng bản chất, không "học vẹt" công thức. Nhưng tôi phải nói thật, không overclaim: đọc xong tài liệu này, bạn sẽ có một **bản đồ khái niệm đúng và chi tiết** về toàn bộ lý thuyết PDE từ sơ cấp đến mức nghiên cứu sinh (PhD qualifying exam level), cùng với **thói quen ký hiệu chuẩn** để không bị "bẫy" bởi sự tùy tiện của tài liệu bên ngoài. Nhưng để thực sự "ngang trình tiến sĩ khi giải PDE", bạn bắt buộc phải tự tay làm hàng trăm bài tập và tự chứng minh lại các định lý — không có tài liệu nào, kể cả tài liệu này, thay thế được việc đó. Tôi sẽ chỉ rõ ở cuối mỗi phần lớn: phần nào là "phải tự làm" để thành thạo.

### 1.1. Vì sao PDE khó hơn ODE một bậc

Với ODE (phương trình vi phân thường), bạn chỉ có **một** biến độc lập (thường là t như quy ước của bạn), nên hàm số y = y(t) chỉ "biến thiên" theo một hướng duy nhất. Với PDE, hàm số phụ thuộc vào **từ hai biến độc lập trở lên** — ví dụ một biến không gian x và một biến thời gian t, hoặc nhiều biến không gian (x, y, z) và t. Hệ quả trực tiếp:

- Đạo hàm bây giờ phải chỉ rõ là đạo hàm **theo biến nào**, trong khi **giữ các biến độc lập còn lại cố định**. Đây chính là bản chất của đạo hàm riêng (partial derivative) — không phải một phép toán mới, mà là đạo hàm thường, chỉ áp dụng lên một "lát cắt" của hàm nhiều biến.
- ODE chỉ cần **điều kiện đầu** (initial condition) để bài toán có nghiệm duy nhất. PDE cần **cả điều kiện đầu lẫn điều kiện biên** (boundary condition) trên miền không gian Ω — vì hàm không chỉ tiến hóa theo t mà còn trải rộng trong không gian, và giá trị trên biên của miền ảnh hưởng đến giá trị bên trong.
- Số nghiệm và tính duy nhất nghiệm phụ thuộc rất nhạy vào **loại** PDE (elliptic/parabolic/hyperbolic — phần 4), khác hẳn ODE nơi tồn tại-duy nhất nghiệm chủ yếu chỉ cần Lipschitz (Picard–Lindelöf).

### 1.2. Mở rộng quy ước ký hiệu Leibniz của bạn sang nhiều biến

Bạn đã quy ước: không dùng tham số mơ hồ, luôn viết rõ hàm số phụ thuộc biến độc lập nào, và chỉ dùng ký hiệu Leibniz cho đạo hàm. Tôi giữ nguyên tinh thần đó, mở rộng cho trường hợp nhiều biến độc lập:

**Quy ước A — luôn viết rõ các biến độc lập của hàm.** Nếu u phụ thuộc vào biến không gian x = (x₁,...,xₙ) ∈ Ω ⊂ ℝⁿ và thời gian t, tôi luôn viết u(x,t), không bao giờ viết tắt "u" một khi đã giới thiệu — trừ khi đang viết giữa một chuỗi biến đổi dài và đã nói rõ "từ đây viết u thay cho u(x,t) để gọn, với x, t cố định ngầm hiểu".

**Quy ước B — đạo hàm riêng viết đầy đủ kiểu Leibniz, không viết tắt chỉ số dưới khi tự trình bày.**

```latex
\frac{\partial u(x,t)}{\partial t} \quad \text{(đạo hàm riêng theo } t\text{, giữ } x \text{ cố định)}
```

```latex
\frac{\partial u(x,t)}{\partial x} \quad \text{(đạo hàm riêng theo } x\text{, giữ } t \text{ cố định)}
```

```latex
\frac{\partial^2 u(x,t)}{\partial x^2}, \qquad \frac{\partial^2 u(x,t)}{\partial x \, \partial t}
```

**Nhưng — điều quan trọng tôi phải nói thẳng:** 99% sách giáo khoa, bài báo, và đề thi PhD dùng ký hiệu viết tắt chỉ số dưới: uₜ, uₓ, uₓₓ, uₓₜ (subscript notation), hoặc ký hiệu toán tử ∇u, Δu, ∂ₜu. Nếu tôi chỉ dạy bạn ký hiệu Leibniz đầy đủ mà không dạy bạn "dịch" sang ký hiệu chuẩn của ngành, bạn sẽ bị sốc khi đọc Evans, Strauss hay bất kỳ paper nào. Vì vậy, **mỗi khi giới thiệu một PDE mới, tôi sẽ luôn viết cả hai dạng song song**: dạng Leibniz đầy đủ (để hiểu đúng bản chất, không nhầm biến) và dạng viết tắt chuẩn ngành (để bạn đọc được tài liệu khác). Bảng quy đổi gốc:

| Ký hiệu đầy đủ (dùng trong tài liệu này) | Ký hiệu viết tắt chuẩn ngành | Ý nghĩa |
| --- | --- | --- |
| ∂u(x,t)/∂t | uₜ hoặc ∂ₜu | đạo hàm riêng theo thời gian |
| ∂u(x,t)/∂xᵢ | u\_{xᵢ} | đạo hàm riêng theo tọa độ không gian thứ i |
| ∂²u(x,t)/∂xᵢ∂xⱼ | u\_{xᵢxⱼ} | đạo hàm riêng cấp hai hỗn hợp |
| (∂u(x,t)/∂x₁,...,∂u(x,t)/∂xₙ) | ∇u(x,t) hoặc Du(x,t) | gradient — **chỉ lấy đạo hàm theo biến không gian**, t giữ cố định |
| Σᵢ ∂²u(x,t)/∂xᵢ² | Δu(x,t) | Laplacian — tổng các đạo hàm riêng cấp 2 theo từng biến không gian |

**Lưu ý bẫy kinh điển:** ∇ và Δ chỉ tác động lên các biến không gian. Khi viết phương trình nhiệt ∂u(x,t)/∂t = Δu(x,t), vế trái là đạo hàm theo t (1 biến), vế phải là tổng đạo hàm cấp 2 theo từng xᵢ (n biến) — đây là lý do **không được nhầm Δu(x,t) với ∂²u(x,t)/∂t²**. Rất nhiều người mới nhầm vì cả hai đều "là đạo hàm cấp 2", nhưng chúng lấy theo các biến hoàn toàn khác nhau.

**Quy ước C — quy tắc "vế biến thiên không thể bằng hằng số" vẫn giữ nguyên, mở rộng nghĩa "biến thiên".** Trong PDE, "biến thiên" nghĩa là phụ thuộc vào (x,t) nói chung (có thể chỉ phụ thuộc x, chỉ phụ thuộc t, hoặc cả hai). Hệ số trong phương trình (như hệ số khuếch tán, vận tốc truyền sóng) có thể là hằng số thật sự (không gian/thời gian đồng nhất) hoặc là hàm số c(x,t) (môi trường không đồng nhất) — bạn **phải nói rõ ngay từ đầu bài** cái nào là hằng, cái nào là hàm, giống hệt tinh thần ODE của bạn.

**Quy ước D — câu định nghĩa mở đầu lời giải, mở rộng cho PDE:** luôn nêu rõ miền xác định Ω (không gian) và miền thời gian, cộng thêm điều kiện biên/đầu. Ví dụ mẫu:

> "Gọi u = u(x,t) là hàm số mô tả \[đại lượng vật lý\] tại vị trí x ∈ Ω ⊂ ℝⁿ và thời điểm t > 0, thỏa mãn phương trình \[...\] với điều kiện đầu u(x,0) = g(x) cho mọi x ∈ Ω, và điều kiện biên \[Dirichlet: u(x,t) = h(x,t) | Neumann: ∂u(x,t)/∂n = h(x,t)\] cho mọi x ∈ ∂Ω, t > 0."

Câu này một mình nó đã loại bỏ 90% nhầm lẫn mà người mới học PDE hay mắc: quên biên, quên miền, lẫn loại điều kiện biên.

### 1.3. Bản đồ lộ trình của tài liệu

Tài liệu đi theo thứ tự: PDE là gì và vì sao phân loại (Phần 2) → PDE cấp 1 bằng phương pháp đặc trưng, nền tảng cho mọi PDE phi tuyến cấp 1 sau này (Phần 3) → ba phương trình "nguyên mẫu" của PDE cấp 2 tuyến tính: sóng, nhiệt, Laplace (Phần 4–6), đây là xương sống toàn bộ lý thuyết → kỹ thuật giải kinh điển: phân ly biến số/Fourier, biến đổi Fourier (Phần 7–8) → nền tảng giải tích hiện đại bắt buộc cho trình độ cao học/NCS: hàm suy rộng, không gian Sobolev, nghiệm yếu, bài toán biến phân (Phần 9–11) → lý thuyết chính quy và nửa nhóm toán tử (Phần 12) → PDE phi tuyến và các vấn đề mở (Phần 13) → phương pháp số và lộ trình đọc tiếp (Phần 14).

Mỗi phần lớn sẽ có: (i) bản chất vật lý/hình học (không học vẹt), (ii) phát biểu toán học chính xác, (iii) định lý chủ chốt với ý tưởng chứng minh (không phải lúc nào cũng chứng minh đầy đủ 100% — tôi sẽ nói rõ khi nào tôi lược bỏ chi tiết kỹ thuật), (iv) bẫy ký hiệu/khái niệm thường gặp.

## 2. PDE là gì — bản chất thực sự

### 2.1. Định nghĩa, không học vẹt

Một **phương trình đạo hàm riêng (PDE)** là một phương trình ràng buộc giữa một hàm số nhiều biến u(x,t) (hoặc u(x) nếu không có thời gian) và các đạo hàm riêng của nó. Tổng quát, một PDE cấp k có dạng:

```latex
F\Big(x, t, u(x,t), \frac{\partial u(x,t)}{\partial x_1}, \ldots, \frac{\partial u(x,t)}{\partial t}, \frac{\partial^2 u(x,t)}{\partial x_1^2}, \ldots, \frac{\partial^k u(x,t)}{\partial t^k}\Big) = 0
```

**Bản chất thực sự (đừng chỉ nhớ công thức):** một ODE mô tả cách MỘT đại lượng vô hướng tiến hóa theo MỘT biến (thường là t). Một PDE mô tả cách một đại lượng **trải rộng trong không gian** tiến hóa — tại MỌI điểm x của không gian **cùng một lúc**, và các điểm đó **ảnh hưởng lẫn nhau** thông qua đạo hàm không gian. Đây là lý do PDE luôn gắn liền với các hiện tượng vật lý có tính "lan truyền" hoặc "khuếch tán" cục bộ: nhiệt độ tại điểm x lúc t phụ thuộc vào nhiệt độ ở các điểm lân cận x; biên độ sóng tại x phụ thuộc vào độ cong (đạo hàm cấp 2 không gian) của sóng quanh x.

Nói cách khác: **đạo hàm riêng theo không gian chính là cách toán học mã hóa "tương tác cục bộ"** — một điểm chỉ "biết" về các điểm lân cận vô cùng gần nó (qua giới hạn của tỉ sai phân), và từ vô số tương tác cục bộ đó, một hành vi toàn cục (sóng lan, nhiệt khuếch tán) xuất hiện. Đây là bản chất mà rất nhiều tài liệu bỏ qua, khiến người học chỉ thấy PDE là "một đống ký hiệu đạo hàm".

### 2.2. Phân loại theo cấp (order)

**Cấp của PDE** = cấp đạo hàm riêng cao nhất xuất hiện trong phương trình. Ví dụ:

- Cấp 1: ∂u(x,t)/∂t + c·∂u(x,t)/∂x = 0 (phương trình vận chuyển — Phần 3)
- Cấp 2: ∂u(x,t)/∂t = ∂²u(x,t)/∂x² (phương trình nhiệt — Phần 5)
- Cấp 2: ∂²u(x,t)/∂t² = ∂²u(x,t)/∂x² (phương trình sóng — Phần 4)

**Vì sao cấp quan trọng:** cấp của PDE quyết định số điều kiện phụ (điều kiện đầu theo t, điều kiện biên theo x) cần thiết để bài toán có nghiệm duy nhất, tương tự như ODE cấp k cần k điều kiện đầu.

### 2.3. Phân loại theo tính tuyến tính

Đây là phân loại **quan trọng nhất về mặt phương pháp giải**, vì nó quyết định bạn có được dùng nguyên lý chồng chất nghiệm (superposition) hay không.

- **Tuyến tính (linear):** nếu coi u(x,t) và các đạo hàm riêng của nó là các "biến" x₁, x₂,..., thì F là hàm tuyến tính theo các biến đó (hệ số có thể phụ thuộc x, t nhưng không phụ thuộc u). Ví dụ: a(x,t)·∂u(x,t)/∂t + b(x,t)·∂²u(x,t)/∂x² = f(x,t). Tính chất cốt lõi: nếu u₁(x,t) và u₂(x,t) là hai nghiệm của PT thuần nhất, thì αu₁(x,t) + βu₂(x,t) cũng là nghiệm (nguyên lý chồng chất) — đây là nền tảng của toàn bộ Phần 7, 8 (phân ly biến số, Fourier).
- **Tuyến tính nửa (semilinear):** phần đạo hàm cấp cao nhất tuyến tính, nhưng có số hạng phi tuyến theo u (không theo đạo hàm cao nhất). Ví dụ: ∂u(x,t)/∂t - ∂²u(x,t)/∂x² = u(x,t)³ (phương trình phản ứng–khuếch tán phi tuyến).
- **Tựa tuyến tính (quasilinear):** hệ số của đạo hàm cấp cao nhất phụ thuộc vào u và các đạo hàm cấp thấp hơn, nhưng đạo hàm cấp cao nhất xuất hiện tuyến tính (bậc 1). Ví dụ kinh điển: phương trình Burgers ∂u(x,t)/∂t + u(x,t)·∂u(x,t)/∂x = 0 — hệ số của ∂u(x,t)/∂x chính là u(x,t).
- **Phi tuyến hoàn toàn (fully nonlinear):** đạo hàm cấp cao nhất xuất hiện phi tuyến (ví dụ dưới dạng tích, lũy thừa, hoặc bên trong hàm khác). Ví dụ: phương trình Monge–Ampère det(D²u(x)) = f(x), hoặc phương trình Hamilton–Jacobi ∂u(x,t)/∂t + H(x, ∇u(x,t)) = 0 với H phi tuyến theo ∇u.

**Vì sao phân biệt quasilinear và semilinear quan trọng với bạn:** bạn sẽ gặp rất nhiều tài liệu gọi chung chung là "phi tuyến", nhưng kỹ thuật giải khác nhau hoàn toàn. Semilinear vẫn tận dụng được cấu trúc tuyến tính (biến đổi Fourier, semigroup — Phần 12) cộng thêm số hạng nhiễu loạn nhỏ. Quasilinear buộc phải dùng phương pháp đặc trưng (Phần 3) vì bản thân "tốc độ lan truyền" phụ thuộc vào nghiệm.

### 2.4. Phân loại theo thuần nhất (homogeneous) hay không

PT **thuần nhất**: không có số hạng "nguồn" (source term) độc lập với u. PT **không thuần nhất**: có số hạng f(x,t) ở vế phải không phụ thuộc u. Ví dụ: ∂u(x,t)/∂t - Δu(x,t) = f(x,t) — f(x,t) đại diện cho nguồn nhiệt sinh ra liên tục trong miền, độc lập với nhiệt độ hiện tại.

**Lưu ý quan trọng theo quy ước của bạn:** nếu f(x,t) ≡ 0 với mọi (x,t) thì đó là hằng số 0 thật sự — không mâu thuẫn với quy tắc "vế biến thiên không bằng hằng", vì 0 là trường hợp đặc biệt hợp lệ ("không có gì" vẫn là một giá trị hằng hợp lệ, miễn là bạn ý thức rõ đó là lựa chọn mô hình, không phải nhầm lẫn ký hiệu).

### 2.5. Điều kiện biên — khái niệm sinh tử của PDE mà ODE không có

Một PDE cấp 2 trên miền Ω cần điều kiện biên trên ∂Ω để nghiệm duy nhất (đây là điểm khác biệt căn bản với ODE). Ba loại kinh điển:

- **Dirichlet:** u(x,t) = h(x,t) cho mọi x ∈ ∂Ω — áp đặt giá trị hàm trên biên (ví dụ: giữ nhiệt độ biên cố định).
- **Neumann:** ∂u(x,t)/∂n (x,t) = h(x,t) cho mọi x ∈ ∂Ω, trong đó ∂u(x,t)/∂n = ∇u(x,t)·n(x) là đạo hàm theo pháp tuyến ngoài n(x) của ∂Ω — áp đặt "luồng" (flux) qua biên (ví dụ: biên cách nhiệt hoàn toàn ⟺ h ≡ 0).
- **Robin (hỗn hợp):** αu(x,t) + β·∂u(x,t)/∂n(x,t) = h(x,t) — kết hợp cả hai, mô tả trao đổi nhiệt với môi trường ngoài theo định luật Newton về làm nguội.

**Bẫy ký hiệu kinh điển:** ∂u(x,t)/∂n **không phải** là một đạo hàm riêng độc lập theo một "biến n" nào đó — n(x) chỉ là vector pháp tuyến đơn vị tại điểm x trên biên, và ∂u(x,t)/∂n(x,t) := ∇u(x,t)·n(x) là một **tích vô hướng**, viết gọn bằng ký hiệu đạo hàm theo hướng (directional derivative) để gợi nhớ, chứ bản chất là đạo hàm theo hướng n, không phải đạo hàm riêng kiểu Leibniz theo một biến độc lập mới.

### 2.6. Bài toán đặt đúng (well-posed) theo Hadamard

Một bài toán PDE (kèm điều kiện đầu/biên) được gọi là **đặt đúng (well-posed)** theo nghĩa Hadamard nếu: (i) nghiệm **tồn tại**, (ii) nghiệm **duy nhất**, (iii) nghiệm **phụ thuộc liên tục** vào dữ kiện đầu vào (điều kiện đầu, biên, hệ số) — tức là nhiễu nhỏ ở đầu vào chỉ gây nhiễu nhỏ ở nghiệm. Điều kiện (iii) cực kỳ quan trọng và hay bị bỏ qua bởi người mới: có những bài toán PDE **tồn tại và duy nhất nghiệm nhưng không ổn định** (ví dụ bài toán Cauchy ngược thời gian cho phương trình nhiệt — Phần 13), khiến chúng **vô dụng về mặt mô hình vật lý** dù về mặt đại số không sai. Toàn bộ Phần 4–6, 11–13 sẽ liên tục quay lại kiểm tra cả ba điều kiện này cho từng PT, chứ không chỉ tìm công thức nghiệm.

## 3. PDE cấp 1 & Phương pháp đặc trưng (Characteristics)

### 3.1. Vì sao bắt đầu từ cấp 1

Phương pháp đặc trưng là kỹ thuật **nền tảng nhất** của toàn bộ lý thuyết PDE phi tuyến — nó cũng chính là công cụ để hiểu Hamilton–Jacobi (Phần 13) và luật bảo toàn (Phần 13). Ý tưởng cốt lõi, không học vẹt: **biến PDE thành một họ ODE dọc theo những đường cong đặc biệt trong không gian (x,t)**, gọi là đường đặc trưng.

### 3.2. Phương trình vận chuyển (transport equation) — ví dụ mẫu

Xét bài toán: gọi u = u(x,t) là hàm số mô tả nồng độ một chất tại vị trí x ∈ ℝ và thời điểm t > 0, với c là hằng số vận tốc dòng chảy, thỏa:

```latex
\frac{\partial u(x,t)}{\partial t} + c\,\frac{\partial u(x,t)}{\partial x} = 0, \qquad u(x,0) = g(x)
```

(viết tắt chuẩn ngành: uₜ + c·uₓ = 0). **Bản chất:** vế trái chính là đạo hàm của u dọc theo một hướng cụ thể trong mặt phẳng (x,t) — cụ thể là hướng (c, 1). Thật vậy, xét đường cong x(s) = x₀ + cs, t(s) = s (tham số hóa bởi s, đi qua điểm (x₀, 0) khi s=0). Đạo hàm của u dọc đường này:

```latex
\frac{d}{ds}\,u(x(s), t(s)) = \frac{\partial u(x(s),t(s))}{\partial x}\cdot\frac{dx(s)}{ds} + \frac{\partial u(x(s),t(s))}{\partial t}\cdot\frac{dt(s)}{ds} = c\,\frac{\partial u}{\partial x} + \frac{\partial u}{\partial t} = 0
```

Tức là **u là hằng số dọc theo đường cong x(s) = x₀ + cs**! Những đường thẳng này (trong mặt phẳng (x,t)) gọi là **đường đặc trưng**. Vì u không đổi dọc đường đặc trưng xuất phát từ (x₀, 0), và tại s=0 giá trị là g(x₀), ta suy ra ngay công thức nghiệm:

```latex
u(x,t) = g(x - ct)
```

**Ý nghĩa vật lý:** nghiệm là "hình dạng ban đầu g" tịnh tiến nguyên vẹn với vận tốc c — đúng như trực giác "vận chuyển" (transport/advection). Đây là PDE **hyperbolic** đơn giản nhất: thông tin lan truyền với **vận tốc hữu hạn** dọc đường đặc trưng, khác hẳn phương trình nhiệt (Phần 5) nơi thông tin lan truyền tức thời với vận tốc vô hạn.

### 3.3. Phương pháp đặc trưng tổng quát (quasilinear cấp 1)

Xét PT tựa tuyến tính tổng quát hơn (ví dụ trong ℝ² với biến x, y — có thể thay y bằng t tùy ngữ cảnh):

```latex
a(x,y,u)\,\frac{\partial u(x,y)}{\partial x} + b(x,y,u)\,\frac{\partial u(x,y)}{\partial y} = c(x,y,u)
```

Ý tưởng: tìm đường cong (x(s), y(s)) sao cho dọc đường đó, PDE trở thành ODE của u theo s. So sánh vế trái với đạo hàm toàn phần du(x(s),y(s))/ds = (∂u/∂x)(dx(s)/ds) + (∂u/∂y)(dy(s)/ds), ta thấy nếu chọn:

```latex
\frac{dx(s)}{ds} = a(x(s),y(s),u(s)), \qquad \frac{dy(s)}{ds} = b(x(s),y(s),u(s)), \qquad \frac{du(s)}{ds} = c(x(s),y(s),u(s))
```

thì PT gốc tự động thỏa mãn dọc đường cong này. Đây gọi là **hệ phương trình đặc trưng** (characteristic system) — một hệ **ODE** (ba phương trình, ba ẩn x(s), y(s), u(s) theo tham số s), với điều kiện đầu lấy từ đường cong dữ liệu ban đầu (thường là y=0, tức x(0)=x₀, y(0)=0, u(0)=g(x₀)). Giải hệ ODE này cho mỗi x₀, rồi "ghép" lại (khử tham số x₀, s để biểu diễn u theo x,y trực tiếp) cho ra nghiệm PDE.

**Bẫy hay gặp — khi nào phương pháp này thất bại:** các đường đặc trưng xuất phát từ các x₀ khác nhau có thể **cắt nhau** tại một điểm (x,y) hữu hạn nếu a, b phụ thuộc vào u (trường hợp quasilinear, không phải tuyến tính). Tại điểm cắt, u(x,y) bị đòi hỏi mang **hai giá trị khác nhau** cùng lúc — nghiệm cổ điển (classical solution, khả vi liên tục) **không còn tồn tại** sau thời điểm đó. Đây chính là cơ chế hình thành **sốc (shock)** trong phương trình Burgers và luật bảo toàn (Phần 13) — không phải một hiện tượng "lạ", mà là hệ quả tất yếu của hình học đường đặc trưng cắt nhau.

### 3.4. Ví dụ Burgers — thấy tận mắt sự hình thành sốc

Phương trình Burgers không nhớt:

```latex
\frac{\partial u(x,t)}{\partial t} + u(x,t)\,\frac{\partial u(x,t)}{\partial x} = 0, \qquad u(x,0)=g(x)
```

Ở đây a = u (chính nghiệm), b = 1 (hệ số của ∂/∂t). Hệ đặc trưng: dx(s)/ds = u(s), dt(s)/ds=1, du(s)/ds=0 ⟹ **u không đổi dọc đường đặc trưng**, và vì u không đổi nên dx(s)/ds = u(s) = hằng số = g(x₀) ⟹ đường đặc trưng là đường thẳng x = x₀ + g(x₀)·t. Nếu g giảm (g'(x₀) < 0 ở đâu đó), các đường đặc trưng xuất phát từ các x₀ khác nhau sẽ **hội tụ và cắt nhau** tại thời điểm hữu hạn t\* = -1/min g'(x₀) — đó chính là thời điểm sốc hình thành. Sau t\*, phải chuyển sang khái niệm **nghiệm yếu/nghiệm entropy** (Phần 13) vì nghiệm cổ điển không còn ý nghĩa.

### 3.5. Bài toán hoàn chỉnh (fully nonlinear cấp 1) — hệ đặc trưng Charpit

Với PT phi tuyến hoàn toàn F(x, u(x), ∇u(x)) = 0 (viết p = ∇u(x) là "biến động lượng"), hệ đặc trưng tổng quát (phương trình Charpit) là một hệ Hamilton chính tắc theo (x, p):

```latex
\frac{dx(s)}{ds} = \nabla_p F, \qquad \frac{dp(s)}{ds} = -\nabla_x F - p\,\frac{\partial F}{\partial u}, \qquad \frac{du(s)}{ds} = p\cdot \nabla_p F
```

Đây chính là cầu nối trực tiếp đến **cơ học Hamilton** và phương trình **Hamilton–Jacobi** (Phần 13) — một trong những mối liên hệ đẹp nhất giữa PDE và Vật Lý cổ điển mà bạn, với nền tảng thích Vật Lý, chắc chắn sẽ thấy thú vị: nghiệm của PT Hamilton–Jacobi chính là "hàm tác dụng" (action) của cơ học giải tích, và các đường đặc trưng chính là **quỹ đạo cổ điển** tuân theo phương trình Hamilton.

**Việc bạn cần tự làm để thành thạo:** giải bằng tay ít nhất 10–15 bài toán PDE cấp 1 tuyến tính và quasilinear (có thể lấy từ Chương 2–3 của Strauss hoặc Chương 3 của Evans), đặc biệt chú ý xác định miền mà nghiệm cổ điển còn hợp lệ (trước khi đặc trưng cắt nhau).

## 4. Phân loại PDE tuyến tính cấp 2 & Phương trình sóng

### 4.1. Dạng chuẩn tắc và phân loại elliptic/parabolic/hyperbolic

Xét PT tuyến tính cấp 2 tổng quát trong 2 biến độc lập (gọi chúng là ξ, η để tổng quát — có thể là (x,y) hoặc (x,t) tùy bài toán):

```latex
A\,\frac{\partial^2 u(\xi,\eta)}{\partial \xi^2} + 2B\,\frac{\partial^2 u(\xi,\eta)}{\partial \xi\,\partial \eta} + C\,\frac{\partial^2 u(\xi,\eta)}{\partial \eta^2} + (\text{số hạng cấp thấp hơn}) = 0
```

**Bản chất phân loại (không học vẹt):** đây là cùng một cấu trúc đại số với dạng toàn phương Ax² + 2Bxy + Cy² trong hình học — chính xác là "loại đường conic" mà bạn học ở phổ thông, chỉ thay x,y bằng ∂/∂ξ, ∂/∂η! Dấu của biệt thức B² - AC quyết định loại:

- **B² - AC < 0 ⟹ Elliptic** (giống ellipse: x² + y² = 1). Nguyên mẫu: phương trình Laplace Δu(x) = 0 (Phần 6). **Không có hướng lan truyền đặc trưng thực** — toàn bộ miền "liên kết" với nhau tức thời, không có khái niệm "nhân quả" theo một hướng. Đây là lý do bài toán elliptic luôn là bài toán **biên thuần túy** (không có "điều kiện đầu"), mô tả trạng thái **cân bằng** (steady-state).
- **B² - AC = 0 ⟹ Parabolic** (giống parabola: y = x²). Nguyên mẫu: phương trình nhiệt ∂u(x,t)/∂t = Δu(x,t) (Phần 5). Có **một** họ đường đặc trưng (suy biến, trùng nhau) — thông tin lan truyền tức thời nhưng có hướng thời gian bất đối xứng (không thể đảo ngược — Phần 13).
- **B² - AC > 0 ⟹ Hyperbolic** (giống hyperbola: x² - y² = 1). Nguyên mẫu: phương trình sóng ∂²u(x,t)/∂t² = Δu(x,t). Có **hai** họ đường đặc trưng thực phân biệt — thông tin lan truyền với **vận tốc hữu hạn** dọc các đường này (nón ánh sáng/nón đặc trưng).

**Lưu ý quan trọng:** với hệ số A, B, C là hàm của (ξ,η) (không phải hằng số), loại PDE **có thể thay đổi theo từng điểm trong miền** — ví dụ phương trình Tricomi yₓₓ·u + uᵧᵧ = 0 là elliptic khi y>0, hyperbolic khi y<0, parabolic trên đường y=0 — đây là hiện tượng "PDE loại hỗn hợp" (mixed type), quan trọng trong khí động lực học siêu âm/cận âm.

### 4.2. Phương trình sóng 1 chiều — nghiệm d'Alembert

Gọi u = u(x,t) là hàm số mô tả độ lệch của một sợi dây đàn hồi tại vị trí x ∈ ℝ và thời điểm t > 0, với c > 0 là hằng số vận tốc truyền sóng, thỏa:

```latex
\frac{\partial^2 u(x,t)}{\partial t^2} = c^2\,\frac{\partial^2 u(x,t)}{\partial x^2}, \qquad u(x,0)=g(x), \quad \frac{\partial u(x,0)}{\partial t}=h(x)
```

(viết tắt chuẩn ngành: uₜₜ = c²uₓₓ). **Mẹo phân tích nhân tử hóa toán tử** (đây là bản chất, không phải thủ thuật): vì (∂²/∂t² - c²∂²/∂x²) phân tích được như hiệu hai bình phương,

```latex
\left(\frac{\partial}{\partial t} - c\,\frac{\partial}{\partial x}\right)\left(\frac{\partial}{\partial t} + c\,\frac{\partial}{\partial x}\right) u(x,t) = 0
```

Đặt v(x,t) := (∂u(x,t)/∂t + c·∂u(x,t)/∂x) — thì PT trên nói (∂v(x,t)/∂t - c·∂v(x,t)/∂x) = 0, chính là PT vận chuyển của Phần 3.2! Nên v(x,t) = φ(x+ct) với φ nào đó. Giải tiếp PT bậc nhất cho u từ v, ta ra nghiệm tổng quát:

```latex
u(x,t) = F(x-ct) + G(x+ct)
```

với F, G là hai hàm một biến tùy ý — **chính là tổng của một sóng truyền sang phải với vận tốc c và một sóng truyền sang trái với vận tốc c**. Áp điều kiện đầu, ta được **công thức d'Alembert**:

```latex
u(x,t) = \frac{g(x-ct)+g(x+ct)}{2} + \frac{1}{2c}\int_{x-ct}^{x+ct} h(y)\,dy
```

### 4.3. Miền phụ thuộc, miền ảnh hưởng, và vận tốc hữu hạn

Công thức trên cho thấy u(x₀,t₀) **chỉ phụ thuộc** vào giá trị g, h trong đoạn \[x₀-ct₀, x₀+ct₀\] — gọi là **miền phụ thuộc** (domain of dependence). Ngược lại, giá trị g(x₁) chỉ **ảnh hưởng** đến các điểm (x,t) nằm trong **nón đặc trưng** |x-x₁| ≤ ct — gọi là **miền ảnh hưởng**. Đây là biểu hiện toán học chính xác của nguyên lý **nhân quả vật lý với vận tốc hữu hạn** (không có "tác động tức thời ở xa") — khác hẳn PT nhiệt (Phần 5) nơi mọi điểm ảnh hưởng đến mọi điểm khác ngay lập tức.

### 4.4. Năng lượng và tính duy nhất nghiệm

Định nghĩa **năng lượng** tại thời điểm t (trên toàn trục hoặc trên một miền bị chặn với điều kiện biên phù hợp):

```latex
E(t) := \frac{1}{2}\int \left[\left(\frac{\partial u(x,t)}{\partial t}\right)^2 + c^2\left(\frac{\partial u(x,t)}{\partial x}\right)^2\right] dx
```

Tính trực tiếp dE(t)/dt bằng cách lấy đạo hàm dưới dấu tích phân rồi tích phân từng phần (dùng chính PT sóng để thay ∂²u/∂t²), ta chứng minh được **dE(t)/dt = 0** (với điều kiện biên Dirichlet/Neumann thuần nhất, hoặc trên toàn trục với u, ∂u/∂x triệt tiêu ở vô cực) — tức là **năng lượng bảo toàn**. Đây chính là phiên bản toán học của định luật bảo toàn năng lượng cơ học! Và hệ quả trực tiếp: **tính duy nhất nghiệm** — nếu u₁, u₂ là hai nghiệm cùng điều kiện đầu/biên, đặt w = u₁ - u₂ thì w giải PT sóng với điều kiện đầu 0, nên năng lượng của w tại t=0 bằng 0, bảo toàn nên bằng 0 mọi t, suy ra ∂w/∂t ≡ 0 và ∂w/∂x ≡ 0 ⟹ w là hằng số ⟹ w≡0 (vì w(x,0)=0). **Phương pháp năng lượng này là kỹ thuật chứng minh duy nhất nghiệm mạnh nhất và tổng quát nhất trong toàn bộ lý thuyết PDE** — bạn sẽ thấy nó lặp lại ở Phần 5, 11, 12 dưới dạng biến thể (estimate năng lượng, bất đẳng thức Grönwall).

### 4.5. Phương trình sóng nhiều chiều không gian — nghiệm Kirchhoff/Poisson

Trong không gian 3 chiều, nghiệm của PT sóng với u(x,0)=0, ∂u(x,0)/∂t=h(x) cho bởi **công thức Kirchhoff**: trung bình của h trên mặt cầu bán kính ct quanh x, nhân với t:

```latex
u(x,t) = t \cdot \frac{1}{4\pi (ct)^2}\int_{|y-x|=ct} h(y)\, dS(y)
```

**Hiện tượng Huygens (nguyên lý Huygens mạnh):** trong không gian lẻ chiều (3,5,7,...) ≥3, nghiệm tại (x,t) chỉ phụ thuộc vào dữ liệu trên **mặt cầu** |y-x|=ct (không phải toàn bộ hình cầu bên trong!) — sóng truyền "sắc nét", có "đuôi" biến mất sau khi đi qua. Trong không gian chẵn chiều (2,4,...), nguyên lý Huygens mạnh **không còn đúng** — nghiệm phụ thuộc vào toàn bộ hình cầu, sóng có "đuôi kéo dài" (wake) phía sau. Đây là lý do âm thanh truyền trong không gian 3D nghe rõ ràng "dứt điểm", trong khi sóng mặt nước (gần 2D) có vệt gợn kéo dài — một trong những sự thật toán học đẹp và ít người để ý nhất của lý thuyết PDE.

## 5. Phương trình nhiệt (Heat equation)

### 5.1. Bài toán và nhân nhiệt (heat kernel)

Gọi u = u(x,t) là hàm số mô tả nhiệt độ tại vị trí x ∈ ℝⁿ và thời điểm t > 0, thỏa (viết tắt chuẩn ngành: uₜ = Δu):

```latex
\frac{\partial u(x,t)}{\partial t} = \Delta u(x,t), \qquad x\in\mathbb{R}^n,\ t>0, \qquad u(x,0) = g(x)
```

Nghiệm cơ bản (fundamental solution), còn gọi **nhân nhiệt (heat kernel)**, là nghiệm ứng với "nguồn điểm" g = δ (hàm Dirac tại gốc — xem Phần 9 để hiểu chính xác ý nghĩa):

```latex
\Phi(x,t) := \frac{1}{(4\pi t)^{n/2}}\, \exp\!\left(-\frac{|x|^2}{4t}\right), \qquad t>0
```

Với điều kiện đầu tổng quát g, nghiệm là **tích chập**:

```latex
u(x,t) = \int_{\mathbb{R}^n} \Phi(x-y,t)\,g(y)\,dy = \frac{1}{(4\pi t)^{n/2}}\int_{\mathbb{R}^n} \exp\!\left(-\frac{|x-y|^2}{4t}\right) g(y)\,dy
```

**Bản chất của heat kernel (không học vẹt):** Φ(x,t) chính là **mật độ xác suất của phân phối Gauss** với phương sai 2t (per chiều) — phương trình nhiệt **là** phương trình mô tả mật độ xác suất của chuyển động Brown! Đây không phải là sự trùng hợp: nghiệm u(x,t) = E\[g(x + B(t))\] với B(t) là chuyển động Brown n chiều chuẩn (công thức Feynman–Kac, một trong những cầu nối sâu sắc nhất giữa PDE và xác suất). Trực giác vật lý: nhiệt khuếch tán = trung bình có trọng số Gauss của nhiệt độ ban đầu quanh mỗi điểm, với "bán kính ảnh hưởng" tăng theo √t.

### 5.2. Tính chất lan truyền tức thời (vận tốc vô hạn) — vì sao PT nhiệt "vật lý sai nhưng mô hình đúng"

Nếu g(x) ≥ 0 và g ≢ 0 có giá compact (chỉ khác 0 trên một miền bị chặn), thì công thức tích chập ở trên cho u(x,t) > 0 với **mọi** x ∈ ℝⁿ, với **mọi** t > 0 nhỏ tùy ý — tức là nhiệt "lan truyền tức thời" đến khắp không gian, trái ngược với PT sóng (vận tốc hữu hạn, Phần 4.3)! Đây là một điểm **không overclaim** cần nói rõ: về mặt vật lý, không có tín hiệu nào truyền nhanh hơn ánh sáng, nên PT nhiệt cổ điển (Fourier) **không hoàn toàn chính xác về mặt vật lý** ở quy mô cực nhỏ — nó là một **xấp xỉ** rất tốt ở quy mô vĩ mô, bỏ qua hiệu ứng tương đối tính. Các mô hình chính xác hơn (phương trình truyền nhiệt hyperbolic, phương trình Cattaneo) có vận tốc hữu hạn nhưng phức tạp hơn và ít dùng trong thực hành kỹ thuật.

### 5.3. Nguyên lý cực đại (Maximum Principle) — công cụ số một của PT parabolic/elliptic

**Phát biểu (nguyên lý cực đại yếu cho miền bị chặn):** Gọi Ω ⊂ ℝⁿ bị chặn, Qₜ = Ω × (0,T\]. Nếu u(x,t) liên tục trên bao đóng của Qₜ, khả vi đủ bậc trong Qₜ, và thỏa ∂u(x,t)/∂t - Δu(x,t) ≤ 0 (gọi là **siêu nghiệm**, supersolution — "lạnh đi nhanh hơn khuếch tán thuần túy cho phép") trong Qₜ, thì:

```latex
\max_{\overline{Q_T}} u = \max_{\Gamma_T} u
```

trong đó Γ\_T (biên parabolic) = (Ω̄ × {0}) ∪ (∂Ω × \[0,T\]) — tức là **đáy và mặt bên** của hình trụ, KHÔNG BAO GỒM đỉnh (t=T). **Bản chất, không học vẹt:** giá trị cực đại của nhiệt độ chỉ có thể xảy ra ở điều kiện đầu hoặc trên biên không gian — không thể "tự sinh ra" cực đại mới ở giữa miền tại một thời điểm sau. Trực giác vật lý tuyệt đối hiển nhiên: nhiệt không tự làm nóng lên ở một điểm nếu không có nguồn, nó chỉ san bằng từ nơi nóng sang nơi lạnh.

**Chứng minh ý tưởng (không chứng minh đầy đủ kỹ thuật ε, xem Evans Ch.2 để đầy đủ):** giả sử phản chứng, cực đại đạt tại điểm trong (x₀,t₀) ∈ Ω×(0,T). Tại điểm cực đại, giải tích cổ điển cho ∇u(x₀,t₀)=0, Δu(x₀,t₀)≤0 (ma trận Hessian âm nửa xác định), và ∂u(x₀,t₀)/∂t ≥ 0 (vì nếu t₀\<T, đây là cực đại theo t nên đạo hàm không âm từ bên trái — nếu t₀=T chỉ cần ≥0 vẫn đúng do là cực đại). Kết hợp: ∂u(x₀,t₀)/∂t - Δu(x₀,t₀) ≥ 0 - (≤0) ≥ 0, mâu thuẫn với giả thiết ≤ 0 nếu bất đẳng thức ngặt; kỹ thuật ε-perturbation (xét u\_ε = u - εt) xử lý trường hợp dấu bằng.

**Hệ quả trực tiếp — duy nhất nghiệm bằng nguyên lý cực đại (không cần năng lượng!):** nếu u₁, u₂ cùng giải PT nhiệt với cùng điều kiện đầu/biên, w = u₁-u₂ thỏa đẳng thức (= 0, vừa là siêu nghiệm vừa là dưới nghiệm) nên áp nguyên lý cực đại cho cả w và -w: max w = max trên biên = 0 và min w = min trên biên = 0 ⟹ w ≡ 0.

### 5.4. Tính chất làm trơn (smoothing effect) — một điểm khác biệt sâu sắc với PT sóng

Từ công thức tích chập Φ\*g, vì Φ(x,t) là hàm **C^∞** (khả vi vô hạn lần) theo (x,t) với t>0 (bất kể g chỉ cần khả tích, có thể không liên tục, thậm chí chỉ cần là một độ đo!), nghiệm u(x,t) là **C^∞** với mọi t>0, dù điều kiện đầu g gồ ghề đến đâu. Đây gọi là **tính chất làm trơn tức thời** (instantaneous smoothing) của PT parabolic — khác hẳn PT sóng, nơi độ gồ ghề (ví dụ góc nhọn) của điều kiện đầu được **bảo toàn và lan truyền** theo công thức d'Alembert, không bao giờ biến mất. Đây cũng là lý do về mặt toán học PT nhiệt **không thể đảo ngược thời gian** (bài toán ngược t sẽ "làm gồ ghề ngược" một hàm trơn thành hàm không trơn — bài toán đặt sai/ill-posed, xem Phần 13), trong khi PT sóng đối xứng hoàn hảo theo t → -t.

### 5.5. Bẫy ký hiệu thường gặp với PT nhiệt nhiều chiều

Đừng nhầm ∂u(x,t)/∂t = Δu(x,t) (một đạo hàm theo t, vế phải là TỔNG n đạo hàm cấp 2 theo không gian) với ∂u(x,t)/∂t = ∂²u(x,t)/∂x² (trường hợp riêng n=1, lúc đó Δu(x,t) = ∂²u(x,t)/∂x² đúng là MỘT đạo hàm cấp 2, nhưng chỉ vì n=1 nên tổng chỉ có một số hạng). Khi viết lời giải, luôn ghi rõ n = số chiều không gian ngay từ câu định nghĩa mở đầu.

## 6. Phương trình Laplace & Poisson

### 6.1. Hàm điều hòa — bản chất "cân bằng tuyệt đối"

Một hàm u(x), x ∈ Ω ⊂ ℝⁿ được gọi là **điều hòa (harmonic)** nếu Δu(x) = 0 trong Ω (viết tắt: Δu=0). PT Poisson là dạng không thuần nhất: -Δu(x) = f(x) (dấu trừ là quy ước chuẩn để toán tử -Δ là **dương** — xem Phần 11). **Bản chất:** hàm điều hòa mô tả trạng thái **cân bằng** của một đại lượng khuếch tán (nhiệt độ ổn định không đổi theo thời gian, thế tĩnh điện trong miền không có điện tích, độ cao màng xà phòng căng trên khung biên cho trước) — đây chính là **nghiệm dừng** (steady-state) của PT nhiệt Phần 5: nếu ∂u(x,t)/∂t = Δu(x,t) và u không còn đổi theo t (∂u/∂t=0), thì Δu(x)=0.

### 6.2. Tính chất giá trị trung bình (Mean Value Property) — trái tim của lý thuyết hàm điều hòa

**Định lý:** u điều hòa trong Ω khi và chỉ khi với mọi hình cầu B(x₀,r) ⊂ Ω,

```latex
u(x_0) = \frac{1}{|\partial B(x_0,r)|}\int_{\partial B(x_0,r)} u(y)\, dS(y) = \frac{1}{|B(x_0,r)|}\int_{B(x_0,r)} u(y)\, dy
```

tức là giá trị tại tâm **bằng chính xác** trung bình trên mặt cầu (và trên cả hình cầu đặc) bán kính bất kỳ quanh nó. **Đây không phải một tính chất phụ — nó tương đương hoàn toàn với định nghĩa Δu=0**, và là nguồn gốc của hầu hết các định lý quan trọng khác:

- **Nguyên lý cực đại mạnh:** nếu u điều hòa trong Ω liên thông, bị chặn, và đạt cực đại (hoặc cực tiểu) tại một điểm TRONG Ω, thì u là **hằng số trên toàn Ω**. (Trực giác: nếu u(x₀) là cực đại và bằng trung bình các giá trị xung quanh, thì mọi giá trị xung quanh cũng phải bằng chính cực đại đó, không thì trung bình sẽ nhỏ hơn — lan truyền lý luận này ra toàn miền liên thông.)
- **Bất đẳng thức Harnack:** hai điểm bất kỳ trong một miền con compact của Ω, giá trị của hàm điều hòa không âm tại hai điểm đó **so sánh được với nhau** theo một hằng số chỉ phụ thuộc hình học miền — hệ quả: hàm điều hòa không âm hoặc đồng nhất 0 hoặc dương khắp nơi trong miền liên thông.
- **Định lý Liouville:** hàm điều hòa bị chặn trên toàn ℝⁿ bắt buộc là hằng số (so sánh với định lý Liouville trong giải tích phức — cùng gốc!).
- **Tính giải tích (analyticity):** hàm điều hòa tự động là **giải tích thực** (khai triển Taylor hội tụ địa phương), dù định nghĩa chỉ đòi hỏi khả vi cấp 2 — một trong những hiện tượng "chính quy nội tại" (interior regularity, xem Phần 12) đẹp nhất của PDE elliptic.

### 6.3. Hàm Green và biểu diễn nghiệm

**Ý tưởng cốt lõi:** muốn giải -Δu(x)=f(x) trong Ω với u=0 trên ∂Ω, ta tìm **hàm Green** G(x,y) sao cho nghiệm biểu diễn được dưới dạng tích chập:

```latex
u(x) = \int_\Omega G(x,y)\, f(y)\, dy
```

G(x,y) được xây dựng từ **nghiệm cơ bản** Φ(x) của toán tử Laplace trên toàn ℝⁿ (n≥3):

```latex
\Phi(x) := \frac{1}{n(n-2)\alpha(n)\,|x|^{n-2}}
```

(α(n) = thể tích hình cầu đơn vị trong ℝⁿ), cộng với một **hàm hiệu chỉnh điều hòa** φˣ(y) (phụ thuộc x như tham số) được chọn sao cho tổng G(x,y) = Φ(y-x) - φˣ(y) triệt tiêu đúng trên biên ∂Ω: G(x,y) = Φ(y-x) khi y chạy xa x nhưng phải "trừ đi" một lượng điều hòa để ép điều kiện biên. Việc tìm φˣ tương đương với giải một bài toán Dirichlet đồng nhất khác (nên hàm Green không "miễn phí" — với miền tổng quát, việc xây dựng nó khó ngang bài toán gốc; nó chỉ tường minh với miền có đối xứng cao như hình cầu, nửa không gian).

### 6.4. Công thức Poisson cho hình cầu

Với Ω = B(0,R) (hình cầu bán kính R), hàm Green tính được tường minh bằng **phương pháp ảnh (method of images)** (phản chiếu điểm x qua mặt cầu), cho ra **công thức tích phân Poisson**:

```latex
u(x) = \frac{R^2-|x|^2}{n\,\alpha(n)\,R}\int_{\partial B(0,R)} \frac{h(y)}{|x-y|^n}\, dS(y)
```

giải bài toán Δu(x)=0 trong B(0,R), u(x)=h(x) trên ∂B(0,R). Nhân Poisson K(x,y) = (R²-|x|²)/(nα(n)R|x-y|ⁿ) có tính chất đẹp: dương, tích phân trên biên bằng 1 — tức là u(x) là **trung bình có trọng số** của giá trị biên, trọng số tập trung mạnh ở điểm biên gần x nhất. Khi x → điểm biên x₀, trọng số tập trung hoàn toàn vào x₀ (nhân Poisson hội tụ về "hàm delta trên biên"), đây là cơ chế đằng sau việc u(x) → h(x₀) liên tục — tức bài toán Dirichlet trên hình cầu **luôn giải được** với mọi h liên tục trên biên.

### 6.5. Nguyên lý Dirichlet — cầu nối sang bài toán biến phân (Phần 11)

Một cách nhìn khác, sâu sắc hơn: trong các hàm w thỏa w=h trên ∂Ω, hàm u giải -Δu=0 trong Ω, u=h trên ∂Ω **chính là hàm cực tiểu hóa phiếm hàm năng lượng Dirichlet**:

```latex
J[w] := \frac{1}{2}\int_\Omega |\nabla w(x)|^2\, dx
```

trong số các hàm w thỏa điều kiện biên đó. Đây gọi là **Nguyên lý Dirichlet**, và nó là một trường hợp riêng của **phương trình Euler–Lagrange** trong phép tính biến phân: cực tiểu hóa một phiếm hàm dạng ∫F(x,w,∇w)dx luôn dẫn đến một PT Euler–Lagrange, và với J\[w\] ở trên, PT Euler–Lagrange chính xác là -Δw=0. **Đây là một trong những ý tưởng quan trọng nhất của toàn bộ PDE hiện đại**: thay vì giải trực tiếp một PT vi phân, ta biến nó thành bài toán **tối ưu hóa** trên một không gian hàm số — và chính hướng đi này (hợp thức hóa bằng không gian Sobolev, Phần 10–11) là nền tảng của lý thuyết tồn tại nghiệm hiện đại, thay thế cho việc phải "đoán công thức tường minh" như cách làm cổ điển ở trên — vốn **chỉ khả thi với các miền hình học đặc biệt** (cầu, nửa không gian, hình hộp).

## 7. Phân ly biến số & Chuỗi Fourier

### 7.1. Ý tưởng cốt lõi — không học vẹt "tách u=XT"

Phương pháp phân ly biến số **không phải** một thủ thuật đại số tùy tiện. Bản chất: nó khai thác **tính tuyến tính** (Phần 2.3) để tìm một **cơ sở (basis)** gồm các nghiệm riêng đặc biệt có dạng tích, rồi dùng nguyên lý chồng chất để ghép thành nghiệm tổng quát thỏa điều kiện đầu bất kỳ — hoàn toàn tương tự cách bạn phân tích một vector thành tổ hợp tuyến tính của các vector cơ sở trực giao trong đại số tuyến tính. PT PDE ở đây đóng vai trò là một **bài toán trị riêng (eigenvalue problem)** của toán tử vi phân.

### 7.2. Ví dụ mẫu — PT nhiệt trên đoạn hữu hạn với biên Dirichlet

Gọi u = u(x,t) là hàm số mô tả nhiệt độ tại vị trí x ∈ (0,L) và thời điểm t>0, thỏa:

```latex
\frac{\partial u(x,t)}{\partial t} = \frac{\partial^2 u(x,t)}{\partial x^2}, \qquad u(0,t)=u(L,t)=0,\quad u(x,0)=g(x)
```

**Bước 1 — tìm nghiệm riêng dạng tích:** giả sử (chỉ là một PHỎNG ĐOÁN có cơ sở — ta sẽ chứng minh nó đủ tổng quát ở Bước 3) tồn tại nghiệm dạng u(x,t) = X(x)·T(t). Thay vào PT:

```latex
X(x)\,\frac{dT(t)}{dt} = \frac{d^2X(x)}{dx^2}\,T(t) \;\Longrightarrow\; \frac{1}{T(t)}\frac{dT(t)}{dt} = \frac{1}{X(x)}\frac{d^2X(x)}{dx^2}
```

Vế trái chỉ phụ thuộc t, vế phải chỉ phụ thuộc x — mà hai vế bằng nhau với MỌI x, t độc lập nhau, nên theo đúng quy tắc của bạn ("vế biến thiên không thể bằng vế không biến thiên theo cùng biến đó"), **cả hai vế phải bằng một hằng số chung**, gọi là -λ (dấu trừ là quy ước để λ ra dương, như sẽ thấy):

```latex
\frac{dT(t)}{dt} = -\lambda\, T(t), \qquad \frac{d^2X(x)}{dx^2} = -\lambda\, X(x)
```

Hai PT này giờ là **ODE** (đúng theo quy ước ODE của bạn: T=T(t), X=X(x) là hàm của một biến độc lập).

**Bước 2 — bài toán trị riêng Sturm–Liouville cho X:** với điều kiện biên X(0)=X(L)=0 (từ u(0,t)=u(L,t)=0), PT d²X(x)/dx² = -λX(x) chỉ có nghiệm khác 0 (không tầm thường) khi λ nhận các giá trị rời rạc đặc biệt — gọi là **trị riêng (eigenvalues)**:

```latex
\lambda_k = \left(\frac{k\pi}{L}\right)^2, \qquad X_k(x) = \sin\!\left(\frac{k\pi x}{L}\right), \qquad k=1,2,3,\ldots
```

(Kiểm chứng nhanh bằng Vật Lý trực giác của bạn: đây đúng là các **mode dao động chuẩn** của một sợi dây hai đầu cố định — sóng đứng với số nút nguyên.) Tương ứng, Tₖ(t) = exp(-λₖt).

**Bước 3 — chồng chất và khớp điều kiện đầu bằng chuỗi Fourier Sine:**

```latex
u(x,t) = \sum_{k=1}^{\infty} b_k \sin\!\left(\frac{k\pi x}{L}\right) \exp\!\left(-\left(\frac{k\pi}{L}\right)^2 t\right)
```

Tại t=0: g(x) = Σ bₖ sin(kπx/L) — đây chính xác là **khai triển chuỗi Fourier sine** của g trên (0,L)! Nhờ tính **trực giao** của hệ {sin(kπx/L)} trên (0,L) (∫₀ᴸ sin(kπx/L)sin(jπx/L)dx = 0 nếu k≠j, = L/2 nếu k=j — chứng minh được bằng tích phân từng phần hai lần, hoặc bằng lý luận trừu tượng: các hàm riêng ứng với trị riêng khác nhau của một toán tử tự liên hợp luôn trực giao), hệ số bₖ tính được tường minh:

```latex
b_k = \frac{2}{L}\int_0^L g(x)\sin\!\left(\frac{k\pi x}{L}\right) dx
```

### 7.3. Vì sao phương pháp này "bị giới hạn" — điểm cần hiểu, không chỉ thuộc công thức

Phương pháp phân ly biến số **chỉ hoạt động tường minh khi**: (i) PT và điều kiện biên **tách được** theo từng biến (thường cần miền hình học đơn giản: đoạn, hình chữ nhật, hình tròn, hình cầu — nơi hệ tọa độ tự nhiên khớp với hình học biên), và (ii) toán tử không gian (ở đây d²/dx²) sinh ra một **hệ hàm riêng đầy đủ trực giao** (orthogonal complete basis) trên không gian hàm phù hợp. Điểm (ii) chính là nội dung của **Định lý phổ (Spectral Theorem)** cho toán tử tự liên hợp compact — một kết quả giải tích hàm sâu sắc đứng sau "phép màu" mà chuỗi Fourier luôn hội tụ về đúng hàm g (theo nghĩa L², Phần 10). Với miền hình học phức tạp (không có đối xứng), phân ly biến số **không áp dụng được trực tiếp** — đây chính là động lực cho các phương pháp hiện đại hơn (Phần 10–12: Sobolev, biến phân, số).

### 7.4. Mở rộng: điều kiện biên Neumann, bài toán Laplace trên hình chữ nhật/hình tròn

Với biên Neumann (∂u(0,t)/∂x = ∂u(L,t)/∂x = 0), hệ hàm riêng đổi thành {cos(kπx/L)}, k=0,1,2,... (lưu ý k=0 cho hàm riêng hằng số — ứng với trị riêng λ=0, phản ánh việc nhiệt tổng "bảo toàn" khi biên cách nhiệt hoàn toàn, không mất ra ngoài). Với PT Laplace trên hình chữ nhật (0,a)×(0,b), phân ly u(x,y)=X(x)Y(y) cho XY-separation tương tự, nhưng giờ **cả hai** phương ODE đều có dạng dao động hoặc mũ tùy dấu hằng số tách λ — cần phân tích cẩn thận chiều nào có điều kiện biên thuần nhất (Dirichlet 0 ở cả hai đầu) để chọn chiều đó sinh ra nghiệm riêng dạng sin/cos (bài toán Sturm-Liouville), còn chiều kia sinh nghiệm dạng sinh/cosh để khớp điều kiện biên không thuần nhất còn lại. Với hình tròn/hình cầu, phân ly dẫn đến **phương trình Bessel** (bán kính) nhân với hàm mũ phức e^{ikθ} (góc) — đa thức/hàm đặc biệt (Bessel, Legendre) chính là "phiên bản sin/cos" của hệ tọa độ cong, cùng xuất phát từ ý tưởng Sturm-Liouville y hệt.

## 8. Biến đổi Fourier & ứng dụng giải PDE

### 8.1. Từ chuỗi đến biến đổi — khi miền không còn bị chặn

Chuỗi Fourier (Phần 7) dùng hệ trực giao **đếm được** {sin, cos, hoặc eᵢᵏˣ} vì miền (0,L) **bị chặn** — tần số chỉ có thể là bội của π/L (điều kiện biên ép buộc tính rời rạc). Khi miền là toàn bộ ℝⁿ (không biên), tần số trở thành một biến **liên tục** ξ ∈ ℝⁿ, và tổng Σ trở thành tích phân. Định nghĩa biến đổi Fourier của hàm g(x) (quy ước chuẩn dùng trong PDE, có thể khác quy ước Vật Lý của bạn ở hằng số 2π — tôi sẽ luôn nói rõ quy ước đang dùng):

```latex
\hat{g}(\xi) := \int_{\mathbb{R}^n} g(x)\, e^{-i\xi\cdot x}\, dx, \qquad g(x) = \frac{1}{(2\pi)^n}\int_{\mathbb{R}^n} \hat{g}(\xi)\, e^{i\xi\cdot x}\, d\xi
```

**Bản chất (không học vẹt):** đây là phiên bản "liên tục hóa" của khai triển chuỗi Fourier — biểu diễn g như một **chồng chất liên tục** (tích phân thay vì tổng) của các hàm mũ phức eᵢξˣ (các "mode" tần số ξ), với ĝ(ξ) đo "lượng" mỗi tần số ξ góp mặt.

### 8.2. Tính chất cốt lõi khiến Fourier "giải" được PDE: biến đạo hàm thành nhân tử

**Định lý quan trọng nhất của toàn bộ phần này:**

```latex
\widehat{\left(\frac{\partial g(x)}{\partial x_j}\right)}(\xi) = i\xi_j\, \hat{g}(\xi)
```

(chứng minh bằng tích phân từng phần, giả sử g triệt tiêu ở vô cực). **Ý nghĩa:** phép lấy đạo hàm riêng (một phép toán giải tích, khó) biến thành phép **nhân với iξⱼ** (một phép toán đại số, dễ!) trong miền tần số. Đây chính là lý do biến đổi Fourier biến **PDE tuyến tính hệ số hằng** thành một **phương trình đại số** (hoặc ODE theo t nếu còn biến thời gian) trong miền tần số ξ — toàn bộ độ khó của đạo hàm riêng "biến mất", đổi lại bạn phải làm việc trong không gian tần số rồi biến đổi ngược lại.

### 8.3. Ví dụ — giải lại PT nhiệt bằng Fourier để thấy rõ bản chất

Áp biến đổi Fourier (theo biến x, với t là tham số) vào ∂u(x,t)/∂t = Δu(x,t):

```latex
\frac{\partial \hat{u}(\xi,t)}{\partial t} = -|\xi|^2\, \hat{u}(\xi,t)
```

(vì Δ tương ứng với nhân (iξ)·(iξ) = -|ξ|²). Đây giờ là **ODE** theo t (với ξ là tham số cố định!) — đúng tinh thần ODE của bạn: gọi û = û(ξ,t) là hàm số theo biến độc lập t (ξ là tham số của họ ODE, không phải biến độc lập của riêng PT này). Nghiệm tường minh ngay lập tức:

```latex
\hat{u}(\xi,t) = \hat{g}(\xi)\, e^{-|\xi|^2 t}
```

Biến đổi ngược lại, dùng tính chất "tích trong miền tần số = tích chập trong miền không gian" (convolution theorem), ta thu lại **chính xác** công thức Φ\*g của Phần 5.1 — vì biến đổi Fourier ngược của e^(-|ξ|²t) chính là nhân nhiệt Φ(x,t). Đây là minh chứng đẹp: hai con đường (nghiệm cơ bản trực tiếp, và Fourier) cho **cùng một kết quả**, vì chúng chỉ là hai cách biểu diễn khác nhau của cùng một cấu trúc toán học.

### 8.4. Biến đổi Fourier và phương trình Schrödinger — cầu nối Vật Lý

Với PT Schrödinger tự do (quy ước ℏ=m=1 để gọn): i·∂ψ(x,t)/∂t = -Δψ(x,t), biến đổi Fourier cho i·∂ψ̂(ξ,t)/∂t = |ξ|²ψ̂(ξ,t) ⟹ ψ̂(ξ,t) = ψ̂₀(ξ)·e^(-i|ξ|²t). **So sánh trực tiếp với PT nhiệt:** cùng một cấu trúc đại số (nhân với hàm mũ của -|ξ|²t hoặc -i|ξ|²t), nhưng số mũ **thực** (nhiệt, tắt dần/khuếch tán, mất thông tin — entropy tăng) với số mũ **thuần ảo** (Schrödinger, dao động/bảo toàn chuẩn L² — unita, không mất thông tin). Đây là lý do toán học chính xác tại sao PT Schrödinger **thuận nghịch theo thời gian** (ma trận tiến hóa unita e^(iΔt) có nghịch đảo e^(-iΔt) = chính nó, đơn giản lùi t) trong khi PT nhiệt **không thể đảo ngược** (e^(-|ξ|²t) với t<0 phát nổ exponential, không khả tích) — một ví dụ tuyệt vời cho thấy "i" (đơn vị ảo) không phải chi tiết kỹ thuật, mà **chính là** sự khác biệt vật lý giữa khuếch tán và sóng lượng tử.

### 8.5. Nguyên lý bất định và biến đổi Fourier

Một hệ quả toán học thuần túy của biến đổi Fourier (không cần Vật Lý lượng tử để phát biểu) là **bất đẳng thức bất định**: nếu g chuẩn hóa (∫|g|²=1), thì:

```latex
\left(\int x^2 |g(x)|^2\,dx\right)\left(\int \xi^2 |\hat{g}(\xi)|^2\,d\xi\right) \;\geq\; \frac{\pi}{2} \left(\int |g(x)|^2\,dx\right)^2
```

(dạng chuẩn hóa chính xác phụ thuộc quy ước hằng số của biến đổi Fourier dùng). **Bản chất toán học thuần túy:** một hàm càng "tập trung" trong không gian x (phương sai nhỏ) thì biến đổi Fourier của nó càng "trải rộng" trong tần số ξ, và ngược lại — không thể đồng thời tập trung ở cả hai miền. Nguyên lý bất định Heisenberg trong cơ học lượng tử **chính là** trường hợp riêng của bất đẳng thức toán học thuần túy này, áp dụng cho hàm sóng ψ, không phải một tiên đề vật lý độc lập — một điểm rất đáng để bạn, với nền tảng thích đào sâu bản chất, ghi nhớ kỹ.

### 8.6. Giới hạn của biến đổi Fourier cổ điển — động lực cho Phần 9

Biến đổi Fourier cổ điển (Riemann/Lebesgue) đòi hỏi g khả tích (hoặc ít nhất khả tích bình phương, L²) để tích phân hội tụ. Nhưng trong thực hành PDE, ta thường xuyên cần lấy biến đổi Fourier của hàm hằng số, hàm bước nhảy Heaviside, hoặc — quan trọng nhất — **hàm Dirac δ** (nguồn điểm) mà ta đã dùng "không nghiêm ngặt" ở Phần 5.1 và 6.3. δ không phải một hàm số theo nghĩa cổ điển (không có hàm nào thỏa ∫δ(x)φ(x)dx = φ(0) với mọi φ liên tục mà vẫn là hàm đo được thông thường) — để làm chặt chẽ hoàn toàn mọi thứ ta đã dùng "trực giác" ở các phần trước, ta cần khung lý thuyết **hàm suy rộng (distributions)**, chủ đề của Phần 9.

## 9. Hàm suy rộng (Distributions) — nền tảng chuyển sang nghiệm yếu

### 9.1. Động lực — vì sao phải rời bỏ khái niệm "hàm số" cổ điển

Từ Phần 3–8, chúng ta đã dùng δ (Dirac), đã nói "nghiệm sốc không khả vi cổ điển" (Phần 3.4), đã giả định điều kiện đầu g "gồ ghề" vẫn cho nghiệm nhiệt hợp lệ (Phần 5.4). Tất cả những điều này **không thể biện minh chặt chẽ** nếu ta khăng khăng đòi hàm số phải khả vi theo nghĩa cổ điển (giới hạn tỉ sai phân tồn tại tại từng điểm). Lý thuyết **hàm suy rộng (distributions)**, do Laurent Schwartz xây dựng hoàn chỉnh (Fields Medal 1950), giải quyết vấn đề này bằng cách **đảo ngược góc nhìn một cách triệt để**.

### 9.2. Ý tưởng cốt lõi — đo một hàm bằng cách nó "tác động" lên hàm thử

**Quan sát nền tảng:** một hàm số cổ điển f khả tích địa phương được **xác định hoàn toàn** bởi cách nó tích phân chống lại các hàm "thử" (test function) φ trơn, có giá compact: biết ∫f(x)φ(x)dx với MỌI φ ∈ C\_c^∞ (trơn vô hạn, triệt tiêu ngoài một tập compact) thì biết f hầu khắp nơi (bổ đề biến phân cơ bản). Vậy, thay vì định nghĩa f như "một quy tắc gán giá trị tại từng điểm x", ta định nghĩa f như **một phiếm hàm tuyến tính liên tục** φ ↦ ∫f(x)φ(x)dx trên không gian hàm thử.

**Định nghĩa hàm suy rộng (distribution):** một hàm suy rộng T là một phiếm hàm tuyến tính liên tục T: C\_c^∞(Ω) → ℝ (ký hiệu ⟨T,φ⟩ thay cho T(φ)). Mọi hàm khả tích địa phương f sinh ra một hàm suy rộng T\_f qua ⟨T\_f,φ⟩ := ∫f(x)φ(x)dx — nên **mọi hàm số thông thường đều là hàm suy rộng**, nhưng tập hàm suy rộng **lớn hơn nghiêm ngặt**: δ là hàm suy rộng ⟨δ,φ⟩ := φ(0) (không sinh ra từ bất kỳ hàm khả tích địa phương f nào — đây là một định lý, không phải định nghĩa tùy tiện, chứng minh bằng phản chứng dùng dãy hàm thử tập trung dần quanh 0).

### 9.3. Đạo hàm của hàm suy rộng — định nghĩa bằng "chuyển vị qua tích phân từng phần"

**Đây là bước đột phá quan trọng nhất:** với f khả vi cổ điển, công thức tích phân từng phần cho ∫f'(x)φ(x)dx = -∫f(x)φ'(x)dx (vì φ có giá compact nên số hạng biên = 0). Vế phải **chỉ cần f khả tích**, không cần f khả vi! Ta **định nghĩa** đạo hàm của hàm suy rộng T bất kỳ (không cần khả vi cổ điển) bằng cách lật công thức này thành định nghĩa:

```latex
\langle T', \varphi \rangle := -\langle T, \varphi' \rangle \quad \text{(tổng quát hóa cho nhiều biến và cấp cao hơn bằng dấu } (-1)^{|\alpha|})
```

**Hệ quả chấn động nhưng hoàn toàn chặt chẽ:** MỌI hàm suy rộng đều khả vi **vô hạn lần** theo nghĩa suy rộng! Ví dụ: hàm bước nhảy Heaviside H(x) (=0 với x<0, =1 với x≥0) có đạo hàm suy rộng H'(x) = δ(x) (tính trực tiếp: ⟨H',φ⟩ = -⟨H,φ'⟩ = -∫₀^∞φ'(x)dx = -\[φ(x)\]₀^∞ = φ(0) = ⟨δ,φ⟩). Đây chính xác là công thức mà kỹ sư điện tử vẫn dùng một cách "trực giác" khi nói "đạo hàm của bước nhảy là xung Dirac" — giờ nó có nền tảng toán học hoàn toàn nghiêm ngặt.

### 9.4. Đạo hàm yếu (weak derivative) — cầu nối sang Sobolev

Trong thực hành PDE, ta thường chỉ cần một khái niệm **hẹp hơn** hàm suy rộng tổng quát: nói f có **đạo hàm yếu** g (ký hiệu vẫn viết ∂f(x)/∂x = g(x) theo nghĩa yếu) nếu đạo hàm suy rộng của f **chính là hàm suy rộng sinh bởi một hàm khả tích địa phương g** — tức là:

```latex
\int_\Omega f(x)\,\frac{\partial \varphi(x)}{\partial x}\, dx = -\int_\Omega g(x)\,\varphi(x)\, dx \qquad \forall \varphi \in C_c^\infty(\Omega)
```

**Vì sao quan trọng:** hàm số như |x| không khả vi cổ điển tại 0, nhưng CÓ đạo hàm yếu — chính là hàm dấu sign(x) (kiểm tra: ∫|x|φ'(x)dx tích phân từng phần từng nửa trục, ra -∫sign(x)φ(x)dx — đúng công thức). Nhưng hàm bước nhảy H(x) ở Phần 9.3 **không có** đạo hàm yếu (vì đạo hàm suy rộng của nó là δ, mà δ không sinh từ hàm khả tích địa phương nào — đã chứng minh ở 9.2) — đây là ranh giới chính xác giữa "hàm suy rộng tổng quát" và "hàm có đạo hàm yếu", và ranh giới này **chính xác là** ranh giới định nghĩa không gian Sobolev (Phần 10).

### 9.5. Nghiệm cơ bản, nghĩa chặt chẽ của phương trình chứa δ

Giờ ta có thể phát biểu lại chặt chẽ điều đã dùng "trực giác" ở Phần 5, 6: Φ(x,t) (nhân nhiệt) là **nghiệm cơ bản** của ∂/∂t - Δ theo nghĩa hàm suy rộng:

```latex
\frac{\partial \Phi(x,t)}{\partial t} - \Delta \Phi(x,t) = \delta(x)\,\delta(t) \quad \text{(theo nghĩa hàm suy rộng trên } \mathbb{R}^n \times \mathbb{R})
```

tức là Φ "giải PT nhiệt với nguồn tức thời, điểm, tại gốc" theo một nghĩa **hoàn toàn chính xác và kiểm chứng được** (lấy ⟨·,φ⟩ hai vế và tính toán trực tiếp), không còn là phát biểu "nghe có lý về mặt vật lý nhưng mơ hồ về mặt toán học" nữa.

### 9.6. Hội tụ trong không gian hàm suy rộng, và bẫy cần tránh

Một dãy hàm suy rộng Tₙ → T nếu ⟨Tₙ,φ⟩ → ⟨T,φ⟩ với mọi φ (hội tụ yếu\*, không phải hội tụ từng điểm hay hội tụ đều!). Ví dụ kinh điển: dãy hàm "xung vuông cao dần, hẹp dần" fₙ(x) = n trên \[0,1/n\], =0 nơi khác, hội tụ (theo nghĩa hàm suy rộng) về δ, mặc dù fₙ(0) → ∞ (không hội tụ điểm) và không có hàm giới hạn cổ điển nào. **Bẫy cần tránh tuyệt đối:** không bao giờ được "nhân hai hàm suy rộng tùy tiện" (ví dụ δ(x)·δ(x), hoặc δ(x)·H(x) tại chính điểm kỳ dị) — phép nhân hàm suy rộng nói chung **không được định nghĩa** (trừ trường hợp đặc biệt một trong hai nhân tử là hàm trơn C^∞); đây là nguồn gốc của nhiều "nghịch lý" giả tạo khi người học áp dụng đại số hàm số thông thường một cách thiếu cẩn trọng lên hàm suy rộng. Lý thuyết xử lý nghiêm ngặt việc nhân hàm suy rộng (ví dụ trong lý thuyết tái chuẩn hóa của Vật Lý lượng tử trường) là một nhánh sâu và khó riêng (đại số Colombeau, microlocal analysis — vượt phạm vi tài liệu này, chỉ nêu để bạn biết nó tồn tại và không overclaim rằng mọi phép nhân đều ổn).

## 10. Không gian Sobolev

### 10.1. Định nghĩa — "đóng kín" không gian hàm dưới phép lấy đạo hàm

Không gian Sobolev Wᵏ'ᵖ(Ω) gồm các hàm u ∈ Lᵖ(Ω) sao cho **mọi** đạo hàm yếu (Phần 9.4) đến cấp k của u cũng thuộc Lᵖ(Ω):

```latex
W^{k,p}(\Omega) := \left\{ u \in L^p(\Omega) : \frac{\partial^\alpha u(x)}{\partial x^\alpha} \in L^p(\Omega) \text{ theo nghĩa yếu, với mọi đa chỉ số } |\alpha|\le k \right\}
```

với chuẩn ‖u‖*{W^{k,p}} := (Σ*{|α|≤k} ∫\_Ω |∂^α u(x)/∂x^α|^p dx)^{1/p}. Trường hợp p=2 đặc biệt quan trọng, ký hiệu riêng Hᵏ(Ω) := Wᵏ'²(Ω) — vì khi đó Hᵏ là một **không gian Hilbert** (có tích vô hướng, không chỉ chuẩn), cho phép dùng toàn bộ công cụ hình học Euclid (chiếu trực giao, Riesz representation) — đây là lý do Hᵏ xuất hiện khắp nơi trong lý thuyết elliptic (Phần 11).

**Bản chất, không học vẹt:** Wᵏ'ᵖ là "phiên bản hoàn chỉnh hóa" (completion) của không gian hàm trơn Cᵏ dưới chuẩn này — tương tự cách ℝ là hoàn chỉnh hóa của ℚ dưới chuẩn giá trị tuyệt đối (lấp đầy các "lỗ hổng" bằng giới hạn của dãy Cauchy). Lý do cần hoàn chỉnh hóa: không gian Cᵏ với chuẩn Sobolev **không đầy đủ** (có dãy Cauchy hội tụ ra ngoài Cᵏ, ví dụ hội tụ về hàm có góc nhọn) — mà các định lý tồn tại nghiệm (Lax-Milgram, Phần 11) cần tính đầy đủ (completeness) để áp dụng được các định lý giải tích hàm cơ bản.

### 10.2. Định lý nhúng Sobolev (Sobolev Embedding) — đánh đổi giữa "đạo hàm" và "độ trơn cổ điển"

Đây là một trong những định lý sâu sắc và hữu dụng nhất của giải tích hiện đại. Phát biểu đơn giản hóa (trường hợp Ω ⊂ ℝⁿ đủ "tốt", ví dụ Lipschitz): nếu u ∈ Wᵏ'ᵖ(Ω) và **k đủ lớn so với n/p**, cụ thể k - n/p > m (m nguyên không âm), thì u (sau khi sửa trên một tập đo 0) **chính là một hàm Cᵐ cổ điển**:

```latex
k - \frac{n}{p} > m \quad\Longrightarrow\quad W^{k,p}(\Omega) \hookrightarrow C^{m}(\overline{\Omega})
```

**Bản chất:** "số đạo hàm yếu bị chặn trong Lᵖ" (một điều kiện tích phân, rất yếu, cho phép hàm gồ ghề cục bộ) có thể **đánh đổi** lấy "độ trơn cổ điển theo từng điểm" (một điều kiện mạnh hơn nhiều), MIỄN LÀ số chiều không gian n đủ nhỏ so với số đạo hàm yếu k đang kiểm soát. Trực giác định tính: càng nhiều chiều không gian, một hàm càng "dễ" có kỳ dị cục bộ (một điểm kỳ dị trong ℝ³ "chiếm ít thể tích" hơn một đường kỳ dị, nên dễ "trốn" khỏi các chuẩn tích phân hơn) — nên cần kiểm soát nhiều đạo hàm hơn (k lớn hơn) để bù lại.

**Ví dụ cụ thể để thấy rõ con số:** trong ℝ³ (n=3), H¹ = W^{1,2} chỉ cho k-n/p = 1 - 3/2 = -1/2 < 0 — **không** đủ để nhúng vào C⁰ (hàm H¹ trong 3D có thể không liên tục! một bẫy rất phổ biến khiến người mới nhầm "nghiệm yếu H¹" với "nghiệm liên tục"). Cần ít nhất H² (k=2: 2-3/2=1/2>0, nhúng vào C⁰, thực ra vào không gian Hölder C^{0,1/2}) để đảm bảo nghiệm yếu cũng liên tục cổ điển trong 3D.

### 10.3. Định lý Rellich–Kondrachov — nhúng compact

Phiên bản mạnh hơn: nếu Ω bị chặn và k - n/p > 0 không đủ lớn để nhúng vào Cᵐ nhưng vẫn dương một phần, ta có nhúng vào Lᵠ với q nào đó LỚN HƠN p (nhúng Sobolev-Gagliardo-Nirenberg), và quan trọng hơn — trên miền bị chặn, phép nhúng Wᵏ'ᵖ ↪ Lᵠ (q < số mũ tới hạn) là **compact**: mọi dãy bị chặn trong Wᵏ'ᵖ có một dãy con hội tụ trong Lᵠ. **Vì sao cực kỳ quan trọng:** đây chính là công cụ kỹ thuật đứng sau hầu hết các chứng minh tồn tại nghiệm bằng **phương pháp biến phân trực tiếp (direct method)** trong phép tính biến phân (Phần 11) — cần tính compact để trích một dãy con hội tụ từ dãy cực tiểu hóa.

### 10.4. Vết (Trace) — cho ý nghĩa "giá trị trên biên" của hàm Sobolev

**Vấn đề:** một hàm u ∈ Wᵏ'ᵖ(Ω) chỉ được xác định "hầu khắp nơi" (vì là lớp tương đương trong Lᵖ) — biên ∂Ω là một tập có **độ đo Lebesgue bằng 0** trong ℝⁿ, nên nói "giá trị của u trên biên" **không có nghĩa trực tiếp** từ định nghĩa Lᵖ thuần túy! Nhưng điều kiện biên (Phần 2.5) là thứ sinh tử của PDE — vậy làm sao hợp thức hóa?

**Giải pháp — toán tử vết:** với Ω đủ tốt (Lipschitz), tồn tại một **toán tử tuyến tính liên tục duy nhất** (toán tử vết, trace operator) T: W^{1,p}(Ω) → L^p(∂Ω) sao cho T(u) = u|\_{∂Ω} với mọi u **trơn** (nơi giá trị biên có nghĩa cổ điển hiển nhiên), và T được **mở rộng bằng tính liên tục** (dùng tính trù mật của hàm trơn trong W^{1,p}) cho toàn bộ không gian Sobolev. Đây chính là cách toán học chặt chẽ cho ý nghĩa "u = h trên ∂Ω" (điều kiện Dirichlet) khi u chỉ là một hàm Sobolev, không nhất thiết liên tục.

### 10.5. Các không gian con quan trọng: H₀¹ và ý nghĩa điều kiện biên thuần nhất

Định nghĩa H₀¹(Ω) := bao đóng của C\_c^∞(Ω) (hàm trơn, giá compact BÊN TRONG Ω, tự động triệt tiêu gần biên) trong chuẩn H¹. **Ý nghĩa:** u ∈ H₀¹(Ω) chính xác tương đương với "u ∈ H¹(Ω) và vết của u trên ∂Ω bằng 0" (định lý, không hiển nhiên — cần chứng minh hai chiều). Đây là không gian **tự nhiên** để hợp thức hóa bài toán Dirichlet thuần nhất (u=0 trên biên) bằng phương pháp biến phân — thay vì phải "áp" điều kiện biên như một ràng buộc riêng, điều kiện biên **được mã hóa ngay trong định nghĩa không gian hàm** mà ta tìm nghiệm — một trong những ý tưởng tinh tế và mạnh mẽ nhất khi chuyển từ PDE cổ điển sang PDE biến phân hiện đại.

## 11. Bài toán biến phân cho PDE Elliptic

### 11.1. Từ dạng cổ điển sang dạng yếu — phép biến đổi then chốt

Xét lại bài toán Dirichlet: -Δu(x) = f(x) trong Ω, u(x)=0 trên ∂Ω. Giả sử u là nghiệm **cổ điển** (khả vi cấp 2). Nhân hai vế với một hàm thử φ ∈ C\_c^∞(Ω) bất kỳ rồi tích phân trên Ω, sau đó tích phân từng phần (công thức Green, số hạng biên triệt tiêu vì φ có giá compact):

```latex
\int_\Omega \nabla u(x)\cdot \nabla \varphi(x)\, dx = \int_\Omega f(x)\,\varphi(x)\, dx \qquad \forall \varphi \in C_c^\infty(\Omega)
```

**Quan sát sinh tử:** vế trái giờ chỉ đòi hỏi u có đạo hàm cấp **1** (không phải cấp 2!) khả tích bình phương — ta đã "chuyển" một đạo hàm từ u sang φ nhờ tích phân từng phần. Bằng mật độ (C\_c^∞ trù mật trong H₀¹), đẳng thức trên mở rộng cho MỌI φ ∈ H₀¹(Ω), và ta **định nghĩa**: u ∈ H₀¹(Ω) là **nghiệm yếu** của bài toán Dirichlet nếu đẳng thức trên đúng với mọi φ ∈ H₀¹(Ω).

**Bản chất, không học vẹt:** nghiệm yếu không phải một "nghiệm giả", mà là sự nới lỏng **chính xác và cần thiết** của khái niệm nghiệm — nó đòi hỏi ít điều kiện trơn hơn (chỉ cần H¹ thay vì C²), nhưng vẫn mã hóa đầy đủ nội dung vật lý của PT gốc (định lý sau sẽ cho thấy: nếu nghiệm yếu đủ trơn, nó tự động là nghiệm cổ điển — Phần 12). Việc giảm số đạo hàm cần thiết là chìa khóa để các công cụ giải tích hàm (không gian Hilbert, định lý compact) phát huy tác dụng.

### 11.2. Định lý Lax–Milgram — công cụ tồn tại-duy nhất tổng quát nhất

Đặt dạng song tuyến tính B\[u,φ\] := ∫\_Ω ∇u(x)·∇φ(x) dx và phiếm hàm tuyến tính ⟨f,φ⟩ := ∫\_Ω f(x)φ(x) dx trên không gian Hilbert H := H₀¹(Ω). Bài toán trở thành: tìm u ∈ H sao cho B\[u,φ\] = ⟨f,φ⟩ với mọi φ ∈ H.

**Định lý Lax–Milgram:** Nếu B\[·,·\] là dạng song tuyến tính trên không gian Hilbert H thỏa (i) **bị chặn**: |B\[u,v\]| ≤ C‖u‖‖v‖, và (ii) **cưỡng bức (coercive)**: B\[u,u\] ≥ γ‖u‖² với γ>0 nào đó (độc lập u), thì với mọi phiếm hàm tuyến tính liên tục ⟨f,·⟩ trên H, tồn tại **duy nhất** u ∈ H thỏa B\[u,φ\]=⟨f,φ⟩ với mọi φ ∈ H, và ‖u‖ ≤ (1/γ)‖f‖.

**Ý tưởng chứng minh (không chứng minh đầy đủ kỹ thuật, xem Evans Ch.6 hoặc Brezis Ch.5):** (1) Tính bị chặn biến B thành một toán tử tuyến tính bị chặn A: H→H qua định lý biểu diễn Riesz (⟨Au,v⟩\_H = B\[u,v\]); (2) tính cưỡng bức cho A **bị chặn dưới** (‖Au‖≥γ‖u‖) ⟹ A đơn ánh và có ảnh đóng; (3) chứng minh ảnh của A là **toàn bộ H** bằng lý luận ảnh trực giao bù — nếu ảnh không toàn bộ, tồn tại w≠0 trực giao với toàn bộ ảnh, nhưng B\[w,w\]=⟨Aw,w⟩... dẫn đến mâu thuẫn với cưỡng bức. Với B đối xứng, phần chứng minh còn tương đương với cực tiểu hóa phiếm hàm năng lượng ½B\[u,u\]-⟨f,u⟩ (chính là nguyên lý Dirichlet, Phần 6.5, nhưng giờ nghiêm ngặt hóa hoàn toàn).

**Vì sao đây là công cụ "vạn năng":** Lax–Milgram áp dụng cho MỌI dạng song tuyến tính bị chặn và cưỡng bức — không cần đối xứng (khác Nguyên lý Dirichlet cổ điển chỉ áp dụng khi B đối xứng, tương ứng toán tử tự liên hợp). Điều này mở rộng phạm vi áp dụng sang các PT elliptic tổng quát hơn nhiều: -div(A(x)∇u(x)) + b(x)·∇u(x) + c(x)u(x) = f(x) với A(x) ma trận hệ số (không nhất thiết đối xứng), miễn A thỏa điều kiện **elliptic đều** (uniform ellipticity: ξᵀA(x)ξ ≥ θ|ξ|² với θ>0, mọi x,ξ).

### 11.3. Phương pháp Galerkin — xấp xỉ hữu hạn chiều, cầu nối sang số

**Ý tưởng:** chọn một dãy không gian con hữu hạn chiều H\_m ⊂ H (m=1,2,...) với ∪H\_m trù mật trong H (ví dụ H\_m = span{φ₁,...,φₘ} với {φₖ} là cơ sở trực giao của H — chính là các hàm riêng Sturm-Liouville của Phần 7 khi H=H₀¹ trên đoạn!). Tìm uₘ ∈ H\_m thỏa B\[uₘ,φ\] = ⟨f,φ⟩ với mọi φ ∈ H\_m — đây giờ chỉ là một **hệ phương trình đại số tuyến tính m×m** hữu hạn chiều (viết uₘ = Σcₖφₖ, phương trình trở thành hệ tuyến tính cho các hệ số cₖ), luôn giải được (nếu B cưỡng bức, ma trận hệ số khả nghịch). Sau đó chứng minh uₘ **hội tụ** (dùng ước lượng năng lượng từ tính cưỡng bức để chặn ‖uₘ‖ đều theo m, rồi trích dãy con hội tụ yếu nhờ H là Hilbert phản xạ, cuối cùng chỉ ra giới hạn chính là nghiệm yếu) về nghiệm của bài toán gốc khi m→∞.

**Ý nghĩa kép:** (1) đây là một cách chứng minh tồn tại nghiệm **khác** với Lax-Milgram, áp dụng được cho cả một số bài toán phi tuyến mà Lax-Milgram không với tới (sau khi bổ sung ước lượng compact phù hợp); (2) đây **chính là nền tảng lý thuyết** của phương pháp phần tử hữu hạn (Finite Element Method) dùng trong tính toán số (Phần 14) — H\_m chính là không gian hàm cơ sở (thường là đa thức từng mảnh) trên lưới rời rạc hóa miền Ω.

### 11.4. Phổ của toán tử elliptic — tổng quát hóa Sturm-Liouville lên nhiều chiều

Với A(x), b, c cố định, toán tử Lu := -div(A∇u) + b·∇u + cu (dạng yếu qua B\[u,φ\]) là tự liên hợp nếu b=0 và A đối xứng. Lý thuyết phổ (spectral theory) cho toán tử compact tự liên hợp (ở đây nghịch đảo của L, được compact hóa nhờ định lý Rellich-Kondrachov Phần 10.3) cho: tồn tại một dãy **trị riêng thực** 0<λ₁≤λ₂≤... →∞ và **hệ hàm riêng trực giao đầy đủ** {wₖ} trong L²(Ω) thỏa Lwₖ=λₖwₖ (theo nghĩa yếu) — đây **chính xác** là sự tổng quát hóa của Phần 7.2 (ở đó L=-d²/dx² trên đoạn, {wₖ}={sin(kπx/L)}) lên miền Ω ⊂ ℝⁿ tổng quát bất kỳ, dù không còn công thức tường minh cho λₖ, wₖ nữa — chỉ còn sự tồn tại trừu tượng được đảm bảo bởi giải tích hàm.

## 12. Lý thuyết chính quy Elliptic & Nửa nhóm toán tử

### 12.1. Vấn đề chính quy — nghiệm yếu có "thực sự tốt" không?

Phần 11 cho tồn tại-duy nhất nghiệm yếu u ∈ H₀¹(Ω) — nhưng H¹ chỉ đảm bảo "một đạo hàm khả tích bình phương", rất yếu. Câu hỏi **chính quy (regularity)**: nếu dữ liệu f "tốt hơn" (ví dụ f ∈ L², hoặc f ∈ Cᵏ) và biên ∂Ω "tốt hơn" (trơn), thì nghiệm yếu u có **tự động tốt hơn** (thuộc H², hay thậm chí C^∞) hay không? Đây không phải câu hỏi thừa — câu trả lời quyết định liệu nghiệm yếu có "thực sự giải PT theo nghĩa cổ điển" hay không.

### 12.2. Định lý chính quy nội tại (Interior Regularity) — phương pháp thương sai phân

**Định lý (Evans, Ch.6):** nếu u ∈ H¹(Ω) là nghiệm yếu của -Δu=f trong Ω, và f ∈ L²(Ω), thì u ∈ H²\_{loc}(Ω) (tức H² trên mọi tập con compact bên trong Ω), với ước lượng:

```latex
\|u\|_{H^2(\Omega')} \le C\left(\|f\|_{L^2(\Omega)} + \|u\|_{L^2(\Omega)}\right) \qquad \text{với } \Omega' \Subset \Omega
```

**Ý tưởng chứng minh (không chứng minh chi tiết kỹ thuật ε, xem Evans Ch.6.3):** dùng **thương sai phân (difference quotient)** D^h\_k u(x) := \[u(x+he\_k)-u(x)\]/h thay cho đạo hàm riêng ∂u/∂xₖ (vì u chỉ ∈ H¹, chưa chắc khả vi cấp 2 để thao tác trực tiếp). Thay φ = -D^{-h}*k(D^h\_k u) (một hàm thử "nhân tạo" xây từ chính u) vào dạng yếu, biến đổi đại số khéo léo cho một ước lượng chặn ‖D^h\_k ∇u‖*{L²} đều theo h (độc lập h) — rồi cho h→0, giới hạn của thương sai phân (nếu bị chặn đều) chính là đạo hàm yếu cấp 2 tồn tại. Đây là kỹ thuật "lách qua" việc chưa biết u khả vi cấp 2 để **chứng minh** nó khả vi cấp 2, một mánh khóe rất đặc trưng và đẹp của giải tích hiện đại.

**Mở rộng tuần hoàn (bootstrap):** nếu f ∈ Hᵏ(Ω) và ∂Ω đủ trơn (C^{k+2}), lặp lại lý luận trên cho u ∈ H^{k+2}\_{loc}(Ω) — và nếu f ∈ C^∞, áp định lý nhúng Sobolev (Phần 10.2) lặp đi lặp lại ("bootstrap": H^{k} → Hᵏ⁺² → Hᵏ⁺⁴ → ... → nhúng vào Cᵐ với m tùy ý lớn) suy ra **u ∈ C^∞(Ω)**. **Đây chính là lời giải đáp cho câu hỏi Phần 11.1**: nghiệm yếu, nếu dữ liệu đủ trơn, tự động là nghiệm cổ điển trơn — khái niệm nghiệm yếu không "làm mất thông tin", nó chỉ là một **công cụ trung gian tiện lợi** để chứng minh tồn tại, sau đó chính quy hóa đưa ta quay lại nghiệm cổ điển khi có thể.

### 12.3. Chính quy biên và giới hạn thực sự — ước lượng Schauder

Chính quy **đến tận biên** (không chỉ nội tại) đòi hỏi thêm giả thiết trơn của ∂Ω (vì biên gồ ghề — ví dụ có góc nhọn — có thể phá vỡ chính quy dù f rất trơn: nghiệm của bài toán Dirichlet trên hình vuông có **kỳ dị tại góc**, dù f ≡ 0!). **Ước lượng Schauder** (dùng không gian Hölder Cᵏ'ᵅ thay vì Sobolev) cho kết quả chính quy cổ điển mạnh hơn, không cần qua đạo hàm yếu, nhưng kỹ thuật chứng minh (dùng hàm "đông lạnh hệ số" freezing coefficients, so sánh địa phương với PT hệ số hằng đã biết nghiệm tường minh) phức tạp hơn — đây là nội dung chuẩn của giáo trình PDE elliptic cấp độ NCS (Gilbarg-Trudinger).

### 12.4. Nửa nhóm toán tử (Semigroup Theory) — thống nhất cách nhìn bài toán tiến hóa

**Ý tưởng cốt lõi:** viết lại PT nhiệt ∂u(x,t)/∂t = Δu(x,t) dưới dạng **trừu tượng** du(t)/dt = Au(t) trong đó bây giờ u(t) := u(·,t) được coi là **một điểm trong không gian hàm** (ví dụ L²(ℝⁿ)) phụ thuộc biến độc lập DUY NHẤT t (!), và A := Δ là một **toán tử tuyến tính** (không nhất thiết bị chặn) tác động trên không gian hàm đó. Đây là một phép "trừu tượng hóa" ngoạn mục: một PDE (vô hạn chiều theo nghĩa nào đó, vì u(·,t) là một hàm) được viết thành **một ODE tuyến tính** du(t)/dt = Au(t), u(0)=g, với u(t) là một hàm số (theo quy ước ODE của bạn!) nhận giá trị trong không gian Banach, không phải trong ℝ.

**Nghiệm hình thức:** nếu A là một số thực (trường hợp ODE 1 chiều cổ điển), nghiệm là u(t) = e^{At}g. Lý thuyết nửa nhóm (Hille-Yosida) mở rộng chính xác ý nghĩa của "e^{At}" khi A là toán tử tuyến tính (có thể không bị chặn) trên không gian Banach: ta định nghĩa một họ toán tử S(t) := e^{tA} (t≥0), gọi là **nửa nhóm liên tục mạnh (C₀-semigroup)**, thỏa S(0)=Id, S(t+s)=S(t)S(s) (tính chất nhóm — "tiến hóa từ 0 đến t+s = tiến hóa từ 0 đến t rồi tiếp tục đến s", đúng trực giác vật lý của tính nhân quả và tính dừng của hệ), và S(t)g → g khi t→0⁺ (liên tục mạnh).

**Định lý Hille-Yosida:** cho biết chính xác những toán tử A nào sinh ra được một C₀-semigroup (điều kiện trên giải thức (resolvent) của A) — với A=Δ trên L²(ℝⁿ) (miền xác định là H²(ℝⁿ)), điều kiện này thỏa mãn, và S(t) = e^{tΔ} **chính là** phép tích chập với nhân nhiệt Φ(·,t) (Phần 5.1) — ta vừa thấy công thức "cổ điển" Φ\*g và khung "trừu tượng" e^{tΔ}g là **cùng một đối tượng**, chỉ khác góc nhìn.

**Vì sao khung nhìn này mạnh:** nó thống nhất PT nhiệt, PT sóng (viết lại thành hệ bậc 1 với "vận tốc" là biến phụ thêm), PT Schrödinger (semigroup unita e^{itΔ}, Phần 8.4) dưới **cùng một lý thuyết trừu tượng**, và quan trọng hơn — nó mở đường trực tiếp sang **PDE phi tuyến tiến hóa** (semilinear): viết du(t)/dt = Au(t) + F(u(t)) (F phi tuyến, "nhiễu loạn nhỏ"), biến đổi thành phương trình tích phân (công thức Duhamel) u(t) = S(t)g + ∫₀ᵗ S(t-s)F(u(s))ds, rồi áp dụng định lý điểm bất động Banach (Banach fixed point) trên một không gian hàm phù hợp để chứng minh tồn tại nghiệm **địa phương theo thời gian** — đây chính là kỹ thuật chuẩn mực để chứng minh tồn tại nghiệm cho PT Navier-Stokes, Schrödinger phi tuyến (NLS), KdV, và hầu hết PDE tiến hóa phi tuyến ở trình độ nghiên cứu hiện đại.

## 13. Cauchy–Kovalevskaya, Well-posedness, và nhập môn PDE phi tuyến

### 13.1. Định lý Cauchy–Kovalevskaya — và vì sao nó "gây hiểu lầm" nếu dùng sai chỗ

**Phát biểu (đơn giản hóa):** nếu tất cả hệ số của PDE và dữ liệu Cauchy (điều kiện đầu trên một siêu mặt không đặc trưng) đều là hàm **giải tích thực (real-analytic)** — tức khai triển Taylor hội tụ địa phương — thì bài toán Cauchy có nghiệm giải tích **duy nhất**, địa phương quanh mọi điểm của siêu mặt dữ liệu, với hầu như BẤT KỲ PDE nào (kể cả phi tuyến hoàn toàn), miễn siêu mặt không đặc trưng theo nghĩa kỹ thuật.

**Vì sao đây là kết quả "gây hiểu lầm" nếu không cẩn thận (bài học không-overclaim quan trọng nhất của toàn bộ Phần 13):** định lý này nghe như "giải quyết mọi PDE", nhưng nó **không nói gì về tính ổn định (continuous dependence, điều kiện (iii) của Hadamard, Phần 2.6)**! Ví dụ kinh điển của **Hadamard** chính ông đưa ra để cảnh báo: bài toán Cauchy cho PT Laplace (elliptic!) ∂²u/∂x²+∂²u/∂y²=0 với dữ liệu Cauchy trên đường y=0: u(x,0)=0, ∂u(x,0)/∂y = (1/n)sin(nx) — nghiệm giải tích tồn tại tường minh u(x,y)=(1/n²)sin(nx)sinh(ny), nhưng khi n→∞, dữ liệu đầu vào → 0 ĐỀU, trong khi nghiệm u(x,y) tại y≠0 cố định **bùng nổ không giới hạn** (vì sinh(ny) tăng exponential theo n). **Kết luận:** bài toán Cauchy cho PT elliptic (và PT nhiệt nếu đặt ngược thời gian — Phần 5.4) **đặt sai (ill-posed)** dù Cauchy-Kovalevskaya đảm bảo tồn tại-duy nhất nghiệm giải tích! Đây là lý do: PT elliptic KHÔNG BAO GIỜ được giải với điều kiện Cauchy (hai điều kiện trên một siêu mặt) — luôn phải là bài toán biên (một điều kiện trên toàn biên kín). Loại bài toán phù hợp với loại PDE (Phần 4.1: elliptic↔biên, parabolic↔đầu+biên một phía, hyperbolic↔Cauchy) không phải quy ước tùy tiện — nó chính xác là ranh giới giữa đặt đúng và đặt sai.

### 13.2. Luật bảo toàn (Conservation Laws) — tổng quát hóa Burgers

Dạng tổng quát: ∂u(x,t)/∂t + ∂F(u(x,t))/∂x = 0, với F gọi là **hàm thông lượng (flux function)** — PT Burgers (Phần 3.4) là trường hợp riêng F(u)=u²/2. **Ý nghĩa vật lý:** tích phân ∫ab u(x,t)dx ("tổng lượng chất" trong đoạn \[a,b\]) chỉ thay đổi do thông lượng ra/vào tại hai đầu mút — chính là định luật bảo toàn khối lượng/số hạt/động lượng dạng vi phân, viết lại từ dạng tích phân d/dt∫u dx = F(u(a,t))-F(u(b,t)).

### 13.3. Nghiệm yếu và điều kiện Rankine–Hugoniot

Sau thời điểm hình thành sốc (Phần 3.4), ta định nghĩa **nghiệm yếu** (tương tự tinh thần Phần 9/11: nhân hàm thử, tích phân từng phần để chuyển đạo hàm sang hàm thử, cho phép u chỉ cần khả tích địa phương, có bước nhảy): u là nghiệm yếu nếu ∫∫\[u·∂φ/∂t + F(u)·∂φ/∂x\]dx dt = 0 với mọi hàm thử φ. Nếu u có một bước nhảy (sốc) dọc một đường cong x=s(t) trong mặt phẳng (x,t), điều kiện nghiệm yếu tương đương với **điều kiện Rankine–Hugoniot**:

```latex
\frac{ds(t)}{dt} = \frac{F(u_R) - F(u_L)}{u_R - u_L}
```

trong đó u\_L, u\_R là giá trị giới hạn bên trái/phải của sốc — tốc độ lan truyền sốc là "độ dốc trung bình" của thông lượng, một công thức có thể suy ra trực tiếp từ bảo toàn khối lượng qua mặt sốc di chuyển (tương tự định luật bảo toàn động lượng khi hai vật va chạm).

### 13.4. Nghiệm không duy nhất và điều kiện entropy — bài học sâu sắc nhất của PDE phi tuyến

**Vấn đề nghiêm trọng:** nghiệm yếu (thỏa Rankine-Hugoniot) **không duy nhất**! Ví dụ: bài toán Riemann (dữ liệu đầu là bước nhảy đơn: u(x,0)=u\_L với x<0, u\_R với x>0) với u\_L < u\_R (Burgers) có VÔ SỐ nghiệm yếu thỏa Rankine-Hugoniot — bao gồm cả một "sốc giả" lan truyền ngược chiều vật lý thực (không ai quan sát thấy trong tự nhiên) VÀ nghiệm "quạt giãn nở" (rarefaction fan) đúng vật lý. Cần thêm một **điều kiện chọn lọc vật lý** để loại nghiệm giả — gọi là **điều kiện entropy** (lấy cảm hứng trực tiếp từ nhiệt động lực học: entropy vật lý chỉ TĂNG qua sốc không thuận nghịch, không bao giờ giảm). Có nhiều cách phát biểu tương đương (điều kiện Lax: tốc độ đặc trưng bên trái sốc phải lớn hơn tốc độ sốc, lớn hơn tốc độ đặc trưng bên phải — tức đường đặc trưng "chảy vào" sốc từ cả hai phía, không chảy ra; hoặc dùng bất đẳng thức entropy tích phân với một cặp hàm entropy-thông lượng (η,ψ) lồi). **Định lý Kružkov** (1970): với F thỏa điều kiện kỹ thuật phù hợp, tồn tại **duy nhất** nghiệm entropy cho bài toán Cauchy luật bảo toàn vô hướng — khôi phục lại tính well-posedness đã mất khi chuyển sang nghiệm yếu.

### 13.5. Phương trình Hamilton–Jacobi và nghiệm nhớt (Viscosity Solutions)

PT Hamilton-Jacobi ∂u(x,t)/∂t + H(x,∇u(x,t)) = 0 (xuất hiện tự nhiên từ Phần 3.5) đối mặt vấn đề tương tự: nghiệm cổ điển thường chỉ tồn tại địa phương (đường đặc trưng cắt nhau tạo "góc nhọn" (kink) trong u, không phải bước nhảy trong u như luật bảo toàn, mà là bước nhảy trong ∇u). Khái niệm **nghiệm nhớt** (viscosity solution, Crandall-Lions, 1983) định nghĩa nghiệm yếu phù hợp bằng cách kiểm tra bất đẳng thức vi phân tại các điểm tiếp xúc với hàm thử trơn từ trên/dưới (thay vì tích phân từng phần như nghiệm yếu phân bố) — tên gọi "nhớt" xuất phát từ việc đây chính là giới hạn ε→0 của nghiệm (trơn, duy nhất) của PT nhiễu loạn thêm số hạng nhớt εΔu(x,t) (chính là PT nhiệt với hệ số nhỏ cộng vào — lại một lần nữa PT nhiệt đóng vai trò "làm trơn/chọn lọc" nghiệm vật lý đúng, y hệt vai trò của nó ở điều kiện entropy). Đây là một trong những lý thuyết đẹp và sâu nhất của PDE phi tuyến hiện đại, và là chủ đề trung tâm của lý thuyết điều khiển tối ưu, trò chơi vi phân, và một phần của kinh tế học toán (định giá quyền chọn kiểu Mỹ).

### 13.6. Tóm tắt triết lý — "không overclaim" cho toàn bộ Phần 13

Lý thuyết PDE phi tuyến **không có một lý thuyết thống nhất** như PDE tuyến tính (Phần 1–12). Mỗi lớp PDE phi tuyến quan trọng (Navier-Stokes, Einstein, Yang-Mills, Ricci flow, Monge-Ampère, Hamilton-Jacobi, luật bảo toàn...) có bộ công cụ kỹ thuật **riêng biệt**, nhiều bài toán vẫn **mở** (ví dụ: tồn tại-duy nhất nghiệm trơn toàn cục cho Navier-Stokes 3D là một trong bảy Bài toán Thiên niên kỷ Clay, chưa có lời giải). Tài liệu này chỉ giới thiệu được cánh cửa vào — để thực sự làm việc ở trình độ nghiên cứu với một lớp PDE phi tuyến cụ thể, bạn cần một khóa học/sách chuyên biệt cho đúng lớp đó (xem Phần 14.2).

## 14. Phương pháp số tổng quan & Lộ trình tự học tiếp

### 14.1. Phương pháp số — tổng quan để bạn "biết nó tồn tại và vì sao cần"

**Sai phân hữu hạn (Finite Difference):** thay đạo hàm riêng bằng tỉ sai phân trên lưới rời rạc hóa Ω — ví dụ ∂²u(x,t)/∂x² ≈ \[u(x+h,t)-2u(x,t)+u(x-h,t)\]/h². Đơn giản triển khai, nhưng khó xử lý hình học biên phức tạp, và **tính ổn định số** (sai số không bùng nổ khi lặp bước thời gian) đòi hỏi điều kiện CFL (Courant-Friedrichs-Lewy): bước thời gian Δt phải đủ nhỏ so với bước không gian Δx theo một tỉ lệ cụ thể phụ thuộc loại PDE (với PT sóng: vận tốc số trên lưới c·Δt/Δx ≤ 1 — "thông tin số không được lan truyền nhanh hơn một ô lưới mỗi bước thời gian", một phiên bản rời rạc hóa trực tiếp của khái niệm miền phụ thuộc Phần 4.3!).

**Phần tử hữu hạn (Finite Element Method, FEM):** chính là hiện thực hóa trực tiếp phương pháp Galerkin (Phần 11.3) với H\_m là không gian hàm đa thức từng mảnh (piecewise polynomial) trên một lưới tam giác hóa/tứ giác hóa miền Ω — xử lý hình học biên phức tạp tốt hơn hẳn sai phân hữu hạn, và có nền tảng lý thuyết hội tụ chặt chẽ thừa hưởng trực tiếp từ lý thuyết biến phân Phần 11 (sai số FEM ước lượng được bằng các bất đẳng thức xấp xỉ Sobolev).

**Phổ phương pháp (Spectral Methods):** dùng cơ sở hàm riêng toàn cục (Fourier, Chebyshev) thay vì cơ sở địa phương (đa thức từng mảnh) — hội tụ cực nhanh (exponential) khi nghiệm trơn, chính là hiện thực hóa trực tiếp Phần 7 (phân ly biến số/Fourier) trên máy tính.

**Lưu ý không-overclaim:** mỗi nhánh trên là cả một lĩnh vực con với hàng chục giáo trình riêng (giải tích số PDE); tài liệu này chỉ nêu đủ để bạn thấy **mối liên hệ trực tiếp** giữa lý thuyết giải tích (Phần 1–13) và thực hành tính toán — lý thuyết không phải "học cho biết", nó **chính là** nền tảng chứng minh các phương pháp số hoạt động đúng.

### 14.2. Lộ trình đọc tiếp — theo đúng thứ tự, từ sơ cấp đến NCS

| Giai đoạn | Sách / nguồn | Nội dung chính, vì sao đọc |
| --- | --- | --- |
| Nền tảng (đã có ở đây, cần làm bài tập) | W. Strauss, *Partial Differential Equations: An Introduction* | Văn phong trực giác, nhiều ví dụ vật lý, phù hợp củng cố Phần 2–8 bằng bài tập tay |
| Nền tảng (song song) | H. Brezis, *Functional Analysis, Sobolev Spaces and PDE* | Giải tích hàm + Sobolev chặt chẽ, chuẩn bị trực tiếp cho Phần 9–11 |
| Chuẩn NCS (bắt buộc, kinh điển nhất) | L. C. Evans, *Partial Differential Equations* (2nd ed., GSM 19, AMS) | Bao trùm gần như toàn bộ Phần 1–13 ở mức độ chứng minh đầy đủ nghiêm ngặt — đây là sách bạn nên đọc kỹ lại TỪNG ĐỊNH LÝ đã nêu ở đây, tự chứng minh lại trước khi xem lời giải |
| Chuyên sâu Elliptic (sau Evans) | Gilbarg–Trudinger, *Elliptic Partial Differential Equations of Second Order* | Lý thuyết Schauder, chính quy biên đầy đủ (Phần 12.3), chuẩn bắt buộc cho ai làm elliptic/hình học vi phân |
| Chuyên sâu Hyperbolic phi tuyến | Dafermos, *Hyperbolic Conservation Laws in Continuum Physics* | Mở rộng sâu Phần 13.2–13.4, entropy, tính duy nhất Kružkov đầy đủ |
| Chuyên sâu Hamilton-Jacobi | Bardi–Capuzzo-Dolcetta, *Optimal Control and Viscosity Solutions* | Mở rộng Phần 13.5 nối với điều khiển tối ưu |
| Nửa nhóm & tiến hóa phi tuyến | Pazy, *Semigroups of Linear Operators and Applications to PDEs*; Cazenave–Haraux cho NLS | Mở rộng sâu Phần 12.4 |
| Harmonic/Fourier nâng cao | Stein–Shakarchi, *Fourier Analysis*; Grafakos, *Classical/Modern Fourier Analysis* | Mở rộng Phần 8, chuẩn bị cho giải tích điều hòa/vi mô địa phương (microlocal) ở trình độ sau NCS |
| Giải tích số cho PDE | LeVeque, *Finite Difference Methods for ODEs and PDEs*; Johnson, *Numerical Solution of PDE by FEM* | Mở rộng Phần 14.1 |

**Thứ tự khuyến nghị thực tế:** Strauss (làm hết bài tập) song song Brezis (chương Sobolev) → Evans toàn bộ (tự chứng minh lại mọi định lý trước khi đọc lời giải, đây là bước quyết định "trình" của bạn) → chọn một hướng chuyên sâu (Gilbarg-Trudinger nếu thích elliptic/hình học, Dafermos nếu thích hyperbolic/vật lý chất lỏng, Pazy/Cazenave nếu thích tiến hóa phi tuyến/lượng tử).

### 14.3. Checklist tự kiểm tra quy ước — dùng mỗi khi giải một bài PDE mới

- [ ] Đã viết câu định nghĩa mở đầu: hàm số u = u(...) phụ thuộc biến độc lập nào, miền Ω là gì, điều kiện đầu/biên là gì, loại biên nào (Dirichlet/Neumann/Robin)?
- [ ] Mọi đạo hàm riêng viết đầy đủ kiểu Leibniz ít nhất một lần khi giới thiệu, kèm ký hiệu viết tắt chuẩn ngành để đối chiếu?
- [ ] Đã xác định loại PDE (cấp, tuyến tính/semilinear/quasilinear/phi tuyến hoàn toàn, elliptic/parabolic/hyperbolic) trước khi chọn phương pháp giải?
- [ ] Nếu dùng phân ly biến số: đã kiểm tra PT và biên thực sự tách được theo hệ tọa độ đang dùng?
- [ ] Nếu dùng "nghiệm yếu": đã nói rõ không gian hàm nào (H¹, H₀¹,...) và nghiệm yếu nghĩa là thỏa đẳng thức tích phân nào, với mọi hàm thử nào?
- [ ] Nếu PT phi tuyến có thể hình thành sốc/kỳ dị: đã kiểm tra miền hợp lệ của nghiệm cổ điển (trước khi đặc trưng cắt nhau), và nếu cần nghiệm yếu, đã áp điều kiện chọn lọc (entropy/Rankine-Hugoniot) đúng chưa?
- [ ] Đã tự hỏi cả ba điều kiện Hadamard (tồn tại, duy nhất, phụ thuộc liên tục) — không chỉ tìm ra MỘT công thức nghiệm là xong?

### 14.4. Lời kết — nhắc lại cam kết không-overclaim

Tài liệu này đã cố gắng trình bày đầy đủ và trung thực bản đồ khái niệm của PDE từ sơ cấp đến ngưỡng cửa nghiên cứu. Nhưng xin nhắc lại một lần cuối, rất nghiêm túc: **việc đọc xong 14 phần này KHÔNG tương đương với việc hoàn thành một khóa PDE cấp NCS thực sự** — nó tương đương với việc có một bản đồ chính xác, chi tiết, và đúng hướng trước khi bắt đầu chuyến đi. Chuyến đi thực sự là hàng trăm giờ tự chứng minh định lý, giải bài tập, và vật lộn với các chi tiết kỹ thuật (các bất đẳng thức ε, các lý luận trù mật, các bổ đề compact) mà tài liệu này đã lược giản để giữ được tính mạch lạc và bản chất. Chúc bạn đi hết chuyến đi đó — với nền tảng Vật Lý và sự say mê bản chất mà bạn đã thể hiện, tôi tin bạn hoàn toàn có khả năng.
