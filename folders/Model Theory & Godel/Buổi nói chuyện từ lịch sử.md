# Giảng về Model Theory & Định lý Bất toàn Gödel

Đây là một trong những câu chuyện trí tuệ đẹp nhất và cũng "rùng rợn" nhất của toán học. Mình sẽ kể full theo đúng yêu cầu: **Cách 1** là một câu chuyện lịch sử dài, trực giác, đi từ 2300 năm trước đến tận 1931 và xa hơn; **Cách 2** là bản dựng lại toàn bộ bằng ngôn ngữ toán học chặt chẽ, định nghĩa – định lý – chứng minh, không còn ẩn dụ.

---

# CÁCH 1 — CÂU CHUYỆN

---

## một chút thú vị:

Như đã nói, bất kỳ hệ thống hình thức khép kín nào cũng bị giới hạn bởi định lý Gödel. Tuy nhiên, tâm trí con người dường như không phải là một hệ thống hình thức cố định. Con người có thể thay đổi giả định, chấp nhận tiên đề mới, tạm thời dung nạp mâu thuẫn để vượt qua các nghịch lý không thể giải quyết trong hệ thống hiện tại. Như Hofstadter mô tả, ý thức và hiểu biết nảy sinh từ các "vòng lặp kỳ lạ" (strange loops)—khả năng tự tham chiếu và nhảy giữa các cấp bậc phân cấp. Khi gặp một mệnh đề Gödel không thể chứng minh trong hệ thống, tâm trí có thể bước ra siêu cấp (meta-level) để xác nhận tính đúng đắn của nó từ bên ngoài.

đặc biệt là các mô hình ngôn ngữ lớn (LLM), thao tác trên các ký hiệu (token) theo quy tắc cú pháp và thống kê, nhưng thiếu sự gắn kết trải nghiệm với thế giới. Floridi và cộng sự đã chứng minh rằng LLM vòng tránh (circumvent) chứ không giải quyết vấn đề nền tảng ký hiệu: chúng thiếu ánh xạ trực tiếp từ trải nghiệm đến thế giới.
Nhận thức sinh học có cấu trúc phân tầng: ngôn ngữ được xây dựng trên các tầng tiền ngôn ngữ—cảm giác nội tạng (interoception), khớp nối cảm giác–vận động, phân loại tri giác, và tư duy khái niệm. AI "đảo ngược" cấu trúc này: nó đặt ngôn ngữ lên trên cùng mà không có các tầng nền tảng. Đây không phải là sự thiếu hụt định lượng có thể khắc phục bằng cách mở rộng quy mô hoặc gắn thêm robot; đó là một lỗi miền (domain error): các phép toán "nền tảng" được định nghĩa trên không gian khái niệm, trong khi LLM hoạt động trên không gian token—một miền hoàn toàn khác biệt về mặt phân loại.



---

### Chương I: Euclid và giấc mơ về những viên gạch hoàn hảo (khoảng 300 TCN)

Hãy tưởng tượng bạn đang ở Alexandria, Ai Cập, hơn 2300 năm trước. Một nhà toán học tên là Euclid vừa làm một việc điên rồ: ông muốn xây *toàn bộ* hình học — mọi định lý về tam giác, đường tròn, góc, diện tích — chỉ từ **5 tiên đề** (postulate) cực kỳ đơn giản, kiểu như "qua hai điểm luôn vẽ được một đường thẳng", rồi dùng logic thuần túy để suy ra mọi thứ còn lại.

Đây là ý tưởng cách mạng: thay vì tin vào từng sự thật hình học một cách rời rạc (tin bằng quan sát, bằng trực giác), ông xây một **tòa lâu đài suy diễn** — vài viên gạch nền (tiên đề) + luật xây (logic) = toàn bộ công trình (định lý). Trong suốt hơn 2000 năm, "Các nguyên lý" (*Elements*) của Euclid được xem là hình mẫu của chân lý tuyệt đối, chắc chắn, không thể lay chuyển.

Nhưng có một viên gạch khiến người ta áy náy suốt hai thiên niên kỷ: **tiên đề song song** (qua một điểm ngoài đường thẳng, có đúng một đường thẳng song song với nó). Nó không "hiển nhiên" như 4 tiên đề kia. Vô số nhà toán học cố chứng minh nó *suy ra được* từ 4 tiên đề còn lại — tức là nó không cần thiết, chỉ là hệ quả. Không ai thành công.

### Chương II: Vết nứt đầu tiên — khi "chân lý" hóa ra có nhiều phiên bản

Đầu thế kỷ 19, ba người gần như độc lập với nhau — Gauss (Đức), Bolyai (Hungary), Lobachevsky (Nga) — làm một việc táo bạo: thay vì cố *chứng minh* tiên đề song song, họ **phủ định nó** và xem điều gì xảy ra. Nếu qua một điểm có *vô số* đường song song (hoặc *không có* đường nào), thì sao?

Điều đáng kinh ngạc: không có mâu thuẫn nào xảy ra cả! Họ xây được những hệ hình học hoàn toàn nhất quán, đẹp đẽ, chỉ khác "thế giới" mà ta quen — hình học Euclid chỉ là MỘT khả năng trong nhiều khả năng. Sau này Riemann còn đi xa hơn, xây hình học trên mặt cầu, nơi mọi "đường thẳng" đều cắt nhau (không có đường song song nào cả) — và chính hình học này 60 năm sau trở thành nền tảng toán học cho Thuyết tương đối rộng của Einstein!

