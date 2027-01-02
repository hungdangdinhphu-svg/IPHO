# CƠ CHẤT ĐIỂM — THƯ VIỆN CÔNG CỤ CHO VẤN ĐỀ 1 & VẤN ĐỀ 2

**Phạm vi:** Động học · Động lực học · Các định luật bảo toàn · Dao động (trong cơ học chất điểm)
**Mục tiêu:** HSGQG Vật lý (Việt Nam) và IPhO, theo triết lý trong README: *giảm phụ thuộc trực giác bằng cách biến "tìm CHỖ" thành duyệt có hệ thống một thư viện precondition hữu hạn.*
**Phiên bản:** 0.1 (bản đầu, chắc chắn còn sai sót; xem Phần 0 và Phần 9)

---

## PHẦN 0. TUYÊN BỐ TRUNG THỰC, PHẠM VI, CÁCH ĐỌC

### 0.1. Những gì tôi cam kết và không cam kết

Bạn yêu cầu không "lách" và không làm màu. Vì vậy:

1. **Không có thuật toán vạn năng.** Tài liệu này là *thư viện precondition xấp xỉ, hữu hạn, có tổ chức*, đúng như kết luận trong README của bạn. Nó **giảm** vai trò của trực giác chứ **không xóa** được. Ở mỗi công cụ tôi ghi rõ bước nào vẫn cần phán đoán.
2. **Kiểm chứng.** Các công thức dễ sai nhất được tôi kiểm tra bằng sympy/numpy trước khi đưa vào (danh sách ở Phần 9.2). Phần còn lại là kiến thức chuẩn tôi tự kiểm bằng suy dẫn và trường hợp giới hạn, **chưa** chạy code kiểm cho từng dòng.
3. **Không trích đề.** Tôi không có đề HSGQG/IPhO thật để đối chiếu và không muốn bịa nguồn. Mọi ví dụ là *bài dựng lại theo cấu trúc* (ghi rõ), không phải "đề năm X".
4. **Tôi không truy cập được thư mục GitHub bạn nêu** (trang chặn truy cập tự động), nên không biết định dạng file hiện có của bạn. Tài liệu này độc lập; bạn có thể chỉnh định dạng khi đưa vào repo.
5. **Chỗ tôi phải diễn giải hoặc giả định** được gắn nhãn ở Phần 9.1. Đáng chú ý nhất: cụm "Phương pháp/Thuật toán Tọa độ hóa mở rộng" tôi *đoán* nghĩa (xem K7) và bạn nên đối chiếu với ý bạn.

### 0.2. Nhãn độ tin cậy dùng trong tài liệu

| Nhãn | Ý nghĩa |
|---|---|
| **[C]** | Kiến thức chuẩn, đã kiểm bằng suy dẫn / giới hạn (một số có kiểm số, xem 9.2) |
| **[H]** | Heuristic / cách tổ chức của tôi, hữu ích nhưng không phải định lý |
| **[EXT]** | Ngoài đề cương trong ảnh bạn gửi, nhưng cần cho HSGQG/IPhO (ví dụ momen xung lượng chất điểm, Kepler, Lagrange) |
| **[?]** | Tôi chưa chắc hoặc cần bạn đối chiếu |

### 0.3. Phạm vi đã chốt

Theo ảnh bạn gửi, 16 mục chia thành 4 nhóm:

| Nhóm | Mục trong ảnh | Mã công cụ trong tài liệu |
|---|---|---|
| a. Động học | thẳng đều/biến đổi đều · rơi tự do · tròn đều/biến đổi đều · khảo sát bằng phương pháp tọa độ | K1–K8 |
| b. Động lực học | định luật Newton · các lực cơ học · ứng dụng vào bài tập · hệ quy chiếu phi quán tính | D1–D11 |
| c. Bảo toàn | động lượng · công–công suất · cơ năng · va chạm | C1–C9 |
| d. Dao động | DĐĐH cơ bản (v, a) · con lắc đơn/lò xo/vật lý/xoắn · tắt dần–cưỡng bức–cộng hưởng (phương trình vi phân) · DĐĐH chất điểm | O1–O8 |

**Không làm:** động lực học vật rắn (chỉ nhắc ranh giới, và cho mô men quán tính như *dữ kiện đầu vào* khi cần con lắc vật lý/xoắn), chất lưu, sóng, nhiệt, điện từ, tương đối hẹp.

**Điều cần biết về IPhO** (từ syllabus IPhO công khai, bản 2015 và các bản quốc gia dựa trên nó): syllabus có định luật bảo toàn động lượng/momen động lượng/năng lượng, lực quán tính và lực ly tâm cùng thế năng trong hệ quay, cơ học thiên thể (Kepler, năng lượng trên quỹ đạo elip), và ghi rõ rằng đề *không được đòi hỏi* dùng nhiều vi–tích phân hay giải phương trình vi phân, đồng thời đề *có thể chứa khái niệm ngoài syllabus nếu cung cấp đủ thông tin*. Hệ quả cho bạn: **kỹ năng chuyển hóa (Vấn đề 1, 2) quan trọng hơn kỹ thuật giải ODE**, và công cụ "hạng nặng" (Lagrange, ODE tổng quát) là *bonus hợp pháp*, không phải nền tảng. Đề cương HSGQG Việt Nam thay đổi theo năm nên tôi chỉ dựa vào ảnh bạn gửi. **[?]**

### 0.4. Ký hiệu

Vector in **đậm** (**F**, **v**, **a**, **r**); vô hướng in thường. `·` là tích vô hướng, `×` là tích có hướng. Đạo hàm theo thời gian: ẋ, ẍ. ω₀ là tần số riêng; γ = b/(2m) là hệ số tắt; ρ là bán kính cong quỹ đạo. Gia tốc trọng trường g coi là hằng số trừ khi ghi khác.

---

## PHẦN 1. KHUNG HÌNH THỨC ĐỂ "TÌM CHỖ" CÓ HỆ THỐNG

Phần này biến ý tưởng trong README (M = (O,V,L,C,Q,I), họ {Pre(ℓ)}, tìm cặp (ℓ, CHỖ)) thành thứ *có thể duyệt* cho cơ học chất điểm.

### 1.1. Cụ thể hóa mô hình M cho cơ chất điểm

| Thành phần | Nội dung cụ thể trong cơ chất điểm |
|---|---|
| **O** (ontology) | Chất điểm; vật coi như chất điểm (điều kiện: kích thước ≪ mọi độ dài của bài, không quay đáng kể); dây, ròng rọc, lò xo, mặt (nhẵn/nhám, cố định/di động), nêm; hệ quy chiếu; trường (trọng trường, hấp dẫn, quán tính) |
| **V** | Tọa độ tổng quát q_j(t); vận tốc, gia tốc; lực chưa biết (phản lực N, ma sát f, sức căng T); thời gian; các hằng số (m, k, g, μ, e…); *đại lượng cần tìm* |
| **L** | Thư viện công cụ K1–K8, D1–D11, C1–C9, O1–O8 và toán tử tiền xử lý P1–P13, mỗi cái kèm Dom, Pre, Suf, Post, Err (1.2) |
| **C** | Dữ kiện đề; ràng buộc hình học (dây không dãn, tiếp xúc, lăn không trượt); điều kiện đầu/biên; đối xứng; lý tưởng hóa (dây nhẹ, ròng rọc nhẹ, nhẵn) |
| **Q** | Đại lượng cần tìm, dạng đáp án (biểu thức/số/điều kiện tồn tại/cực trị), đơn vị |
| **I** | Ánh xạ diễn giải: từ chữ trong đề sang thực thể O, V, C. **Lỗi lớn nhất thường nằm ở đây** (đọc sai "nhẵn", "không dãn", "va chạm mềm", "bắt đầu trượt"…) |

### 1.2. Bốn thuộc tính của mỗi công cụ ℓ (tách bạch như README yêu cầu)

| Thuộc tính | Nghĩa | Ví dụ với "bảo toàn cơ năng" |
|---|---|---|
| **Dom(ℓ)** | Miền mà định luật *tồn tại/đúng* (bản chất) | Mọi hệ quán tính, tương tác bảo toàn + lực liên kết không sinh công |
| **Pre(ℓ)** | Điều kiện cần *để dùng tại một CHỖ cụ thể* | Trong khoảng [t₁,t₂] mọi lực không thế **không** sinh công tổng cộng |
| **Suf(ℓ)** | Phép thử **kiểm được bằng tay** cho thấy Pre thỏa; đây chính là "dấu hiệu nhận diện CHỖ" | Liệt kê hết lực; lực nào không thế thì chứng minh công bằng 0 (vuông góc dịch chuyển, hoặc ràng buộc tĩnh…) |
| **Post(ℓ)** | Phương trình/ràng buộc mới sinh ra | E₁ = E₂ (một phương trình vô hướng) |
| **Err(ℓ)** | Sai số / mức xấp xỉ nếu Pre chỉ thỏa gần đúng | Bỏ ma sát nhỏ: sai số ~ công ma sát / cơ năng |

**Dom ≠ Pre.** Ví dụ: định luật bảo toàn động lượng có Dom rất rộng (mọi hệ cô lập), nhưng Pre tại một CHỖ cụ thể có thể hẹp (chỉ theo phương ngang, chỉ trong khoảng va chạm). Ngược lại, công thức x = x₀+v₀t+½at² có Dom hẹp (a = hằng số) nhưng Pre tại một CHỖ chỉ là "a không đổi *trên đoạn này*".

### 1.3. "CHỖ" có kiểu: bộ ba (Σ, τ, e)

**Ý tưởng cốt lõi [H].** Trong cơ chất điểm, mọi công cụ đều tác dụng lên một *bộ ba*:

> **CHỖ = (Σ, τ, e)**
> - **Σ** = *hệ được chọn* (một tập chất điểm/vật + lò xo/dây thuộc hay không thuộc hệ)
> - **τ** = *thời điểm hoặc khoảng thời gian/quá trình* (một trạng thái, hay cặp trạng thái đầu–cuối)
> - **e** = *hướng / trục / điểm quy chiếu* (thành phần theo trục nào; momen quanh điểm nào)

Vì Σ, τ, e mỗi cái đều lấy từ một danh sách **hữu hạn và nhỏ** (mục 1.4), số ứng viên (ℓ, CHỖ) hữu hạn và duyệt được. Đó là "duyệt từng pixel" cụ thể hóa cho cơ học. Mỗi công cụ có **kiểu CHỖ** riêng:

| Kiểu | Công cụ điển hình | Cái phải chọn |
|---|---|---|
| **(1 vật, 1 thời điểm, 1 hướng)** | Newton 2 (D1), lực hướng tâm | Vật nào, lúc nào, chiếu lên trục nào |
| **(hệ, khoảng thời gian, 1 hướng)** | Bảo toàn động lượng (C1), xung lượng | Hệ nào, trong khoảng nào, phương nào |
| **(hệ, trạng thái đầu, trạng thái cuối)** | Công–động năng (C3), cơ năng (C4) | Hệ nào, hai trạng thái nào |
| **(hệ, điểm O, khoảng thời gian)** | Momen xung lượng (C7) | O là điểm nào (thường chọn O để **triệt lực chưa biết**) |
| **(điểm/đoạn quỹ đạo)** | Bán kính cong, tọa độ tự nhiên (K5, D6) | Điểm nào trên quỹ đạo |
| **(cặp đối tượng liên kết)** | Ràng buộc động học (K7): dây, tiếp xúc | Sợi dây/điểm tiếp xúc nào |
| **(phương trình chuyển động, vị trí cân bằng)** | Dao động (O1–O8) | Cân bằng nào, tọa độ lệch nào |

### 1.4. Ba danh sách "đặc biệt" để sinh ứng viên CHỖ

**(a) Thời điểm/trạng thái đặc biệt τ** (mỗi cái là ứng viên cho "trạng thái đầu/cuối" hoặc điểm chia giai đoạn)

| # | Trạng thái | Điều kiện toán học sinh ra |
|---|---|---|
| τ1 | Đầu và cuối quá trình | Điều kiện đầu, điều kiện cuối |
| τ2 | Vật dừng tức thời (điểm biên, quay đầu) | v = 0 |
| τ3 | Tốc độ cực trị | dv/dt = 0, tức thành phần **tiếp tuyến** của lực = 0 |
| τ4 | Rời mặt / bắt đầu mất tiếp xúc | N = 0 |
| τ5 | Dây bắt đầu chùng / bắt đầu căng | T = 0 (chùng), hoặc dây thẳng và đủ dài (căng) |
| τ6 | Bắt đầu trượt / dừng trượt | f = μ_s N (sắp trượt); v_rel = 0 (dừng trượt) |
| τ7 | Ngay trước / ngay sau va chạm | Chuyển sang C6; chia giai đoạn |
| τ8 | Lò xo ở độ dài tự nhiên; lò xo dãn/nén cực đại | x = 0; v = 0 |
| τ9 | Hai vật gặp nhau / cách nhau nhỏ nhất | r_A = r_B; **v_rel ⟂ r_rel** |
| τ10 | Đỉnh quỹ đạo / điểm cận–viễn | v_y = 0; **v ⟂ r** |
| τ11 | Vị trí cân bằng / điểm lệch cực đại | F = 0 (∂U/∂q = 0); v = 0 |
| τ12 | Điểm có ràng buộc đổi dạng (dây bắt đầu quấn/thoát vật cản, vật chạm sàn) | Chia giai đoạn (P9) |

**(b) Hệ đặc biệt Σ**

| # | Hệ | Vì sao hữu ích |
|---|---|---|
| Σ1 | Từng vật riêng lẻ | Newton, lực hướng tâm |
| Σ2 | Cả hệ vật nối dây/lò xo (cùng ròng rọc nhẹ) | Triệt sức căng, lực nội |
| Σ3 | Hệ **gồm** lò xo (thế năng đàn hồi thuộc hệ) hoặc **không gồm** (lò xo là ngoại lực) | Chọn cách nào tiện hơn; **không đếm hai lần** |
| Σ4 | Hệ + Trái Đất (thế năng trọng trường thuộc hệ) hoặc lực trọng trường là ngoại lực | Tương tự Σ3 |
| Σ5 | Nêm + vật trên nêm | Triệt phản lực tương tác giữa chúng |
| Σ6 | Hai vật tương tác → chuyển sang chuyển động của **khối tâm** và chuyển động **tương đối** (khối lượng rút gọn) | Bài hai vật (P7) |
| Σ7 | Phần khối lượng "vào/ra" khi khối lượng biến thiên | D8 |

**(c) Hướng/trục/điểm đặc biệt e**

| # | Hướng / điểm | Khi nào |
|---|---|---|
| e1 | Ngang / thẳng đứng | Trọng lực, sàn nhẵn |
| e2 | Dọc dây; dọc mặt nghiêng; vuông góc mặt | Ràng buộc |
| e3 | Tiếp tuyến / pháp tuyến quỹ đạo (t, n) | Chuyển động cong, đổi tốc độ |
| e4 | Hướng tâm / phương vuông góc (r, φ) | Lực xuyên tâm |
| e5 | Đường nối tâm / mặt tiếp tuyến tại điểm va chạm (n, t) | Va chạm |
| e6 | Trục đối xứng của bài | Nơi có bảo toàn (định lý Noether) |
| e7 | Điểm O trên đường tác dụng của lực chưa biết | Chọn O cho momen xung lượng |

### 1.5. Tiêu chí "có ý nghĩa" của một bước (chặt hóa điều kiện (2) trong README)

README nói *Post(ℓ) tạo ra một ràng buộc mới có ý nghĩa*. Tôi đề xuất định nghĩa kiểm được **[H]**:

> Một bước (ℓ, CHỖ) là **có ý nghĩa** nếu phương trình Post của nó
> 1. **độc lập** với các phương trình đã có (không phải tổ hợp tuyến tính/hệ quả của chúng), và
> 2. **hoặc** liên kết ít nhất một ẩn với dữ kiện đã biết, **hoặc** loại được ít nhất một ẩn chưa cần tìm (lực liên kết, thời gian…).

Bước có ý nghĩa nhất là bước **loại được ẩn phiền** mà **không thêm ẩn mới**. Điều này dẫn tới nguyên lý chọn công cụ quan trọng nhất của tài liệu:

### 1.6. Nguyên lý khử ẩn: mỗi định luật bảo toàn là một "máy khử ẩn" **[H]**

Đừng hỏi *"bài này dùng định luật nào?"*. Hãy hỏi *"ẩn nào đang cản mình, và định luật nào khử được nó?"*

| Ẩn phiền | Công cụ khử | Vì sao khử được | Điều kiện (Pre chính) |
|---|---|---|---|
| Nội lực giữa các vật trong hệ | Động lượng (C1), khối tâm (C2) | Nội lực đối nhau, tổng bằng 0 (N3) | Chọn hệ chứa **cả hai** vật tương tác |
| Phản lực pháp tuyến của ràng buộc *tĩnh* | Cơ năng (C4), công (C3) | N ⟂ **v** nên không sinh công | Ràng buộc **không phụ thuộc thời gian**, nhẵn |
| Sức căng dây không dãn | Cơ năng của **cả hệ** (Σ2); ràng buộc hình học | Công tổng của hai đầu dây = 0 | Dây nhẹ, không dãn, không chùng |
| Lực liên kết đi qua điểm O | Momen xung lượng quanh O (C7) | Momen của lực đó quanh O bằng 0 | O nằm trên đường tác dụng của lực |
| Lực xung tại điểm tiếp xúc/dây căng đột ngột | Động lượng/momen xung lượng theo phương/điểm **không có xung ngoại lực** | Xung ngoại lực theo phương đó bằng 0 | Chọn (e, O) đúng (C1, C6) |
| Thời gian t | Công–động năng, cơ năng; hoặc đổi biến v dv = a dx | Phương trình liên hệ trực tiếp v và x | a chỉ phụ thuộc x (K2) |
| Thời gian t **và** vị trí trung gian | Bảo toàn giữa hai trạng thái đầu–cuối | Không cần biết quá trình | Pre của C4 |
| Lực cần biết ở **một thời điểm** | Newton (D1) tại τ đó | Không có công cụ bảo toàn nào cho "lực tức thời" | — |
| Nhiều lực chưa biết trong **cân bằng** | Nguyên lý công ảo (D10) | Phản lực lý tưởng không sinh công ảo | Liên kết lý tưởng |

### 1.7. Kiểm kê ẩn–phương trình (điều kiện Completeness/Closure của README)

Sau mỗi bước ghi hai cột **[H]**:

- **Ẩn:** các thành phần gia tốc/vận tốc/tọa độ chưa biết + mọi lực liên kết chưa biết + các thời điểm chưa biết.
- **Phương trình độc lập:** phương trình động lực (Newton/bảo toàn) + phương trình ràng buộc + điều kiện đầu.

**Đóng kín** khi số phương trình độc lập ≥ số ẩn *và* hệ không suy biến. Một số đếm nhanh thường gặp:

| Tình huống | Ẩn | Phương trình |
|---|---|---|
| Chất điểm, chuyển động phẳng, lực đã biết | a_x, a_y | 2 (Newton) |
| + mỗi dây không dãn / mặt tiếp xúc chưa biết lực | +1 ẩn (T hoặc N) | +1 phương trình ràng buộc hình học |
| + ma sát trượt (mỗi mặt) | +1 ẩn (f) | +1 (f = μN) |
| + ma sát nghỉ (không trượt) | +1 ẩn (f) | +1 ràng buộc (a_rel = 0) |
| Bài va chạm 2 vật 1D | 2 vận tốc sau | 2 (động lượng + hệ số hồi phục e) |
| Bài va chạm 2 vật 2D không ma sát | 4 thành phần sau | 4 (2 thành phần theo t bảo toàn cho từng vật + động lượng theo n + e) |

**Thiếu phương trình?** Quay lại 1.4: còn CHỖ (Σ, τ, e) nào chưa duyệt? **Thừa?** Đó là kiểm tra chéo miễn phí (nếu không nhất quán thì có lỗi mô hình).

### 1.8. Giao thức tổng (thuật toán cho Vấn đề 1 → Vấn đề 2)

```
BƯỚC 0  Đọc đề → viết M = (O,V,L,C,Q,I). Gạch chân từng ràng buộc lý tưởng hóa
        (nhẵn, không dãn, nhẹ, va chạm mềm/đàn hồi…). Ghi Err nếu có xấp xỉ.
BƯỚC 1  Tiền xử lý (Phần 2): chọn hệ quy chiếu, hệ tọa độ, chia giai đoạn theo
        sự kiện, chọn chế độ (dính/trượt, căng/chùng…), không thứ nguyên hóa nếu cần.
BƯỚC 2  Xác định Q → tra bảng "Q → công cụ" (7.1) và bảng "ẩn phiền → công cụ khử" (1.6).
BƯỚC 3  SINH ỨNG VIÊN: với mỗi giai đoạn, liệt kê các CHỖ (Σ, τ, e) (1.4).
        Với mỗi công cụ ℓ ứng viên, chạy phép thử Suf(ℓ) tại từng CHỖ.
        (Đây là bước "brute-force có kiểm soát": ghi ra hết, rồi lọc.)
BƯỚC 4  LỌC: giữ bước "có ý nghĩa" (1.5). Ưu tiên bước khử ẩn mà không thêm ẩn.
BƯỚC 5  CHUYỂN SANG TOÁN (Vấn đề 2): viết Post của từng bước đã chọn theo
        "Chuyển sang Toán" của công cụ đó. Kiểm kê ẩn–phương trình (1.7).
BƯỚC 6  Kiểm tra 7 điều kiện (7.5): thứ nguyên, giới hạn, đối xứng, biên, nhất quán.
        Nếu chưa đóng kín hoặc mâu thuẫn → quay lại BƯỚC 0 (nghi ngờ diễn giải I) hoặc BƯỚC 3.
BƯỚC 7  Xác định "bài toán đích" (7.2) để chuyển cho Vấn đề 3.
```

**Lưu ý trung thực:** BƯỚC 0 (diễn giải) và BƯỚC 1 (chọn hệ quy chiếu/hệ) vẫn cần phán đoán. Tôi cố gắng biến phán đoán đó thành *danh sách kiểm tra* (Phần 2), nhưng không thể chứng minh danh sách là đầy đủ.

**Một quy trình tìm kiếm tốt hơn thay vì chỉ bruteforce thuần chay vốn dễ "tạch" :**

Từ những thông tin mà đề yêu cầu bản thân cần cung cấp (Câu hỏi từ đề) [CHTD1] và những dữ kiện đề cho [DKDC2]. "Phân tích ngược" bằng cách chỉ quan tâm đến những công cụ/phương pháp liên quan đến [CHTD1] và [DKDC2], điều hay là nó không khó và mất nhiều thời gian đâu. Còn về phần Toán học thì tự xử đi.

---

## PHẦN 2. TIỀN XỬ LÝ (PRE-PROCESSING): ĐƯA BÀI VỀ DẠNG ÁP DỤNG ĐƯỢC CÔNG CỤ

Mỗi toán tử P dưới đây có Pre riêng. Chúng chạy **trước** khi chọn K/D/C/O. Quy ước mỗi thẻ: *Việc làm · Pre · Post · Err/Bẫy*.

### P1. Chọn hệ quy chiếu **[C]**
- **Việc làm:** Xác định hệ quán tính nào có thể dùng (thường: mặt đất; hệ khối tâm; hệ gắn với vật chuyển động đều).
- **Pre:** Hệ đứng yên hoặc chuyển động thẳng đều so với hệ quán tính đã biết; v ≪ c.
- **Post:** Newton 2 viết được ở dạng ΣF = ma **không** thêm lực quán tính.
- **Bẫy:** "Mặt đất là quán tính" chỉ xấp xỉ (bỏ tự quay và công quay quanh Mặt Trời): sai số tương đối cỡ ω²R/g ≈ 3·10⁻³ với ly tâm, và hiệu ứng Coriolis khi chuyển động dài/nhanh. Chỉ cần nêu khi đề đặt câu hỏi về Trái Đất quay.

### P2. Đổi hệ quy chiếu Galileo (tịnh tiến thẳng đều) **[C]**
- **Việc làm:** Sang hệ chuyển động với **u** không đổi: **v**' = **v** − **u**, **r**' = **r** − **u**t; gia tốc, lực, khối lượng giữ nguyên.
- **Pre:** **u** = hằng số (nếu **u** đổi → hệ phi quán tính, sang P4/D9).
- **Post:** Có thể biến bài toán phức tạp thành đơn giản: vật đứng yên, hoặc va chạm với vật nặng vô hạn (tường chuyển động) thành va chạm với tường đứng yên.
- **Bẫy:** **Động năng và công không bất biến** khi đổi hệ. **Định lý công–động năng và bảo toàn năng lượng đúng trong mọi hệ quán tính**, nhưng từng con số ΔK khác nhau giữa các hệ. Đừng trộn số liệu của hai hệ.
- **Mẫu dùng:** Phản xạ từ tường/nêm chuyển động với vận tốc **u**: sang hệ tường, phản xạ đàn hồi đổi dấu thành phần pháp tuyến, rồi chuyển ngược: v'_n = −v_n + 2u_n. **[C]**

### P3. Hệ khối tâm (CM) **[C]**
- **Việc làm:** Đặt **R**_cm = Σmᵢ**r**ᵢ/M, sang hệ chuyển động theo khối tâm (quán tính nếu ΣF_ext = 0, nếu không thì phi quán tính với gia tốc **a**_cm).
- **Pre:** ΣF_ext = 0 (khi đó hệ khối tâm là hệ quán tính). Nếu ΣF_ext ≠ 0, hệ khối tâm là phi quán tính với gia tốc **a**_cm: thêm lực quán tính −mᵢ**a**_cm lên mỗi vật (tổng ngoại lực và quán tính lên hệ bằng 0, nên khối tâm đứng yên trong hệ đó).
- **Post:** Tổng động lượng = 0; động năng K = ½M v_cm² + K' (định lý König, xem C3).
- **Mẫu dùng:** Va chạm (cực kỳ hữu ích: đàn hồi = quay vector vận tốc tương đối, độ lớn giữ nguyên), nổ, phân rã, hai vật quay quanh nhau.

