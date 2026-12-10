https://en.wikipedia.org/wiki/G%C3%B6del%27s_incompleteness_theorems

# Định lý Bất toàn của Gödel

---

# Cách 1: Giảng bằng trực giác ngôn ngữ tự nhiên

## 0. Câu chuyện mở đầu

Đầu thế kỷ 20, Hilbert đặt ra một chương trình lớn: tìm một hệ tiên đề cho toàn bộ toán học sao cho:

1. **Đầy đủ**: mọi mệnh đề toán học đúng đều chứng minh được;
2. **Nhất quán**: không bao giờ chứng minh được mâu thuẫn;
3. **Quyết định được**: có một thủ tục máy móc để, với mệnh đề bất kỳ, xác định nó có chứng minh được hay không.

Gödel năm 1931 chứng minh rằng **không thể có** một hệ như vậy, miễn là hệ đó đủ mạnh để nói về số tự nhiên. Đây là cú đánh vào chương trình Hilbert.

## 1. Hệ hình thức là gì?

**Hệ hình thức** (hay **hệ tiên đề**) là một “cỗ máy chứng minh” gồm:

- một **ngôn ngữ hình thức**: bảng ký hiệu và quy tắc viết công thức;
- một tập **tiên đề**: những câu được chấp nhận mà không cần chứng minh;
- một tập **quy tắc suy luận**: ví dụ “từ `φ` và `φ→ψ`, suy ra `ψ`”.

**Chứng minh** là một dãy hữu hạn các công thức, mỗi công thức hoặc là tiên đề, hoặc là kết quả áp dụng quy tắc suy luận lên các công thức trước đó. Công thức cuối cùng là **định lý**. Ký hiệu `T ⊢ φ` nghĩa là “`φ` chứng minh được từ `T`”.

Trực giác: chứng minh là một “văn bản” hữu hạn mà một cỗ máy có thể kiểm tra từng bước mà không cần sáng tạo gì.

## 2. Nhất quán là gì?

Một hệ là **nhất quán** (consistent) nếu nó **không** chứng minh được cả `φ` lẫn `¬φ` với bất kỳ `φ` nào. Tương đương: không chứng minh được mâu thuẫn `⊥`.

Trực giác: hệ không “nói dối” — không vừa khẳng định vừa phủ định cùng một điều.

Nếu hệ **không nhất quán**, thì theo logic cổ điển, nó chứng minh được **mọi** công thức (vì từ mâu thuẫn suy ra mọi thứ). Khi đó hệ vô dụng.

## 3. Đầy đủ là gì?

Một hệ là **đầy đủ** (complete — theo nghĩa cú pháp, khác với “đầy đủ” của logic bậc nhất) nếu với **mọi** câu `φ` trong ngôn ngữ, hoặc `T ⊢ φ`, hoặc `T ⊢ ¬φ`.

Trực giác: hệ “có ý kiến” về mọi mệnh đề — không bỏ sót câu nào không quyết định được.

**Cẩn thận**: đây là “đầy đủ cú pháp”. Đừng nhầm với **định lý đầy đủ** của logic bậc nhất (nói rằng `T⊢φ ⇔ T⊨φ`), và cũng đừng nhầm với **đầy đủ ngữ nghĩa** (mọi câu đúng trong mô hình chuẩn đều chứng minh được).

## 4. Quyết định được và khả liệt kê đệ quy

Một tập là **quyết định được** (decidable) nếu có một thủ tục máy móc, hữu hạn, luôn dừng, để trả lời “có/không” cho mỗi phần tử.

Một tập là **khả liệt kê đệ quy** (recursively enumerable, r.e.) nếu có một thủ tục máy móc liệt kê dần các phần tử của nó — có thể chạy mãi nếu phần tử không thuộc tập, nhưng nếu thuộc thì cuối cùng sẽ được liệt kê.

Trực giác: “quyết định được” = có thuật toán trả lời dứt khoát; “r.e.” = có thuật toán “đếm dần”, có thể không bao giờ kết luận “không”.

Một hệ tiên đề là **hợp lý về mặt máy móc** (effectively axiomatized) nếu tập tiên đề là r.e. — tức là có một chương trình máy tính liệt kê được các tiên đề. Đây là điều kiện tối thiểu để “máy móc kiểm tra được chứng minh”.