Đây là khoảnh khắc **cực kỳ quan trọng** cho câu chuyện của chúng ta, dù lúc đó chưa ai gọi tên nó: người ta phát hiện ra rằng **cùng một hệ tiên đề có thể được "hiện thực hóa" trong nhiều "thế giới" khác nhau**, và trong mỗi thế giới đó, các tiên đề đều đúng nhưng các hệ quả có thể khác hẳn. Sau này, mỗi "thế giới cụ thể" như vậy sẽ được gọi là một **mô hình (model)** của hệ tiên đề — còn khoa học nghiên cứu các thế giới ấy gọi là **Lý thuyết mô hình (Model Theory)**. Bài học rút ra: *tiên đề không còn là "chân lý tuyệt đối" nữa, mà chỉ là luật chơi — và có nhiều bàn cờ khác nhau cùng tuân theo một bộ luật.*

### Chương III: Cantor, vô hạn, và cơn ác mộng nghịch lý

Cuối thế kỷ 19, Georg Cantor làm một việc gây sốc hơn nữa: ông chứng minh **có nhiều loại vô hạn khác nhau** — vô hạn đếm được của số tự nhiên nhỏ hơn vô hạn không đếm được của số thực. Ông xây cả một "lý thuyết tập hợp" (set theory) để làm nền tảng cho *toàn bộ* toán học — số, hàm, không gian, tất cả đều có thể định nghĩa bằng tập hợp.

Nhưng rồi thảm họa xảy ra. Năm 1901, Bertrand Russell phát hiện một nghịch lý chết người trong chính lý thuyết tập hợp "ngây thơ" này. Kể theo kiểu dân gian: Có một ngôi làng nọ, người thợ cắt tóc duy nhất tuyên bố "Tôi cắt tóc cho tất cả những ai KHÔNG tự cắt tóc cho mình, và chỉ những người đó." Câu hỏi: ai cắt tóc cho người thợ cắt tóc? Nếu anh ta tự cắt cho mình → anh ta thuộc nhóm "tự cắt tóc" → theo lời tuyên bố, anh ta không được tự cắt. Nếu anh ta không tự cắt → anh ta thuộc nhóm phải được cắt → anh ta phải tự cắt. Mâu thuẫn cả hai chiều!

Russell nhận ra phiên bản toán học của nghịch lý này nằm ngay trong lý thuyết tập hợp của Cantor (tập hợp của mọi tập hợp không chứa chính nó). Cả tòa nhà toán học, tưởng đã vững chắc từ thời Euclid, bỗng run rẩy. Nếu nền móng có vết nứt, làm sao tin những gì xây bên trên?

### Chương IV: David Hilbert và giấc mơ vĩ đại nhất lịch sử toán học

Bước sang thế kỷ 20, nhà toán học lỗi lạc người Đức David Hilbert đứng ra tuyên bố một chương trình đầy tham vọng, gọi là **Chương trình Hilbert**. Ý tưởng của ông đơn giản mà táo bạo đến mức điên rồ:

> *Hãy biến toàn bộ toán học thành một trò chơi ký hiệu thuần túy — giống hệt như cờ vua.*

Nghe lạ, nhưng logic rất sâu sắc. Trong cờ vua, "con mã đi hình chữ L" không cần biết "con mã" là gì, không cần triết lý về ý nghĩa — chỉ cần một tập luật chơi rõ ràng, và một trọng tài (hay thậm chí một cái máy) có thể kiểm tra nước đi có hợp lệ hay không, hoàn toàn máy móc, không cần "hiểu" gì cả.

Hilbert muốn làm y hệt với toán học: định nghĩa một **hệ hình thức (formal system)** gồm:

- Một **bảng chữ cái** (alphabet) hữu hạn các ký hiệu (như "∀", "∃", "0", "+", "(", ")"...)
- Luật ngữ pháp để ghép ký hiệu thành các **công thức hợp lệ** (well-formed formula) — giống như luật chính tả, câu nào "đọc được", câu nào không.
- Một số công thức được chọn làm **tiên đề** (axiom) — điểm xuất phát.
- Vài **luật suy diễn** (inference rule) — ví dụ nếu đã có "A" và có "A thì B" thì được phép viết ra "B".
- **Chứng minh** (proof) là một chuỗi hữu hạn các công thức, mỗi công thức hoặc là tiên đề, hoặc suy ra từ các công thức trước bằng luật suy diễn, và công thức cuối cùng là cái ta muốn chứng minh (gọi là **định lý**, theorem).

Điểm mấu chốt: toàn bộ quá trình này **không cần hiểu ý nghĩa** của các ký hiệu! Một cái máy mù chữ về ngữ nghĩa, chỉ biết so khớp hình dạng ký hiệu, vẫn có thể kiểm tra một chứng minh có đúng luật hay không. Đây gọi là khía cạnh **cú pháp (syntax)** của toán học.

Nếu làm được điều này cho *toàn bộ* toán học (bắt đầu từ số học, rồi set theory, rồi giải tích...), Hilbert tin rằng ta sẽ loại bỏ vĩnh viễn mọi nghịch lý kiểu Russell, vì mọi thứ chỉ còn là trò chơi ký hiệu có luật rõ ràng, kiểm tra được một cách máy móc, không còn chỗ cho sự mơ hồ của ngôn ngữ tự nhiên hay trực giác sai lầm.

Nhưng Hilbert không dừng ở đó. Ông đặt ra ba câu hỏi lớn, và muốn trả lời "có" cho cả ba, bằng những phương pháp cực kỳ đáng tin cậy (gọi là phương pháp "hữu hạn" – finitary):