### P4. Chọn hệ phi quán tính *có chủ đích* **[C]**
- **Việc làm:** Khi hệ chuyển động có gia tốc **a**₀ không đổi so với hệ quán tính, ta có thể *coi* mọi vật chịu thêm trường −m**a**₀ và dùng g hiệu dụng: **g**_eff = **g** − **a**₀.
- **Pre:** **a**₀ đã biết; nếu hệ quay thì thêm ly tâm, Coriolis (D10).
- **Post:** Bài toán tĩnh/dao động trong hệ đó dùng g_eff; thế năng trong hệ đó U = −m**g**_eff·**r**.
- **Bẫy:** Lực quán tính **không có phản lực** (N3 không áp dụng cho nó). Tính động lượng/năng lượng của hệ thì phải nhất quán *một* hệ, trong hệ phi quán tính **không** dùng "động lượng tổng bảo toàn" như thường lệ mà không xét lực quán tính.
- **Mẫu dùng:** Con lắc trong xe/thang máy: T = 2π√(l/g_eff); mặt phẳng nghiêng đặt trên xe.

### P5. Chọn hệ tọa độ **[C]**
| Hệ | Khi nào chọn | Biểu thức chính |
|---|---|---|
| Descartes (x,y) | Gia tốc/lực hằng số, mặt phẳng phẳng, va chạm với tường thẳng | v = (ẋ,ẏ), a = (ẍ,ÿ) |
| Cực (r,φ) | Lực xuyên tâm, dây/thanh quay quanh điểm, chuyển động xoắn | **v** = ṙ**e**_r + rφ̇**e**_φ; **a** = (r̈ − rφ̇²)**e**_r + (rφ̈ + 2ṙφ̇)**e**_φ |
| Tự nhiên (t,n) | Vật trên quỹ đạo cho trước; cần lực hướng tâm | **a** = s̈**t** + (ṡ²/ρ)**n**; ρ bán kính cong |
| Dọc–vuông góc với mặt nghiêng | Vật trượt trên mặt nghiêng; ném lên/xuống nghiêng | g phân thành g sinα (dọc), g cosα (vuông góc) |
| Cầu/trụ (r,θ,φ) | Ít gặp trong chất điểm phẳng; chuyển động 3D có trục đối xứng | Tham khảo tài liệu Toán |
- **Quy tắc chọn [H]:** Chọn hệ sao cho (i) ràng buộc trở thành một tọa độ hằng số (ví dụ r = R trên vòng), (ii) các lực chưa biết vuông góc với trục ta cần, (iii) lực đã biết có thành phần đơn giản.
- **Bẫy:** Trong tọa độ cực, **e**_r, **e**_φ **đổi hướng theo thời gian**; không được đạo hàm nhầm coi chúng là hằng.

### P6. Chọn/gộp/tách hệ Σ **[H]**
- **Việc làm:** Dùng 1.4(b) liệt kê ứng viên Σ. Chọn Σ theo bảng khử ẩn 1.6.
- **Pre:** Với Σ nhiều vật: mọi vật trong Σ dùng **cùng hệ quy chiếu**; mọi lực phải được xếp đúng vào *nội* hoặc *ngoại* (một lực không đếm cả hai lần).
- **Bẫy điển hình:** (i) Đưa lò xo vào hệ *và* vẫn ghi lực đàn hồi như ngoại lực; (ii) đưa Trái Đất vào hệ *và* vẫn ghi công của trọng lực; (iii) quên rằng khi hệ gồm nêm + vật, ràng buộc *phụ thuộc thời gian* (nêm di động) làm N của từng vật có thể sinh công dù tổng công của cặp (N, N') vẫn bằng 0.

### P7. Bài hai vật → khối tâm + chuyển động tương đối **[C]**
- **Việc làm:** Đặt **R** = (m₁**r**₁ + m₂**r**₂)/M, **r** = **r**₁ − **r**₂; khối lượng rút gọn μ = m₁m₂/(m₁+m₂).
- **Pre:** Chỉ hai vật; lực tương tác chỉ phụ thuộc **r** và hướng theo **r** (hoặc bất kỳ nội lực nào, cho phần khối tâm).
- **Post:** M**R̈** = ΣF_ext; μ**r̈** = **F**₁₂(**r**) (bài một vật với khối lượng μ). Động năng K = ½M V_cm² + ½μ v_rel².
- **Mẫu dùng:** Kepler với khối lượng hữu hạn, dao động hai vật nối bằng lò xo (ω² = k/μ), va chạm.

### P8. Lý tưởng hóa: bảng hệ quả và sai số **[C]**
| Giả thiết đề cho | Hệ quả (Post) | Err / chỗ hết đúng |
|---|---|---|
| Dây nhẹ, không dãn | (i) sức căng **đều** dọc dây (nếu không ma sát với vật khác); (ii) độ dài không đổi → ràng buộc động học; (iii) chỉ kéo, không đẩy (T ≥ 0) | Dây nặng: T thay đổi dọc dây (viết Newton cho từng đoạn nhỏ, xem D2); va chạm/nảy căng đột ngột sinh **xung** (C6) |
| Ròng rọc nhẹ, không ma sát | Sức căng hai phía bằng nhau | Ròng rọc có khối lượng: mô men quán tính (ngoài phạm vi) |
| Mặt nhẵn | Chỉ có N ⟂ mặt, f = 0 | Ma sát nhỏ: Err ~ μ |
| Lò xo nhẹ, tuân theo Hooke | F = k·Δl dọc lò xo; lực hai đầu bằng nhau | Lò xo có khối lượng m_s: khối lượng hiệu dụng ≈ m + m_s/3 (O3) |
| Vật coi là chất điểm | Bỏ kích thước, bỏ quay | Nêu điều kiện: kích thước ≪ độ dài khác; xem "va chạm lệch tâm" ngoài phạm vi |
| Va chạm tức thời | Bỏ lực hữu hạn (trọng lực, ma sát hữu hạn, lực đàn hồi) trong Δt; giữ **xung** | Nếu Δt không đủ nhỏ, sai số ~ F_hữu hạn·Δt/(xung va chạm) |
| Sức cản không khí bỏ qua | g = hằng số, chuyển động parabol | Khi v lớn hoặc vật nhẹ: xem D5 |
| Trái Đất quán tính, g hằng | Newton chuẩn | Độ cao ~R: dùng GMm/r² |
| Bỏ ma sát hai chiều giữa nhiều vật | Bảo toàn cơ năng khả thi (nếu không va chạm mềm) | Cần kiểm tra Pre của C4 |

### P9. Chia giai đoạn theo sự kiện **[H]**
- **Việc làm:** Quét toàn bộ bài theo trục thời gian, đánh dấu mọi **sự kiện** trong 1.4(a): τ2, τ4, τ5, τ6, τ7, τ8, τ12. Mỗi khoảng giữa hai sự kiện liên tiếp là một **giai đoạn** với bộ Pre riêng.
- **Post:** Trong mỗi giai đoạn, dùng đúng công cụ hợp lệ; tại sự kiện, dùng điều kiện nối (liên tục vị trí; vận tốc liên tục hoặc nhảy theo C6).
- **Bảng "giai đoạn → công cụ hợp lệ":**

| Giai đoạn | Công cụ thường dùng | Công cụ **cấm** |
|---|---|---|
| Chuyển động tự do dưới lực bảo toàn | C4 (cơ năng), D1 | — |
| Va chạm/xung tức thời | C1, C7 (theo phương/điểm không có xung ngoại lực), C6 | C4 **cho hệ có va chạm không đàn hồi**; D1 với lực hữu hạn |
| Trượt có ma sát | C3 (công của ma sát), D1, D3 | C4 chưa tính công ma sát |
| Dây căng đột ngột | C1/C7 theo phương không có xung ngoại | C4 (mất năng lượng khi dây căng đột ngột và vật mất thành phần vận tốc dọc dây) |
| Vật rời mặt / bắt đầu bay | K3 | D1 với N (đã bằng 0) |

- **Bẫy:** Quên một sự kiện (ví dụ dây chùng giữa chừng) làm sai cả lời giải. **Duyệt danh sách τ1–τ12 từng dòng.**

### P10. Chọn chế độ, giả sử rồi kiểm tra ("assume–verify") **[C]**
Nhiều bài có nhánh do các **bất đẳng thức** (ma sát nghỉ ≤ μN, T ≥ 0, N ≥ 0). Thuật toán cố định:
1. Liệt kê mọi biến rời rạc: (ma sát mỗi mặt: dính / trượt lên / trượt xuống), (mỗi dây: căng / chùng), (mỗi tiếp xúc: giữ / rời).
2. Chọn một tổ hợp chế độ; giải hệ phương trình tương ứng.
3. **Kiểm tra bất đẳng thức của chế độ đã giả sử** (f ≤ μ_sN nếu dính; T ≥ 0 nếu căng; N ≥ 0 nếu tiếp xúc; v_rel có hướng phù hợp nếu trượt).
4. Nếu vi phạm → đổi tổ hợp, lặp lại. Số tổ hợp hữu hạn, thường ≤ 4.
5. Tập mọi tổ hợp thỏa = nghiệm hợp lệ. Nếu có 2 tổ hợp cùng thỏa → bài chưa xác định (thiếu dữ kiện) hoặc phải xét lịch sử/điều kiện đầu.
- **Post:** Đáp án kèm **điều kiện tồn tại** (ví dụ "chỉ trượt nếu tanα > μ_s").

### P11. Phân tích thứ nguyên và không thứ nguyên hóa **[C]**
- **Việc làm:** Đặt t = τ₀ t̃, x = L x̃ với τ₀, L chọn từ tham số của bài (ví dụ τ₀ = √(m/k), L = A hoặc l).
- **Post:** Phương trình còn ít tham số; tham số không thứ nguyên chính (như γ/ω₀, μ, m/M, gl/v²) cho biết bài thuộc chế độ nào.
- **Pre:** Không cần gì đặc biệt; luôn làm được.
- **Dùng để:** kiểm tra kết quả (thứ nguyên khớp), nhận biết giới hạn, phát hiện tham số quyết định "dạng nghiệm" (ví dụ γ/ω₀ < 1).

### P12. Khai triển và tuyến tính hóa quanh trạng thái tham chiếu **[C]**
- **Việc làm:** Khi biến thiên nhỏ quanh cân bằng: f(q₀+δ) ≈ f(q₀) + f'(q₀)δ + ½f''(q₀)δ² + … Giữ bậc thấp nhất **không triệt tiêu**.
- **Pre:** δ ≪ tỷ số các đại lượng thứ nguyên (góc nhỏ: θ ≪ 1 rad; biên độ ≪ chiều dài).
- **Post:** sinθ ≈ θ, cosθ ≈ 1 − θ²/2, (1+ε)ⁿ ≈ 1 + nε, √(1+ε) ≈ 1 + ε/2; phương trình vi phân phi tuyến → tuyến tính.
- **Err:** Bậc tiếp theo. Với con lắc đơn: sai số tương đối của chu kỳ ≈ θ₀²/16 (O3).
- **Bẫy:** Giữ đúng bậc: phép trừ hai đại lượng gần bằng nhau có thể làm số hạng bậc cao quan trọng. Với thế năng, cần khai triển **đến bậc 2** mới có ω (ω² = U''(q₀)/m).

### P13. Đổi biến độc lập/biến phụ **[C]**
| Từ | Sang | Khi nào | Kết quả |
|---|---|---|---|
| t → x | v dv/dx = a(x) | a phụ thuộc vị trí (lò xo, hấp dẫn) | ½v² = ∫a dx + C (chính là năng lượng) |
| t → v | dv/a(v) = dt; v dv/a(v) = dx | a phụ thuộc vận tốc (sức cản) | Tích phân tách biến |
| t → θ (chuyển động cực) | d/dt = φ̇ d/dφ với φ̇ = L/(mr²) | Lực xuyên tâm | Phương trình quỹ đạo (Binet, C7) |
| r → u = 1/r | u'' + u = −mF(1/u)/(L²u²) | Lực xuyên tâm | Kepler: u'' + u = mk/L² |
| (x,y) → (s, θ) trên đường cong | tọa độ tự nhiên | Vật bị ràng buộc trên đường | Bài một bậc tự do |
| Đặt x' = x − x_eq | Dời gốc về vị trí cân bằng thật | Dao động chịu lực hằng số | Loại số hạng hằng số |

---

## PHẦN 3. ĐỘNG HỌC (a) — K1 đến K8

Mỗi thẻ có: **Kiểu CHỖ · Nội dung · Pre · Suf (dấu hiệu) · Post · Trình tự cố định (V1) · Chuyển sang Toán (V2) · Bẫy · Nâng cao.**

---

Bạn có thể đang ảo giác nặng về Vector đó, hãy xem thử cái này: <img width="1141" height="722" alt="image" src="https://github.com/user-attachments/assets/fd46c379-15b6-448f-950f-28a8708ff29b" />



### K1. Chuyển động thẳng đều / biến đổi đều (gia tốc hằng, một trục) **[C]**

- **Kiểu CHỖ:** (1 vật, 1 khoảng thời gian hoặc 2 trạng thái, 1 trục).
- **Nội dung:**
  - v() = v₀ + at    {Vận tốc tức thời}
  - x() = x₀ + v₀t + ½at²    {Hàm tọa độ}
  - v² − v₀² = 2a(x − x₀)    {với v là vận tốc lúc sau, v_0 là vận tốc ban đầu}
  - x − x₀ = ½(v₀ + v)t      {Công thức quãng đường theo vận tốc trung bình}
  - Đều: a = 0, x() = x₀ + vt.
- **Dom:** Mọi chuyển động thẳng có gia tốc hằng.
- **Pre (tại CHỖ):** a **không đổi theo trục** suốt đoạn đang xét (không có sự kiện τ nào làm đổi lực trong đoạn).
- **Suf:** Dùng D1 chiếu lên trục: nếu *mọi* lực thành phần theo trục là hằng số trong đoạn → Pre thỏa. Nếu có lực thay đổi (lò xo, cản, ma sát đổi chiều) → **không** áp dụng, sang K2.
- **Post:** 5 biến (Δx, v₀, v, a, t), **chỉ 2 phương trình độc lập**. Cần biết 3 biến để tìm 2 biến còn lại.
- **Trình tự cố định (V1 "tìm chọn công thức"):**
  1. Chọn chiều dương của trục, ghi dấu cho v₀, a, Δx.
  2. Ghi 5 biến; đánh dấu *biết* (3), *cần tìm* (1–2), *không quan tâm* (1).
  3. Chọn công thức **không chứa** biến "không quan tâm":

| Biến vắng | Công thức |
|---|---|
| Δx | v = v₀ + at |
| v | Δx = v₀t + ½at² |
| t | v² = v₀² + 2aΔx |
| a | Δx = ½(v₀ + v)t |
| v₀ | Δx = vt − ½at² |

- **Chuyển sang Toán (V2):** Đại số bậc nhất/bậc hai. Bài nhiều giai đoạn: nối bằng *v liên tục và x liên tục* tại sự kiện.
- **Bẫy:**
  - Quãng đường ≠ độ dời khi vật đổi chiều: quãng đường = ∫|v|dt; **chia tại τ2 (v = 0)** rồi cộng.
  - "Chậm dần đều" nghĩa là **a ngược chiều v**, không phải "a < 0" (phụ thuộc trục).
  - "Giây thứ n": Δx trong [n−1, n] = v₀ + a(n − ½) (không phải v₀ + an).
  - Từ trạng thái nghỉ, quãng đường các khoảng thời gian liên tiếp bằng nhau tỉ lệ 1 : 3 : 5 : …
- **Nâng cao:** Bài "gặp nhau": x_A(t) = x_B(t) là phương trình bậc hai theo t. **Tồn tại gặp nhau ⇔ Δ ≥ 0** *và* nghiệm t > 0 nằm trong khoảng hợp lệ. Có thể có hai lần gặp.
- **Đồ thị:** Độ dốc của x–t là v; độ dốc của v–t là a; **diện tích dưới v–t** là độ dời; diện tích dưới a–t là Δv. Bài đồ thị thường giải nhanh hơn bằng hình học.

---

### K2. Chuyển động một chiều với gia tốc **không hằng** **[C]**

- **Kiểu CHỖ:** (1 vật, khoảng thời gian, 1 trục) với tính chất "a phụ thuộc đúng một biến".
- **Nội dung (ba trường hợp):**

| a phụ thuộc | Phương trình | Kết quả |
|---|---|---|
| t | dv = a(t)dt; dx = v dt | v = v₀ + ∫a dt; x = x₀ + ∫v dt |
| **x** | **v dv = a(x) dx** | ½v² − ½v₀² = ∫a dx (đây chính là **năng lượng**), rồi t = ∫dx/v |
| **v** | dv/a(v) = dt; v dv/a(v) = dx | t = ∫dv/a(v); x = ∫v dv/a(v) |

- **Pre:** Chuyển động một chiều (hoặc đã tách thành phần); a là hàm **một** biến (nếu a(x, v) → không tách được, sang O5 hoặc số).
- **Suf (nhìn vào lực):** Ngoại lực theo thời gian (kéo theo lịch trình) → a(t). Lò xo, hấp dẫn, lực thế → a(x). Lực cản → a(v).
- **Trình tự cố định (V1):** (1) Viết a = F/m theo D1; (2) xem F phụ thuộc biến nào; (3) chọn dạng tách biến tương ứng; (4) nếu Q **không cần t** mà a(x) → dùng ½v² (nhanh nhất).
- **Chuyển sang Toán (V2):** Tích phân tách biến, thêm hằng số theo điều kiện đầu.
- **Mẫu dùng (đã kiểm):**
  - Cản tuyến tính (F = −bv): v = v₀e^{−bt/m}; quãng đường dừng hữu hạn **x = mv₀/b**.
  - Cản bậc hai (F = −cv²): 1/v = 1/v₀ + ct/m; x = (m/c)·ln(1 + cv₀t/m) (**không giới hạn**); v(x) = v₀e^{−cx/m}.
- **Bẫy:** Quên hằng số tích phân; chia cho v khi v = 0 (mất nghiệm đứng yên); dấu của lực cản (luôn ngược v, dùng sgn(v)).

---

### K3. Rơi tự do và chuyển động ném (gia tốc g hằng, hai trục) **[C]**

- **Kiểu CHỖ:** (1 vật, khoảng thời gian sau khi rời tay/bắn, 2 trục vuông góc).
- **Nội dung:**
  - x = x₀ + v₀cosθ·t; y = y₀ + v₀sinθ·t − ½gt².
  - Quỹ đạo: y = x tanθ − (g x²/(2v₀²))(1 + tan²θ).
  - Đỉnh: t = v₀sinθ/g; H = v₀²sin²θ/(2g). Tầm xa cùng độ cao: R = v₀²sin2θ/g.
  - **Parabol an toàn (bao hình):** y = v₀²/(2g) − g x²/(2v₀²).
  - **Tốc độ tối thiểu để trúng điểm (x, y):** v₀² = g(y + √(x² + y²)); khi đó tanθ = v₀²/(gx).
  - **Ném lên mặt nghiêng góc β** (θ đo từ phương ngang): R = 2v₀²cosθ sin(θ−β)/(g cos²β); cực đại tại θ = π/4 + β/2, **R_max = v₀²/(g(1 + sinβ))**. Xuống dốc: β → −β, R_max = v₀²/(g(1 − sinβ)).
- **Pre:** (i) Sau khi rời tay chỉ còn trọng lực; (ii) g hằng (độ cao ≪ R_Trái Đất); (iii) hệ quy chiếu quán tính, hoặc dùng g_eff; (iv) vật coi là chất điểm.
- **Suf:** Nhận ra "sau thời điểm bắn, không còn tương tác" hay "vật rơi, chỉ chịu trọng lực".
- **Trình tự cố định (V1):**
  1. Chọn trục (P5): ngang–đứng, hoặc **dọc–vuông góc mặt nghiêng** khi có mặt nghiêng.
  2. Viết x(t), y(t).
  3. Liệt kê **điều kiện CHỖ** (từ 1.4a): đích (x*, y*); đỉnh (v_y = 0); chạm mặt (y = f(x)); trạng thái đặc biệt (v ⟂ mặt…).
  4. Mỗi điều kiện cho một phương trình; khử t (từ phương trình theo x) hoặc khử góc (dùng 1 + tan²θ).
  5. Đếm ẩn–phương trình (1.7).
- **Chuyển sang Toán (V2):**
  - Ẩn là góc → phương trình bậc hai theo **u = tanθ**: (gx²/(2v₀²))u² − xu + (y + gx²/(2v₀²)) = 0.
  - Có nghiệm ⇔ Δ ≥ 0 (đây chính là điều kiện tồn tại nghiệm và cho đường bao).
  - Hai nghiệm u ↔ hai quỹ đạo (nếu cùng độ cao thì góc bù nhau).
- **Kỹ thuật mạnh:**
  - **Mặt nghiêng:** dùng tọa độ dọc nghiêng, g phân thành (g sinβ dọc, g cosβ vuông góc). Thời gian bay của vật ném lên nghiêng: t = 2v_⊥/(g cosβ), với v_⊥ là thành phần vận tốc vuông góc mặt.
  - **Hệ rơi tự do (P4):** hai vật chỉ chịu trọng lực thì trong hệ gắn với một vật, vật kia chuyển động **thẳng đều** với **r**_A − **r**_B = (**v**_A0 − **v**_B0)t. Đây là lý do "khỉ và thợ săn": đạn ngắm thẳng vào khỉ trúng khỉ khi khỉ buông rơi.
- **Bẫy:**
  - Mặt nghiêng: nhầm góc ném đối với phương ngang hay mặt nghiêng.
  - Bỏ nghiệm thứ hai của phương trình bậc hai theo tanθ.
  - Dùng công thức tầm xa R = v₀²sin2θ/g khi độ cao đầu và cuối **khác nhau**.
- **Nâng cao [EXT]:** Nảy nhiều lần với hệ số hồi phục e (dãy thời gian/tầm xa là cấp số nhân, xem C6). Có sức cản (D5): không còn parabol.

---

### K4. Chuyển động tròn (đều và biến đổi đều) **[C]**

Tọa độ cực polar coordinates $(r(t), \theta(t))$ là một hệ tọa độ tổng quát trên mặt phẳng, còn K4 trong ảnh là một bài toán/mô hình chuyển động bị ràng buộc (quỹ đạo tròn có bán kính $R$ không đổi, nên chỉ còn 1 biến vị trí độc lập là góc $\theta(t)$).

**Lưu ý quan trọng:** Đừng có quen tay mà tự ý chèn thêm dấu vector vào quỹ đạo cong, hãy biết phân biệt giữa tốc độ/vận tốc. Vector chỉ cho tuyến tính.

- **Kiểu CHỖ:** (1 vật, thời điểm/khoảng, hệ (t, n)).
- **Nội dung:**
  - ω = θ̇; v = ωR; T = 2π/ω; f = 1/T.
  - **a_n = v²/R = ω²R** (hướng tâm); **a_t = dv/dt = Rα**; a = √(a_n² + a_t²).
  - Đều: a_t = 0 (**vẫn có a_n**). Biến đổi đều: α = hằng: ω = ω₀ + αt; θ = θ₀ + ω₀t + ½αt²; ω² − ω₀² = 2αΔθ. Số vòng N = Δθ/2π.
- **Pre:** Quỹ đạo tròn bán kính R = hằng (do ràng buộc). Nếu không tròn hoặc R đổi → K5.
- **Suf:** Có dây/thanh/vòng/mặt giữ khoảng cách đến một tâm cố định.
- **Trình tự cố định (V1):** (1) Xác định tâm và R; (2) tách gia tốc thành a_n, a_t; (3) nếu bài yêu cầu lực → D6; (4) nếu bài yêu cầu thời điểm gặp → dùng điều kiện dưới.
- **Chuyển sang Toán (V2):** Gặp nhau trên đường tròn: **θ_A(t) = θ_B(t) + 2πk, k ∈ ℤ** (giữ **họ nghiệm**, không lấy k = 0 vội). Hai vật cùng chiều quay: thời gian giữa hai lần gặp liên tiếp T_gặp = 1/|1/T_A − 1/T_B|. Ngược chiều: 1/T_gặp = 1/T_A + 1/T_B.
- **Bẫy:** Nhầm ω với f (thiếu 2π); quên rằng chuyển động tròn đều **có** gia tốc; áp dụng a_n = v²/R cho quỹ đạo không tròn (phải dùng ρ, K5).
- **Nâng cao [EXT]:** Tâm chuyển động (bánh xe lăn): v = v_tâm + ω × r' (cộng vận tốc, K6). Điểm trên vành bánh lăn không trượt vẽ **xycloid**: x = R(φ − sinφ), y = R(1 − cosφ); tại điểm cao nhất v = 2v_tâm, tại điểm tiếp đất v = 0.

**Lưu ý, đoạn bên dưới hãy để ý kỹ, vì cách quy ước ký hiệu không giống tôi từng nói ở trên:**

**Từ VLTN của Thầy Năng:** Lý do vì sao lại có gia tốc (hướng tâm, tiếp tuyến) dù v là hằng số? Câu trả lời đó là câu hỏi thiếu chặt chẽ, bởi vì nó là vector v chứ không phải v, vector v có hướng và độ lớn, kể cả vector gia tốc, vì chúng đều là vector (véc-tơ). Chúng ta đạo hàm vector v thì kết quả trả về sẽ là vector "không", tức là vẫn có gia tốc.

Còn lý do tại sao lại có vector gia tốc a_t và a_n? Tại vì vốn dĩ chỉ có duy nhất một vector gia tốc a. Nhưng vì nó là một vector, ta hoàn toàn có thể **phân tích** (Rất giống với phân tích lực mà ta hay dùng) nó thành 2 vector thành phần a_t, a_n;

Nhưng có một sự khác biệt cực kỳ tinh tế mà bạn cần nắm rõ để không bị "tẩu hỏa nhập ma" khi lên Đại học: Lý do phải tách a ra làm 2 thật ra vẫn còn, và nó tinh tế: Vì gia tốc đặc trưng cho sự thay đổi của vận tốc. Mà vận tốc v là vector, nó có 2 thuộc tính: Độ lớn (tốc độ nhanh/chậm) và Phương chiều (hướng bay). 

Sự thay đổi về độ lớn của vận tốc sinh ra a_t (gia tốc tiếp tuyến). Sự thay đổi về hướng của vận tốc sinh ra a_t (gia tốc pháp tuyến).

Toán: Khi bạn đạo hàm vector vận tốc v = v * t (với t là vector đơn vị tiếp tuyến, bạn nên xem K5 để hiểu thêm) ta có được kết quả sau:

vector a = vector a_t * t + vector a_n * n    (Với n là vector đơn vị pháp tuyến);

Nhưng hãy nhớ, khi phân tích lực vector F ở lớp 10, bạn được tự do chọn hệ trục (thường là trục Ox nằm ngang, Oy thẳng đứng, hoặc Ox song song mặt phẳng nghiêng). Nhưng khi phân tích gia tốc a thành a_t và a_n, bạn KHÔNG ĐƯỢC TỰ CHỌN HỆ TRỤC. Hệ trục ở đây là hệ trục tự nhiên, nó bị ép buộc bởi hình dáng của quỹ đạo tại điểm đó; Nói chung cũng phức tạp, bạn chỉ nên hiểu lý do vì sao lại có gia tốc là ôk.

Cơ mà nếu vẫn còn câu hỏi rằng thế tại sao ở Vật Lý 10, người ta phải đẻ ra 2 cái a_n, a_t thì.... Bạn thử dùng hệ trục tọa độ Descartes (ở lớp 10 thì là Oxy) rồi không cho cái a đó thành a_n, a_t đi xem, rồi sau đó làm lại với a_n, a_t xem coi cái nào nhanh hơn với Định Luật 2 Newton, good luck:)

