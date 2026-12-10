https://en.wikipedia.org/wiki/Model_theory

---

Dưới đây là một bài nhập môn **Model Theory bậc nhất** (first-order model theory), giảng theo đúng 2 cách bạn yêu cầu. Tôi sẽ dùng “mô hình” theo nghĩa logic, không phải “model” trong machine learning.

---

# Cách 1: Giảng bằng trực giác ngôn ngữ tự nhiên

Hãy tưởng tượng **Model Theory** là môn học nghiên cứu mối quan hệ giữa:

- **cú pháp**: những câu viết bằng một ngôn ngữ hình thức;
- **ngữ nghĩa**: những “thế giới” cụ thể mà trong đó các câu đó đúng hoặc sai.

Nói vui: bạn viết một bản mô tả bằng ngôn ngữ logic, rồi hỏi: “Có những thế giới nào khớp với bản mô tả này? Trong mọi thế giới khớp với nó, câu nào luôn đúng? Hai thế giới khác nhau có thể ‘giống nhau’ theo nghĩa nào?”

## 1. Ngôn ngữ / chữ ký

**Chữ ký** là “bảng ký hiệu” của ngôn ngữ. Nó gồm:

- **hằng**: tên riêng của một đối tượng, ví dụ `0`;
- **hàm**: máy biến một vài đối tượng thành đối tượng khác, ví dụ `+`, `S` (hàm kế tiếp);
- **quan hệ**: câu hỏi về một vài đối tượng, ví dụ `<`, `=`;
- mỗi ký hiệu có **hạng** (arity): nó nhận bao nhiêu đối tượng. Hàm `+` có hạng 2; quan hệ `<` có hạng 2.

Ví dụ chữ ký `σ = {0, S, +, ·, <}` là đủ để nói về số tự nhiên.

## 2. Cấu trúc

**Cấu trúc** là một “thế giới cụ thể” cho chữ ký đó. Nó gồm:

- một **vũ trụ** / miền đối tượng: tập hợp những thứ đang nói tới;
- **diễn giải** mỗi hằng thành một phần tử cụ thể;
- diễn giải mỗi hàm thành một hàm cụ thể trên vũ trụ;
- diễn giải mỗi quan hệ thành một quan hệ cụ thể trên vũ trụ.

Ví dụ cấu trúc `N = (ℕ, 0, S, +, ·, <)` lấy vũ trụ là số tự nhiên, `0` là số 0, `S(n)=n+1`, `+`, `·`, `<` hiểu theo nghĩa thường.

## 3. Thuật ngữ

**Thuật ngữ** là một “cái tên” được xây từ biến, hằng và hàm. Ví dụ `x + 0`, `S(S(0))`. Trực giác: thuật ngữ là biểu thức chỉ ra một đối tượng khi ta đã biết giá trị của các biến.

## 4. Công thức, công thức nguyên tử, câu

**Công thức nguyên tử** là câu khẳng định đơn giản nhất: `t₁ = t₂` hoặc `R(t₁,…,tₙ)`. Ví dụ `x < y`, `x + 0 = x`.

**Công thức** là biểu thức xây từ công thức nguyên tử bằng các phép logic: không, và, hoặc, kéo theo, với mọi, tồn tại. Ví dụ:

`∀x ∃y (x < y)`.

**Biến tự do** là biến chưa được lượng hóa; **biến liên kết** là biến nằm dưới `∀` hoặc `∃`. Một **câu** là công thức không có biến tự do. Câu là thứ có thể nói “đúng” hay “sai” trong một cấu trúc mà không cần gán giá trị cho biến.

## 5. Phép gán và sự thỏa mãn

**Phép gán** là việc gán cho mỗi biến một đối tượng trong vũ trụ. Nhờ phép gán, ta tính được giá trị của thuật ngữ và kiểm tra được công thức.