1. **Tính nhất quán (Consistency)**: Hệ có bao giờ chứng minh được cả một mệnh đề P *và* phủ định của nó (¬P) hay không? Nếu không bao giờ xảy ra → hệ nhất quán, không có mâu thuẫn nội tại.
2. **Tính đầy đủ (Completeness)**: Với *mọi* mệnh đề P viết được trong ngôn ngữ của hệ, hệ có luôn chứng minh được P hoặc chứng minh được ¬P hay không? Nói cách khác, hệ có "giải quyết" được mọi câu hỏi đặt ra cho nó không, không bỏ sót câu nào lửng lơ?
3. **Tính quyết định được (Decidability — Entscheidungsproblem)**: Có tồn tại một **thuật toán** (một quy trình máy móc, chạy hữu hạn bước) để, với bất kỳ mệnh đề nào, xác định được nó có chứng minh được hay không?

Đây là giấc mơ lớn nhất của toán học đầu thế kỷ 20: biến toán học thành một cỗ máy hoàn hảo, không mâu thuẫn, không thiếu sót, và tự động kiểm tra được.

### Chương V: Hai thế giới song song — Cú pháp và Ngữ nghĩa

Nhưng ngay khi Hilbert xây dựng hệ hình thức thuần túy ký hiệu đó, một câu hỏi tự nhiên nảy ra: *làm sao biết các ký hiệu đó "nói" đúng về cái gì đó thật sự?* Ví dụ ký hiệu "0", "S" (successor – "số liền sau"), "+", "×" trong một hệ tiên đề về số học — làm sao biết chúng thực sự nói về *số tự nhiên* mà ta vẫn hiểu (0, 1, 2, 3...)?

Đây chính là nơi **Lý thuyết mô hình (Model Theory)** ra đời một cách tường minh, kế thừa trực tiếp bài học từ hình học phi Euclid ở Chương II.

Ý tưởng: Một hệ hình thức (bảng chữ cái + tiên đề + luật suy diễn) giống như một **bản thiết kế trừu tượng**, một bộ luật chơi chưa gắn với "quân cờ cụ thể" nào. Để bộ luật này "có ý nghĩa", ta cần một **mô hình (model)** — đó là:

- Một **tập hợp nền** (gọi là *miền/domain*) — ví dụ tập các số tự nhiên {0, 1, 2, 3, ...}.
- Một cách **diễn giải** (interpretation) mỗi ký hiệu của ngôn ngữ thành một đối tượng/hàm/quan hệ *cụ thể* trên tập nền đó — ví dụ ký hiệu "0" → số 0 thật, ký hiệu "S" → phép "+1" thật, ký hiệu "+" → phép cộng thật.

Khi diễn giải như vậy khiến **mọi tiên đề trở thành đúng** trong tập nền đó, ta nói tập nền + cách diễn giải này là một **mô hình** của hệ tiên đề.

Điều kỳ diệu (và cũng là mầm mống rắc rối sau này): **cùng một hệ tiên đề có thể có NHIỀU mô hình khác nhau, không giống nhau** — y hệt bài học từ hình học phi Euclid! Ví dụ nổi tiếng nhất: tiên đề Peano (bộ tiên đề mô tả số tự nhiên, do Giuseppe Peano đưa ra cuối thế kỷ 19) có mô hình "chuẩn" (standard model) chính là ℕ = {0,1,2,3,...} mà ta quen thuộc. Nhưng hóa ra (và đây là điều rất phản trực giác), tồn tại cả những **mô hình phi chuẩn (non-standard models)** — những "tập số" cũng thỏa mãn y hệt mọi tiên đề Peano, nhưng lại chứa thêm những "số tự nhiên khổng lồ", lớn hơn *mọi* số tự nhiên bình thường 0,1,2,3..., giống như có một "vùng đất vô cực" nằm phía sau toàn bộ dãy số quen thuộc! (Ta sẽ hiểu rõ tại sao điều này tồn tại ở cuối câu chuyện.)

Như vậy, toán học tách thành hai mặt song song không trùng khít:
- **Cú pháp (Syntax)**: "⊢ P" nghĩa là "P chứng minh được bằng các luật hình thức" — thuần túy thao tác ký hiệu, không cần biết nghĩa.
- **Ngữ nghĩa (Semantics)**: "⊨ P" nghĩa là "P đúng trong mọi mô hình của hệ tiên đề" — liên quan đến ý nghĩa thật, đến các "thế giới" cụ thể.

Câu hỏi tự nhiên bật ra: hai khái niệm "chứng minh được" và "đúng" này có **trùng nhau** không?

### Chương VI: Tin vui đầu tiên — Định lý Đầy đủ của Gödel (1929)

Năm 1929, một nghiên cứu sinh 23 tuổi người Áo tên là **Kurt Gödel** bảo vệ luận án tiến sĩ với một kết quả đẹp đẽ, mang lại tin vui lớn cho giấc mơ Hilbert: với **logic bậc nhất** (first-order logic — loại logic đủ mạnh để diễn đạt hầu hết toán học, dùng "với mọi", "tồn tại", các phép liên kết logic), **chứng minh được = đúng trong mọi mô hình**.

Đây gọi là **Định lý Đầy đủ (Completeness Theorem)** của logic bậc nhất: nếu một mệnh đề đúng trong *mọi* mô hình thỏa mãn các tiên đề, thì chắc chắn nó *chứng minh được* bằng các luật suy diễn hình thức — không có "chân lý mồ côi" nào nằm ngoài tầm với của chứng minh. Đây là một cây cầu đẹp đẽ nối liền thế giới cú pháp và thế giới ngữ nghĩa.