## 5. Số hóa Gödel

Ý tưởng then chốt: **mã hóa ngôn ngữ vào số tự nhiên**. Mỗi ký hiệu, công thức, chứng minh được gán một số tự nhiên duy nhất (gọi là **số Gödel**). Vì công thức là dãy hữu hạn ký hiệu, ta có thể mã hóa bằng tích các lũy thừa số nguyên tố hoặc bất kỳ mã hóa hiệu quả nào.

Nhờ đó:

- “`φ` là công thức” trở thành một quan hệ số học;
- “`p` là chứng minh của `φ`” trở thành một quan hệ số học;
- “`φ` chứng minh được từ `T`” trở thành “tồn tại `p` sao cho `p` là chứng minh của `φ`” — một mệnh đề số học có dạng `∃p Proof_T(p, ⌜φ⌝)`.

Trực giác: **cú pháp trở thành số học**. Máy Turing và phép chứng minh đều trở thành các quan hệ số mà hệ tiên đề có thể “nói về”.

## 6. Biểu diễn được

Một hàm hoặc quan hệ số học là **biểu diễn được** trong lý thuyết `T` nếu có một công thức của `T` “mô phỏng” chính xác nó: với mọi số cụ thể, `T` chứng minh được công thức đó đúng/sai tương ứng.

Trực giác: hệ `T` đủ mạnh để **tính toán** các hàm cơ bản — cộng, nhân, kiểm tra chứng minh, v.v. Hệ nào biểu diễn được mọi hàm đệ quy (hoặc ít nhất các hàm primitive recursive) thì đủ mạnh cho định lý Gödel.

## 7. Bổ đề đường chéo (tự quy chiếu)

Đây là trái tim kỹ thuật của định lý. **Bổ đề đường chéo** nói: với bất kỳ công thức `ψ(x)` có một biến tự do, tồn tại một câu `G` sao cho:

`T ⊢ G ↔ ψ(⌜G⌝)`.

Trực giác: `G` là câu nói “**tôi có tính chất ψ**”. Câu `G` “tự trỏ vào chính nó” thông qua số Gödel của mình. Đây là phiên bản logic của nghịch lý “câu này sai” — nhưng được kiểm soát để không tạo mâu thuẫn, mà tạo ra **sự bất toàn**.

## 8. Câu Gödel

Áp dụng bổ đề đường chéo cho công thức `ψ(x) = ¬Prov_T(x)`, trong đó `Prov_T(x)` nói “`x` là số Gödel của một câu chứng minh được từ `T`”. Ta được câu `G` sao cho:

`T ⊢ G ↔ ¬Prov_T(⌜G⌝)`.

Đọc trực giác: **`G` nói “tôi không chứng minh được từ `T`”**.

Bây giờ lập luận:

- Nếu `T ⊢ G`: thì `G` đúng (vì `T` nhất quán, mọi thứ chứng minh được đều đúng trong mô hình chuẩn). Nhưng `G` nói nó **không** chứng minh được — mâu thuẫn. Vậy `T ⊬ G`.
- Nếu `T ⊢ ¬G`: thì `T` chứng minh “`G` chứng minh được”. Nhưng ta vừa thấy `T ⊬ G`. Nếu `T` nhất quán và đủ mạnh, `T` không thể chứng minh một điều sai về khả năng chứng minh của chính nó. Vậy `T ⊬ ¬G`.

Kết luận: **`T` không quyết định được `G`**. Hơn nữa, `G` **đúng** trong mô hình chuẩn (vì nó thực sự không chứng minh được), nhưng `T` không chứng minh được nó. Vậy `T` **bất toàn**.

## 9. Định lý bất toàn thứ nhất

**Phát biểu trực giác**: Bất kỳ hệ hình thức nào **nhất quán**, **hiệu quả về mặt máy móc** (tập tiên đề r.e.), và **đủ mạnh để nói về số tự nhiên** (biểu diễn được các hàm đệ quy cơ bản) đều **bất toàn**: tồn tại một câu `G` đúng trong mô hình chuẩn nhưng không chứng minh được, và `¬G` cũng không chứng minh được.

Nói cách khác: **không có hệ tiên đề vừa nhất quán, vừa đầy đủ, vừa máy móc kiểm tra được, cho số học.**