**Thỏa mãn** nghĩa là: với cấu trúc `M`, phép gán `s`, công thức `φ` đúng trong `M` theo `s`. Ký hiệu `M ⊨ φ[s]`. Ví dụ `N ⊨ (x < x+1)[s]` nếu `s(x)=5`.

## 6. Lý thuyết và mô hình

**Lý thuyết** là một tập hợp các câu, thường đóng vai trò “tiên đề” hoặc “bản mô tả”.

**Mô hình của lý thuyết `T`** là một cấu trúc làm cho mọi câu trong `T` đều đúng. Ký hiệu `M ⊨ T`.

Ví dụ lý thuyết thứ tự tuyến tính gồm các câu nói `<` phản xạ? không, bất đối xứng, bắc cầu, và mọi hai phần tử so sánh được. `(ℕ,<)` là một mô hình; `(ℚ,<)` cũng là một mô hình.

## 7. Hệ quả logic, hằng đúng, khả thỏa

`T ⊨ φ` — đọc là “`T` suy ra logic `φ`” — nghĩa là: **mọi** mô hình của `T` đều làm `φ` đúng. Trực giác: không có thế giới nào khớp với `T` mà lại làm sai `φ`.

`⊨ φ` — `φ` là **hằng đúng** — nghĩa là `φ` đúng trong mọi cấu trúc.

Một lý thuyết là **khả thỏa** nếu nó có ít nhất một mô hình. Nếu không có mô hình nào, nó **mâu thuẫn**.

## 8. Đẳng cấu và tương đương sơ cấp

**Đẳng cấu** là một cách đổi tên các phần tử của cấu trúc này sang cấu trúc kia sao cho mọi hằng, hàm, quan hệ được bảo toàn. Trực giác: hai cấu trúc “giống hệt nhau về cấu trúc”, chỉ khác nhãn tên.

**Tương đương sơ cấp** yếu hơn: hai cấu trúc làm đúng **cùng một tập câu bậc nhất**. Chúng có thể không đẳng cấu nhưng không câu bậc nhất nào phân biệt được chúng.

## 9. Cấu trúc con, nhúng, nhúng sơ cấp

**Cấu trúc con** là cấu trúc nằm trong cấu trúc lớn hơn và các phép toán/quan hệ khớp với cấu trúc lớn.

**Nhúng** là đẳng cấu từ cấu trúc này vào một cấu trúc con của cấu trúc kia.

**Nhúng sơ cấp** mạnh hơn: không chỉ bảo toàn các ký hiệu cơ bản, mà bảo toàn mọi công thức bậc nhất. Nếu `M` nhúng sơ cấp vào `N`, thì `M` và `N` “không phân biệt được” bằng các câu bậc nhất với tham số trong `M`.

## 10. Compactness

**Định lý compact** nói: nếu mọi tập con **hữu hạn** của một lý thuyết `T` đều khả thỏa, thì cả `T` cũng khả thỏa. Trực giác: nếu mọi “mảnh hữu hạn” của bản mô tả đều khớp được với một thế giới nào đó, thì toàn bộ bản mô tả vô hạn cũng khớp được với một thế giới nào đó — trong logic bậc nhất.

Hệ quả: nếu `T ⊨ φ`, thì chỉ cần một tập con hữu hạn của `T` đã đủ suy ra `φ`.

## 11. Löwenheim–Skolem

Định lý này nói logic bậc nhất không kiểm soát tốt “kích thước” của mô hình. Nếu một lý thuyết có mô hình vô hạn, nó thường có mô hình đếm được; và nếu có mô hình vô hạn, nó có mô hình lớn tùy ý. Trực giác: bạn không thể dùng một tập câu bậc nhất để “khóa cứng” duy nhất cấu trúc số tự nhiên sai khác đẳng cấu.

## 12. Định lý đầy đủ

**Định lý đầy đủ** của logic bậc nhất nói: một câu là **chứng minh được** từ `T` đúng khi và chỉ khi nó là **hệ quả logic** của `T`. Trực giác: “có một chứng minh hình thức” và “đúng trong mọi mô hình” là hai mặt của cùng một chuyện.