*(Lưu ý quan trọng để không nhầm lẫn về sau: đây là "đầy đủ của BẢN THÂN LOGIC" — nghĩa là bộ luật suy diễn logic đủ sức chứng minh mọi chân lý logic phổ quát. Nó KHÁC với "đầy đủ của MỘT LÝ THUYẾT CỤ THỂ" như số học — tức câu hỏi liệu, với một bộ tiên đề cụ thể về số học, mọi câu *về số học* có được giải quyết hay không. Hai khái niệm "đầy đủ" này dùng chung một từ nhưng ý nghĩa khác nhau — và chính sự khác biệt này sẽ là chìa khóa của toàn bộ câu chuyện tiếp theo.)*

Mọi thứ có vẻ đang ủng hộ Hilbert. Không khí lạc quan bao trùm giới toán học.

### Chương VII: Quả bom của chàng trai 25 tuổi (1931)

Chỉ hai năm sau, cũng chính Gödel đó, lúc này 25 tuổi, công bố một bài báo làm rung chuyển toàn bộ nền móng toán học — có lẽ là kết quả gây chấn động nhất trong lịch sử logic học: **Định lý Bất toàn (Incompleteness Theorems)**.

Ý tưởng khởi nguồn của ông bắt nguồn từ một nghịch lý cổ xưa hơn cả Euclid: **Nghịch lý Kẻ nói dối (Liar Paradox)**, đã được triết gia Hy Lạp Epimenides nhắc tới từ 2500 năm trước: "Câu này sai." Nếu câu đó đúng → thì nó nói đúng rằng nó sai → nên nó sai. Nếu nó sai → thì điều nó nói ("câu này sai") là sai → nên nó đúng. Một vòng lặp tự tham chiếu (self-reference) không lối thoát.

Trong hàng ngàn năm, nghịch lý này bị coi là trò chơi chữ vô hại của triết học, không liên quan gì đến toán học nghiêm túc. Thiên tài của Gödel là nhận ra: **nếu biến được câu "Câu này không chứng minh được" thành một câu số học thuần túy, nằm ngay bên trong hệ tiên đề số học, thì nghịch lý ngôn ngữ biến thành một định lý toán học thật sự** — không còn là trò chơi chữ nữa, mà là sự thật toán học không thể chối cãi.

Nhưng làm sao một câu *về* hệ thống (nói về việc "chứng minh được hay không") lại có thể viết *bên trong* chính hệ thống đó, vốn chỉ nói về số và phép cộng, phép nhân?

### Chương VIII: Phép thuật đánh số của Gödel

Đây là bước đột phá kỹ thuật thiên tài nhất của Gödel, gọi là **phép đánh số Gödel (Gödel numbering)**.

Ý tưởng: gán cho MỌI ký hiệu, mọi công thức, mọi chuỗi chứng minh trong hệ hình thức một **con số tự nhiên duy nhất**, theo một quy tắc máy móc, có thể đảo ngược được (biết số thì dựng lại được công thức, biết công thức thì tính ra được số). Ví dụ (đơn giản hóa): ký hiệu "0" → số 1, ký hiệu "+" → số 2, ký hiệu "(" → số 3,... rồi một công thức là một dãy ký hiệu, ta mã hóa cả dãy thành MỘT con số duy nhất (Gödel dùng tích các số nguyên tố lũy thừa, nhưng chi tiết kỹ thuật không quan trọng bằng ý tưởng).

Hệ quả kinh ngạc: bây giờ, một phát biểu *về cú pháp* — ví dụ "dãy chứng minh số X là một chứng minh hợp lệ cho công thức số Y" — trở thành một **quan hệ số học thuần túy** giữa hai con số X và Y! Và vì hệ tiên đề số học (như tiên đề Peano) đủ mạnh để diễn đạt các phép toán số học cơ bản, nó cũng đủ mạnh để diễn đạt (mã hóa) chính cái quan hệ "X là chứng minh của Y" đó, dưới dạng một công thức số học Prov(x) ("x là mã số của một mệnh đề chứng minh được").

Gödel sau đó dùng một kỹ thuật gọi là **đường chéo hóa (diagonalization)** — một phương pháp tự tham chiếu tinh vi (có họ hàng với cách Cantor chứng minh có nhiều loại vô hạn khác nhau!) — để xây dựng một công thức đặc biệt, gọi là **câu Gödel G**, mà về mặt ý nghĩa (khi dịch ngược mã số ra), nó nói chính xác là:

> **"Tôi (câu G này) không thể chứng minh được trong hệ tiên đề này."**

Đây không còn là một câu triết học mơ hồ như "Câu này sai" nữa — G là một công thức số học cụ thể, hợp lệ, viết hoàn toàn trong ngôn ngữ số học (chỉ dùng số, +, ×, và các lượng từ), nhưng nhờ phép mã hóa khéo léo, ý nghĩa của nó lại "nói về chính nó".

### Chương IX: Định lý Bất toàn thứ nhất — vết nứt vĩnh viễn

Bây giờ hãy lý luận như Gödel: xét câu G = "G không chứng minh được".

- **Giả sử hệ chứng minh được G.** Vậy G đúng (vì nó được chứng minh). Nhưng G lại *nói rằng* "G không chứng minh được" — vậy hệ vừa chứng minh một điều sai (nó chứng minh được G, nhưng G khẳng định ngược lại). Nếu hệ nhất quán (không bao giờ chứng minh điều sai/mâu thuẫn), điều này không thể xảy ra. → **Hệ không thể chứng minh được G.**
- Nhưng nếu hệ **không chứng minh được G**, thì... điều G nói ("G không chứng minh được") lại chính là **sự thật**! G đúng, nhưng hệ không chứng minh được nó.
- Còn nếu hệ chứng minh được **¬G** (phủ định của G, tức "G CÓ chứng minh được")? Có thể lý luận kỹ hơn (Gödel dùng một điều kiện gọi là ω-nhất quán, sau này Rosser năm 1936 cải tiến để chỉ cần nhất quán thông thường) để chỉ ra điều này cũng dẫn đến mâu thuẫn. → **Hệ cũng không thể chứng minh được ¬G.**