---

### K5. Chuyển động cong tổng quát: thành phần tiếp tuyến–pháp tuyến, tọa độ cực, bán kính cong **[C]**

- **Kiểu CHỖ:** (1 điểm trên quỹ đạo, 1 thời điểm, hệ (t, n) hoặc (r, φ)).
- **Nội dung:**
  - **v** = ṡ**t**; **a** = s̈**t** + (ṡ²/ρ)**n**.
  - **ρ = v²/a_n = v³/|v × a|**. Cho y = y(x): ρ = (1 + y'²)^{3/2}/|y''|.
  - Cực: **v** = ṙ**e**_r + rφ̇**e**_φ; **a** = (r̈ − rφ̇²)**e**_r + (rφ̈ + 2ṙφ̇)**e**_φ.
  - Tốc độ diện tích: dA/dt = ½r²φ̇ (nối với C7).
- **Pre:** Quỹ đạo khả vi hai lần; ρ ≠ 0. Với cực: r ≠ 0.
- **Suf:** Đề hỏi *"bán kính cong"*, *"gia tốc hướng tâm tại điểm"*, *"lực hướng tâm tại điểm"*; hoặc lực và tốc độ tại điểm đã biết mà quỹ đạo chưa biết → suy ρ.
- **Trình tự cố định (V1):** (1) Tại điểm quan tâm, tính **a** (từ D1) và **v**; (2) tách a_n = **a**·**n** = |**a** × **v**|/v; (3) ρ = v²/a_n.
- **Chuyển sang Toán (V2):** Phép chiếu vector; nếu có quỹ đạo tường minh, đạo hàm bậc 1, 2.
- **Mẫu dùng:** Parabol ném xiên: a_n = g cosα_loc (α_loc là góc của **v** với phương ngang tại điểm đó), do đó ρ = v²/(g cosα_loc); **tại đỉnh**: ρ = v_x²/g = v₀²cos²θ/g.
- **Bẫy:** Dùng R hình học thay ρ; quên rằng chỉ **thành phần pháp tuyến** của lực tạo a_n; nhầm dấu khi chiều của **n** hướng về phía lõm.

Sự thật: Nếu tọa độ cực có r = const (hằng số) thì nó sẽ thành chuyển động tròn ở Vật Lý 10.

---

### K6. Vận tốc tương đối, cộng vận tốc, đuổi bắt **[C]**

- **Kiểu CHỖ:** (cặp đối tượng, khoảng thời gian, không gian vector).
- **Nội dung:**
  - **v**_A = **v**_B + **v**_{A/B} (B chuyển động tịnh tiến đối với A); gia tốc tương tự.
  - **Khoảng cách gần nhất** của hai điểm chuyển động thẳng đều: đặt **r**₀ = vị trí tương đối lúc t = 0, **u** = vận tốc tương đối.
    - t* = −(**r**₀·**u**)/u² (nếu t* < 0 thì gần nhất tại t = 0).
    - d_min = |**r**₀ × **u**|/|**u**| (hai chiều: |x₀u_y − y₀u_x|/u).
    - Va chạm nếu d_min ≤ R₁ + R₂ (hai vật cầu bán kính R₁, R₂).
  - **Thuyền qua sông** (vận tốc thuyền so với nước v, dòng u, rộng d): thời gian ngắn nhất d/v (hướng ⟂ bờ). Nếu v < u, **độ trôi nhỏ nhất** khi **v**_{thuyền/nước} ⟂ **v** thực, cosα = −v/u và độ trôi = d√(u² − v²)/v. Nếu v > u, có thể sang thẳng góc (sinα = u/v).
- **Pre:** Hệ B **tịnh tiến** (không quay) so với A; nếu quay, thêm Coriolis (D10).
- **Suf:** Có "dòng", "gió", "tàu chuyển động", "thang máy"; hoặc đề hỏi khoảng cách gần nhất/thời điểm gặp của hai vật chuyển động đều.
- **Trình tự cố định (V1):** (1) Chọn hệ đơn giản nhất (P2), thường là hệ một trong hai vật; (2) tính **u** và **r**₀; (3) áp dụng công thức d_min hoặc điều kiện gặp.
- **Chuyển sang Toán (V2):** Cực tiểu hóa hàm bậc hai |**r**₀ + **u**t|² theo t.
- **Đuổi bắt (pursuit) [EXT]:** Ràng buộc là *hướng*: vận tốc của vật đuổi luôn hướng tới mục tiêu. Tốc độ thay đổi khoảng cách r giữa hai vật: ṙ = −v_đuổi + v_mt·cosφ, với φ là góc giữa **v**_mục tiêu và đường nối (chiều từ vật đuổi ra mục tiêu). Nên viết trong **tọa độ cực gắn với mục tiêu** (hoặc hệ mục tiêu nếu nó chuyển động thẳng đều). Bài này thường cần biến đổi riêng từng trường hợp, tôi không đưa công thức tổng quát.
- **Bẫy:** Đảo dấu vận tốc tương đối; dùng cộng vận tốc khi hệ B quay; quên điều kiện t* > 0.

---

### K7. Tọa độ hóa mở rộng: ràng buộc động học **[C]**, cách đặt tên **[?]**

> **Ghi chú diễn giải [?]:** Cụm "Phương pháp/Thuật toán Tọa độ hóa Mở rộng" trong README tôi hiểu là: *gán tọa độ cho mọi điểm quan trọng, viết mọi ràng buộc thành phương trình tọa độ rồi đạo hàm theo thời gian.* Nếu ý bạn khác, hãy cho tôi biết; phần thuật toán dưới đây vẫn đúng bất kể tên gọi.

- **Kiểu CHỖ:** (cặp/nhóm đối tượng liên kết: dây, thanh cứng, điểm tiếp xúc, đường dẫn).
- **Nội dung / Thuật toán ALG-K7:**
  1. Chọn hệ trục cố định. Đặt tọa độ (x_i, y_i) hoặc tọa độ suy rộng q_i cho **mọi điểm quan trọng**: mỗi vật, đầu dây, tâm ròng rọc, điểm tiếp xúc, đầu thanh.
  2. **Liệt kê MỌI ràng buộc** (duyệt từng đối tượng nối):

| Loại | Phương trình |
|---|---|
| Dây không dãn (căng) | Σ (độ dài các đoạn) = hằng |
| Thanh cứng / khoảng cách cố định | (x_A−x_B)² + (y_A−y_B)² = L² |
| Điểm nằm trên đường/mặt cho trước | f(x, y) = 0 (hoặc y = h(x)) |
| Tiếp xúc giữ (không xuyên, không rời) | khoảng cách đến mặt = 0 (theo P10: N ≥ 0) |
| Lăn không trượt | v_điểm tiếp xúc = 0 ⇒ v_tâm = ωR |

  3. **Bậc tự do:** f = 2N − (số ràng buộc độc lập) (mặt phẳng).
  4. Chọn f tọa độ độc lập; biểu diễn phần còn lại qua chúng.
  5. **Đạo hàm lần 1** cho ràng buộc vận tốc; **lần 2** cho ràng buộc gia tốc, **có số hạng phụ**.
     - Thanh cứng: Δ**r**·Δ**v** = 0 (tức **thành phần vận tốc dọc thanh bằng nhau**); Δ**r**·Δ**a** + |Δ**v**|² = 0.
  6. Nối với D1: gia tốc trong Newton chính là các đạo hàm tọa độ ở bước 5.
- **Quy tắc rút gọn (đều suy ra từ ALG-K7):**
  - Dây qua ròng rọc cố định: tốc độ (gia tốc) hai đầu bằng nhau theo chiều dây.
  - **Ròng rọc động** (dây vòng qua nó, hai nhánh thẳng đứng): độ dài dây ở hai nhánh là (x_C − y₁) + (x_C − y₂) = hằng, với x_C là tọa độ tâm ròng rọc, y₁, y₂ là tọa độ hai điểm mà dây rời khỏi nhánh (đo cùng chiều dương, chẳng hạn xuống). Suy ra **x_C = (y₁ + y₂)/2 + hằng** và a_C = (a₁ + a₂)/2. Ví dụ: một đầu dây buộc trần (y₁ cố định), đầu kia vắt qua ròng rọc cố định nối vật A treo: 2x_C + x_A = hằng ⇒ a_A = −2a_C.
  - Tổng quát: nếu Σ ℓ_i = hằng thì **Σ ±a_i = 0** (dấu theo chiều dài đoạn tăng/giảm).
  - **Điểm tiếp xúc giữa hai vật cứng:** thành phần vận tốc **pháp tuyến** bằng nhau (giữ tiếp xúc).
- **Pre:** Ràng buộc **holonomic** dạng f(q, t) = 0. Dây chỉ là đẳng thức khi **căng**; khi chùng là bất đẳng thức ℓ ≤ L (P10).
- **Suf:** Có bất kỳ thứ gì *nối*, *ép*, *dẫn* các đối tượng với nhau.
- **Chuyển sang Toán (V2):** Hệ đại số **tuyến tính** cho các gia tốc/vận tốc ẩn; kết hợp với Newton thành hệ đóng kín (1.7).
- **Bẫy:**
  - Dây quấn nhiều đoạn (quên đoạn nào tham gia độ dài).
  - Ròng rọc động: thiếu một ràng buộc.
  - Đạo hàm bậc hai của ràng buộc phi tuyến **bỏ số hạng |Δ**v**|²** (chính là hướng tâm tương đối).
  - Nhầm dấu chiều dương giữa các đoạn dây.
- **Nâng cao [EXT]:** **Tâm quay tức thời** (vật cứng phẳng): vận tốc mọi điểm ⟂ đường nối tới tâm quay tức thời; dựng từ ràng buộc "thành phần dọc thanh bằng nhau". Ranh giới với động học vật rắn: tôi không đi sâu.

---

### K8. Bài toán cực trị và bao hình trong động học **[C/H]**

- **Kiểu CHỖ:** (1 tham số tự do λ — góc, thời gian, hướng, vận tốc — và một đại lượng cần tối ưu).
- **Công cụ:**
  - **(a)** Đạo hàm: dF/dλ = 0 (kiểm bằng đạo hàm hai hoặc biên).
  - **(b)** **Discriminant:** khi điều kiện chạm là phương trình bậc hai theo λ (như K3): Δ ≥ 0 ⇒ miền tồn tại; Δ = 0 ⇒ biên (bao hình).
  - **(c)** **Hình học:** đường tiếp xúc (quỹ đạo tiếp xúc với đường mục tiêu ⇒ nghiệm kép).
  - **(d)** **Bao hình:** họ F(x, y; λ) = 0 ⇒ khử λ từ F = 0, ∂F/∂λ = 0.
  - **(e)** **Nguyên lý thời gian nhỏ nhất (Fermat, dạng động học):** đường đi nhanh nhất qua hai vùng có tốc độ v₁, v₂ thỏa sinθ₁/v₁ = sinθ₂/v₂.
- **Suf:** Đề hỏi "lớn nhất", "nhỏ nhất", "điều kiện để…", "vùng an toàn", "góc tối ưu".
- **Trình tự cố định (V1):** (1) Xác định tham số tự do λ; (2) viết điều kiện chạm/mục tiêu thành phương trình theo λ; (3) chọn (a)–(e); (4) kiểm biên miền.
- **Chuyển sang Toán (V2):** Bài Toán cực trị/bất đẳng thức; đôi khi dùng AM–GM.
- **Mẫu dùng (đã kiểm):** v₀² ≥ g(y + √(x² + y²)) (tốc độ tối thiểu); R_max trên mặt nghiêng; parabol an toàn.
- **Bẫy:** Nghiệm tối ưu nằm ngoài miền (t < 0, góc ngoài khoảng); quên xét biên; Δ ≥ 0 chỉ bảo đảm nghiệm *thực*, còn cần *hợp lý vật lý* (t > 0, chưa chạm đất trước…).

---

## PHẦN 4. ĐỘNG LỰC HỌC (b) — D1 đến D11

---

https://share.gemini.google/DkOlThcDlSZf

### Bổ sung.

Trong Động lực học chất điểm, Phương trình ràng buộc (Constraint Equation) là linh hồn của bài toán, tôi đánh giá nó là thứ khó nhằn nhất nhưng 1 khi giải được thì coi như xong.

Để viết được phương trình ràng buộc cho mọi bài toán Động lực học chất điểm (không chỉ ròng rọc) cho một HQC bất kỳ mà bạn chọn, hãy áp dụng method sau:

PHƯƠNG PHÁP: "HÌNH HỌC HÓA - ĐẠO HÀM HÓA"

Bước 1: Xác định loại ràng buộc (Nhận diện "xiềng xích")

Trước khi viết toán, hãy nhìn vào hệ thống và tự hỏi: "Cái gì đang giới hạn chuyển động của các vật?"

Có 3 loại ràng buộc phổ biến trong Động lực học chất điểm:

Ràng buộc khoảng cách không đổi: Tổng khoảng cách giữa các vật là hằng số.

Ràng buộc bề mặt: Vật bị "giam" trên một quỹ đạo hình học xác định.

Ràng buộc tiếp xúc (kiểu như bánh xe không trượt): Vận tốc dài liên hệ với vận tốc góc.

Bước 2: Chọn HQC và Hệ tọa độ 

Hãy nên nhớ rằng II Newton và các định luật vật lý của Newton nó chỉ ổn với HQC Quán tính, còn nếu là HQC phi quán tính thì lực quán tính sẽ phải được thêm vào.

Chọn HQC: Bạn muốn quan sát từ đâu? (Mặt đất, ròng rọc, hay một vật đang chuyển động hay gì đó?).

Chọn hệ tọa độ: Tùy vào hình học bài toán mà chọn;

Quy ước dấu: Chọn một chiều dương nhất quán. (Ví dụ: hướng xuống là dương);

Bước 3: Viết phương trình Vị trí (Hình học thuần túy)

Đây là bước quan trọng nhất. Hãy tạm quên lực đi. Chỉ dùng hình học để viết mối quan hệ giữa tọa độ của các vật.

Ví dụ ròng rọc: Tổng chiều dài dây = khoảng cách từ vật 1 đến ròng rọc + khoảng cách từ vật 2 đến ròng rọc.

L = (y1 - y_r) + (y2 - y_r) = hằng số

Ví dụ mặt phẳng nghiêng: Vật bị giam trên mặt phẳng có góc nghiêng α. Mối quan hệ giữa tọa độ x và y là:

y = x * tan(α)

Ví dụ con lắc: Vật bị giam trên đường tròn bán kính L. Mối quan hệ giữa x và y là:

x² + y² = L²

Bước 4: Đạo hàm theo thời gian (Động học hóa)

Đây là phép thuật biến Hình học thành Động học. Đạo hàm 2 lần phương trình vị trí theo thời gian (t) để biến tọa độ (y) thành vận tốc (v) và gia tốc (a).


Well... hãy thành thạo K7 và Cộng Vận Tốc/Cộng Gia Tốc.

Và hãy hiểu về việc sau:

+) Cho nhiều hệ trục tọa độ (các mốc khác nhau) cùng thể loại trong cùng 1 bản vẽ

+) 1 Bản vẽ sẽ thống nhất 1 hệ trục tọa độ.

Kết hợp: https://github.com/hungdangdinhphu-svg/IPHO/blob/main/folders/from22.07.2026/In-house%20files/To%C3%A1n/Thu%E1%BA%ADt%20to%C3%A1n%20h%C3%B3a%20%26%20T%E1%BB%95ng%20qu%C3%A1t%20h%C3%B3a/Geometry/To%C3%A0n%20b%E1%BB%99%20c%C3%B4ng%20th%E1%BB%A9c%20h%C3%ACnh%20h%E1%BB%8Dc%20(kh%C3%B4ng%20ph%E1%BA%A3i%20Gi%E1%BA%A3i%20T%C3%ADch)%20c%E1%BA%A7n%20thi%E1%BA%BFt%20cho%20HSGQG.md


### D1. Định luật Newton và thuật toán "quét biên" (vẽ lực) **[C]** + thuật toán **[H]**

- **Kiểu CHỖ:** (1 vật, 1 thời điểm, 1 hướng).
- **Nội dung:**
  - N1: tồn tại hệ quán tính (định nghĩa hệ quán tính).
  - N2: **ΣF** = d**p**/dt = m**a** (m không đổi).
  - N3: **F**_AB = −**F**_BA (hai lực đặt lên **hai vật khác nhau**). Dạng mạnh: hai lực còn cùng đường nối (lực xuyên tâm).

https://github.com/hungdangdinhphu-svg/IPHO/blob/main/folders/from22.07.2026/Notes/My-Notebooks/%E1%BA%A2nh%20vui%20v%E1%BA%BB/1795078008175_624727258039481647_4547468469833986719_acc0d520c365042d675c03cbbe463fe5.jpg

  Bẫy kinh điển: Trong cực kỳ nhiều bài toán chỉ có thể xác định phản lực N theo II Newton, vì N không hiển nhiên có độ lớn bằng P.

  Trong các bài tĩnh học cơ bản trên mặt phẳng nghiêng, hãy nhớ rằng sẽ là vô lý nếu vector phản lực N có độ lớn là lớn hơn so với vector trọng lực P, nó chỉ có thể bằng hoặc nhỏ hơn nhé. Mặc dù điều này rất hẹp (không đúng khi tổng quát hơn), nhưng cho ta thấy rằng chúng ta cần để ý đến HƯỚNG và ĐỘ LỚN của các lực, tuân thủ các định luật nền tảng và các giá trị, thông tin, dữ liệu để tránh sai ngu =)))
  
  - Nguyên lý chồng chất lực.
- **Dom:** Hệ quán tính, v ≪ c, chất điểm.
- **Pre (tại CHỖ):** (i) đang dùng hệ quán tính, hoặc đã thêm đủ lực quán tính (D9, D10); (ii) khối lượng không đổi (nếu đổi, sang D8); (iii) đã **liệt kê đầy đủ** lực.
- **Suf:** Bất kỳ khi có vật và lực. Nhưng D1 là công cụ **tốn ẩn nhất** (mỗi lực liên kết chưa biết là một ẩn); dùng khi các công cụ khử ẩn ở 1.6 không đủ, hoặc khi cần *lực tức thời*.
- **Trình tự cố định ALG-D1 (V1 + V2):**
  1. Chọn **một vật** (Σ1); vẽ riêng vật đó.
  2. **QUÉT BIÊN:** đi vòng quanh biên của vật (như quét pixel). *Mỗi chỗ tiếp xúc với vật khác cho một lực:*

| Loại tiếp xúc | Lực | Hướng | Ẩn |
|---|---|---|---|
| Mặt | Pháp tuyến N (đẩy vật) | ⟂ mặt, hướng ra khỏi mặt | 1 (N ≥ 0) |
| Mặt (nhám) | Ma sát f | Dọc mặt | 1 (hoặc = μN nếu trượt) |
| Dây | Sức căng T | Dọc dây, hướng ra khỏi vật | 1 (T ≥ 0) |
| Lò xo | Đàn hồi | Dọc lò xo | 0 nếu biết độ biến dạng |
| Vật đẩy/kéo chủ động | F cho trước | — | 0 |

  3. **QUÉT TRƯỜNG:** trọng lực m**g** (luôn), hấp dẫn, lực quán tính nếu hệ phi quán tính.
  4. Ghi hướng giả định cho lực chưa biết (dấu đại số của kết quả sẽ cho biết đúng/sai).
  5. **Chọn trục** để *loại* phản lực chưa biết khỏi một phương trình: chiếu lên phương **vuông góc** với lực ẩn khi có thể.
  6. Viết ΣF_e = m a_e cho từng trục.
  7. Thêm ràng buộc K7 (liên hệ gia tốc), N3 (nối lực giữa các vật, không thêm ẩn mới).
  8. Đếm ẩn–phương trình (1.7). Kiểm bất đẳng thức chế độ (P10: N ≥ 0, T ≥ 0, |f| ≤ μ_sN).
- **Chuyển sang Toán (V2):** Hệ phương trình đại số (tuyến tính theo gia tốc và lực).
- **Chiến lược hệ nhiều vật nối:** (1) chọn Σ = **cả hệ** theo phương dây để tìm gia tốc chung (sức căng nội bị triệt); (2) **cô lập từng vật** để tìm T, N.
- **Bẫy:**
  - **"Lực hướng tâm" không phải một lực mới**; đó là *tổng* các lực theo phương hướng tâm (không vẽ thêm).
  - N3: hai lực của cặp tác dụng lên hai vật khác nhau nên **không triệt tiêu** trên cùng vật.
  - Vẽ "lực đà", "lực chuyển động" (không tồn tại).
  - Chiều dương không thống nhất giữa các vật/trục.
  - Ma sát: hướng ngược **chuyển động tương đối** (hoặc xu hướng).
- **Nâng cao:** Với hệ nhiều vật: **ΣF_ext = M a_cm** (C2) cho phép bỏ qua mọi lực nội. Lực vuông góc với **v** không sinh công (nền tảng cho C3).

---

### D2. Liên kết: dây, ròng rọc, phản lực **[C]**

- **Kiểu CHỖ:** (1 dây hoặc 1 điểm tiếp xúc).
- **Nội dung:**
  - **Dây nhẹ không dãn:** sức căng đều dọc dây (nếu không tiếp xúc nhám với vật khác); chỉ kéo (T ≥ 0); giữ độ dài (K7).
  - **Ròng rọc nhẹ, không ma sát trục:** sức căng hai phía bằng nhau. (Ròng rọc có khối lượng: (T₁ − T₂)R = Iα, thuộc vật rắn nên ngoài phạm vi.)
  - **Dây nặng đồng chất** (khối lượng dài λ): T thay đổi dọc dây; viết Newton cho phần tử dm = λds. Dây treo tĩnh: T(s) = λgs (s tính từ đầu tự do).
  - **Dây vắt qua trụ cố định nhám** (công thức Euler–Eytelwein/"capstan"): **T_lớn = T_nhỏ·e^{μφ}**, với φ là góc ôm (rad). Đúng khi dây **sắp trượt** hoặc đang trượt đều; khi dây đứng yên có thể T_lớn/T_nhỏ ≤ e^{μ_sφ}. Trụ nhẵn: T đều.
- **Pre:** "Dây nhẹ" nghĩa là m_dây ≪ khối lượng vật *và* gia tốc không quá lớn; kiểm bằng T·ẩn.
- **Suf:** Có dây, chuỗi, ròng rọc, xích.
- **Trình tự cố định (V1):** Với mỗi dây: (1) Có khối lượng? (2) Có tiếp xúc nhám với vật khác? (3) Căng hay chùng (τ5, P10)? Với mỗi ròng rọc: (4) nhẹ? (5) trục không ma sát? (6) cố định hay động (K7)?
- **Chuyển sang Toán (V2):** Sức căng là ẩn đại số; dây nặng cho phương trình vi phân theo s; capstan cho phương trình dT/dφ = μT (tích phân tách biến).
- **Bẫy:** Coi sức căng hai phía ròng rọc bằng nhau khi ròng rọc **có** ma sát trục hay có khối lượng; quên rằng dây chỉ **kéo**: nếu nghiệm T < 0 thì dây chùng (đổi chế độ P10).

---

### D3. Ma sát **[C]**

- **Kiểu CHỖ:** (1 mặt tiếp xúc, 1 trạng thái).
- **Nội dung:**
  - **Nghỉ:** |f| ≤ μ_sN; hướng ngược **xu hướng trượt**.
  - **Trượt:** f = μ_kN; hướng ngược **vận tốc tương đối** của hai bề mặt.
  - **Góc ma sát φ_m:** tanφ_m = μ. Phản lực toàn phần **R** = N + f luôn nằm **trong nón ma sát** (góc lệch so với pháp tuyến ≤ φ_m).
  - Vật trên mặt nghiêng α: nằm yên nếu tanα ≤ μ_s. Trượt xuống: a = g(sinα − μ_k cosα).
  - **Lực kéo nhỏ nhất** để kéo đều vật trên mặt ngang: **F_min = μmg/√(1 + μ²)** khi hướng kéo hợp với phương ngang góc θ có tanθ = μ (F kéo lên trên).
  - **Nhiệt do ma sát:** Q = μ_kN·s_rel (s_rel = quãng đường **trượt tương đối**).