Cẩn thận: **lý thuyết đầy đủ** là lý thuyết quyết định mọi câu: với mọi câu `φ`, hoặc `T ⊨ φ`, hoặc `T ⊨ ¬φ`.

## 13. Kiểu

**Kiểu** là một “bản mô tả có thể có” của một phần tử hoặc một bộ phần tử: tập các công thức mà phần tử đó có thể thỏa. Kiểu được **hiện thực** nếu có phần tử thật sự thỏa mọi công thức trong đó; bị **bỏ qua** nếu không có. Đây là công cụ trung tâm để xây mô hình theo yêu cầu.

---

# Cách 2: Phát biểu chặt chẽ

Ta giảng trong **logic bậc nhất** với đẳng thức. Một **chữ ký** `σ` gồm các tập ký hiệu hằng `C`, hàm `F`, quan hệ `R`, mỗi ký hiệu có hạng xác định.

## 1. Cấu trúc

Một `σ`-cấu trúc là bộ

\[
\mathcal M=(M,\{c^{\mathcal M}\}_{c\in C},\{f^{\mathcal M}\}_{f\in F},\{R^{\mathcal M}\}_{R\in R})
\]

trong đó:

- `M` là tập khác rỗng, gọi là vũ trụ;
- `c^M ∈ M`;
- nếu `f` có hạng `n` thì `f^M : M^n → M`;
- nếu `R` có hạng `n` thì `R^M ⊆ M^n`.

Đẳng thức `=` luôn được hiểu là đẳng thức thật trên `M`.

## 2. Thuật ngữ và công thức

Cho tập biến `Var`. Với phép gán `s: Var → M`, giá trị của thuật ngữ `t` trong `M` dưới `s`, ký hiệu `t^{\mathcal M}[s]`, được định nghĩa quy nạp:

- `x^M[s]=s(x)`;
- `c^M[s]=c^M`;
- `(f(t_1,\dots,t_n))^M[s]=f^M(t_1^M[s],\dots,t_n^M[s])`.

Công thức nguyên tử là `t_1=t_2` hoặc `R(t_1,\dots,t_n)`. Công thức được xây bằng `¬, ∧, ∨, →, ↔, ∃, ∀`.

## 3. Thỏa mãn

Định nghĩa `M ⊨ φ[s]` quy nạp:

- `M ⊨ (t_1=t_2)[s]` khi và chỉ khi `t_1^M[s]=t_2^M[s]`;
- `M ⊨ R(t_1,\dots,t_n)[s]` khi và chỉ khi `(t_1^M[s],\dots,t_n^M[s])∈R^M`;
- các mệnh đề cho `¬,∧,∨,→,↔` theo nghĩa thông thường;
- `M ⊨ ∃x φ[s]` khi và chỉ khi tồn tại `a∈M` sao cho `M ⊨ φ[s(x↦a)]`;
- `M ⊨ ∀x φ[s]` khi và chỉ khi với mọi `a∈M`, `M ⊨ φ[s(x↦a)]`.

Một **câu** là công thức không có biến tự do. Nếu `φ` là câu, `M ⊨ φ[s]` không phụ thuộc `s`; ta viết `M ⊨ φ`.

## 4. Lý thuyết, mô hình, hệ quả logic

Một **lý thuyết** `T` là tập các câu. Ta viết:

\[
\mathcal M \models T \quad \text{nếu} \quad \mathcal M\models \varphi \text{ với mọi } \varphi\in T.
\]

Khi đó `M` là **mô hình** của `T`.

\[
T\models \varphi
\]

nghĩa là với mọi `σ`-cấu trúc `M`, nếu `M⊨T` thì `M⊨φ`. Nếu `∅⊨φ`, ta nói `φ` là **hằng đúng** và viết `⊨φ`.