Kết luận chấn động: **G là một câu đúng (true), nhưng hệ tiên đề không thể chứng minh được G, cũng không thể chứng minh được phủ định của G.** Đây chính là **Định lý Bất toàn thứ nhất**:

> *Bất kỳ hệ tiên đề nào đủ mạnh để diễn đạt số học cơ bản (cộng, nhân trên số tự nhiên) và nhất quán (không mâu thuẫn), thì luôn tồn tại những mệnh đề đúng mà hệ đó KHÔNG BAO GIỜ chứng minh được. Hệ đó, dù có bổ sung thêm bao nhiêu tiên đề nữa (miễn vẫn nhất quán và vẫn có thể liệt kê được bằng thuật toán), vẫn luôn còn những "lỗ hổng" — nó không thể vừa nhất quán vừa đầy đủ.*

Đây là cú đánh trực diện vào mục tiêu thứ 2 của Hilbert (Chương IV): **tính đầy đủ là bất khả thi** đối với bất kỳ hệ nào đủ mạnh để chứa số học. "Chứng minh được" (provable) và "đúng" (true) **không còn trùng khít nhau nữa** một khi hệ đủ phức tạp — khác hẳn với Định lý Đầy đủ của chính Gödel năm 1929 cho logic thuần túy (nhắc lại sự khác biệt ở Chương VI: đó là đầy đủ của *logic*, đây là bất toàn của *một lý thuyết cụ thể* như số học).

### Chương X: Định lý Bất toàn thứ hai — giấc mơ Hilbert sụp đổ hoàn toàn

Gödel còn đi xa hơn một bước, giáng đòn chí mạng vào mục tiêu thứ 1 của Hilbert (tính nhất quán). Ông nhận xét: toàn bộ lập luận ở Chương IX, bản thân nó, *cũng* có thể mã hóa và hình thức hóa **bên trong** chính hệ tiên đề đó! Cụ thể, ta có thể viết một câu số học Con(T) nghĩa là **"hệ T này nhất quán"** (= "không bao giờ chứng minh được cả 0=1 và không-0=1"), và chứng minh được rằng:

> **Nếu T nhất quán, thì T không thể tự chứng minh được Con(T) — tức là T không thể tự chứng minh chính nó nhất quán.**

Nói cách khác: *một hệ toán học không bao giờ có thể, bằng chính sức mạnh nội tại của nó, đảm bảo rằng nó không mâu thuẫn.* Nếu muốn chứng minh số học nhất quán, bạn buộc phải dùng đến một hệ *mạnh hơn* nằm bên ngoài nó — nhưng rồi chính hệ mạnh hơn đó lại không thể tự chứng minh sự nhất quán của bản thân nó, cứ thế lùi vô hạn, không bao giờ có điểm dừng "từ bên trong".

Đây chính là nhát dao cuối cùng kết liễu giấc mơ nguyên thủy của Hilbert ở Chương IV: ông muốn dùng những phương pháp cực kỳ đơn giản, chắc chắn tuyệt đối ("hữu hạn") để chứng minh *toàn bộ* toán học nhất quán từ bên trong chính nó. Gödel chứng minh điều đó là **bất khả thi về nguyên tắc**, không phải vì chúng ta chưa đủ thông minh, mà vì đó là một giới hạn logic nội tại, giống như việc không ai có thể tự nhấc bổng mình lên bằng cách kéo dây giày của chính mình.

### Chương XI: Dư âm — Turing, máy tính, và những thế giới song song vẫn còn đó

Năm 1936, chàng trai người Anh Alan Turing (và độc lập, Alonzo Church) giải quyết nốt câu hỏi thứ 3 của Hilbert (Entscheidungsproblem — Chương IV) theo hướng tiêu cực: ông phát minh ra khái niệm **máy Turing** (mô hình toán học đầu tiên cho "máy tính"), và chứng minh **bài toán dừng (Halting Problem)** — "có thuật toán nào xác định được một chương trình có dừng hay chạy mãi mãi không?" — là **không thể giải được bằng thuật toán nào cả**. Kết quả này có cùng "chất tự tham chiếu" như Gödel, và cho thấy: không hề tồn tại một thuật toán tổng quát xác định mệnh đề nào chứng minh được, mệnh đề nào không — khai tử hoàn toàn giấc mơ thứ ba của Hilbert. (Về sau, công trình này đặt nền móng trực tiếp cho máy tính hiện đại!)

Còn nhớ những **mô hình phi chuẩn** kỳ lạ ở Chương V không? Giờ ta đã hiểu lý do sâu xa tại sao chúng tồn tại: vì tiên đề Peano **không đầy đủ** (Chương IX), nên câu G (và vô số câu khác) không bị tiên đề quyết định — cả T + G lẫn T + ¬G đều là những hệ *nhất quán*. Theo Định lý Đầy đủ của chính Gödel (Chương VI: nhất quán ⟺ có mô hình), **cả hai đều phải có mô hình riêng của chúng** — và chính những mô hình của "T + ¬G" (và những câu tương tự) tạo ra các mô hình phi chuẩn kỳ lạ, chứa những "số khổng lồ vô hạn" không nằm trong dãy số tự nhiên quen thuộc. Tính bất toàn và sự tồn tại của nhiều mô hình khác nhau là **hai mặt của cùng một đồng xu**.