- **Pre:** Có tiếp xúc (N ≥ 0). μ_s, μ_k hằng, không phụ thuộc tốc độ hay diện tích (theo mô hình đề cho).
- **Suf:** Có bề mặt nhám tiếp xúc.
- **Trình tự cố định ALG-D3 (P10, tối đa 2^k tổ hợp cho k mặt):**
  1. Với mỗi mặt: **giả sử dính**, giải hệ với f là ẩn.
  2. Kiểm **|f| ≤ μ_sN**.
  3. Nếu vi phạm: đổi sang **trượt**, f = μ_kN (hướng theo v_rel dự kiến), giải lại; kiểm v_rel đúng hướng đã giả sử.
  4. Với nhiều mặt, lặp qua các tổ hợp (mặt 1 dính/trượt × mặt 2 dính/trượt × …) đến khi có tổ hợp nhất quán.
- **Chuyển sang Toán (V2):** Hệ đại số + các bất đẳng thức của chế độ; đáp án kèm **điều kiện** (ví dụ F ≤ …).
- **Mẫu dùng (đã tự kiểm bằng D1):** Vật m đặt trên vật M, sàn nhẵn, ma sát nghỉ μ_s giữa hai vật.
  - Lực F kéo vật **dưới** M theo phương ngang: hai vật không trượt tương đối ⇔ **F ≤ μ_s(M + m)g**.
  - Lực F kéo vật **trên** m: hai vật không trượt ⇔ **F ≤ μ_s m g (M + m)/M**.
- **Bẫy:**
  - Nhầm μ_s và μ_k.
  - Ma sát nghỉ có thể **cùng chiều** chuyển động của vật (băng chuyền, xe tăng tốc).
  - Nhầm N ≠ mg khi có lực xiên/nghiêng.
  - Trượt là so với **bề mặt kia**, không phải so với đất.
  - Coi ma sát nghỉ là tỏa nhiệt. Nếu không có trượt tương đối thì không tỏa nhiệt; ma sát nghỉ vẫn có thể sinh công dương lên vật này và công âm lên vật kia, tổng của cặp bằng 0.

  Lưu ý về lực ma sát: Lực ma sát giữa m_1 và m_2 là một cặp lực - phản lực (Định luật III Newton). Khi bạn xét m_2, nó là F_ms2 hướng sang trái; Khi xét m_1, nó là F'_ms1 hướng sang phải (kéo m_1 đi theo);

Nếu bạn đi bộ về phía trước, chân bạn đẩy mặt đất ra sau $\rightarrow$ ma sát hướng về phía trước (giúp bạn tiến lên). Nếu bạn đặt một cái hộp lên băng chuyền đang chạy sang phải, cái hộp chuyển động sang phải so với mặt đất, nghĩa là lực ma sát lại đang đẩy nó cùng chiều chuyển động của nó!

---

### D4. Lực đàn hồi, lò xo **[C]**

- **Kiểu CHỖ:** (1 lò xo, 1 trạng thái biến dạng).
- **Nội dung:**
  - F = k|l − l₀|, hướng đưa lò xo về l₀.
  - **Ghép nối tiếp:** 1/k = Σ1/k_i. **Song song:** k = Σk_i.
  - **Cắt lò xo:** đoạn chiếm tỉ lệ f chiều dài có k' = k/f.
  - Thế năng đàn hồi ½k(Δl)².
  - **Lò xo có khối lượng m_s** (dao động chậm, lò xo đồng đều): khối lượng hiệu dụng **m + m_s/3** (đã kiểm: ∫½(m_s/L)(ẋs/L)²ds = m_sẋ²/6).
- **Pre:** Biến dạng trong giới hạn Hooke; lò xo nhẹ (lực hai đầu bằng nhau); dây đàn hồi chỉ kéo (chùng → lực 0, sự kiện τ8/τ5).
- **Suf:** Có lò xo/dây co giãn.
- **Trình tự cố định (V1):** (1) Xác định l₀; (2) đặt tọa độ **từ vị trí cân bằng tĩnh** (P13): trọng lực và lực đàn hồi tĩnh triệt nhau ⇒ chỉ còn −kx; (3) kiểm lò xo không bị nén quá mức (dây chùng: chia giai đoạn).
- **Chuyển sang Toán (V2):** Phương trình m ẍ = −kx (O1).
- **Mẫu dùng:** Hai vật m₁, m₂ nối lò xo: ω² = k/μ (P7), μ = m₁m₂/(m₁ + m₂).
- **Bẫy:** Nhầm độ giãn với chiều dài lò xo; k ghép sai; lò xo cắt: k **tăng** khi đoạn ngắn hơn; hai vật nối lò xo có **hai** gia tốc khác nhau.

---

### D5. Lực cản (chuyển động trong môi trường) **[C]**

- **Kiểu CHỖ:** (1 vật, khoảng thời gian, trục theo v).
- **Nội dung:**
  - **Cản tuyến tính** F = −bv: v = (mg/b)(1 − e^{−bt/m}) khi rơi từ nghỉ; **v_t = mg/b**; hằng số thời gian m/b.
  - **Cản bậc hai** F = −cv|v|: **v_t = √(mg/c)**; v = v_t·tanh(gt/v_t); độ cao rơi y = (v_t²/g)·ln cosh(gt/v_t); v(y) = v_t√(1 − e^{−2gy/v_t²}).
  - **Tuyến tính tách được hai trục** (chuyển động ném có cản tuyến tính: x(t) và y(t) độc lập); **bậc hai thì không tách**.
- **Pre:** Đề cho dạng lực cản (không suy đoán).
- **Suf:** "Lực cản tỉ lệ với v (hoặc v²)".
- **Trình tự cố định (V1):** (1) Vận tốc giới hạn tìm **không cần ODE**: đặt a = 0 ⇒ v_t; (2) cần v(t) hoặc v(x) ⇒ K2 (đổi biến, tách biến).
- **Chuyển sang Toán (V2):** ODE tách biến bậc nhất.
- **Bẫy:** Hướng cản luôn **ngược v** (dùng −b**v**, không −b|v|); v_t đạt **tiệm cận** (không đạt hữu hạn thời gian); nhầm dạng cản.

---

### D6. Chuyển động cong: lực hướng tâm và tiếp tuyến **[C]**

- **Kiểu CHỖ:** (1 vật, 1 điểm trên quỹ đạo, hệ (t, n)).
- **Nội dung:** **ΣF_n = mv²/ρ** (hướng vào tâm cong), **ΣF_t = m dv/dt**.
- **Pre:** Xác định đúng tâm cong (K5); hệ quán tính.
- **Suf:** Vật đi trên quỹ đạo cong (vòng, cầu, nón, cua, dây quay).
- **Trình tự cố định ALG-D6:**
  1. Xác định điểm quan tâm và **tâm cong** (hướng **n**).
  2. **Chiếu** mọi lực lên **n** (hướng tâm dương) và **t**.
  3. Viết Σ(lực hướng vào tâm) − Σ(lực hướng ra) = mv²/ρ.
  4. Nếu cần v: lấy từ **năng lượng** (C4) giữa trạng thái đã biết và điểm đó; sau đó thay v vào phương trình hướng tâm để tìm lực (chuỗi công cụ **Năng lượng → v → Newton hướng tâm → lực**).
  5. Kiểm điều kiện chế độ: N ≥ 0, T ≥ 0 (τ4, τ5).
- **Mẫu dùng (đã kiểm):**
  - Con lắc đơn: T = mg cosθ + mv²/l; kết hợp v² = 2gl(cosθ − cosθ₀) ⇒ **T = mg(3cosθ − 2cosθ₀)**.
  - **Con lắc nón:** cosθ = g/(ω²l) (ω² = g/(l cosθ)).
  - **Đường cua nghiêng góc α, không ma sát:** tanα = v²/(gR). Có ma sát: v²_max = gR(tanα + μ)/(1 − μ tanα), v²_min = gR(tanα − μ)/(1 + μ tanα).
  - **Vòng xiếc bán kính R** (vật chất điểm, nhẵn): v_đỉnh² ≥ gR ⇒ v_đáy² ≥ 5gR; thả từ nghỉ ở độ cao h so với đáy: **h ≥ 5R/2**.
  - **Dây** quay tròn thẳng đứng: v_đáy² ≥ 5gl; **thanh cứng**: v_đáy² ≥ 4gl (chỉ cần v_đỉnh ≥ 0).
  - **Trượt trên bán cầu (nhẵn):** rời mặt tại **cosθ = 2/3** (θ đo từ đỉnh).
- **Bẫy:** Dùng R hình học thay ρ; nhầm dấu hướng tâm/ly tâm; quên rằng tại điểm N = 0 vật chuyển sang chuyển động ném (K3).

---

### D7. Lực hấp dẫn và trường hấp dẫn **[C]**

- **Kiểu CHỖ:** (2 vật hoặc 1 vật và trường).
- **Nội dung:**
  - F = GMm/r². g(h) = GM/(R + h)² ≈ g(1 − 2h/R).
  - **Vệ tinh tròn:** v² = GM/r; T² = 4π²r³/(GM).
  - **Vỏ cầu đồng chất:** bên trong lực bằng 0; bên ngoài như khối lượng tập trung tại tâm. **Trong cầu đặc đồng chất** (r < R): g(r) = GMr/R³ (dao động điều hòa qua đường hầm xuyên tâm: ω² = g/R, T ≈ 84 phút).
- **Pre:** Vật đối xứng cầu hoặc chất điểm.
- **Suf:** Có hai thiên thể/vệ tinh, hoặc "độ cao lớn", "vệ tinh", "đường hầm".
- **Trình tự cố định (V1):** (1) Chọn Σ; (2) **quỹ đạo tròn**: D1 hướng tâm; **quỹ đạo tổng quát**: C4 và C7 (Kepler); (3) g biến thiên: dùng thế năng −GMm/r chứ không dùng mgh.
- **Bẫy:** Dùng mgh ở độ cao ~R; nhầm khối lượng "hiệu dụng" trong cầu rỗng/đặc; nhớ Trái Đất quay khi hỏi "trọng lượng" (D10).

---

### D8. Khối lượng biến thiên **[C] + thuật toán [H]**

- **Kiểu CHỖ:** (hệ cố định gồm khối lượng tại t và phần sắp vào/ra, khoảng dt, hướng).
- **Nội dung:** **F = m dv/dt** *không* áp dụng trực tiếp khi khối lượng đổi. Dạng đúng:

> **m d**v**/dt = F_ext + (dm/dt)(u − v)**

với dm/dt là tốc độ đổi khối lượng của vật (âm khi phóng ra), **u** là vận tốc (trong hệ quán tính) của phần khối lượng bị thêm vào/tách ra.
- **Hệ quả:**
  - **Nhận khối lượng đang nằm yên** (u = 0): F_ext = d(mv)/dt.
  - **Tên lửa** (vận tốc phóng khí so với tên lửa là −u_rel, u_rel > 0 theo chiều ngược chuyển động): **m dv/dt = u_rel·|dm/dt| + F_ext**; không trọng lực: **Δv = u_rel ln(m₀/m)**; có trọng lực đều (bay lên thẳng đứng): v = u_rel ln(m₀/m) − gt.
  - **Xích thả từ nghỉ, treo thẳng đứng, đầu dưới sát mặt bàn, rơi tự do xuống bàn** (mắt xích dừng ngay khi chạm bàn): lực bàn = **3λgx** (x là chiều dài đã nằm trên bàn): gồm λgx (trọng lượng phần trên bàn) và λv² = 2λgx (đổi động lượng).
- **Pre:** Xác định **rõ hệ** và vận tốc phần vào/ra trong hệ quán tính.
- **Trình tự cố định (V1):** (1) Chọn hệ **cố định về mặt vật chất tại t** (gồm phần chính + phần dm sắp vào/ra); (2) viết p(t + dt) − p(t) = F_ext·dt; (3) chuyển thành d**p**/dt; (4) chiếu.
- **Bẫy:** Dùng **bảo toàn cơ năng** khi có va chạm mềm/mắt xích dừng đột ngột (mất năng lượng); áp dụng F = m dv/dt sai; nhầm hệ quy chiếu của **u**.

https://github.com/hungdangdinhphu-svg/IPHO/tree/main/folders/from22.07.2026/Notes/My-Notebooks/T%C3%AAn%20l%E1%BB%ADa%20Meshchersky%20C%C6%A1%20h%E1%BB%8Dc

---

### D9. Hệ quy chiếu chuyển động có gia tốc tịnh tiến **[C]**

- **Kiểu CHỖ:** (hệ quy chiếu với gia tốc a₀).
- **Nội dung:** Lực quán tính F_qt = −m**a**₀ (không có phản lực). **g_eff = g − a₀**. Thế năng của lực quán tính (a₀ hằng): U = m**a**₀·**r**; cùng với trọng lực: U = −m**g**_eff·**r**.
- **Pre:** Biết **a₀ của hệ** (không phải của vật đang xét).
- **Suf:** Vật/hệ đặt trong xe, thang máy, nêm có gia tốc cho trước hoặc dễ tính.
- **Trình tự cố định (V1):** (1) Xác định a₀; (2) tính g_eff (vector); (3) làm bài trong hệ đó như trường g_eff (K3, D6, O3).
- **Mẫu dùng:** Trọng lượng biểu kiến trong thang máy gia tốc a hướng lên: N = m(g + a). Con lắc trong xe gia tốc a: cân bằng nghiêng tanφ = a/g; chu kỳ 2π√(l/√(g² + a²)). Mặt nghiêng trên xe: g_eff.
- **Bẫy:** Nếu **a₀ chưa biết** (nêm bị vật đẩy): không dùng hệ này ngay; viết Newton cho nêm trong hệ quán tính trước (thêm ẩn a₀). Lực quán tính **không** có cặp N3.

---

### D10. Hệ quy chiếu quay: lực ly tâm, Coriolis **[C]**

- **Kiểu CHỖ:** (hệ quay với trục và ω xác định).
- **Nội dung:** Trong hệ quay đều tốc độ góc **ω**, phương trình cho vật có vận tốc **v'** so với hệ quay:

> m**a'** = **F** − 2m **ω** × **v'** − m **ω** × (**ω** × **r'**)

  - **Ly tâm:** F_cf = mω²r_⊥ (hướng ra xa **trục**, r_⊥ là khoảng cách đến **trục**); thế năng U_cf = −½mω²r_⊥².
  - **Coriolis:** F_C = −2m**ω**×**v'** (⟂ **v'** nên **không sinh công**).
  - Nếu ω đổi: thêm −m(d**ω**/dt)×**r'**.
- **Hệ quả:**
  - **Bảo toàn "năng lượng hiệu dụng" trong hệ quay đều:** E' = ½mv'² + U(r) − ½mω²r_⊥² = hằng (nếu U đứng yên trong hệ quay).
  - **Trái Đất quay:** g_eff = g − ω×(ω×R); rơi tự do từ độ cao h lệch về phía **đông** một đoạn d = (1/3)ωcosλ√(8h³/g) (λ là vĩ độ; đã kiểm số).
- **Pre:** Xác định trục quay và ω; hệ quay có ω hằng (hoặc thêm số hạng Euler).
- **Suf:** Vật chuyển động trên/trong vật quay; vật nằm yên trên đĩa quay; bài Trái Đất quay; đề nói "quan sát trong hệ quay".
- **Nên dùng khi nào [H]:** Nếu vật **đứng yên hoặc chuyển động đơn giản** trong hệ quay ⇒ bài **tĩnh** trong hệ quay (dễ). Nếu vật chuyển động phức tạp trong hệ quán tính, dùng **tọa độ cực trong hệ quán tính** (P5) thường an toàn hơn.
- **Trình tự cố định (V1):** (1) Xác định trục, ω; (2) có thể thêm F_cf, F_C; (3) chọn phương chiếu (dọc bán kính/vuông góc).
- **Mẫu dùng (đã kiểm):**
  - **Hạt trượt nhẵn trên thanh quay đều** (thanh vuông góc trục): r̈ = ω²r ⇒ r = Ae^{ωt} + Be^{−ωt}; phản lực N = 2mω ṙ (Coriolis cân bằng bởi N).
  - **Hạt trên vòng bán kính R quay quanh trục thẳng đứng với ω:** θ̈ = sinθ(ω²cosθ − g/R); cân bằng mới cosθ₀ = g/(Rω²) (tồn tại nếu ω² > g/R); dao động nhỏ: **ω_dđ² = ω² − g²/(R²ω²)**.
- **Bẫy:** Cộng ly tâm vào Newton ở **hệ quán tính**; lấy khoảng cách đến tâm thay vì đến **trục**; sai dấu Coriolis; quên rằng **F_C không sinh công** nhưng làm đổi hướng và đòi phản lực.
- **Ghi chú syllabus [?]:** IPhO nêu lực quán tính, ly tâm, thế năng trong hệ quay, và có ghi "cộng gia tốc không có số hạng Coriolis; nhận ra khi nào Coriolis bằng 0". Hiểu là *không bắt buộc nhớ công thức Coriolis*, nhưng cần biết khi nào nó hiện diện và khi nào bị cân bằng bởi phản lực.

---

### D11. Cân bằng tĩnh và nguyên lý công ảo (chất điểm) **[C], phần công ảo [EXT]**

https://chat.deepseek.com/share/9kzz7uc3zxscduzxt2

https://share.gemini.google/CUvdfOvCxM9N

- **Kiểu CHỖ:** (1 hệ ở trạng thái cân bằng, một dịch chuyển ảo).
- **Nội dung:**
  - ΣF = 0. **Ba lực** cân bằng: đồng quy, tam giác lực khép kín; định lý Lami: F₁/sin α₁ = F₂/sin α₂ = F₃/sin α₃ (α_i là góc đối diện).
  - **Công ảo:** với liên kết **lý tưởng**, cân bằng ⇔ **ΣF_i^{(chủ động)}·δ**r**_i = 0** với mọi dịch chuyển ảo tương thích với ràng buộc.
  - **Cân bằng bảo toàn:** dU/dq = 0; **ổn định** nếu d²U/dq² > 0.
- **Pre:** Liên kết lý tưởng (nhẵn); δ**r** tương thích với ràng buộc tại thời điểm "đóng băng".
- **Suf:** Nhiều vật liên kết, cần tìm góc/lực cân bằng mà không cần các phản lực.
- **Trình tự cố định ALG-D11:** (1) Chọn tọa độ suy rộng q; (2) cho δq nhỏ, tính δ**r**_i theo δq; (3) viết Σ**F**_i·δ**r**_i = Q_q δq; (4) Q_q = 0.
- **Bẫy:** Đưa ma sát vào như phản lực lý tưởng; δ**r** ≠ chuyển động thực khi ràng buộc phụ thuộc thời gian.

---

### Bảng "kiểu bài ứng dụng" → chuỗi công cụ (mục "Ứng dụng định luật Newton và các lực cơ học vào bài tập") **[H]**

| Kiểu bài | Chuỗi công cụ | Điểm mấu chốt |
|---|---|---|
| Mặt phẳng nghiêng + ma sát | P5 (dọc–vuông góc) → D1 → D3 (P10) | Kiểm f ≤ μ_sN trước khi coi là trượt |
| Atwood, ròng rọc (động) | K7 (ràng buộc) → D1 mỗi vật → D2 | Tìm gia tốc chung bằng Σ = cả hệ, rồi cô lập |
| Hai vật chồng lên nhau | D1 mỗi vật → D3 (P10) | Điều kiện không trượt là bất đẳng thức |
| Vật trên nêm **di động** | K7 (a_rel và A) + D1 (vật, nêm); **hoặc** C1 (ngang) + C4 | Kiểm N ≥ 0; ràng buộc phụ thuộc thời gian |
| Xe, thang máy gia tốc | D9 → g_eff | Xác định a₀ **của hệ** |
| Cua nghiêng, vòng xiếc, cầu lồi | D6 + C4 | Năng lượng cho v; hướng tâm cho lực; N ≥ 0 |
| Trượt trên bán cầu / vật rời mặt | C4 + D6 + (τ4: N = 0) | Sau rời mặt: K3 |
| Dây trượt/dây nặng trên bàn | C2 (khối tâm) hoặc D2 (dây nặng); chú ý D8 nếu va chạm mềm | Cơ năng không bảo toàn khi mắt xích dừng |
| Lò xo + vật | D4 → O | Đặt gốc tại cân bằng tĩnh |
| Rơi có cản | D5 + K2 | v_t: đặt a = 0 |
| Đĩa quay / vật nằm yên trên vật quay | D10 (hoặc D6 ở hệ quán tính) | Trục quay đúng; f_ms nghỉ cung cấp hướng tâm |
| Nhiều vật nối + lực nội | C2 hoặc D1 (Σ = cả hệ rồi cô lập) | Triệt nội lực bằng N3 |

---

## PHƯƠNG TRÌNH LIÊN KẾT

Phương trình liên kết. Tạo mối liên hệ giữa các ẩn số, mở đường cho phương trình động lực học, nếu không dùng được bảo toàn hay gì đó.

Liên kết Holonomic (Liên kết tích phân được): Là liên kết chỉ phụ thuộc vào tọa độ vị trí và thời gian, có dạng \(f(r_1, r_2, ..., r_n, T) = 0\).

Liên kết Non-holonomic (Liên kết không tích phân được): Là liên kết phụ thuộc cả vào vận tốc (vi phân tọa độ) mà không thể đưa về dạng tọa độ thuần túy, có dạng \(f(r, \dot{r}, T) = 0\).


Phương trình Lagrange loại 1 (Dùng Nhân tử Lagrange - Lagrange Multipliers)



Nguyên lý D'Alembert & Dời chỗ ảo (Virtual Work), Công thức cốt lõi: \(\sum (F_i - m_i a_i) \cdot \delta r_i = 0\).


Ma trận liên kết và Vi phân toàn phần (Dành cho liên kết hình học phức tạp)


Tọa độ suy rộng + Lagrangian. Chọn vị trí nêm là \(x\), vị trí vật đối với nêm là \(y\). Viết \(L = T - V\) rồi đạo hàm là ra kết quả.



---

## PHẦN 5. CÁC ĐỊNH LUẬT BẢO TOÀN (c) — C1 đến C9

Nhắc lại nguyên lý ở 1.6: **mỗi định luật bảo toàn là một máy khử ẩn.** Vì vậy mỗi thẻ ở đây có mục "Suf-test" dưới dạng thuật toán kiểm điều kiện, đây là nơi phép "duyệt từng pixel" trong README hiệu quả nhất.

Đóng góp mới nhất cho phần này từ 31/12/2026:

https://github.com/hungdangdinhphu-svg/IPHO/tree/main/folders/from22.07.2026/Notes/My-Notebooks/baitap/T%C3%B3m%20t%E1%BA%AFt%20l%C3%BD%20thuy%E1%BA%BFt%20ch%E1%BA%B7t%20ch%E1%BA%BD%20h%C6%A1n%20v%C3%A0%20d%E1%BB%85%20hi%E1%BB%83u%20h%C6%A1n%20h%E1%BB%87%20th%E1%BB%91ng%20h%C6%A1n%20cho%20b%E1%BA%A3o%20to%C3%A0n%2C%20va%20ch%E1%BA%A1m%2C%20c%C3%B4ng%2C%20c%C3%B4ng%20su%E1%BA%A5t%2C%20xung%2C%20n%C4%83ng%20l%C6%B0%E1%BB%A3ng%20c%C3%A1c%20ki%E1%BB%83u


https://chat.deepseek.com/share/rw3dnxa7ztz56v6dg1

https://vi.wikipedia.org/wiki/M%C3%B4_men_l%E1%BB%B1c#/media/T%E1%BA%ADp_tin:Torque_animation.gif



---

Bài toán mẫu: Một hạt khối lượng m trượt không ma sát trên một vòng dây tròn bán kính R. Vòng dây này quay đều với vận tốc góc w quanh trục thẳng đứng đi qua tâm của nó.

```py

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from scipy.integrate import solve_ivp

# --- Thông số bài toán ---
g = 9.81        # Gia tốc trọng trường (m/s^2)
R = 1.0         # Bán kính vòng dây (m)
omega = 5.0     # Vận tốc góc quay quanh trục thẳng đứng (rad/s)
theta_0 = np.pi / 6  # Góc lệch ban đầu (rad)
theta_dot_0 = 0.0    # Vận tốc góc ban đầu

# --- Phương trình vi phân ---
def eom(t, y):
    theta, theta_dot = y
    dtheta = theta_dot
    dtheta_dot = np.sin(theta) * (omega**2 * np.cos(theta) - g / R)
    return [dtheta, dtheta_dot]

# Giải ODE
t_span = (0, 10)
t_eval = np.linspace(t_span[0], t_span[1], 300)
sol = solve_ivp(eom, t_span, [theta_0, theta_dot_0], t_eval=t_eval)

theta_vals = sol.y[0]
phi_vals = omega * t_eval  # Góc quay của vòng quanh trục Z

# --- Vẽ Animation 3D ---
fig = plt.figure(figsize=(7, 7))
ax = fig.add_subplot(111, projection='3d')

# Khởi tạo điểm cho vòng tròn trong hệ quy chiếu cục bộ
alpha = np.linspace(0, 2 * np.pi, 200)
ring_y_local = R * np.sin(alpha)
ring_z_local = -R * np.cos(alpha)

ring_line, = ax.plot([], [], [], color='royalblue', lw=2.5, label='Vòng dây')
bead_scatter = ax.scatter([], [], [], color='red', s=120, label='Hạt m')
axis_line, = ax.plot([0, 0], [0, 0], [-1.3 * R, 1.3 * R], 'k--', lw=1.2, label='Trục quay Z')

ax.set_xlim([-1.3 * R, 1.3 * R])
ax.set_ylim([-1.3 * R, 1.3 * R])
ax.set_zlim([-1.3 * R, 1.3 * R])
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
ax.legend(loc='upper right')

def update(frame):
    phi = phi_vals[frame]
    th = theta_vals[frame]
    cos_p, sin_p = np.cos(phi), np.sin(phi)

    # Tọa độ vòng dây xoay quanh trục Z
    rx = -ring_y_local * sin_p
    ry = ring_y_local * cos_p
    rz = ring_z_local
    ring_line.set_data(rx, ry)
    ring_line.set_3d_properties(rz)

    # Tọa độ của hạt cườm
    bx_local = 0
    by_local = R * np.sin(th)
    bz_local = -R * np.cos(th)

    bx = -by_local * sin_p
    by = by_local * cos_p
    bz = bz_local
    bead_scatter._offsets3d = ([bx], [by], [bz])

    return ring_line, bead_scatter

ani = FuncAnimation(fig, update, frames=len(t_eval), interval=33, blit=False)
plt.show()

```