## 10. Định lý bất toàn thứ hai

Gödel đi xa hơn. Ông chỉ ra rằng câu “`T` nhất quán” — ký hiệu `Con(T)` — có thể viết được trong ngôn ngữ số học (nhờ số hóa Gödel). Và:

**Phát biểu trực giác**: Nếu `T` nhất quán, thì `T` **không chứng minh được** `Con(T)`.

Trực giác: một hệ đủ mạnh **không thể tự chứng minh sự trong sạch của chính mình**. Muốn chứng minh `T` nhất quán, ta phải dùng một hệ mạnh hơn `T` — và hệ mạnh hơn đó lại không tự chứng minh được sự nhất quán của chính nó, cứ thế mãi.

Đây là lý do chương trình Hilbert thất bại ở mục tiêu “chứng minh nhất quán của toán học bằng phương tiện sơ cấp”.

## 11. Những hiểu lầm thường gặp

- **“Gödel nói toán học không có chân lý”** — Sai. Ông nói toán học **có chân lý vượt ngoài mọi hệ hình thức cụ thể**. Câu `G` đúng, chỉ là không chứng minh được trong `T`.
- **“Gödel nói con người giỏi hơn máy”** — Không hẳn. Định lý áp dụng cho **mọi** hệ hình thức hiệu quả, kể cả hệ do máy hay người tạo ra.
- **“Có hệ đầy đủ cho số học nếu bỏ nhất quán”** — Đúng, nhưng hệ không nhất quán thì chứng minh mọi thứ, vô dụng.
- **“Chỉ áp dụng cho số học”** — Không. Áp dụng cho mọi lý thuyết đủ mạnh để biểu diễn số học, ví dụ lý thuyết tập hợp ZFC.

---

# Cách 2: Phát biểu chặt chẽ

## 1. Ngôn ngữ số học

Xét ngôn ngữ bậc nhất `L_A` với chữ ký:

\[
\{0, S, +, \cdot, <\}
\]

trong đó `S` là hàm kế tiếp, `+`, `·` là cộng, nhân, `<` là quan hệ thứ tự. Số tự nhiên `n` được viết tắt là `\bar n = S(S(\cdots S(0)\cdots))` (`n` lần `S`), gọi là **số hạng chuẩn**.

## 2. Robinson arithmetic Q và Peano arithmetic PA

**Robinson arithmetic Q** gồm các tiên đề:

1. `∀x (Sx ≠ 0)`
2. `∀x∀y (Sx = Sy → x = y)`
3. `∀x (x ≠ 0 → ∃y (x = Sy))`
4. `∀x (x + 0 = x)`
5. `∀x∀y (x + Sy = S(x+y))`
6. `∀x (x · 0 = 0)`
7. `∀x∀y (x · Sy = x·y + x)`
8. `∀x∀y (x < y ↔ ∃z (z ≠ 0 ∧ x + z = y))`

**Peano arithmetic PA** = Q + **sơ đồ quy nạp**:

\[
[\varphi(0) \wedge \forall x(\varphi(x)\to\varphi(Sx))] \to \forall x\,\varphi(x)
\]

với mọi công thức `φ` của `L_A`.

Q đã đủ mạnh cho Định lý Gödel thứ nhất; PA (và mọi mở rộng r.e. của Q) đủ mạnh cho cả hai định lý.

## 3. Số hóa Gödel

Một **phép số hóa Gödel** là một ánh xạ hiệu quả, đơn ánh:

\[
\ulcorner\cdot\urcorner : \{\text{ký hiệu, công thức, chứng minh}\} \to \mathbb N
\]

sao cho các quan hệ cú pháp trở thành quan hệ đệ quy. Cụ thể, tồn tại các quan hệ đệ quy (thực ra primitive recursive):

- `Form(x)`: `x` là số Gödel của một công thức;
- `Sent(x)`: `x` là số Gödel của một câu;
- `Proof_T(p, x)`: `p` là số Gödel của một chứng minh từ `T` của công thức có số Gödel `x`.

Định nghĩa **vị từ chứng minh được**:

\[
Prov_T(x) := \exists p\, Proof_T(p, x).
\]

Đây là quan hệ **r.e.**, không nhất thiết quyết định được.