### Lời kết câu chuyện

Hành trình đi từ Euclid (muốn một tòa lâu đài chân lý tuyệt đối) đến Gödel (chứng minh tòa lâu đài đó, nếu đủ phong phú để chứa số học, sẽ vĩnh viễn có những góc tối không soi rọi được bằng ánh sáng chứng minh nội tại) là một trong những hành trình đẹp và bi tráng nhất của tư duy con người. Nó không có nghĩa là toán học "sụp đổ" hay "vô dụng" — toán học vẫn cực kỳ mạnh mẽ và hữu ích — mà nó dạy ta một bài học triết học sâu sắc: **"đúng" (một khái niệm ngữ nghĩa, thuộc về Lý thuyết mô hình) và "chứng minh được" (một khái niệm cú pháp, thuộc về Lý thuyết chứng minh) là hai khái niệm khác nhau, và một khi hệ thống đủ mạnh để tự nói về chính mình, khoảng cách giữa chúng không bao giờ có thể xóa bỏ hoàn toàn.**

---

# CÁCH 2 — PHÁT BIỂU CHẶT CHẼ

*(Từ đây bỏ hoàn toàn văn phong kể chuyện; mọi khái niệm được định nghĩa chính xác theo chuẩn logic toán học.)*

## A. Ngôn ngữ bậc nhất (First-order language)

Một **chữ ký (signature)** σ gồm: tập ký hiệu hằng (constant symbols), tập ký hiệu hàm (function symbols) với ngôi (arity) xác định, tập ký hiệu quan hệ (relation/predicate symbols) với ngôi xác định.

**Bảng chữ cái logic** cố định: biến $x_0, x_1, \dots$; liên từ $\lnot, \land, \lor, \to, \leftrightarrow$; lượng từ $\forall, \exists$; dấu bằng $=$; dấu ngoặc, dấu phẩy.

**Hạng từ (term)** của σ được định nghĩa đệ quy: biến và hằng là hạng từ; nếu $f$ là ký hiệu hàm $n$-ngôi và $t_1,\dots,t_n$ là hạng từ thì $f(t_1,\dots,t_n)$ là hạng từ.

**Công thức (formula)**: nếu $R$ là quan hệ $n$-ngôi và $t_1,\dots,t_n$ là hạng từ thì $R(t_1,\dots,t_n)$ và $t_1=t_2$ là công thức nguyên tử (atomic formula); đóng dưới $\lnot,\land,\lor,\to,\leftrightarrow$ và $\forall x\,\varphi,\exists x\,\varphi$.

**Biến tự do/biến buộc** (free/bound variable) định nghĩa theo cách chuẩn. **Câu (sentence)** là công thức không có biến tự do.

## B. Cấu trúc (Structure) và Mô hình (Model)

Một **σ-cấu trúc** $\mathcal{M}$ gồm:
- Một tập khác rỗng $|\mathcal{M}|$ (miền/universe);
- Với mỗi hằng $c$: một phần tử $c^{\mathcal M}\in|\mathcal M|$;
- Với mỗi ký hiệu hàm $n$-ngôi $f$: một hàm $f^{\mathcal M}:|\mathcal M|^n\to|\mathcal M|$;
- Với mỗi ký hiệu quan hệ $n$-ngôi $R$: một quan hệ $R^{\mathcal M}\subseteq|\mathcal M|^n$.