https://chat.deepseek.com/share/p7qljqqhmovcjdao9x

Thật sự bất ngờ với khả năng của Gemini 4 Argon! : https://share.gemini.google/eQmnEoopKNoO

https://github.com/hungdangdinhphu-svg/IPHO/blob/main/folders/from22.07.2026/Notes/My-Notebooks/baitap/Gi%E1%BA%A3ng%20B%E1%BA%A3o%20To%C3%A0n%20C%C6%A1%20Ch%E1%BA%A5t%20%C4%90i%E1%BB%83m.pdf

https://github.com/hungdangdinhphu-svg/IPHO/blob/main/folders/from22.07.2026/Notes/My-Notebooks/baitap/image.png

Rất là Ok: https://chat.deepseek.com/share/dtt66wfhuqv2een3fh

### C1. Xung lượng và bảo toàn động lượng **[C]**

Một ví dụ phản trực giác: Khi ta bắn đạn vào cây gỗ, xét hệ gồm gỗ và đạn thì hệ này bảo toàn động lượng theo phương ngang (x);

Thực tế sai vì mặc dù khi ta phân tích lực của hệ ở trạng thái đầu (chưa va chạm) thì cây phương ngang không bị tác dụng lực gì, tương tự với viên đạn (với góc nhìn, canh thời điểm đúng cách) giữ nguyên vận tốc (với không có lực cản không khí). Nhưng ở trạng thái sau, khi đạn va chạm với cây, cây vốn bị đất giữ chặt lại nên lý tưởng thì cây không hề chuyển động (nó nghe khá giống ma sát nghỉ), tức cây bị ngoại lực tác dụng lên (là đất).

Tức, ta cần phân tích lực cho đầy đủ các trạng thái cho từng vật trong hệ để hạn chế ảo giác.

Kỹ hơn, nếu ta nghĩ cây trước lúc va chạm mà vẫn có lực do đất (thực tế là triệt tiêu rồi) tác dụng lên, thì cây nó sẽ tự di chuyển dù có đạn bắn hay ai đẩy cái cây hay không, tức là cây đi bộ =))

Nên là ta nên quy ước như vầy: t thuộc [a,b], tức là chỉ cần t lệch ra khỏi đoạn [a,b] thì coi như không còn chặt chẽ nữa;

P_e(t) là hàm động lượng của hệ theo thời gian t và phương e,

Nếu điều này thỏa mãn: dP_e(t)/dt = tổng hợp lực của hệ là hàm F_ext,hệ,e(t) = 0 với mọi t thuộc [a,b] thì theo phương e, và t trong [a,b] có bảo toàn động lượng;

Có thể thấy rằng cái bẫy ở trên (phản ví dụ ở trên) là dựa vào việc nó cố tình cho t rời khỏi đoạn [a,b] (trạng thái đầu, trạng thái cuối, với trạng thái đầu trong [a,b] còn trạng thái sau thì không);


**Thật sự đáng lo: Vậy nên, đây chính là lý do ta cần đầy đủ công cụ toán học giải tích chặt chẽ, cũng như tôi nói thật là rất có thể nên cực kỳ hạn chế tin tưởng vào các phát biểu từ các giáo trình, bài giảng trên trường, bạn nên lên wiki và tự lên mạng đọc định nghĩa gốc rễ chặt chẽ tổng quát nhất của nó, và hiểu đầy đủ.**


- **Kiểu CHỖ:** (Σ, khoảng thời gian [t₁, t₂], phương e).
- **Nội dung:**
  - **p** = m**v**; ΣF_ext = d**P**/dt.
  - **Định lý xung lượng:** ∫ΣF_ext dt = Δ**P** (vector, viết theo từng thành phần).
  - **Bảo toàn theo phương e:** nếu ΣF_ext,e = 0 (hoặc xung ngoại lực theo e bằng 0) thì P_e không đổi.
- **Dom:** Hệ quán tính.
- **Pre (tại CHỖ):** Trong [t₁, t₂] và **theo phương e**: (i) mọi ngoại lực có thành phần theo e triệt tiêu, hoặc (ii) **xung** ngoại lực theo e ≪ xung nội (va chạm: Δt → 0, ngoại lực hữu hạn).
- **Suf-test ALG-C1:**
  1. Chọn Σ **chứa mọi vật tương tác** mà ta muốn khử nội lực (1.6).
  2. Liệt kê **mọi ngoại lực** lên Σ trong khoảng đang xét (quét biên D1, quét trường).
  3. Với từng phương e ứng viên (e1, e2, e5 trong 1.4c): xét thành phần của từng ngoại lực theo e:
     - Tất cả bằng 0 ⇒ **bảo toàn chính xác** theo e.
     - Chỉ là lực hữu hạn nhưng Δt rất ngắn ⇒ **bảo toàn gần đúng**, ghi Err: ε_p ≈ F_ngoại·Δt/|Δp_nội|.
     - Có **xung ngoại** lớn (phản lực tường, mặt cố định, dây căng đột ngột, chốt) ⇒ **không** bảo toàn theo phương của xung đó.
  4. Viết Σm_iv_{i,e} (sau) = Σm_iv_{i,e} (trước).
- **Post:** Một phương trình vô hướng cho mỗi phương e thỏa.
- **Chuyển sang Toán (V2):** Phương trình đại số tuyến tính theo các vận tốc.
- **Mẫu dùng:**
  - Vật trên nêm, sàn **nhẵn**: sàn chỉ có phản lực đứng ⇒ chỉ bảo toàn theo phương **ngang**.
  - **Súng–đạn, nổ, phân rã:** nội lực ≫ ngoại lực trong Δt.
  - Người đi trên thuyền: xem C2.
- **Bẫy:**
  - Va chạm với tường/mặt cố định: động lượng theo **pháp tuyến** *không* bảo toàn (tường tác dụng xung).
  - Trọng lực làm P_y không bảo toàn về nguyên tắc, nhưng bỏ qua được trong va chạm tức thời.
  - Bảo toàn động lượng phải viết trong **cùng một hệ quán tính**, đủ dấu.
  - Bài có ràng buộc (dây căng đột ngột): xung của sức căng ⇒ phương dọc dây **không** bảo toàn.

---

### C2. Khối tâm và định lý chuyển động khối tâm **[C]**

- **Kiểu CHỖ:** (Σ, khoảng thời gian, phương e).
- **Nội dung:**
  - **R** = Σm_i**r**_i/M.
  - **M a_cm = ΣF_ext** (mọi nội lực triệt).
  - Nếu ΣF_ext,e = 0: V_cm,e = hằng; nếu ban đầu nghỉ, **X_cm,e = hằng** ⇒ Σm_iΔx_{i,e} = 0.
- **Pre:** Xác định đúng ΣF_ext (kể cả phản lực từ ngoài hệ).
- **Suf:** Đề hỏi *dịch chuyển* của vật khi vật khác dịch chuyển trong một hệ **không có ngoại lực theo phương đó**; hoặc gia tốc chung của hệ nhiều vật nối.
- **Trình tự cố định ALG-C2:** (1) Chọn Σ; (2) tính ΣF_ext theo phương e; (3) nếu = 0 và ban đầu nghỉ: đặt Σm_iΔx_i = 0; (4) biểu diễn Δx_i qua **dịch chuyển tương đối** đã cho.
- **Mẫu dùng (đã kiểm):** Người khối lượng m đi được đoạn L so với thuyền (khối lượng M) trên mặt nước nhẵn: thuyền lùi Δ = mL/(m + M).
- **Bẫy:** Dùng dịch chuyển **tương đối** như dịch chuyển so với đất; quên rằng V_cm ≠ 0 nếu ban đầu không nghỉ.

---

### C3. Công, công suất, định lý động năng **[C]**

- **Kiểu CHỖ:** (Σ, trạng thái 1, trạng thái 2).
- **Nội dung:**
  - dA = **F**·d**r**; P = **F**·**v** = dA/dt; P̄ = A/Δt.
  - **ΔK = A_tổng** (công của **mọi** lực tác dụng lên từng vật, kể cả NỘI LỰC!).
  - **König:** K = ½MV_cm² + K' (K' trong hệ khối tâm).
  - Nội lực: A_int = ∫**F**₁₂·d(**r**₁ − **r**₂) (chỉ phụ thuộc dịch chuyển **tương đối**).
- **Công đặc biệt:**

| Lực | Công |
|---|---|
| Trọng lực | −mgΔh (Δh là độ cao **tăng**) |
| Đàn hồi | ½k(x₁² − x₂²) (x là độ biến dạng) |
| Ma sát trượt | −μ_kN·s (s là **quãng đường** tương đối) |
| Pháp tuyến ⟂ v, lực hướng tâm | 0 |
| Sức căng dây không dãn (cả hệ) | Tổng hai đầu = 0 |
| Lực hằng | **F**·Δ**r** |

- **Pre:** Hệ quán tính; dịch chuyển tính đúng cho **điểm đặt** lực.
- **Suf:** Đề hỏi v theo vị trí (không hỏi t); lực thay đổi theo vị trí; có lực không thế.
- **Trình tự cố định ALG-C3:** (1) Chọn Σ và hai trạng thái; (2) **quét biên + quét trường** cho *từng vật* trong Σ; (3) với mỗi lực xác định công (tính, hoặc bằng 0 vì ⟂ dịch chuyển, hoặc triệt theo cặp); (4) ΔK_tổng = ΣA.
- **Công suất:** P = Fv cosα. Xe chạy đều trên đường: lực kéo = lực cản ⇒ **v_max = P/F_cản**.
- **Bẫy:** ΔK phụ thuộc hệ quy chiếu (P2); dùng **độ dời** thay quãng đường cho ma sát; cộng công nội lực của **thanh/dây không dãn** (tổng bằng 0 chỉ khi không biến dạng và không trượt); pháp tuyến của mặt **di động** có sinh công.

---

### C4. Thế năng và bảo toàn cơ năng **[C]**

https://share.gemini.google/7crT4MChYIVz

- **Kiểu CHỖ:** (Σ, trạng thái 1, trạng thái 2).
- **Nội dung:**
  - Lực bảo toàn ⇔ **F** = −∇U ⇔ ∮**F**·d**r** = 0 (miền đơn liên: ∇×**F** = 0).
  - **U:** trọng trường đều mgh; đàn hồi ½kx²; hấp dẫn −GMm/r; ly tâm (hệ quay) −½mω²r_⊥²; lực quán tính hằng m**a**₀·**r**.
  - **E = K + U; E₂ − E₁ = A_không thế.**
- **Dom:** Hệ quán tính (hoặc hệ có tính thế của lực quán tính).
- **Pre (tại CHỖ):** (i) Lực **không thế** có công tổng bằng 0 hoặc được tính vào A_nt; (ii) lực liên kết không sinh công tổng cộng (N ⟂ v; T dây không dãn của cả hệ); (iii) trong khoảng đang xét **không** có va chạm không đàn hồi/dây căng đột ngột/dừng đột ngột.
- **Suf-test ALG-C4 (thuật toán kiểm điều kiện):**
  1. Chọn Σ và hai trạng thái (τ1, hoặc τ2, τ11…).

Chọn hai thời điểm/cấu hình $\tau_1$ (đầu) và $\tau_2$ (cuối) ứng với các vị trí, vận tốc đã biết hoặc cần tìm. Nếu quá trình có biến cố làm thay đổi bản chất phương trình, chia thành các đoạn nhỏ hơn.

Lập danh sách đầy đủ mọi lực tác dụng lên từng vật trong hệ (không bỏ sót lực nào) rồi xếp vào từng nhóm:
  
  2. **Quét mọi lực** lên từng vật (D1). Phân loại:
     - **Lực thế** (trọng lực, đàn hồi, hấp dẫn): đưa vào U, **không** đếm thêm công (P6).
     - **Lực không thế** (ma sát, cản, lực kéo cho trước): tính A_nt.
     - **Lực liên kết:** N *tĩnh* ⟂ **v** ⇒ 0; T của dây không dãn: đưa **cả hệ** vào Σ để tổng công bằng 0.
  3. **Kiểm ràng buộc phụ thuộc thời gian** (nêm di động, ống/mặt quay): N của từng vật có thể sinh công. Chọn Σ **gồm cả** vật chuyển động của ràng buộc để tổng công N = 0 (nhưng E của **từng** vật không bảo toàn).
  4. **Kiểm sự kiện mất năng lượng** trong khoảng: va chạm mềm, dây căng đột ngột, mắt xích dừng… Nếu có, **chia giai đoạn** (P9), dùng C6 tại sự kiện.
  5. Viết E₁ + A_nt = E₂.
- **Post:** Một phương trình vô hướng.
- **Chuyển sang Toán (V2):** Đại số; thường kết hợp với D6 (lực hướng tâm) hoặc C1.
- **Bẫy:**
  - Đếm **hai lần** (đưa lò xo/Trái Đất vào Σ mà vẫn tính công của chúng).
  - Chọn gốc thế năng khác nhau ở hai vế.
  - **Cơ năng không bảo toàn khi va chạm mềm** dù mọi lực khác là thế.
  - Hệ quy chiếu: C4 đúng trong mọi hệ quán tính nhưng số ΔK khác nhau.
  - Mặt di động: **N sinh công**.

---

### C5. Đồ thị thế năng 1D: cân bằng, biên, chu kỳ **[C]**

- **Kiểu CHỖ:** (hàm U(q), một mức năng lượng E).
- **Nội dung:**
  - **Vùng cho phép:** K = E − U(q) ≥ 0.
  - **Điểm dừng (biên):** U(q) = E.
  - **Cân bằng:** U'(q₀) = 0. **Ổn định** nếu U''(q₀) > 0.
  - **Dao động nhỏ:** ω² = U''(q₀)/m_eff, m_eff là hệ số của ½q̇² trong động năng (nếu K = ½M_eff(q)q̇²).
  - **Chu kỳ chính xác:** T = 2∫_{q₁}^{q₂} dq/|q̇| = **√(2m)∫_{q₁}^{q₂} dq/√(E − U)**.
  - Tốc độ cực đại tại cực tiểu của U; E > U_max ⇒ chuyển động không bị giới hạn (thoát khỏi hố).
- **Pre:** Một bậc tự do; lực bảo toàn; nếu nhiều vật: đã quy về một tọa độ q qua ràng buộc (K7).
- **Suf:** Đề cho U(x) hoặc đường trượt; hỏi cân bằng, tần số, vùng chuyển động, vận tốc thoát.
- **Trình tự cố định ALG-C5:** (1) Viết U(q) và M_eff(q); (2) giải U' = 0; (3) dùng U'' để phân loại; (4) vẽ E − U ≥ 0; (5) tần số hoặc chu kỳ tương ứng.
- **Bẫy:** U'' = 0 (cần bậc cao hơn ⇒ dao động không điều hòa); quên M_eff **phụ thuộc q**; nhầm cân bằng bền/không bền.

---

### C6. Va chạm **[C]** (một số mục mở rộng **[EXT]**)

- **Kiểu CHỖ:** (Σ, khoảng va chạm [t⁻, t⁺], (n, t) tại điểm tiếp xúc).
- **Nội dung:**
  - **Xung** là đại lượng cốt lõi; lực hữu hạn bị bỏ qua trong Δt.
  - **Hệ số hồi phục (Newton):** e = −(v₂' − v₁')_n/(v₂ − v₁)_n, 0 ≤ e ≤ 1 (dọc **pháp tuyến n**).
  - Thành phần **tiếp tuyến** của mỗi vật **không đổi** (bề mặt nhẵn: xung ⟂ mặt).
  - **1D:**
    - v₁' = [(m₁ − e m₂)v₁ + m₂(1 + e)v₂]/(m₁ + m₂)
    - v₂' = [(m₂ − e m₁)v₂ + m₁(1 + e)v₁]/(m₁ + m₂)
    - Mất động năng: **ΔK = ½μ_r(1 − e²)(v₁ − v₂)_n²**, μ_r = m₁m₂/(m₁ + m₂) (đã kiểm).
  - **Đàn hồi (e = 1), m₁ = m₂:** trao đổi vận tốc. **Va vào vật nặng vô hạn chuyển động u:** v' = 2u − v (P2). **Va vào tường cố định:** v_n' = −e v_n, v_t' = v_t.
  - **Hoàn toàn không đàn hồi (e = 0):** cùng vận tốc theo **n**; mất K cực đại.
  - **Nổ/phân rã (hai mảnh):** P bảo toàn; trong hệ khối tâm p = √(2μE_giải phóng) mỗi mảnh.
  - **Tán xạ đàn hồi (P3), vật 2 đứng yên** [EXT]: tanθ₁ = m₂sinΘ/(m₁ + m₂cosΘ) (Θ là góc tán xạ trong hệ khối tâm). Nếu m₁ > m₂: **sinθ_max = m₂/m₁** (đã kiểm). Nếu m₁ = m₂: hai vật bay ra **vuông góc** (θ₁ + θ₂ = 90°).
  - **Bài đếm số va chạm** (hai khối và tường, đàn hồi) [EXT]: dùng tọa độ (√m₁v₁, √m₂v₂); mỗi va chạm là một phép phản xạ; số va chạm liên quan π. Với tỉ số khối lượng 100ⁿ, số va chạm là ⌊π·10ⁿ⌋ (n = 0, 1, 2 cho 3, 31, 314 va chạm).
- **Pre:** Δt ngắn; ngoại lực hữu hạn bỏ qua; đối tượng nhẵn (xung tiếp tuyến bằng 0) hoặc đã biết xung tiếp tuyến.
- **Suf:** Đề có "va chạm", "nổ", "đạn ghim vào", "bật lại", "dây căng đột ngột".
- **Trình tự cố định ALG-C6:**
  1. Xác định **Δt ngắn**; bỏ lực hữu hạn (trọng lực, ma sát hữu hạn, lò xo, sức căng thường) trong Δt.
  2. Xác định **điểm/mặt va chạm và pháp tuyến n**; chọn trục (n, t) (e5).
  3. Liệt kê **xung ngoại lực** (phản lực tường/mặt cố định, chốt, dây căng đột ngột), xác định phương của từng xung.
  4. **Bảo toàn động lượng** theo mọi phương e **không có xung ngoại** (C1). **Bảo toàn L_O** với điểm O nằm trên đường tác dụng của xung ngoại chưa biết (C7).
  5. **Điều kiện hồi phục** e cho thành phần **n** (một phương trình cho mỗi cặp tiếp xúc).
  6. Đếm ẩn–phương trình (1.7).
  7. Kiểm: sau va chạm hai vật tách ra (v_rel,n ≥ 0); không xuyên qua nhau.
  8. **Không dùng bảo toàn cơ năng** trừ khi e = 1 và không có tổn thất khác. Sau va chạm chuyển sang giai đoạn kế (P9), thường C4/D6.
- **Dây căng đột ngột (dây không dãn):** thành phần vận tốc **dọc dây** bị triệt (hoặc đổi dấu theo e nếu dây đàn hồi), thành phần vuông góc dây giữ nguyên; mất năng lượng ½mv_dọc². **Xung sức căng dọc dây** ⇒ dọc dây không bảo toàn động lượng của vật.
- **Mẫu chuỗi công cụ:** **Đạn ghim vào con lắc (chất điểm treo dây):** C1 (ngay sau va chạm, phương ngang) ⇒ C4 (sau va chạm) ⇒ D6 (điều kiện dây căng tại đỉnh). Vòng đầy đủ cần v_đáy² ≥ 5gl.
- **Bẫy:** Dùng cơ năng cho va chạm không đàn hồi; quên xung phản lực của tường; nhầm "va chạm mềm" (e = 0 **chỉ cho thành phần n**, không có nghĩa dính hoàn toàn nếu thành phần t khác 0 và có ma sát); quên kiểm hướng tách; va chạm xiên có ma sát cần thêm xung tiếp tuyến (ngoài phạm vi).

---

**Ví dụ 1:**

```py

import numpy as np
import matplotlib.pyplot as plt


def simulate_energy_workflow():
    # --- Tham số bài toán ---
    m1 = 2.0  # kg (vật trượt trên nêm)
    m2 = 0.5  # kg (vật treo thẳng đứng)
    M = 3.0  # kg (nêm di động)
    alpha = np.deg2rad(30.0)
    mu = 0.1
    g = 10.0

    s1 = 0.8  # m (quãng đường trượt giai đoạn 1 trước khi chốt dừng nêm)
    s2 = 0.4  # m (quãng đường trượt giai đoạn 2 sau khi nêm dừng)
    H0 = 1.2  # m (độ cao ban đầu của m1)
    z2_0 = 0.5  # m (độ cao ban đầu của m2)

    # --- Giai đoạn 1: tau_0 -> tau_1^- (nêm tự do, trượt quãng đường s1) ---
    # Thế năng ban đầu (mốc z = 0 tại mặt sàn)
    U_tau0 = m1 * g * H0 + m2 * g * z2_0
    K_tau0 = 0.0
    E_tau0 = K_tau0 + U_tau0

    # Công lực không thế (ma sát trượt) trên quãng đường s1
    A_nt_1 = -mu * (m1 * g * np.cos(alpha)) * s1

    # Thế năng tại tau_1^-
    z1_tau1 = H0 - s1 * np.sin(alpha)
    z2_tau1 = z2_0 + s1
    U_tau1 = m1 * g * z1_tau1 + m2 * g * z2_tau1

    # Từ E_tau0 + A_nt_1 = K_tau1 + U_tau1:
    K_tau1_minus = E_tau0 + A_nt_1 - U_tau1

    # Phân bố vận tốc tại tau_1^- theo liên kết động lượng ngang: m1*v*cos(alpha) = M*V_M
    # Động năng hệ: 0.5*(m1 + m2)*v^2 + 0.5*M*(m1*cos(alpha)/M * v)^2 = K_tau1_minus
    coeff_v2 = 0.5 * (m1 + m2) + 0.5 * M * ((m1 * np.cos(alpha)) / M) ** 2
    v_tau1_minus = np.sqrt(K_tau1_minus / coeff_v2)
    VM_tau1_minus = (m1 * np.cos(alpha) / M) * v_tau1_minus

    # --- Sự kiện tại tau_1: nêm M bị chốt giữ dừng đột ngột (tau_1^- -> tau_1^+) ---
    VM_tau1_plus = 0.0
    v_tau1_plus = v_tau1_minus  # giữ liên tục tốc độ dây theo mô hình bài giải
    loss_at_stop = 0.5 * M * (VM_tau1_minus**2)  # động năng nêm bị triệt tiêu tại chốt
    K_tau1_plus = 0.5 * (m1 + m2) * (v_tau1_plus**2)
    E_tau1_plus = K_tau1_plus + U_tau1

    # --- Giai đoạn 2: tau_1^+ -> tau_2 (nêm cố định, trượt thêm quãng đường s2) ---
    A_nt_2 = -mu * (m1 * g * np.cos(alpha)) * s2
    z1_tau2 = z1_tau1 - s2 * np.sin(alpha)
    z2_tau2 = z2_tau1 + s2
    U_tau2 = m1 * g * z1_tau2 + m2 * g * z2_tau2

    # Định lý biến thiên cơ năng cho giai đoạn 2: E_tau1_plus + A_nt_2 = E_tau2
    E_tau2 = E_tau1_plus + A_nt_2
    K_tau2 = E_tau2 - U_tau2
    v_tau2 = np.sqrt(2.0 * K_tau2 / (m1 + m2))

    # --- In kết quả đối chiếu ---
    print("=== KIỂM CHỨNG ĐỊNH LÝ BIẾN THIÊN CƠ NĂNG: E_đầu + A_nt = E_sau ===")
    print(f"[tau_0]   E(tau_0)   = {E_tau0:.4f} J (K = {K_tau0:.4f} J, U = {U_tau0:.4f} J)")
    print(f"[GĐ 1]    A_nt_1     = {A_nt_1:.4f} J")
    print(
        f"[tau_1^-] E(tau_1^-) = {K_tau1_minus + U_tau1:.4f} J | E_0 + A_nt_1 = {E_tau0 + A_nt_1:.4f} J"
    )
    print(
        f"          v(tau_1^-) = {v_tau1_minus:.4f} m/s, V_M(tau_1^-) = {VM_tau1_minus:.4f} m/s"
    )
    print(
        f"[Sự kiện tau_1] Nêm dừng đột ngột (V_M -> 0), tiêu hao động năng nêm = {loss_at_stop:.4f} J"
    )
    print(f"[tau_1^+] E(tau_1^+) = {E_tau1_plus:.4f} J (K = {K_tau1_plus:.4f} J)")
    print(f"[GĐ 2]    A_nt_2     = {A_nt_2:.4f} J")
    print(
        f"[tau_2]   E(tau_2)   = {E_tau2:.4f} J | E(tau_1^+) + A_nt_2 = {E_tau1_plus + A_nt_2:.4f} J"
    )
    print(f"          v(tau_2)   = {v_tau2:.4f} m/s")

    # --- Trực quan hóa theo quãng đường trượt tích lũy s ---
    s_g1 = np.linspace(0.0, s1, 100)
    U_g1 = m1 * g * (H0 - s_g1 * np.sin(alpha)) + m2 * g * (z2_0 + s_g1)
    A_nt_g1 = -mu * (m1 * g * np.cos(alpha)) * s_g1
    E_g1 = E_tau0 + A_nt_g1
    K_g1 = E_g1 - U_g1

    s_g2 = np.linspace(s1, s1 + s2, 100)
    ds2 = s_g2 - s1
    U_g2 = m1 * g * (z1_tau1 - ds2 * np.sin(alpha)) + m2 * g * (z2_tau1 + ds2)
    A_nt_g2 = A_nt_1 - mu * (m1 * g * np.cos(alpha)) * ds2
    E_g2 = E_tau1_plus + (A_nt_g2 - A_nt_1)
    K_g2 = E_g2 - U_g2

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.8))

    # Đồ thị 1: K, U, E theo quãng đường trượt s
    ax1.plot(s_g1, E_g1, label="Cơ năng E (GĐ 1: nêm tự do)", linewidth=2)
    ax1.plot(s_g1, K_g1, "--", label="Động năng K (GĐ 1)", linewidth=1.8)
    ax1.plot(s_g1, U_g1, ":", label="Thế năng U (GĐ 1)", linewidth=1.8)

    ax1.plot(s_g2, E_g2, label="Cơ năng E (GĐ 2: nêm cố định)", linewidth=2)
    ax1.plot(s_g2, K_g2, "--", label="Động năng K (GĐ 2)", linewidth=1.8)
    ax1.plot(s_g2, U_g2, ":", label="Thế năng U (GĐ 2)", linewidth=1.8)

    ax1.axvline(
        s1, color="red", linestyle="-.", label="Mốc tau_1 (nêm dừng đột ngột)"
    )
    ax1.set_title("Biến thiên K, U, E theo quãng đường s")
    ax1.set_xlabel("Quãng đường trượt s (m)")
    ax1.set_ylabel("Năng lượng (J)")
    ax1.grid(True, alpha=0.3)
    ax1.legend(fontsize=8)

    # Đồ thị 2: So sánh vế trái (E_đầu + A_nt) và vế phải (E_sau) ở từng giai đoạn
    labels = ["GĐ 1\n(tau_0 -> tau_1^-)", "GĐ 2\n(tau_1^+ -> tau_2)"]
    lhs = [E_tau0 + A_nt_1, E_tau1_plus + A_nt_2]
    rhs = [K_tau1_minus + U_tau1, E_tau2]

    x = np.arange(len(labels))
    width = 0.32
    ax2.bar(x - width / 2, lhs, width, label="E_đầu + A_nt")
    ax2.bar(x + width / 2, rhs, width, label="E_sau")
    ax2.set_xticks(x)
    ax2.set_xticklabels(labels)
    ax2.set_ylim(25, 31)
    ax2.set_title("Kiểm chứng E_đầu + A_nt = E_sau")
    ax2.set_ylabel("Năng lượng (J)")
    ax2.grid(True, axis="y", alpha=0.3)
    ax2.legend()

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    simulate_energy_workflow()


```