## 4. Biểu diễn được

Một quan hệ `R ⊆ ℕ^k` là **biểu diễn được** trong `T` nếu tồn tại công thức `φ_R(x_1,…,x_k)` của `L_A` sao cho với mọi `n_1,…,n_k`:

- nếu `R(n_1,…,n_k)` đúng thì `T ⊢ φ_R(\bar n_1,…,\bar n_k)`;
- nếu `R(n_1,…,n_k)` sai thì `T ⊢ ¬φ_R(\bar n_1,…,\bar n_k)`.

**Định lý biểu diễn**: Mọi hàm/quan hệ đệ quy (thậm chí primitive recursive) đều biểu diễn được trong Q (do đó trong PA và mọi mở rộng nhất quán r.e. của Q).

Đặc biệt, `Proof_T` biểu diễn được bởi công thức `Proof_T(x,y)`, và `Prov_T(x) := ∃p Proof_T(p,x)` **biểu diễn nửa** được (chỉ chiều đúng).

## 5. Bổ đề đường chéo

**Bổ đề (Diagonal Lemma / Fixed-point Lemma).** Cho `T` là lý thuyết r.e. mở rộng Q. Với mọi công thức `ψ(x)` có đúng một biến tự do `x`, tồn tại câu `G` sao cho:

\[
T \vdash G \leftrightarrow \psi(\ulcorner G\urcorner).
\]

**Chứng minh phác**: Định nghĩa hàm đệ quy `d` sao cho `d(⌜θ⌝) = ⌜θ(⌜θ⌝)⌝` (thay `x` bằng số Gödel của chính `θ`). Hàm `d` biểu diễn được bởi công thức `D(x,y)`. Đặt `G := ∃y(D(⌜ψ⌝, y) ∧ ψ(y))`. Kiểm tra trực tiếp cho `T ⊢ G ↔ ψ(⌜G⌝)`. ∎

## 6. Định lý bất toàn thứ nhất (dạng Gödel–Rosser)

**Định lý.** Cho `T` là lý thuyết bậc nhất trong `L_A`, **nhất quán**, **r.e.** (tập tiên đề khả liệt kê đệ quy), và `T ⊇ Q`. Khi đó `T` **bất toàn**: tồn tại câu `G` trong `L_A` sao cho:

\[
T \nvdash G \quad\text{và}\quad T \nvdash \neg G.
\]

**Chứng minh phác (dạng Gödel, cần ω-nhất quán).** Áp dụng bổ đề đường chéo cho `ψ(x) = ¬Prov_T(x)`, được `G` với:

\[
T \vdash G \leftrightarrow \neg Prov_T(\ulcorner G\urcorner).
\]

- Nếu `T ⊢ G`: thì `Prov_T(⌜G⌝)` đúng (có chứng minh thật), nên `T ⊢ Prov_T(⌜G⌝)` (do biểu diễn nửa). Nhưng `T ⊢ G` cho `T ⊢ ¬Prov_T(⌜G⌝)`. Vậy `T` mâu thuẫn — trái giả thiết.
- Nếu `T ⊢ ¬G`: thì `T ⊢ Prov_T(⌜G⌝)`, tức `T` chứng minh “`G` có chứng minh”. Nhưng `T ⊬ G` (vừa chứng minh). Nếu `T` **ω-nhất quán**, `T` không thể chứng minh `∃p Proof_T(p, ⌜G⌝)` khi thực sự không có `p` nào như vậy. Mâu thuẫn.

Vậy `T ⊬ G` và `T ⊬ ¬G`.

**Dạng Rosser** loại bỏ giả thiết ω-nhất quán, chỉ cần nhất quán thường, bằng cách dùng câu Rosser:

\[
R := \forall p\,(Proof_T(p, \ulcorner R\urcorner) \to \exists q < p\, Proof_T(q, \ulcorner \neg R\urcorner)).
\]

Trực giác: “nếu tôi có chứng minh thì `¬R` có chứng minh ngắn hơn tôi”. Câu này dẫn đến bất toàn chỉ với giả thiết nhất quán.

## 7. Định lý bất toàn thứ hai

Định nghĩa câu nhất quán:

\[
Con(T) := \neg Prov_T(\ulcorner 0 = S0 \urcorner)
\]