**Quan hệ thỏa mãn (satisfaction relation)** $\mathcal M\models\varphi[s]$ (với $s$ là phép gán giá trị cho biến tự do) được định nghĩa quy nạp theo độ phức tạp công thức — đây chính là **định nghĩa chân lý kiểu Tarski (Tarski's definition of truth)**:
- $\mathcal M\models R(t_1,\dots,t_n)[s]$ iff $(t_1^{\mathcal M}[s],\dots,t_n^{\mathcal M}[s])\in R^{\mathcal M}$;
- $\mathcal M\models \lnot\varphi[s]$ iff $\mathcal M\not\models\varphi[s]$; tương tự cho $\land,\lor,\to$;
- $\mathcal M\models\forall x\,\varphi[s]$ iff với mọi $a\in|\mathcal M|$, $\mathcal M\models\varphi[s(x/a)]$; tương tự $\exists$.

Với câu $\varphi$ (không biến tự do), viết $\mathcal M\models\varphi$ ("$\mathcal M$ thỏa mãn/mô hình hóa $\varphi$", hoặc "$\varphi$ đúng trong $\mathcal M$").

**Lý thuyết (theory)** $T$: một tập hợp câu. $\mathcal M$ là **mô hình** của $T$, ký hiệu $\mathcal M\models T$, nếu $\mathcal M\models\varphi$ với mọi $\varphi\in T$.

**Hệ quả ngữ nghĩa (semantic/logical consequence)**: $\Gamma\models\varphi$ iff mọi mô hình của $\Gamma$ đều là mô hình của $\varphi$.

## C. Hệ suy diễn (Deductive calculus)

Cố định một hệ chứng minh (Hilbert-style hoặc natural deduction) gồm tiên đề logic + quy tắc suy diễn (ví dụ *modus ponens*: từ $\varphi$ và $\varphi\to\psi$ suy ra $\psi$; *generalization*). $\Gamma\vdash\varphi$ ("$\varphi$ chứng minh được từ $\Gamma$") nghĩa là tồn tại dãy hữu hạn công thức kết thúc bằng $\varphi$, mỗi phần tử là tiên đề logic, phần tử của $\Gamma$, hoặc suy ra từ các phần tử trước bằng quy tắc suy diễn.

$\Gamma$ **nhất quán (consistent)** nếu không tồn tại $\varphi$ sao cho $\Gamma\vdash\varphi$ và $\Gamma\vdash\lnot\varphi$ (tương đương $\Gamma\nvdash\bot$).

**Định lý Hợp lý (Soundness Theorem)**: Nếu $\Gamma\vdash\varphi$ thì $\Gamma\models\varphi$.

## D. Định lý Đầy đủ của Gödel (1929)

**Định lý (Completeness Theorem).** Với mọi tập câu $\Gamma$ và câu $\varphi$ trong logic bậc nhất: $$\Gamma\models\varphi \iff \Gamma\vdash\varphi.$$
Dạng tương đương (Model Existence): $\Gamma$ có mô hình $\iff \Gamma$ nhất quán.

**Hệ quả — Định lý Compact (Compactness Theorem)**: $\Sigma$ có mô hình $\iff$ mọi tập con hữu hạn của $\Sigma$ có mô hình.

**Định lý Löwenheim–Skolem**: nếu lý thuyết $T$ (ngôn ngữ đếm được) có một mô hình vô hạn, thì $T$ có mô hình thuộc mọi lực lượng vô hạn $\kappa \ge |\mathcal{L}|$.

## E. Số học Peano (PA) và số học Robinson (Q)

Ngôn ngữ số học $\sigma_{PA} = \{0, S, +, \times, <\}$ ($0$: hằng; $S$: hàm 1 ngôi "số liền sau"; $+,\times$: hàm 2 ngôi; $<$: quan hệ 2 ngôi).

**Số học Robinson $Q$**: hữu hạn tiên đề cơ bản, ví dụ $\forall x(Sx\neq 0)$, $\forall x\forall y(Sx=Sy\to x=y)$, $\forall x(x\neq 0\to\exists y(x=Sy))$, cùng các phương trình đệ quy định nghĩa $+,\times$.

**Số học Peano $PA$** $= Q$ + **sơ đồ quy nạp (induction schema)**: với mọi công thức $\varphi(x,\bar y)$,
$$\big(\varphi(0,\bar y)\land\forall x(\varphi(x,\bar y)\to\varphi(Sx,\bar y))\big)\to\forall x\,\varphi(x,\bar y).$$

**Mô hình chuẩn**: $\mathbb N = (\mathbb N, 0, S, +, \times, <)$ với diễn giải thông thường.

## F. Công cụ cho các Định lý Bất toàn

- $T$ gọi là **tiên đề hóa đệ quy được (recursively axiomatizable)** nếu tập mã Gödel của các tiên đề của $T$ là một tập đệ quy (quyết định được bằng thuật toán).
- **Phép đánh số Gödel**: một song ánh tính toán được $\varphi\mapsto\ulcorner\varphi\urcorner\in\mathbb N$ gán mỗi ký hiệu/công thức/dãy công thức (chứng minh) với một số tự nhiên, sao cho các quan hệ cú pháp cơ bản (ví dụ "$n$ là mã một công thức", "$n$ là mã một chứng minh hợp lệ cho công thức mã $m$") là **quan hệ đệ quy** (computable) trên $\mathbb N$.
- **Biểu diễn được (representability)**: quan hệ $R\subseteq\mathbb N^n$ gọi là biểu diễn được trong $T$ nếu tồn tại công thức $\rho(x_1,\dots,x_n)$ sao cho với mọi $\bar a\in\mathbb N^n$: $R(\bar a)\Rightarrow T\vdash\rho(\bar a)$ và $\lnot R(\bar a)\Rightarrow T\vdash\lnot\rho(\bar a)$ (ở đây $\bar a$ là các numeral tương ứng).
- **Bổ đề biểu diễn (Representability Lemma)**: mọi quan hệ đệ quy (và mọi hàm đệ quy) đều biểu diễn được trong $Q$ (do đó trong mọi lý thuyết nhất quán mở rộng $Q$, kể cả $PA$).
- **Vị từ chứng minh được (provability predicate)** $\mathrm{Prov}_T(x)$: công thức biểu diễn quan hệ đệ quy "$x$ là mã của một câu $T$-chứng minh được".
- **Bổ đề đường chéo / Định lý điểm bất động (Diagonal Lemma / Fixed-Point Theorem)**: với mọi công thức $\psi(x)$ (một biến tự do), tồn tại câu $\varphi$ sao cho $$T\vdash \varphi \leftrightarrow \psi(\ulcorner\varphi\urcorner).$$
- **$\omega$-nhất quán ($\omega$-consistency)**: $T$ là $\omega$-nhất quán nếu không tồn tại $\varphi(x)$ sao cho $T\vdash\exists x\,\varphi(x)$ đồng thời $T\vdash\lnot\varphi(\bar n)$ với mọi $n\in\mathbb N$. (*$\omega$-nhất quán $\Rightarrow$ nhất quán, chiều ngược không đúng.*)

## G. Định lý Bất toàn thứ nhất (First Incompleteness Theorem)

Áp dụng Bổ đề đường chéo cho $\psi(x) = \lnot\mathrm{Prov}_T(x)$, ta được câu Gödel $G$ sao cho
$$T\vdash G \leftrightarrow \lnot\mathrm{Prov}_T(\ulcorner G\urcorner).$$

**Định lý (Gödel, 1931 — bản gốc).** Giả sử $T$ là lý thuyết nhất quán, tiên đề hóa đệ quy được, mở rộng $PA$, và $\omega$-nhất quán. Khi đó tồn tại câu $G$ sao cho $T\nvdash G$ và $T\nvdash \lnot G$; hơn nữa $\mathbb N\models G$.

*Phác thảo chứng minh:* Nếu $T\vdash G$, bằng biểu diễn được của quan hệ chứng minh, $T\vdash\mathrm{Prov}_T(\ulcorner G\urcorner)$; kết hợp $T\vdash G\leftrightarrow\lnot\mathrm{Prov}_T(\ulcorner G\urcorner)$ suy ra $T\vdash\lnot G$, mâu thuẫn tính nhất quán $\Rightarrow T\nvdash G$. Vì $T\nvdash G$, quan hệ "không có số nào mã chứng minh của $G$" đúng với mọi $n$ cụ thể, nên $T\vdash\lnot\mathrm{Prov}_T(\bar n,\ulcorner G\urcorner)$ với mọi $n$ (ký hiệu đầy đủ hơn của vị từ chứng minh có tham chiếu đến mã chứng minh); nếu $T\vdash\lnot G$ thì $T\vdash\mathrm{Prov}_T(\ulcorner G\urcorner)$ tức $T\vdash\exists y\,\mathrm{Proof}(y,\ulcorner G\urcorner)$, mâu thuẫn $\omega$-nhất quán $\Rightarrow T\nvdash\lnot G$. $\blacksquare$

**Định lý (Rosser, 1936 — bản cải tiến).** Nếu $T$ chỉ cần **nhất quán** (không cần $\omega$-nhất quán), tiên đề hóa đệ quy được, và diễn giải được $Q$, thì tồn tại câu $R$ (câu Rosser, xây bằng kỹ thuật "chứng minh ngắn nhất") sao cho $T\nvdash R$ và $T\nvdash\lnot R$.

**Phát biểu tổng quát hiện đại**: *Mọi lý thuyết nhất quán, tiên đề hóa đệ quy được, diễn giải được số học Robinson $Q$, đều không đầy đủ (incomplete)*, trong đó: $T$ gọi là **đầy đủ (complete)** nếu với mọi câu $\varphi$ trong ngôn ngữ của $T$, $T\vdash\varphi$ hoặc $T\vdash\lnot\varphi$.

## H. Định lý Bất toàn thứ hai (Second Incompleteness Theorem)

Định nghĩa $\mathrm{Con}(T) := \lnot\mathrm{Prov}_T(\ulcorner 0=1\urcorner)$ — câu số học biểu đạt "T nhất quán".

**Điều kiện khả suy Hilbert–Bernays–Löb**, vị từ $\mathrm{Prov}_T$ cần thỏa (với $T$ đủ mạnh, ví dụ chứa $PA$):
- (D1) Nếu $T\vdash\varphi$ thì $T\vdash\mathrm{Prov}_T(\ulcorner\varphi\urcorner)$;
- (D2) $T\vdash\mathrm{Prov}_T(\ulcorner\varphi\to\psi\urcorner)\to(\mathrm{Prov}_T(\ulcorner\varphi\urcorner)\to\mathrm{Prov}_T(\ulcorner\psi\urcorner))$;
- (D3) $T\vdash\mathrm{Prov}_T(\ulcorner\varphi\urcorner)\to\mathrm{Prov}_T(\ulcorner\mathrm{Prov}_T(\ulcorner\varphi\urcorner)\urcorner)$.

**Định lý (Gödel, 1931).** Nếu $T$ là lý thuyết nhất quán, tiên đề hóa đệ quy được, mở rộng $PA$ (thỏa các điều kiện trên), thì
$$T\nvdash \mathrm{Con}(T).$$

Nói cách khác: nếu $T$ nhất quán thì $T$ không thể tự chứng minh được tính nhất quán của chính nó (và nếu $T\vdash\mathrm{Con}(T)$ thì thực ra $T$ mâu thuẫn).

*Liên hệ với Định lý thứ nhất*: có thể hình thức hóa chứng minh ở mục G bên trong $T$ để được $T\vdash \mathrm{Con}(T)\to G$; do đó nếu $T\vdash\mathrm{Con}(T)$ thì $T\vdash G$, trái với Định lý Bất toàn thứ nhất.

**Định lý Löb (Löb's Theorem, 1955 — tổng quát hóa)**: Nếu $T\vdash \mathrm{Prov}_T(\ulcorner\varphi\urcorner)\to\varphi$ thì $T\vdash\varphi$. (Đặc biệt với $\varphi=\bot$, suy ra lại Định lý Bất toàn thứ hai.)

## I. Hệ quả liên quan (Model Theory)

- Vì $T\nvdash G$ và $T\nvdash\lnot G$, theo Định lý Đầy đủ (mục D): cả $T\cup\{G\}$ lẫn $T\cup\{\lnot G\}$ đều nhất quán, do đó **đều có mô hình**.
- Mô hình của $T\cup\{\lnot G\}$ không đẳng cấu (isomorphic) với $\mathbb N$ — đây chính là nguồn gốc tồn tại các **mô hình phi chuẩn của số học (non-standard models of arithmetic)**: các cấu trúc thỏa mãn mọi tiên đề $PA$, elementarily equivalent với $\mathbb N$ (cùng thỏa mãn đúng những câu bậc nhất giống nhau), nhưng không đẳng cấu với $\mathbb N$, chứa thêm các phần tử "siêu hữu hạn" (nonstandard elements) lớn hơn mọi số tự nhiên chuẩn.
- Hệ quả thêm (Church, 1936): logic bậc nhất là **không quyết định được (undecidable)** — không tồn tại thuật toán xác định $\vdash\varphi$ cho mọi câu $\varphi$ tùy ý (giải quyết âm tính Entscheidungsproblem); $PA$ (và mọi lý thuyết nhất quán đủ mạnh) cũng là lý thuyết không quyết định được.