Một nêm cứng có tiết diện là tam giác vuông, khối lượng $M = 3\text{ kg}$, mặt nghiêng hợp với phương ngang một góc $\alpha = 30^\circ$, chiều cao đỉnh nêm so với mặt bàn là $H = 1{,}5\text{ m}$, đặt trên một mặt bàn nằm ngang, nhẵn. Một vật nhỏ $m_1 = 4\text{ kg}$ đặt tại đỉnh nêm, nối với một vật nhỏ thứ hai $m_2 = 1\text{ kg}$ (coi $m_1, m_2$ là các chất điểm) bằng một sợi dây nhẹ, không giãn, chịu lực căng đủ lớn để không đứt, vắt qua một ròng rọc lý tưởng (khối lượng và kích thước không đáng kể, không ma sát) gắn cố định tại đỉnh nêm. Trong suốt quá trình chuyển động, đoạn dây từ ròng rọc đến $m_1$ luôn song song với mặt phẳng nghiêng, còn vật $m_2$ trượt không ma sát dọc theo mặt bên thẳng đứng của nêm sao cho đoạn dây từ ròng rọc đến $m_2$ luôn có phương thẳng đứng. Ban đầu, chiều dài đoạn dây thẳng đứng đủ lớn để $m_2$ không chạm mặt bàn và cũng không va chạm với ròng rọc khi đi lên.

Tại thời điểm ban đầu $t = 0$, hệ đứng yên ($m_1$ được giữ ở đỉnh nêm, $m_2$ treo lơ lửng, nêm $M$ đứng yên). Thả nhẹ cho hệ chuyển động tự do. Khi $m_1$ trượt dọc theo mặt nghiêng của nêm được quãng đường $s_1 = 0{,}8\text{ m}$ (tại thời điểm $\tau_1$, khi $m_1$ chưa tới chân nêm), nêm $M$ va chạm hoàn toàn không đàn hồi với một chốt chặn cứng gắn cố định trên mặt bàn làm nêm dừng lại đột ngột trong khoảng thời gian rất ngắn $\Delta t \to 0$ và đứng yên hẳn (không nảy lại, không bị lật). Sau va chạm, $m_1$ tiếp tục trượt trên mặt nêm cố định đến khi đi thêm được quãng đường $s_2 = 0{,}4\text{ m}$ (tại thời điểm $\tau_2$). Biết hệ số ma sát nghỉ cực đại và hệ số ma sát trượt giữa $m_1$ và mặt nêm bằng nhau và bằng $\mu = 0{,}1$; gia tốc trọng trường $g = 10\text{ m/s}^2$.

Yêu cầu:

Phân tích hệ vật, các lực tác dụng, phương trình liên kết động học và diễn biến vật lý qua các mốc thời gian $\tau_1, \tau_2$ theo đúng quy trình.

Xác định vectơ vận tốc (hoặc độ lớn vận tốc trong hệ quy chiếu gắn với mặt bàn) của các vật $m_1, m_2, M$ ngay trước và ngay sau thời điểm $\tau_1$ khi nêm bị chốt chặn dừng đột ngột, cũng như tại thời điểm $\tau_2$ khi $m_1$ đi hết quãng đường $s_2$.


**Ví dụ 2:**

Xét bài toán cơ học trong hệ quy chiếu gắn với mặt đất (được coi là hệ quy chiếu quán tính) và trong trường trọng lực đều có gia tốc trọng trường $\vec{g}$ hướng thẳng đứng từ trên xuống dưới, với độ lớn $g = \text{const}$:

Một băng chuyền có bề mặt phẳng, cứng tuyệt đối (không biến dạng), đặt nghiêng một góc $\alpha$ cố định ($0 < \alpha < \frac{\pi}{2}$) so với mặt phẳng nằm ngang. Phần mặt phẳng nghiêng phía trên của băng chuyền chuyển động tịnh tiến thẳng đều dọc theo đường dốc chính hướng xuống dưới với vector vận tốc $\vec{v}_0$ không đổi (độ lớn $v_0 > 0$).

Đặt một vật rắn nhỏ có khối lượng $m$ lên bề mặt băng chuyền. Coi vật chỉ chuyển động tịnh tiến (không lăn, không lật) và bỏ qua mọi lực cản của môi trường không khí.

Tương tác tiếp xúc giữa vật và bề mặt băng chuyền tuân theo định luật ma sát khô Coulomb với hệ số ma sát trượt không đổi là $\mu > 0$.

Trước thời điểm $t = 0$ ($t < 0$), vật được giữ đứng yên so với mặt đất ($\vec{v}(t) = \vec{0}$) nhờ một sợi dây nhẹ, không dãn, nằm căng dọc theo đường dốc chính của mặt phẳng nghiêng và buộc cố định đầu trên vào giá đỡ đứng yên so với đất.

Tại thời điểm $t = 0$, sợi dây bị cắt đứt tức thời sao cho quá trình cắt không truyền bất kỳ xung lượng nào cho vật, tức là điều kiện đầu về vận tốc ngay sau khi cắt dây là $\vec{v}(0^+) = \vec{0}$.

Điều kiện biên không gian: Chiều dài phần mặt phẳng nghiêng của băng chuyền đủ lớn để vật chưa rời khỏi băng chuyền trước khi đạt tới trạng thái vận tốc bằng vận tốc của băng chuyền.

Gọi $t_1 > 0$ là thời điểm đầu tiên kể từ lúc cắt dây mà vector vận tốc của vật so với mặt đất bằng vector vận tốc của băng chuyền: $\vec{v}(t_1) = \vec{v}_0$.

Hãy tính công cơ học $A_{\text{ms}}$ của lực ma sát trượt $\vec{F}_{\text{ms}}$ tác dụng lên vật (xét trong hệ quy chiếu gắn với mặt đất) trên khoảng thời gian từ $t = 0^+$ đến $t = t_1$.

---

### C7. Momen xung lượng của chất điểm, lực xuyên tâm, Kepler **[EXT]**

- **Kiểu CHỖ:** (Σ, khoảng thời gian, **điểm O** hoặc trục e).
- **Nội dung:**
  - **L**_O = **r** × **p**; d**L**_O/dt = **M**_O = **r** × **F**, với O cố định trong hệ quán tính (hoặc O là khối tâm).
  - Hệ nhiều chất điểm: d**L**_O/dt = **M**_ext,O (nội lực **đối nhau và cùng đường** triệt).
  - **Bảo toàn L_e** nếu M_ext,O·**e** = 0.
  - **Lực xuyên tâm F(r)r̂:** **L** bảo toàn ⇒ chuyển động **phẳng**; tốc độ diện tích dA/dt = L/(2m) = hằng (định luật Kepler 2).
  - **Năng lượng hiệu dụng:** E = ½mṙ² + U_eff(r), U_eff = L²/(2mr²) + U(r). Biên: E = U_eff. Quỹ đạo tròn tại r₀: U_eff'(r₀) = 0; **ổn định nếu U_eff'' > 0** (lực hút ∝ r^{−s} ổn định khi s < 3).
  - **Kepler (U = −k/r, k = GMm):**
    - Quỹ đạo: r = p/(1 + e cosφ); p = L²/(mk); **e = √(1 + 2EL²/(mk²))**.
    - E < 0 (elip): **a = k/(2|E|)** (**không phụ thuộc L**); r_min = a(1 − e), r_max = a(1 + e); p = a(1 − e²).
    - **T = 2π√(a³/(GM))**, tức T² ∝ a³.
    - **Vis-viva:** **v² = GM(2/r − 1/a)**.
    - Quỹ đạo tròn: v = √(GM/r); thoát: v_esc = √(2GM/r).
    - Hai vật: dùng khối lượng rút gọn (P7); T² = 4π²a³/(G(m₁ + m₂)) với a là bán trục lớn của quỹ đạo **tương đối**.
  - **Chuyển quỹ đạo Hohmann** (từ tròn r₁ sang tròn r₂):
    - Δv₁ = √(GM/r₁)·(√(2r₂/(r₁ + r₂)) − 1)
    - Δv₂ = √(GM/r₂)·(1 − √(2r₁/(r₁ + r₂)))
- **Pre:** O cố định (hệ quán tính) hoặc O là khối tâm; nội lực xuyên tâm.
- **Suf-test ALG-C7 (chọn O):**
  1. Chọn Σ và điểm O ứng viên.
  2. Với mỗi ngoại lực, tính **M**_O = **r** × **F**, hoặc kiểm **F** đi qua O (M = 0), hoặc song song trục e (M_e = 0).
  3. **Chọn O sao cho lực chưa biết đi qua O** (phản lực trục, sức căng dây xuyên tâm, xung tại điểm va chạm): khi đó M_ext,O chỉ còn lực đã biết.
  4. Theo từng phương e: M_e = 0 ⇒ L_e bảo toàn.
- **Mẫu dùng:**
  - **Hạt trên mặt nhẵn nối dây kéo qua lỗ:** sức căng đi qua lỗ ⇒ L bảo toàn ⇒ mvr = hằng (v ∝ 1/r); công của lực kéo bằng ΔK (C3).
  - **Chuyển động dưới lực hút ∝ 1/r²:** dùng chuỗi **C7 (L) → C4 (E) → tìm r_min, r_max**.
- **Bẫy:** Chọn O **có gia tốc** (không có d**L**/dt = **M**); nội lực không xuyên tâm (làm dL_tổng ≠ 0); nhầm bán trục lớn với bán kính trung bình; quên khối lượng rút gọn; lấy T² ∝ r³ khi quỹ đạo không tròn (phải dùng a).
- **Ghi chú [?]:** Momen xung lượng của **vật rắn** (động học quay, mô men quán tính) là phần khác, tôi không làm ở đây.

---

### C8. Quét đối xứng và chọn giữa các định luật **[H], gốc: định lý Noether**

**(a) Quét đối xứng.** Với hệ và trường lực đang xét, kiểm ba phép biến đổi:

| Phép biến đổi | Nếu hệ bất biến ⇒ bảo toàn |
|---|---|
| Dịch chuyển theo phương e | Động lượng thành phần P_e |
| Quay quanh trục e | Momen xung lượng thành phần L_e |
| Dịch chuyển thời gian (không có ràng buộc/lực phụ thuộc t tường minh) | Năng lượng E (hoặc hàm Jacobi h nếu ràng buộc phụ thuộc t) |

**Cách kiểm cụ thể:** thế năng U và ràng buộc **có đổi khi dịch chuyển / quay / dịch thời gian không?** Đây chính là "Suf" hiệu quả nhất và nhanh nhất cho C1, C4, C7.

+) Thực tế, viết xong cái hàm $L = T - U$ là không cần giải vội, chỉ cần đảo mắt xem coi có những thứ sau hay không là kết luận được rồi:

1. Khuyết tọa độ nào ($q_k$ vắng mặt) $\implies$ Bảo toàn động lượng liên hợp đó

Nếu trong biểu thức của $L$ không có mặt biến $q_k$ (ngay cả có là $\dot{q}_k$ thì cũng không tính), thì $q_k$ là tọa độ xyclic (cyclic coordinate):

$$\frac{\partial L}{\partial q_k} = 0 \implies p_k = \frac{\partial L}{\partial \dot{q}_k} = \text{const}$$

ex: Khuyết tọa độ dài (như $x, y, z$): Bảo toàn thành phần động lượng theo phương đó.   

Khuyết tọa độ góc (như góc quay $\phi, \theta$): Bảo toàn mômen động lượng quanh trục tương ứng.

2. Khuyết con chữ $t$ đứng trơ trọi $\implies$ Bảo toàn tích phân Jacobi ($h$)

Nhìn khắp biểu thức $L$, nếu thời gian $t$ không xuất hiện tường minh ($\frac{\partial L}{\partial t} = 0$, nghĩa là không có mấy kiểu số hạng nhân thêm $t$, $\sin(\omega t)$, $e^{-kt}$...):

$$h \equiv \sum_i \dot{q}_i \frac{\partial L}{\partial \dot{q}_i} - L = \text{const}$$

Kèo thơm nhất: Nếu liên kết không phụ thuộc $t$ (hệ đứng yên hoặc không bị kéo cưỡng bức), động năng $T$ thuần nhất bậc 2 theo vận tốc $\implies h = T + U = E$ (Bảo toàn cơ năng quen thuộc).

Bẫy: Nếu hệ bị ép quay đều với tốc độ góc $\omega = \text{const}$ (như hạt trượt trên thanh quay đều), $L$ vẫn không chứa $t$ tường minh nhưng xuất hiện số hạng bậc nhất theo $\dot{q}$ trong động năng $\implies$ Hàm Jacobi $h$ vẫn bảo toàn, nhưng cơ năng thông thường $E = T + U$ méo bảo toàn vì ngoại lực cưỡng bức liên tục sinh công.

3. Tọa độ chỉ xuất hiện dưới dạng hiệu $(q_1 - q_2)$ $\implies$ Bảo toàn tổng động lượng

Nếu tọa độ đứng riêng thì không khuyết, nhưng nhìn kỹ thấy chúng chỉ đi chung với nhau dưới dạng hiệu (ví dụ thế năng tương tác hai vật $U(x_1 - x_2)$):

Khi dịch chuyển cả hệ một đoạn $\epsilon$ ($x_1 \to x_1 + \epsilon, x_2 \to x_2 + \epsilon$), hiệu $(x_1 - x_2)$ bất biến $\implies \delta L = 0$.

Định lý Noether chốt luôn tổng động lượng liên hợp bảo toàn: $$P_{\text{tổng}} = p_1 + p_2 = \frac{\partial L}{\partial \dot{x}_1} + \frac{\partial L}{\partial \dot{x}_2} = \text{const}$$

4. Tách biến hoàn toàn ($L = L_1 + L_2$) $\implies$ Độc lập năng lượng

Nếu $L$ tách hẳn thành hai cụm không dính dáng chéo nhau:

$$L(q_1, q_2, \dot{q}_1, \dot{q}_2) = L_1(q_1, \dot{q}_1) + L_2(q_2, \dot{q}_2)$$

Hai chuyển động hoàn toàn tách biệt, hệ chuyển động giống như hai bài toán con độc lập, năng lượng hay tích phân chuyển động của từng phần đều được giữ nguyên riêng lẻ.

**(b) Chọn công cụ khi có nhiều ứng viên (ba câu hỏi) [H]:**

| Câu hỏi | Trả lời | Ưu tiên |
|---|---|---|
| Có cần **thời gian**? | Không | C3/C4 (nối trạng thái) |
| Có **xung/va chạm/sự kiện đột ngột**? | Có | C6 với C1, C7 theo phương không có xung ngoại |
| Lực nào **chưa biết và cần tìm**? | Lực tức thời | D1 tại đúng thời điểm đó |
| Quan tâm **chuyển động khối tâm** hay **dịch chuyển tổng thể**? | Có | C2 |
| Có **lực xuyên tâm** hoặc điểm O đặc biệt? | Có | C7 |
| Có **ràng buộc phụ thuộc thời gian**? | Có | P6: chọn Σ chứa nó; E của Σ bảo toàn, E từng vật thì không |

**(c) Chuỗi công cụ thường gặp:** C6 → C4 → D6 (đạn–con lắc); C7 → C4 (quỹ đạo Kepler); C1 + C4 (nêm và vật: hai phương trình cho hai vận tốc); D1 → K2 → C4 (từ lực đến năng lượng).

**(d) Xấp xỉ bảo toàn và sai số Err:** ε_p ≈ |xung ngoại|/|Δp_nội|; ε_E ≈ |A_nt|/E. Ghi Err khi dùng "xấp xỉ bảo toàn".

---

### C9. Lagrange (phiên bản rút gọn) **[EXT]**

- **Khi nào dùng:** Nhiều tọa độ, ràng buộc phức tạp, phản lực khó triệt bằng công cụ cơ bản. Đây là công cụ "hạng nặng hợp pháp" nhưng **không thuộc nền tảng** (syllabus IPhO không yêu cầu). Nếu hai cách cùng cho kết quả, hãy ưu tiên cách cơ bản vì trình bày dễ kiểm chứng. **[?]**
- **Nội dung:**
  - L = T − U; **d/dt(∂L/∂q̇) − ∂L/∂q = Q** (Q là lực suy rộng của lực **không thế**).
  - **Tọa độ cyclic** (∂L/∂q = 0) ⇒ p_q = ∂L/∂q̇ = hằng (tổng quát của bảo toàn động lượng, momen xung lượng).
  - h = Σq̇∂L/∂q̇ − L bảo toàn nếu L không phụ thuộc t tường minh.