(tức “không chứng minh được mâu thuẫn `0 = S0`”, tương đương với “không chứng minh được `⊥`” trong các hệ thông thường).

**Định lý (Gödel II).** Cho `T` là lý thuyết r.e. mở rộng Q, **nhất quán**. Khi đó:

\[
T \nvdash Con(T).
\]

**Chứng minh phác.** Hình thức hóa lập luận của Định lý I **bên trong `T`**. Cụ thể, chứng minh được trong `T` rằng:

\[
T \vdash Con(T) \to G
\]

(với `G` là câu Gödel của `T`). Nhưng nếu `T ⊢ Con(T)`, thì `T ⊢ G`, trái Định lý I. Vậy `T ⊬ Con(T)`.

Để hình thức hóa được, cần **các điều kiện khả chứng minh của Hilbert–Bernays–Löb** cho vị từ `Prov_T`:

1. Nếu `T ⊢ φ` thì `T ⊢ Prov_T(⌜φ⌝)`;
2. `T ⊢ Prov_T(⌜φ→ψ⌝) → (Prov_T(⌜φ⌝) → Prov_T(⌜ψ⌝))`;
3. `T ⊢ Prov_T(⌜φ⌝) → Prov_T(⌜Prov_T(⌜φ⌝)⌝)`.

Ba điều kiện này đúng cho `Prov_T` chuẩn khi `T ⊇ Q` và r.e.

## 8. Định lý Löb

**Định lý (Löb).** Với `T` thỏa các điều kiện trên, với mọi câu `φ`:

\[
T \vdash Prov_T(\ulcorner\varphi\urcorner) \to \varphi \quad\Longrightarrow\quad T \vdash \varphi.
\]

Trực giác: nếu `T` chứng minh “nếu `φ` chứng minh được thì `φ` đúng”, thì `T` đã chứng minh `φ` rồi. Định lý II là trường hợp riêng: nếu `T ⊢ Con(T)`, tức `T ⊢ ¬Prov_T(⌜⊥⌝)`, thì `T ⊢ Prov_T(⌜⊥⌝) → ⊥`, nên theo Löb `T ⊢ ⊥` — mâu thuẫn với nhất quán.

## 9. Định lý Tarski về không định nghĩa được chân lý

**Định lý (Tarski).** Không tồn tại công thức `Tr(x)` của `L_A` sao cho với mọi câu `φ`:

\[
\mathbb N \models Tr(\ulcorner\varphi\urcorner) \leftrightarrow \varphi.
\]

Trực giác: không thể định nghĩa “câu `x` là đúng” **bên trong** chính ngôn ngữ số học, vì sẽ dẫn đến nghịch lý nói dối. Đây là họ hàng gần của Định lý Gödel: khái niệm chân lý **vượt ra ngoài** mọi hệ hình thức cụ thể.

## 10. Hệ quả và mở rộng

- **Không có hệ tiên đề đầy đủ, nhất quán, r.e. cho số học.** Do đó không có thủ tục quyết định cho chân lý số học (Church–Turing cũng cho kết quả tương tự từ hướng khác).
- **Tập các câu đúng trong `ℕ`** (gọi là `Th(ℕ)`) là **không r.e.** — không có chương trình liệt kê hết chân lý số học.
- **ZFC** (nếu nhất quán) cũng bất toàn và không chứng minh được `Con(ZFC)`; mở rộng lên ZFC + `Con(ZFC)` lại bất toàn tiếp, tạo **tháp nhất quán** vô hạn.
- **Định lý Gödel không nói** hệ nào “yếu” hay “kém”; nó nói về **giới hạn cấu trúc** của mọi hệ hình thức hiệu quả đủ mạnh.

---

## Tóm tắt một dòng

**Gödel I**: mọi hệ nhất quán, r.e., chứa Q đều bất toàn — có câu đúng nhưng không chứng minh được.
**Gödel II**: hệ đó không tự chứng minh được sự nhất quán của chính mình.
**Công cụ**: số hóa Gödel + bổ đề đường chéo + biểu diễn hàm đệ quy + điều kiện Hilbert–Bernays–Löb.
**Ý nghĩa**: chân lý toán học vượt ngoài mọi hệ hình thức cụ thể; chương trình Hilbert bất khả thi ở dạng mạnh.