`T` là **khả thỏa** nếu tồn tại `M` sao cho `M⊨T`; ngược lại `T` **mâu thuẫn**.

## 5. Đẳng cấu, tương đương sơ cấp

Song ánh `h:M→N` là **đẳng cấu** nếu:

- `h(c^M)=c^N`;
- `h(f^M(a_1,\dots,a_n))=f^N(h(a_1),\dots,h(a_n))`;
- `(a_1,\dots,a_n)∈R^M` khi và chỉ khi `(h(a_1),\dots,h(a_n))∈R^N`.

Hai cấu trúc `M,N` là **tương đương sơ cấp**, ký hiệu `M≡N`, nếu với mọi câu `φ`:

\[
\mathcal M\models \varphi \iff \mathcal N\models \varphi.
\]

Đẳng cấu suy ra tương đương sơ cấp; chiều ngược lại không đúng.

## 6. Cấu trúc con và nhúng sơ cấp

`M` là cấu trúc con của `N` nếu `M⊆N`, các hằng và hàm khớp, và các quan hệ của `M` là hạn chế của các quan hệ của `N`.

Ánh xạ `h:M→N` là **nhúng sơ cấp** nếu với mọi công thức `φ(x_1,\dots,x_n)` và mọi `a_1,\dots,a_n∈M`:

\[
\mathcal M\models \varphi(a_1,\dots,a_n)
\iff
\mathcal N\models \varphi(h(a_1),\dots,h(a_n)).
\]

Nếu `M⊆N` và phép bao hàm là nhúng sơ cấp, `M` là **cấu trúc con sơ cấp** của `N`, ký hiệu `M≺N`.

## 7. Compactness

Nếu mọi tập con hữu hạn `T_0⊆T` đều khả thỏa, thì `T` khả thỏa.

Hệ quả: nếu `T⊨φ`, thì tồn tại tập con hữu hạn `T_0⊆T` sao cho `T_0⊨φ`.

## 8. Löwenheim–Skolem

Nếu `σ` đếm được và `T` có mô hình vô hạn, thì `T` có mô hình đếm được.

Tổng quát hơn:

- **Downward:** nếu `|σ|≤κ`, `κ` vô hạn, và `T` có mô hình vô hạn, thì `T` có mô hình lực lượng `≤κ`;
- **Upward:** nếu `T` có mô hình vô hạn và `κ≥|σ|`, thì `T` có mô hình lực lượng `κ`.

## 9. Định lý đầy đủ

Với một hệ chứng minh đầy đủ của logic bậc nhất, với mọi lý thuyết `T` và câu `φ`:

\[
T\vdash \varphi \iff T\models \varphi.
\]

Trong đó `T⊢φ` nghĩa là `φ` chứng minh được hình thức từ `T`.

Một lý thuyết `T` là **đầy đủ** nếu với mọi câu `φ`, hoặc `T⊨φ`, hoặc `T⊨¬φ`.

## 10. Kiểu

Cho `M` là `σ`-cấu trúc và `A⊆M`. Một **n-kiểu bộ phận trên A** là tập `p` các công thức với tham số trong `A`, biến tự do `x_1,\dots,x_n`, sao cho mọi tập con hữu hạn của `p` đều được thỏa bởi một bộ `n` phần tử nào đó trong `M`. Kiểu `p` được **hiện thực** bởi `\bar a∈M^n` nếu `M⊨φ(\bar a)` với mọi `φ∈p`; nếu không, `p` bị **bỏ qua**. Một kiểu là **đầy đủ** nếu nó cực đại theo nghĩa với mọi công thức `φ`, hoặc `φ∈p`, hoặc `¬φ∈p`.

---

Tóm lại: **Model Theory = nghiên cứu quan hệ giữa các câu hình thức và các cấu trúc làm chúng đúng**. Các khái niệm xương sống là: chữ ký → cấu trúc → thỏa mãn → mô hình → hệ quả logic → compactness / Löwenheim–Skolem / completeness / types.