- **Pre:** Ràng buộc holonomic, lý tưởng (phản lực không sinh công ảo).
- **Trình tự cố định ALG-C9:** (1) Chọn f tọa độ độc lập (K7: f = 2N − #ràng buộc); (2) viết T, U theo q, q̇; (3) L; (4) phương trình E–L; (5) tuyến tính hóa (O4).
- **Đã kiểm:** Hạt trên vòng quay: L = ½mR²(θ̇² + ω²sin²θ) + mgR cosθ ⇒ θ̈ = sinθ(ω²cosθ − g/R), khớp D10.
- **Bẫy:** T sai (quên nêm chuyển động); bỏ lực không thế; quên rằng khi ràng buộc phụ thuộc t thì h **không** bằng E.

---

## PHẦN 6. DAO ĐỘNG (d) — O1 đến O8

---

### O1. Nhận dạng dao động điều hòa và "dạng chuẩn" **[C]**

- **Kiểu CHỖ:** (phương trình chuyển động của một tọa độ q, quanh **vị trí cân bằng thật** q₀).
- **Nội dung:**
  - **Dạng chuẩn:** ẍ + ω²x = 0 ⇒ **x = A cos(ωt + φ)**; T = 2π/ω.
  - v = −Aω sin(ωt + φ); a = −ω²x; **v² = ω²(A² − x²)**; v_max = Aω; a_max = Aω².
  - E = ½kA² = ½mω²A²; K và U biến thiên với tần số **2ω**.
  - Đường pha: (x/A)² + (v/(Aω))² = 1.
  - **Ánh xạ hình chiếu:** DĐĐH là hình chiếu của chuyển động tròn đều bán kính A, tốc độ góc ω.
  - **Điều kiện đầu:** A = √(x₀² + (v₀/ω)²); x₀ = A cosφ, v₀ = −Aω sinφ ⇒ tanφ = −v₀/(ωx₀) (chọn góc phần tư theo dấu).
  - **Thời gian giữa hai vị trí** (dùng vòng tròn pha): Δt = Δα/ω. Một số mốc: 0 → A: T/4; 0 → A/2: T/12; A/2 → A: T/6.
  - **Trung bình:** quãng đường một chu kỳ 4A; tốc độ trung bình nửa chu kỳ 4A/T; ⟨x²⟩ = A²/2.
- **Pre:** (i) Lực (hoặc momen) hồi phục **tỉ lệ bậc nhất** với độ lệch khỏi cân bằng; (ii) khối lượng hiệu dụng không đổi.
- **Suf-test ALG-O1 ("bộ nhận dạng chuẩn"):**
  1. Tìm **cân bằng thật** q₀ (ΣF = 0 hoặc U'(q₀) = 0). Đặt **x = q − q₀** (P13). Hằng số lực chỉ **dời gốc**: mẍ = −kx + F₀ ⇒ x' = x − F₀/k.
  2. Viết phương trình chuyển động (D1 hoặc O4 hoặc C9).
  3. Khai triển tuyến tính hóa (P12), giữ số hạng bậc nhất theo x.
  4. Đưa về **m_eff·ẍ + K_eff·x = 0** ⇒ **ω² = K_eff/m_eff**.
  5. Kiểm **K_eff > 0** (nếu K_eff < 0: không dao động, nghiệm dạng mũ, cân bằng không bền).
- **Chuyển sang Toán (V2):** ODE tuyến tính bậc hai hệ số hằng, hai hằng số tích phân (A, φ) từ điều kiện đầu.
- **Bẫy:** Gốc tọa độ **không** phải vị trí cân bằng; nhầm ω với f; nhầm hàm sin/cos khi tìm pha; dùng v = Aω cos(…) ở mọi x (chỉ tại x = 0).

---

### O2. Tổng hợp dao động, dao động điều hòa của chất điểm trong mặt phẳng **[C]**

- **Kiểu CHỖ:** (một tổ hợp các dao động thành phần).
- **Nội dung:**
  - **Cùng phương, cùng ω (phasor):** A² = A₁² + A₂² + 2A₁A₂cos(φ₂ − φ₁); tanφ = (A₁sinφ₁ + A₂sinφ₂)/(A₁cosφ₁ + A₂cosφ₂).
  - **Cùng phương, ω gần nhau (phách):** với A₁ = A₂ = A: x = 2A cos(Δω·t/2)·cos(ω̄t); biên độ điều biến, **tần số phách f_b = |f₁ − f₂|**.
  - **Hai phương vuông góc, cùng ω:** x = A cosωt, y = B cos(ωt + δ) ⇒ elip: x²/A² + y²/B² − (2xy/AB)cosδ = sin²δ. δ = 0, π: đoạn thẳng; δ = ±π/2: elip trục theo x, y.
  - **Lissajous (ω_x ≠ ω_y, tỉ số hữu tỉ):** ω_x/ω_y = (số điểm tiếp xúc với cạnh đứng x = ±A)/(số điểm tiếp xúc với cạnh ngang y = ±B) (với pha tổng quát).
  - **Dao động đẳng hướng 2D (F = −kr):** x, y độc lập cùng ω; quỹ đạo elip **tâm O**; **L = mωAB** = hằng (elip đóng như Kepler nhưng tâm ở giữa).
- **Pre:** Dao động thành phần tuyến tính; chồng chất áp dụng.
- **Suf:** Có hai dao động/nguồn tác dụng đồng thời, hoặc chuyển động 2D trong thế điều hòa.
- **Trình tự cố định ALG-O2:** (1) Biểu diễn mỗi dao động bằng phasor/số phức Âe^{iωt}; (2) cộng phasor; (3) đọc biên độ, pha; (4) nếu ω khác nhau: xét chu kỳ chung (hữu tỉ ⇒ tuần hoàn).
- **Bẫy:** Cộng biên độ đại số; nhầm phách với tổng hợp cùng tần số; hai phương vuông góc **không** cộng biên độ.

---

### O3. Các hệ dao động chuẩn: lò xo, đơn, vật lý, xoắn **[C]**

| Hệ | ω² (hoặc T) | Pre | Ghi chú |
|---|---|---|---|
| Lò xo–vật (ngang, thẳng đứng, nghiêng) | **k/m** | Hooke, lò xo nhẹ | Gốc tại **cân bằng tĩnh**: trọng lực không đổi ω |
| Lò xo có khối lượng m_s | k/(m + m_s/3) | Dao động chậm, lò xo đồng đều | O4 (đã kiểm) |
| Hai vật nối lò xo | k/μ, μ = m₁m₂/(m₁ + m₂) | Sàn nhẵn, dọc lò xo | Khối tâm chuyển động thẳng đều |
| Lò xo ghép | k_nt: 1/k = Σ1/kᵢ; k_ss = Σkᵢ | — | Thay k_eq |
| **Con lắc đơn** | **g/l** | θ₀ ≪ 1 | T ≈ T₀(1 + θ₀²/16 + 11θ₀⁴/3072) (đã kiểm) |
| Con lắc đơn có g_eff | g_eff/l | D9 | Thang máy, xe: g_eff = g − a₀ |
| Con lắc đơn dài (so với R) | g(1/l + 1/R) | Xét Trái Đất tròn | l → ∞: ω² → g/R |
| **Con lắc vật lý** (vật rắn) | **mgd/I**, I = I_cm + md² | Góc nhỏ; I cho trước | Chiều dài tương đương l_tđ = I/(md). Chu kỳ nhỏ nhất khi d = √(I_cm/m) |
| **Con lắc xoắn** | **κ/I** | Momen hồi phục = −κθ | Ghép xoắn tương tự lò xo |
| Ống chữ U (chất lỏng) | 2g/L | L là tổng chiều dài cột chất lỏng | Dùng O4 |
| Khối nổi thẳng đứng | ρ_lgA/m | A là tiết diện, lực đẩy Archimedes | Dùng O4 |
| Đường hầm xuyên tâm trong cầu đồng chất | g/R | D7 | T ≈ 84 phút (Trái Đất) |
| Vật gắn hai lò xo/dây **căng** dao động ngang | 2T₀/(mL) | T₀ là sức căng ban đầu, L độ dài mỗi nhánh | Nếu T₀ = 0 (đúng độ dài tự nhiên): lực hồi phục bậc ba (O8) |

- **Dữ kiện I_cm thường dùng (chỉ dữ kiện; chứng minh thuộc vật rắn):** thanh (vuông góc, qua tâm) mL²/12; đĩa (vuông góc mặt, qua tâm) mR²/2; vành mR²; cầu đặc 2mR²/5. Trục song song: I = I_cm + md².
- **Con lắc vật lý, hệ thức thuận nghịch (Kater):** hai trục ở hai phía khối tâm, cách nhau l_tđ, cho **cùng chu kỳ**; dùng để đo g.
- **Trình tự cố định (V1):** (1) Nhận dạng hệ trong bảng; (2) kiểm **Pre** (góc nhỏ, lò xo nhẹ…); (3) nếu không có sẵn: dùng **O4**.
- **Bẫy:** Dùng T = 2π√(l/g) khi θ₀ lớn; nhầm chiều dài l (tính đến khối tâm của vật kéo dài); quên **g_eff**; con lắc vật lý: dùng l thay vì I/(md).

---

### O4. Phương pháp năng lượng (Rayleigh) và tuyến tính hóa quanh cân bằng **[C]**

Đây là công cụ **rẻ nhất về trực giác** cho dao động một bậc tự do: **không cần lực**, chỉ cần T và U.

- **Kiểu CHỖ:** (hệ một bậc tự do, một cân bằng q₀).
- **Nội dung:** E = ½M_eff(q)q̇² + U(q) = hằng. Đặt q = q₀ + x, khai triển đến bậc hai:

> **E ≈ ½M_eff(q₀)ẋ² + ½U''(q₀)x² + hằng ⇒ ω² = U''(q₀)/M_eff(q₀)**

  - **M_eff = Σm_i(∂**r**_i/∂q)²** (mỗi vật đóng góp m_i × bình phương "hệ số vận tốc" theo q).
  - **K_eff = U''(q₀)**.
- **Pre:** Hệ bảo toàn, **một bậc tự do** (sau ràng buộc K7); biên độ nhỏ. (Nhiều bậc: O7.)
- **Suf-test ALG-O4:**
  1. Chọn **một** tọa độ q; dùng K7 biểu diễn **mọi** vật theo q.
  2. Viết K = Σ½m_iv_i² = ½M_eff(q)q̇²; U(q) gồm mọi lực thế (trọng lực, lò xo).
  3. Giải U'(q₀) = 0 ⇒ cân bằng; kiểm U''(q₀) > 0.
  4. M_eff chỉ cần tại q₀; K_eff = U''(q₀).
  5. ω² = K_eff/M_eff.
- **Cảnh báo "hiệu ứng hình học" (rất hay sai):** Với lò xo có độ dài l(q): U''(q₀) = k[(l')² + (l − l₀)·l''] + (phần trọng lực). **Nếu tại cân bằng lò xo đã biến dạng (l ≠ l₀), số hạng k(l − l₀)l'' KHÔNG được bỏ.** Chỉ khi lò xo ở đúng độ dài tự nhiên tại cân bằng thì K_eff = k(l')².
- **Mẫu dùng (đã kiểm):**
  - Con lắc đơn: K = ½ml²θ̇², U = −mgl cosθ ⇒ ω² = g/l.
  - Ống chữ U: khối lượng chuyển động ρSL, ΔU = ρgSx² ⇒ ω² = 2g/L.
  - Hai vật nối dây qua ròng rọc, một lò xo: M_eff = m₁ + m₂ (dây không dãn), K_eff = k.
- **Bẫy:** Bỏ hiệu ứng hình học; nhầm M_eff (đặc biệt khi các vật có vận tốc khác nhau theo q); dùng khi hệ không bảo toàn; quên rằng chỉ **khai triển đến bậc hai**.

---

### O5. Dao động tắt dần **[C]**

- **Kiểu CHỖ:** (phương trình chuyển động có lực cản phụ thuộc vận tốc).
- **Nội dung:** **ẍ + 2γẋ + ω₀²x = 0**, γ = b/(2m), ω₀² = k/m. Nghiệm đặc trưng r = −γ ± √(γ² − ω₀²).

| Chế độ | Điều kiện | Nghiệm |
|---|---|---|
| **Dưới tới hạn** | γ < ω₀ | x = Ae^{−γt}cos(ω_dt + φ), **ω_d = √(ω₀² − γ²)** |
| **Tới hạn** | γ = ω₀ | x = (A + Bt)e^{−γt} (về cân bằng nhanh nhất, không dao động) |
| **Quá tắt** | γ > ω₀ | x = C₁e^{r₁t} + C₂e^{r₂t}, r₁,₂ = −γ ± √(γ² − ω₀²) |

  - **Giảm lượng loga:** δ = ln(x_n/x_{n+1}) = γT_d.
  - **Hệ số phẩm chất:** Q = ω₀/(2γ) = √(km)/b. Năng lượng ∝ e^{−2γt}. **Tổn hao mỗi chu kỳ ΔE/E ≈ 2π/Q**. Sau ≈ Q/(2π) chu kỳ, năng lượng giảm e lần.
- **Ma sát khô (Coulomb) [C, đã kiểm số]:** mẍ = −kx − μmg·sgn(ẋ).
  - Tần số **vẫn** ω₀ = √(k/m); mỗi nửa chu kỳ là một DĐĐH quanh tâm **dời** ±a, với **a = μ_kmg/k**.
  - Biên độ **giảm tuyến tính**: mỗi nửa chu kỳ giảm **2a** (không phải theo hàm mũ). Các điểm dừng: x_n = ±(x₀ − 2na).
  - **Dừng hẳn** tại điểm dừng đầu tiên có |kx_n| ≤ μ_smg (tức |x_n| ≤ μ_smg/k).
- **Pre:** Cản tuyến tính theo v (hoặc ma sát khô, xử lý theo từng nửa chu kỳ P9). Cản bậc hai không tuyến tính.
- **Trình tự cố định ALG-O5:** (1) Đưa về dạng chuẩn ẍ + 2γẋ + ω₀²x = 0; (2) so sánh γ với ω₀ ⇒ chế độ; (3) viết nghiệm; (4) dùng điều kiện đầu.
- **Bẫy:** ω_d ≠ ω₀ (chỉ ≈ khi γ ≪ ω₀); nhầm hệ số 2γ và γ; T_d ≠ T₀; ma sát khô **không** cho e^{−γt}; dùng μ_k cho điều kiện dừng thay vì μ_s.

---

### O6. Dao động cưỡng bức và cộng hưởng **[C]**

- **Kiểu CHỖ:** (phương trình có lực cưỡng bức điều hòa).
- **Nội dung:** **ẍ + 2γẋ + ω₀²x = (F₀/m)cosΩt**. Nghiệm = nghiệm thuần nhất (**quá độ**, tắt dần) + **nghiệm riêng (ổn định)**:

> **x_ss = X cos(Ωt − δ)**, X = (F₀/m)/√((ω₀² − Ω²)² + 4γ²Ω²), tanδ = 2γΩ/(ω₀² − Ω²)

  (δ ∈ [0, π]; x **trễ pha** δ so với lực; δ = π/2 tại Ω = ω₀.)
  - **Cách tìm nhanh (số phức):** x̂ = (F₀/m)e^{iΩt}/(ω₀² − Ω² + 2iγΩ), x = Re x̂.
  - **Cộng hưởng biên độ:** Ω_r = √(ω₀² − 2γ²) (tồn tại nếu ω₀² > 2γ²), X_max = F₀/(2mγ√(ω₀² − γ²)). **Cộng hưởng vận tốc:** Ω = ω₀, biên độ vận tốc F₀/b.
  - **Công suất trung bình:** P̄ = ½bΩ²X²; cực đại tại Ω = ω₀, **P_max = F₀²/(2b)**; độ rộng nửa công suất ≈ 2γ = ω₀/Q (tắt yếu).
  - **Các giới hạn:** Ω ≪ ω₀: X ≈ F₀/k (tĩnh); Ω ≫ ω₀: X ≈ F₀/(mΩ²), δ → π; tại Ω = ω₀: **X = QF₀/k**.
  - **Không tắt (γ = 0), Ω = ω₀:** x = (F₀/(2mω₀))·t·sinω₀t (biên độ tăng tuyến tính).
  - **Kích thích qua chuyển động nền y = Y cosΩt:** từ mẍ = −k(x − y) − b(ẋ − ẏ), đặt z = x − y (độ biến dạng lò xo) ⇒ z̈ + 2γż + ω₀²z = −ÿ = Ω²Y cosΩt (thay F₀/m bằng Ω²Y).
- **Pre:** Hệ tuyến tính; lực điều hòa; t ≫ 1/γ cho nghiệm ổn định.
- **Trình tự cố định ALG-O6:** (1) Chuẩn hóa dạng ẍ + 2γẋ + ω₀²x = f cosΩt; (2) nghiệm riêng bằng số phức; (3) X, δ; (4) cộng hưởng: dX/dΩ = 0 hoặc dùng công thức; (5) điều kiện đầu chỉ dùng cho phần quá độ.
- **Bẫy:** Nhầm cộng hưởng **biên độ** (Ω_r) với **vận tốc** (ω₀); dùng ω_d thay ω₀; nhầm nghiệm quá độ với ổn định; dấu pha (trễ).

---

### O7. Hệ dao động ghép, mode chuẩn, hệ phương trình vi phân **[C]**

- **Kiểu CHỖ:** (hệ n bậc tự do quanh một cân bằng).
- **Nội dung:** **Mẍ + Kx = 0**, M, K đối xứng, xác định từ K_kin = ½ẋᵀMẋ, U = ½xᵀKx (tại cân bằng: K_ij = ∂²U/∂q_i∂q_j).
  - Thử x = a·e^{iωt} ⇒ **(K − ω²M)a = 0** ⇒ **det(K − ω²M) = 0** cho ω_j²; vectơ riêng a_j là **mode chuẩn**.
  - Nghiệm tổng quát: x = Σ c_j a_j cos(ω_jt + φ_j). Các mode **trực giao**: a_iᵀMa_j = 0 (i ≠ j).
- **Mẫu (đã kiểm):**
  - **Hai vật cùng khối lượng m, lò xo k với tường, lò xo ghép k_c:** ω₁² = k/m (đồng pha), **ω₂² = (k + 2k_c)/m** (ngược pha). Đổi biến ξ± = x₁ ± x₂ tách hai phương trình độc lập.
  - **Phách năng lượng:** thả x₁ = A, x₂ = 0, ghép yếu: x₁ = A cos(Δω·t/2)cos(ω̄t), x₂ = A sin(Δω·t/2)sin(ω̄t); thời gian chuyển toàn bộ năng lượng từ vật 1 sang vật 2 là π/Δω, Δω = ω₂ − ω₁.
  - **Ba vật m–M–m nối hai lò xo k (mô hình phân tử thẳng):** ω = 0 (tịnh tiến), ω² = k/m (M đứng yên, hai m ngược pha), **ω² = (k/m)(1 + 2m/M)** (hai m cùng pha, M ngược pha; tự suy dẫn bằng bảo toàn động lượng).
- **Pre:** Dao động nhỏ (đã tuyến tính hóa, P12); bảo toàn (tắt dần xử lý sau).
- **Suf:** Có ≥ 2 tọa độ dao động độc lập nối với nhau.
- **Trình tự cố định ALG-O7:**
  1. Chọn tọa độ **lệch khỏi cân bằng** (P13) cho từng vật.
  2. Lập M (từ động năng) và K (từ thế năng hoặc từ Newton).
  3. **Khai thác đối xứng trước:** nếu hệ có đối xứng, dùng tọa độ tổng/hiệu để tách khối (P5).
  4. Giải det(K − ω²M) = 0 (đa thức bậc n theo ω²).
  5. Tìm vectơ riêng từng mode (một hằng số nhân tự do).
  6. Điều kiện đầu ⇒ hệ đại số cho c_j, φ_j (dùng trực giao để tách).
- **Kiểm tra chéo:** hệ tự do (không nối tường) phải có mode ω = 0 (tịnh tiến). Tổng các ω_j² = tr(M⁻¹K).
- **Bẫy:** M, K không đối xứng (lập sai); quên mode ω = 0; đặt tọa độ tuyệt đối khi cần tương đối; quên chuẩn hóa vectơ riêng khi dùng điều kiện đầu.

---

### O8. Dao động phi tuyến và ngoài điều hòa **[EXT]**

- **Kiểu CHỖ:** (hàm U(q) có U''(q₀) = 0, hoặc biên độ không nhỏ).
- **Nội dung:**
  - **Tỉ lệ:** nếu U ∝ |x|ⁿ thì **T ∝ A^{1 − n/2}** (n = 2: không phụ thuộc biên độ; n = 4: T ∝ 1/A).
  - **Chu kỳ chính xác:** T = √(2m)∫dq/√(E − U) (C5).
  - **Duffing** (ẍ + ω₀²x + εx³ = 0, biên độ A nhỏ): **ω ≈ ω₀ + 3εA²/(8ω₀)** (đã kiểm số); ε > 0 (cứng hóa): tần số tăng theo biên độ.
  - **Con lắc đơn:** T ≈ T₀(1 + θ₀²/16 + 11θ₀⁴/3072) (đã kiểm số).
  - **Cộng hưởng tham số:** thay đổi tham số (ví dụ chiều dài con lắc) với tần số ≈ 2ω₀/n có thể khuếch đại dao động (cơ chế đu đưa). Tôi không đi sâu.
- **Pre:** E nhỏ hơn mức làm hệ thoát khỏi hố thế.
- **Trình tự cố định ALG-O8:** (1) Tìm **bậc thấp nhất khác 0** của U quanh cân bằng; (2) nếu U ~ xⁿ: dùng tỉ lệ; (3) nếu chỉ hiệu chỉnh nhỏ: dùng công thức dịch tần bậc nhất; (4) cần chính xác: tích phân ở C5.
- **Bẫy:** Dùng ω = √(U''/m) khi U'' = 0; nhầm dấu dịch tần; đánh đồng biên độ và năng lượng.

---

## PHẦN 7. CÁC BẢNG TRA CHÉO

### 7.1. Từ câu hỏi Q → công cụ ứng viên (Vấn đề 1)

| Đề hỏi | Công cụ ứng viên (theo thứ tự thử) | Ghi chú |
|---|---|---|
| Vận tốc **tại một vị trí** (không hỏi t) | C4 / C3 → K2 (a(x)) | Kiểm Pre C4 (sự kiện mất năng lượng?) |
| **Thời gian** | K1, K3, K2 (a(t), a(v)); O1 (pha); C5 (chu kỳ) | — |
| **Lực tức thời** (N, T, f) | D1 (D6 nếu cong), lấy v từ C4 | Chuỗi Năng lượng → v → Newton |
| **Gia tốc** | D1 + K7; C2 (a_cm) | Hệ nhiều vật: cả hệ rồi cô lập |
| **Điều kiện** rời mặt / dây chùng / bắt đầu trượt | τ4/τ5/τ6 + D1 (+ P10) | Bất đẳng thức |
| **Khoảng cách gần nhất, gặp nhau** | K6, K1, K4 (họ nghiệm) | Δ ≥ 0, t > 0 |
| **Dịch chuyển** của vật khi vật khác chuyển động | C2 (khối tâm) | Không có ngoại lực theo phương đó |
| **Vận tốc sau va chạm/nổ** | C6 (+ C1, C7) | Không dùng cơ năng nếu e < 1 |
| **Góc/tối ưu/vùng an toàn** | K8 (Δ, đạo hàm, bao hình) | Kiểm biên miền |
| **Chu kỳ, tần số** | O1, O3, O4; C5 | O4 khi hệ lạ |
| **Biên độ dao động** | O1 (điều kiện đầu/C4), O5, O6 | Phân biệt quá độ và ổn định |
| **Quỹ đạo** (hình dạng) | K3, K5; C7 (Binet, Kepler) | — |
| **Cân bằng, ổn định** | D11, C5 | U', U'' |
| **Năng lượng mất, nhiệt** | C3/C4 (A_nt), C6 (ΔK), D3 (μNs) | Quãng đường tương đối |
| **Công, công suất** | C3 | — |
| **Chuyển động trong hệ quay/Trái Đất** | D10 | Trục quay, ω |
| **Tần số cộng hưởng, độ rộng** | O6 | Ω_r ≠ ω₀ |

### 7.2. "Bài toán đích" để chuyển sang Vấn đề 3 (đầu ra của Vấn đề 2)

| Sau Vấn đề 2 bạn thu được | Cần kỹ năng Toán |
|---|---|
| Hệ **đại số tuyến tính** cho gia tốc, lực (D1 + K7) | Khử ẩn, định thức |
| **Phương trình bậc hai** theo t hoặc tanθ (K1, K3, K8) | Biệt thức, điều kiện nghiệm |
| **ODE tách biến** (K2, D5) | Tích phân cơ bản |
| **ODE tuyến tính hệ số hằng** (O1, O5, O6) | Phương trình đặc trưng, nghiệm riêng, số phức |
| **Hệ ODE tuyến tính/trị riêng** (O7) | Đại số tuyến tính, đối xứng |
| **Tích phân xác định** (C5 chu kỳ, công biến thiên) | Đổi biến, tích phân đặc biệt |
| **Cực trị/bất đẳng thức** (K8) | Đạo hàm, AM–GM, bao hình |
| **Khai triển Taylor/nhiễu loạn** (P12, O8) | Chuỗi lũy thừa |
| **Vector hình học** (K5, K6) | Tích vô hướng, có hướng |
| **Bất đẳng thức chế độ** (D3, P10) | Biện luận theo tham số |

Tham khảo bạn đã nêu: Boas (*Mathematical Methods in the Physical Sciences*: số phức, đại số tuyến tính, ODE, chuỗi Fourier) và Stewart (*Calculus*: tích phân, cực trị, chuỗi). Tôi không viết Vấn đề 3, theo yêu cầu.

### 7.3. Thư viện precondition nén (một dòng mỗi công cụ)

| ID | Công cụ | Kiểu CHỖ | Suf-test (rút gọn) | Post |
|---|---|---|---|---|
| K1 | Thẳng đều/biến đổi đều | (vật, khoảng, trục) | a hằng theo trục trong đoạn | 2 phương trình độc lập giữa (Δx, v₀, v, a, t) |
| K2 | a(t), a(x), a(v) | (vật, khoảng, trục) | Lực chỉ phụ thuộc một biến | Tích phân tách biến; ½v² khi a(x) |
| K3 | Rơi/ném | (vật, khoảng sau khi bắn, 2 trục) | Chỉ còn trọng lực; g hằng | x(t), y(t), quỹ đạo, điều kiện chạm |
| K4 | Chuyển động tròn | (vật, thời điểm, (t,n)) | R hằng do ràng buộc | a_n = v²/R, a_t = Rα; họ nghiệm gặp nhau |
| K5 | Chuyển động cong | (điểm quỹ đạo, (t,n) hoặc (r,φ)) | Cần ρ hoặc lực hướng tâm | ρ = v²/a_n |
| K6 | Vận tốc tương đối | (cặp đối tượng, khoảng) | Có dòng/tàu/hai vật chuyển động đều | d_min, thời điểm gặp |
| K7 | Ràng buộc động học | (dây/thanh/tiếp xúc) | Có thứ *nối/ép/dẫn* | Liên hệ v, a giữa các vật |
| K8 | Cực trị/bao hình | (tham số tự do λ) | "lớn nhất/nhỏ nhất/điều kiện để" | Δ ≥ 0, F = ∂F/∂λ = 0 |
| D1 | Newton + quét biên | (vật, thời điểm, trục) | Vật + lực; hệ quán tính; m hằng | ΣF_e = ma_e |
| D2 | Dây, ròng rọc | (dây/điểm tiếp xúc) | Có dây/ròng rọc | T đều nếu nhẹ; capstan e^{μφ} |
| D3 | Ma sát | (mặt, trạng thái) | Bề mặt nhám tiếp xúc | f ≤ μ_sN hoặc f = μ_kN; nhiệt μNs |
| D4 | Lò xo | (lò xo, biến dạng) | Có lò xo | F = −kΔl; k ghép/cắt |
| D5 | Lực cản | (vật, khoảng, theo v) | Đề cho cản ∝ v hoặc v² | v_t (a = 0); v(t), v(x) |
| D6 | Lực hướng tâm | (vật, điểm quỹ đạo, (t,n)) | Quỹ đạo cong | ΣF_n = mv²/ρ |
| D7 | Hấp dẫn | (2 vật hoặc vật–trường) | Thiên thể/độ cao lớn | GMm/r²; vỏ cầu |
| D8 | Khối lượng biến thiên | (hệ cố định + dm) | Khối lượng vào/ra | m dv/dt = F + (dm/dt)(u − v) |
| D9 | Hệ có gia tốc tịnh tiến | (hệ, a₀) | Xe/thang máy | g_eff = g − a₀ |
| D10 | Hệ quay | (hệ, trục, ω) | Vật trên/trong vật quay | Ly tâm, Coriolis, U_cf |
| D11 | Cân bằng, công ảo | (hệ cân bằng, δq) | Nhiều liên kết, cần góc/lực cân bằng | Σ**F**·δ**r** = 0 |
| C1 | Xung lượng | (Σ, [t₁,t₂], e) | Ngoại lực theo e = 0 hoặc xung nhỏ | ΣP_e bảo toàn |
| C2 | Khối tâm | (Σ, khoảng, e) | Hệ không có ngoại lực theo e | Σm_iΔx_i = 0; M**a**_cm = ΣF_ext |
| C3 | Công, động năng | (Σ, trạng thái 1→2) | Không cần t; lực biến thiên theo x | ΔK = ΣA |
| C4 | Cơ năng | (Σ, trạng thái 1→2) | Lực không thế công 0; không có sự kiện mất năng lượng | E₁ + A_nt = E₂ |
| C5 | Đồ thị thế | (U(q), E) | 1 bậc tự do, bảo toàn | Biên, cân bằng, ω, T |
| C6 | Va chạm | (Σ, [t⁻,t⁺], (n,t)) | Δt ngắn; xung ngoại xác định phương | P_e, L_O, hệ số e |
| C7 | Momen xung lượng | (Σ, khoảng, O hoặc e) | Lực đi qua O hoặc M_e = 0 | L_e bảo toàn; Kepler |
| C8 | Quét đối xứng | (hệ, phép biến đổi) | U, ràng buộc bất biến? | Đại lượng bảo toàn tương ứng |
| C9 | Lagrange | (hệ, q độc lập) | Ràng buộc holonomic lý tưởng | Euler–Lagrange, tích phân đầu |
| O1 | DĐĐH nhận dạng | (phương trình, cân bằng thật) | Lực hồi phục ∝ x | ẍ + ω²x = 0 |
| O2 | Tổng hợp dao động | (tổ hợp thành phần) | Nhiều dao động đồng thời | Phasor; phách; Lissajous |
| O3 | Bảng hệ chuẩn | (hệ trong bảng) | Nhận dạng, kiểm Pre | ω² tra bảng |
| O4 | Rayleigh | (1 bậc tự do, cân bằng) | Hệ bảo toàn, K7 đã đưa về q | ω² = U''/M_eff |
| O5 | Tắt dần | (ẍ + 2γẋ + ω₀²x = 0) | Cản ∝ v hoặc ma sát khô | ω_d, δ, Q; giảm 2a |
| O6 | Cưỡng bức | (có lực điều hòa) | Lực cưỡng bức cos | X, δ, Ω_r, P̄ |
| O7 | Hệ ghép | (n bậc tự do) | ≥ 2 tọa độ nối nhau | det(K − ω²M) = 0 |
| O8 | Phi tuyến | (U'' = 0 hoặc A lớn) | U ~ xⁿ hoặc hiệu chỉnh | T ∝ A^{1−n/2}; dịch tần |

### 7.4. Ba mươi bẫy chéo cần khắc cốt **[H]**

1. Đọc sai ràng buộc lý tưởng hóa ("nhẵn", "không dãn", "va chạm mềm", "bắt đầu trượt") (lỗi I trong M).
2. Đếm hai lần lực thế (đưa vào U mà vẫn tính công) (P6).
3. **Cơ năng không bảo toàn khi va chạm mềm, dây căng đột ngột, mắt xích dừng** (C4, C6, D8).
4. Động lượng theo pháp tuyến không bảo toàn khi va vào tường/mặt cố định (C1, C6).
5. Coi "lực hướng tâm" là một lực thêm vào FBD (D1, D6).
6. Cộng ly tâm vào Newton ở **hệ quán tính** (D10).
7. Lực quán tính có phản lực (D9).
8. Ma sát nghỉ bị coi là luôn ngược chiều chuyển động (D3).
9. Dùng độ dời thay quãng đường cho công ma sát (C3).
10. Mặt di động: coi N không sinh công (C4).
11. Bỏ hiệu ứng hình học khi lò xo đã biến dạng tại cân bằng (O4).
12. Dùng T = 2π√(l/g) khi góc lớn (O3).
13. Gốc tọa độ không phải cân bằng thật (O1).
14. ω_d ≠ ω₀; Ω_r ≠ ω₀ (O5, O6).
15. Ma sát khô không cho e^{−γt} (O5).
16. Quãng đường ≠ độ dời khi đổi chiều (K1).
17. Chậm dần đều ≠ a < 0 (K1).
18. Nhầm mặt phẳng nghiêng: góc ném đo từ mặt hay ngang (K3).
19. Mất nghiệm thứ hai của tanθ (K3, K8).
20. Bỏ họ nghiệm k ∈ ℤ khi hai vật gặp nhau trên vòng (K4).
21. Dùng R hình học thay bán kính cong ρ (K5, D6).
22. Đạo hàm bậc hai ràng buộc quên |Δ**v**|² (K7).
23. Dây chỉ kéo: nghiệm T < 0 nghĩa là dây chùng (D2, P10).
24. Nêm có gia tốc chưa biết: không dùng g_eff ngay (D9).
25. Chọn điểm O có gia tốc cho L (C7).
26. Quên khối lượng rút gọn trong bài hai vật (P7, C7).
27. Nhầm ΔK khác nhau giữa hai hệ quy chiếu (P2).
28. F = m dv/dt khi khối lượng biến thiên (D8).
29. Thiếu sự kiện trong bài nhiều giai đoạn (P9).
30. Không kiểm bất đẳng thức của chế độ đã giả sử (P10).

### 7.5. Kiểm tra cuối: bảy điều kiện trong README áp dụng cho cơ chất điểm

| Điều kiện | Hành động cụ thể |
|---|---|
| (1) **Diễn giải** | Đọc lại đề lần hai chỉ để đối chiếu **từ khóa ràng buộc**. Ghi hết điều kiện đầu, dấu, đơn vị. Vẽ hình có hệ trục. |
| (2) **Hợp lệ (Soundness)** | Với **mỗi** định luật đã dùng: chạy lại Suf-test; ghi Err nếu xấp xỉ (góc nhỏ, Δt ngắn). |
| (3) **Đóng kín** | Kiểm kê ẩn–phương trình (1.7); mỗi ẩn phải xuất hiện trong ≥ 1 phương trình. |
| (4) **Nhất quán** | **Tính cùng một đại lượng bằng hai công cụ khác nhau** (ví dụ v bằng Newton + K2 và bằng C4). Không khớp ⇒ có lỗi mô hình. |
| (5) **Xác định** | Nghiệm tồn tại (Δ ≥ 0, t > 0); bao nhiêu nghiệm (hai góc ném, hai chế độ); nghiệm bền hay không (U'' > 0). |
| (6) **Đầy đủ trường hợp** | Duyệt τ1–τ12 (1.4a) và mọi tổ hợp chế độ (P10). Kiểm các giá trị biên của tham số. |
| (7) **Biến đổi hợp lệ** | **Thứ nguyên** (P11) ở mọi dòng; **giới hạn:** m→∞, M→∞, μ→0, θ→0, k→∞, γ→0; **đối xứng** (đổi hai vật cho nhau, lật trục); **dấu** của từng thành phần. Kết quả mà giới hạn cho ra điều vô lý là kết quả sai. |

**Ví dụ giới hạn hữu ích:** Bài nêm: M → ∞ phải cho nêm đứng yên và a_rel = g sinα (đã kiểm ở Ví dụ 2). Dao động vòng quay: ω → ∞ ⇒ cosθ₀ → 0 (hạt lên ngang tâm vòng). Cưỡng bức: γ → 0 ⇒ X → ∞ tại Ω = ω₀.

---

## PHẦN 8. SÁU VÍ DỤ CHẠY THỬ GIAO THỨC (VẤN ĐỀ 1 → VẤN ĐỀ 2)

> **Lưu ý trung thực:** Đây là bài tôi **tự dựng theo cấu trúc** để minh họa, không phải đề thi có thật. Mỗi ví dụ kết thúc ở **hệ đóng kín**; các biểu thức cuối được đưa ra như **kết quả kiểm tra chéo** (phần lớn tôi đã kiểm bằng sympy/numpy, xem 9.2), không phải trọng tâm.

---

### Ví dụ 1. Ném trúng điểm A, tốc độ nhỏ nhất (K3 + K8)

**Đề (cấu trúc):** Từ O trên mặt đất ném vật tới điểm A cách O theo phương ngang d, cao h. Tìm tốc độ ném nhỏ nhất để trúng A và góc tương ứng.

**M:** O = {chất điểm, trường g đều}; V = {v₀, θ, t}; C = {không cản, bắn tại O, chạm A}; Q = {v₀,min, θ}.

**V1 (tìm CHỖ):**
- Suf K3: sau khi bắn chỉ còn trọng lực ✓.
- Từ khóa "nhỏ nhất" ⇒ K8. CHỖ: điều kiện chạm A tại τ1 (cuối).
- Tham số tự do λ = tanθ.

**V2 (chuyển sang Toán):**
- x = v₀cosθ·t = d; y = v₀sinθ·t − ½gt² = h.
- Khử t, đặt u = tanθ: **(gd²/(2v₀²))·u² − d·u + (h + gd²/(2v₀²)) = 0**.
- Có nghiệm u ⇔ Δ ≥ 0 ⇔ **v₀⁴ − 2gh·v₀² − g²d² ≥ 0** ⇔ v₀² ≥ g(h + √(d² + h²)).
- Biên Δ = 0 ⇒ nghiệm kép u = v₀²/(gd).

**Kiểm kê:** ẩn (u; v₀ là tham số cần tối ưu), 1 phương trình bậc hai ⇒ điều kiện Δ. Đóng kín.

**Kiểm tra (đã kiểm):** v₀,min² = g(h + √(d² + h²)); tanθ = (h + √(d² + h²))/d. Giới hạn h = 0: v₀² = gd, θ = 45° ✓ (tầm xa cực đại).

---

### Ví dụ 2. Vật trượt trên nêm di động, sàn nhẵn (D1 + K7, kiểm chéo bằng C1 + C4)

**Đề (cấu trúc):** Nêm M (mặt nghiêng góc α) trên sàn nhẵn; vật m đặt trên mặt nghiêng nhẵn; thả từ nghỉ. Tìm gia tốc nêm, gia tốc tương đối, lực ép N.

**M:** O = {m, M, sàn nhẵn, mặt nghiêng nhẵn}; V = {A (gia tốc nêm), a_r (gia tốc m so với nêm, dọc mặt nghiêng), N}; Q = {A, a_r, N}.

**V1 (quét biên):**
- Vật m: trọng lực; mặt nêm (N ⟂ mặt).
- Nêm M: trọng lực; phản lực sàn (đứng); N' = N (N3).
- **Ứng viên CHỖ:**
  - *C1 ngang* với Σ = m + M: ngoại lực = trọng lực (đứng) + phản lực sàn (đứng) ⇒ **Suf ✓**, P_x bảo toàn.
  - *C4* với Σ = m + M: N của cặp triệt (tổng công 0); phản lực sàn ⟂ v của nêm; trọng lực thế ⇒ **Suf ✓** (ràng buộc phụ thuộc t nằm **trong** Σ). Nhưng C4 cho **vận tốc**, không cho gia tốc trực tiếp.
  - *D1* cho m và cho M: cần khi hỏi N.
- **Cảnh báo (bẫy 10):** Nếu chỉ dùng C4 cho riêng m, sai vì N sinh công lên m.

**V2 (Route A: Newton + K7).** Chọn chiều: mặt nghiêng dốc xuống phải, nêm gia tốc sang trái (độ lớn A), vật trượt xuống dốc với a_r:
- Nêm, ngang: **MA = N sinα**
- Vật, ngang (so với đất): **m(a_r cosα − A) = N sinα**
- Vật, pháp tuyến mặt: **mg cosα − N = mA sinα**

Ẩn (A, a_r, N), 3 phương trình ⇒ **đóng kín**.

**V2 (Route B: C1 + C4, kiểm chéo).** Với vận tốc tương đối v_r, vận tốc nêm V: MV = m(v_r cosα − V) ⇒ V = mv_r cosα/(M + m). Năng lượng khi m trượt quãng s dọc mặt: mg·s sinα = ½mv_r²(M + m sin²α)/(M + m) ⇒ v_r² = 2gs sinα(M + m)/(M + m sin²α); a_r = ½·d(v_r²)/ds.

**Kết quả (đã kiểm bằng sympy; hai route khớp):**
- **A = mg sinα cosα/(M + m sin²α)**
- **a_r = (M + m)g sinα/(M + m sin²α)**
- **N = Mmg cosα/(M + m sin²α)**

**Giới hạn (bước 7):** M → ∞ ⇒ A → 0, a_r → g sinα, N → mg cosα ✓. α = 90° ⇒ N = 0, a_r = g ✓.

---

### Ví dụ 3. Đạn ghim vào vật treo, đi hết vòng tròn (C6 → C4 → D6, P9)

**Đề (cấu trúc):** Đạn m, vận tốc ngang v₀, ghim vào vật M treo bằng dây nhẹ không dãn dài l. Tìm v₀ nhỏ nhất để hệ đi hết vòng tròn thẳng đứng.

**V1 (P9: chia giai đoạn):**
- **GĐ1 (τ7): va chạm.** Xung ngoại duy nhất là sức căng dây, **thẳng đứng**; đạn bay ngang. Vậy theo **e = ngang** không có xung ngoại ⇒ **C1 ngang ✓**. Trọng lực hữu hạn bỏ qua. **C4 bị cấm** xuyên qua sự kiện này (va chạm mềm mất năng lượng).
- **GĐ2: từ đáy lên đỉnh.** C4 với Σ = (m + M) + dây: T ⟂ v ⇒ công 0; trọng lực thế ✓.
- **Sự kiện τ5 (dây căng) tại đỉnh:** D6 hướng tâm, T ≥ 0.

**V2:**
- **mv₀ = (m + M)V** (GĐ1)
- **½(m + M)V² = ½(m + M)v_đ² + (m + M)g·2l** (GĐ2)
- **T + (m + M)g = (m + M)v_đ²/l**, với **T ≥ 0** (tại đỉnh)

Ẩn (V, v_đ, T) cùng bất đẳng thức T ≥ 0. Đóng kín. Điều kiện T ≥ 0 ⇔ v_đ² ≥ gl ⇒ V² ≥ 5gl.

**Kết quả:** **v₀ ≥ ((m + M)/m)·√(5gl)**. Giới hạn M → 0: v₀ ≥ √(5gl) ✓ (chất điểm treo dây). Phần năng lượng mất trong va chạm: ΔK = ½mv₀²·M/(m + M).

---

### Ví dụ 4. Hạt trên vòng quay (D10 + O4)

**Đề (cấu trúc):** Vòng nhẵn bán kính R quay đều quanh trục thẳng đứng (đường kính) với tốc độ góc ω. Hạt m xỏ vào vòng. Tìm vị trí cân bằng và tần số dao động nhỏ.

**M:** hệ quay (P4 → D10); V = {θ (đo từ điểm thấp nhất)}; một bậc tự do (K7: f = 1).

**V1:** Hạt cân bằng trong hệ quay ⇒ bài tĩnh (D10 "nên dùng"). Coriolis ⟂ mặt vòng (cân bằng bởi phản lực pháp tuyến), **không sinh công**. Năng lượng hiệu dụng bảo toàn (D10). Dao động nhỏ ⇒ O4.

**V2:**
- **K** = ½mR²θ̇² (M_eff = mR²).
- **U_eff(θ)** = −mgR cosθ − ½mω²R²sin²θ (thế ly tâm với r_⊥ = R sinθ).
- **U_eff' = mR sinθ (g − ω²R cosθ) = 0** ⇒ θ = 0 hoặc **cosθ₀ = g/(ω²R)** (tồn tại nếu ω² > g/R).
- **U_eff''(θ₀) = mω²R²sin²θ₀** ⇒ **ω_dđ² = ω²sin²θ₀ = ω² − g²/(ω²R²)**.
- Nếu ω² < g/R: chỉ θ = 0, ω_dđ² = g/R − ω².

**Đóng kín:** 1 tọa độ, 1 điều kiện cân bằng, 1 đạo hàm bậc hai.

**Kiểm chéo:** Lagrange (C9) L = ½mR²(θ̇² + ω²sin²θ) + mgR cosθ cho θ̈ = sinθ(ω²cosθ − g/R), khớp. **Giới hạn:** ω → ∞: θ₀ → 90° ✓; ω² → g/R (từ trên): ω_dđ → 0, liên tục với nhánh dưới ✓ (điểm rẽ nhánh; tại đó U'' = 0, cần O8).

---

### Ví dụ 5. Lò xo, vật, ma sát khô (O5 + P9 + P10 + P13)

**Đề (cấu trúc):** Vật m gắn lò xo k trên mặt ngang nhám, μ_s = μ_k = μ. Kéo lệch x₀ rồi thả nhẹ. Tìm các điểm dừng và vị trí dừng hẳn.

**V1:** Sự kiện τ2 (v = 0) chia bài thành các **nửa chu kỳ** (P9). Mỗi nửa chu kỳ là một chế độ ma sát trượt, hướng ngược v (P10). Trong mỗi nửa: ma sát hằng ⇒ **dời gốc** (P13) ⇒ O1.

**V2:** Đặt a = μmg/k.
- Nửa chu kỳ chuyển động về phía x < 0 (v < 0): mẍ = −kx + μmg ⇒ tâm dao động tại **x = +a**. Điểm dừng kế = 2a − x_n.
- Nửa chu kỳ chuyển động về phía x > 0: tâm tại **x = −a**.
- ⇒ **|x_{n+1}| = |x_n| − 2a**; các điểm dừng x_n = (−1)ⁿ(x₀ − 2na).
- **Điều kiện bắt đầu chuyển động:** kx₀ > μ_smg ⇔ x₀ > a.
- **Điều kiện dừng hẳn** tại điểm dừng đầu tiên có |x_n| ≤ μ_smg/k = a.

**Đóng kín:** chuỗi truy hồi + điều kiện dừng. **Kiểm chéo bằng C3/C4:** ½kx_n² − ½kx_{n+1}² = μmg(|x_n| + |x_{n+1}|) cho cùng bước giảm 2a.

**Ví dụ số:** x₀ = 8,5a ⇒ x₁ = −6,5a, x₂ = 4,5a, x₃ = −2,5a, x₄ = 0,5a ≤ a ⇒ dừng sau 4 nửa chu kỳ tại x = +0,5a. **Đã kiểm số** (mô phỏng cho các điểm dừng 5, −4,02, 3,04, −2,06… với 2a = 0,98).

---

### Ví dụ 6. Vệ tinh giảm tốc tức thời (C7 + C4, τ10; kiểm chéo vis-viva)

**Đề (cấu trúc):** Vệ tinh trên quỹ đạo tròn bán kính r₀ (tốc độ v₀ = √(GM/r₀)). Động cơ làm tốc độ **giảm tức thời** còn αv₀ (α < 1), hướng vận tốc không đổi. Tìm khoảng cách gần nhất r_p, chu kỳ mới.

**V1:** Giai đoạn 1: xung tức thời, vị trí không đổi (τ7). Giai đoạn 2: chuyển động dưới lực hút xuyên tâm ⇒ **C7 (L bảo toàn) + C4 (E bảo toàn)**. Tại điểm giảm tốc, v ⟂ r ⇒ đó là **viễn điểm** (τ10). Điểm gần nhất cũng có v ⟂ r.

**V2:** Đặt x = r_p/r₀, v_p = αv₀/x (từ L: r_pv_p = r₀αv₀).
- ½v_p² − GM/r_p = ½α²v₀² − GM/r₀ ⇒ **(α² − 2)x² + 2x − α² = 0**.
- Nghiệm x = 1 (chính viễn điểm) và **x = α²/(2 − α²)**.
- **r_p = r₀α²/(2 − α²)**.

**Kiểm chéo (vis-viva, C7):** α²v₀² = GM(2/r₀ − 1/a) ⇒ a = r₀/(2 − α²), r_p = 2a − r₀ = r₀α²/(2 − α²) ✓. **Chu kỳ mới:** T = T₀·(2 − α²)^{−3/2} (T ∝ a^{3/2}).

**Giới hạn:** α → 1 ⇒ r_p → r₀ ✓. Điều kiện không va chạm hành tinh bán kính R_hp: r_p > R_hp ⇔ α² > 2R_hp/(r₀ + R_hp).

---

## PHẦN 9. GIẢ ĐỊNH, KIỂM CHỨNG, GIỚI HẠN VÀ BƯỚC TIẾP THEO

### 9.1. Những chỗ tôi phải diễn giải hoặc tự quyết định (hãy đối chiếu)

1. **"Tọa độ hóa mở rộng" (K7):** tôi hiểu là ALG-K7 (gán tọa độ cho mọi điểm quan trọng, viết mọi ràng buộc, đạo hàm, đếm bậc tự do). **[?]**
2. **Bộ ba CHỖ (Σ, τ, e)** và ba danh sách đặc biệt (1.4) là **đề xuất của tôi**, không có trong README. Nó cụ thể hóa "họ precondition có tham số": tham số chính là (Σ, τ, e). **[H]**
3. **Nguyên lý khử ẩn (1.6)** và **tiêu chí "có ý nghĩa" (1.5)** cũng là đề xuất của tôi. **[H]**
4. **Phần vượt ảnh [EXT]:** momen xung lượng của chất điểm và Kepler (C7), Lagrange (C9), khối lượng biến thiên (D8), công ảo (D11), dao động phi tuyến (O8), dây capstan (D2). Tôi thêm vì cần cho HSGQG/IPhO thực tế; bạn có thể bỏ nếu muốn bám sát đề cương ảnh.
5. **Ranh giới vật rắn:** con lắc vật lý/xoắn dùng I như dữ kiện; **không** làm động lực học vật rắn.
6. **Ngôn ngữ "dạng":** theo cảnh báo của bạn, ở tài liệu này mỗi *công cụ* là một "dạng" (đã gắn ID K/D/C/O/P).

### 9.2. Danh sách công thức tôi đã kiểm bằng code (sympy/numpy) so với chỉ suy dẫn tay

**Đã kiểm bằng code:**

| Nội dung | Cách kiểm | Kết quả |
|---|---|---|
| Tầm xa trên mặt nghiêng, góc tối ưu π/4 + β/2, R_max | Tối ưu số + mô phỏng động học trực tiếp | Khớp |
| Tốc độ ném tối thiểu v₀² = g(y + √(x² + y²)) | Giải bậc hai bằng sympy | Khớp |
| Nêm di động: A, a_r, N | Giải hệ 3 phương trình bằng sympy | Khớp |
| Cộng hưởng biên độ Ω_r, X_max, P_max = F₀²/(2b) | Cực đại số | Khớp |
| Chu kỳ con lắc đơn T ≈ T₀(1 + θ₀²/16 + 11θ₀⁴/3072) | Tích phân số, θ₀ = 0,6 | 1,022975 (số) so với 1,022964 (chuỗi) |
| Dịch tần Duffing ω ≈ ω₀ + 3εA²/(8ω₀) | Mô phỏng ODE, ε = 0,05 | 1,01855 (số) so với 1,01875 (công thức); sai khác bậc ε² như mong đợi |
| Hạt trên vòng quay ω_dđ² = ω² − g²/(ω²R²) | Sympy | Khớp |
| Va chạm 1D (v₁', v₂'), ΔK = ½μ_r(1 − e²)(v₁ − v₂)² | Sympy | Khớp |
| Kepler: r_min, r_max, a = k/(2\|E\|) | Sympy + số | Khớp |
| Ma sát khô: biên độ giảm 2μmg/k mỗi nửa chu kỳ | Mô phỏng ODE | 0,98 = 2·0,05·9,8 |
| Mode chuẩn hai vật ghép (k và k + 2k_c) | Trị riêng số | Khớp |
| Tán xạ đàn hồi sinθ_max = m₂/m₁ | Cực đại số | Khớp |
| Lệch Coriolis về phía đông d = (1/3)ωcosλ√(8h³/g) | Mô phỏng ODE trong hệ quay | 0,0136444 (số) so với 0,0136444 (công thức) |
| Khối lượng hiệu dụng lò xo m_s/3 | Tích phân động năng | Khớp |
| Cua nghiêng có ma sát v²_max, v²_min | Sympy | Khớp |
| Hohmann Δv₁, Δv₂ | Sympy (so với vis-viva) | Khớp |
| Kepler giảm tốc: r_p = r₀α²/(2 − α²) | Sympy | Khớp |
| Cản bậc hai: v = v_t tanh(gt/v_t), y = (v_t²/g) ln cosh | Sympy (thỏa ODE) | Khớp |
| Ba vật m–M–m: ω² = 0, k/m, k/m + 2k/M | Sympy | Khớp |
| Ngưỡng ma sát hai vật chồng (F kéo vật trên) | Sympy | Khớp |
| Capstan T ∝ e^{μφ}; F_min = μmg/√(1 + μ²) | Sympy | Khớp |

**Chỉ suy dẫn tay (chưa kiểm bằng code):** bán cầu cosθ = 2/3; vòng xiếc h ≥ 5R/2 và v_đáy² ≥ 5gl; con lắc nón; T = mg(3cosθ − 2cosθ₀); khối lượng biến thiên (tên lửa, xích 3λgx); thuận nghịch Kater; vệ tinh v² = GM/r; đường hầm T ≈ 84 phút; K6 (thuyền qua sông); các bảng lý tưởng hóa; số va chạm ⌊π·10ⁿ⌋ (kết quả nổi tiếng, tôi dựa trí nhớ). **[C] nhưng chưa kiểm số.**

### 9.3. Giới hạn đã biết

1. **Không chứng minh được tính đầy đủ của thư viện.** Danh sách τ/Σ/e (1.4) và các công cụ có thể thiếu. Cách kiểm chứng đúng là 9.4.
2. **Bước diễn giải (I trong M) vẫn cần con người.** Tôi chỉ tăng độ chú ý (bảng P8), không xóa được lỗi diễn giải.
3. **Chưa chạy trên đề thật.** Tôi không có bộ đề để đo tỉ lệ "CHỖ cần thiết nằm trong ứng viên sinh ra".
4. **Chưa phủ:** va chạm có ma sát tiếp tuyến; hệ phi holonomic; động lực học vật rắn; chất lưu; sóng; tương đối hẹp; điện từ; các bài cơ học liên quan nhiệt.
5. **Ràng buộc chi phí thời gian thi:** thuật toán "duyệt hết" (1.4) cần luyện đến mức trực giác hóa; nếu không, chi phí thời gian rất lớn. Mục tiêu là giảm trực giác *ở chỗ nguy hiểm*, không phải thay thế hoàn toàn.
6. **Đề cương HSGQG chính thức** tôi chỉ dựa vào ảnh của bạn; **[?]** các mục IPhO trích ở 0.3 nên đối chiếu bản syllabus mới nhất.
7. **Phạm vi "xác suất sai":** vì có nhiều công thức, khả năng còn lỗi nhỏ (dấu, hệ số) là có. Ưu tiên kiểm lại bằng **bước 7 của 7.5** (thứ nguyên, giới hạn, đối xứng) mỗi khi dùng.

### 9.4. Cách kiểm chứng và cải thiện thư viện (khuyến nghị) **[H]**

1. **Thử nghiệm bắt lỗi:** Chọn 15–20 bài cơ chất điểm ở mức HSGQG/IPhO đã có lời giải chuẩn. Với mỗi bài, chạy giao thức ở 1.8 **mà chưa xem lời giải**, ghi lại các CHỖ đã sinh ra và các bước "trực giác".
2. **Đo độ hụt:** So với lời giải chuẩn, đếm bao nhiêu CHỖ mà lời giải dùng **không** nằm trong danh sách sinh ra. **Mỗi CHỖ bị sót** là một mục mới cho 1.4 hoặc một Suf-test mới.
3. **Log "phần dư trực giác":** Ghi lại chính xác bước nào bạn phải "nhìn ra" mà thư viện không nói. Đó là **ranh giới hiện tại** của phương pháp; đưa vào tài liệu như "chỗ cần trực giác".
4. **Đối chứng hai công cụ:** Với mỗi bài giải bằng công cụ A, tính lại một đại lượng bằng công cụ B (7.5 điều kiện 4). Hai bài không khớp là điểm mù của thư viện.
5. **Mở rộng theo cùng khuôn:** Cho vật rắn, chất lưu… lặp lại mẫu thẻ (Kiểu CHỖ, Pre, Suf-test, Post, Err, ALG, Bẫy) để tài liệu đồng nhất.

### 9.5. Tài liệu tham khảo gợi ý (đã được dùng rộng rãi; tôi không trích dẫn từng trang) **[?]**

- **Toán (Vấn đề 3):** Boas, *Mathematical Methods in the Physical Sciences*, 3e; Stewart, *Calculus*, 7e (bạn đã nêu).
- **Cơ học chất điểm (lý thuyết):** Kleppner & Kolenkow, *An Introduction to Mechanics*; Morin, *Introduction to Classical Mechanics*.
- **Cơ học giải tích (cho C9):** Landau & Lifshitz, *Mechanics* (Vol. 1).
- **Bài tập:** Irodov, *Problems in General Physics*.
- **Syllabus:** Syllabus IPhO (bản công khai của ban tổ chức IPhO); đề cương HSGQG hiện hành của Bộ GD&ĐT (tôi chưa đối chiếu).

### 9.6. Đề xuất làm tiếp

Nếu bạn gửi cho tôi **một vài đề HSGQG/IPhO cơ chất điểm cụ thể** (dưới dạng text hoặc ảnh), tôi có thể **chạy nguyên giao thức 1.8** trên chúng: sinh danh sách (ℓ, CHỖ), lọc, viết hệ phương trình (Vấn đề 2) và **chỉ ra bước nào thư viện không phủ**, để bổ sung ngay các thẻ còn thiếu (đúng tinh thần 9.4). Tôi cũng có thể viết thêm Phụ lục cho **động lực học vật rắn** theo cùng khuôn nếu bạn muốn mở rộng phạm vi.
