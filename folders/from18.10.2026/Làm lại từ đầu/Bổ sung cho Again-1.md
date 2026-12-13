# BẢN ĐỒ TRI THỨC GỐC — HÓA HỌC THPT (PHẦN BỔ SUNG)
## (Các mảng còn thiếu so với bản gốc — cùng tinh thần: bản chất, ví dụ, vì sao, liên hệ)

> **Lưu ý:** File này **không lặp lại** bất kỳ nội dung nào đã có trong file gốc. Nó chỉ bổ sung những mảng kiến thức thuộc chương trình THPT mà bản gốc còn bỏ sót, được đánh số tiếp nối logic của bản đồ cũ (Phần I-bổ sung, III-bổ sung, IV-bổ sung, V-bổ sung, và một Phần VII hoàn toàn mới). Đọc file này **song song, lồng vào** đúng vị trí tương ứng trong bản gốc, vì mỗi mục dưới đây đều "mọc ra" từ một khái niệm đã có ở file cũ.

---

## PHẦN I – BỔ SUNG: Hình dạng phân tử & các loại liên kết còn thiếu

*(Mọc ra từ mục "Liên kết cộng hóa trị" và "Quy tắc octet" ở Phần II file gốc — vì file gốc mới nói liên kết là gì, chưa nói phân tử có liên kết đó sẽ mang hình dạng không gian ra sao.)*

### Sự lai hóa orbital (sp, sp², sp³)
Khi một nguyên tử (điển hình là Carbon, Nitơ, Oxy) tham gia liên kết, các AO gốc của nó (1 AO s và vài AO p riêng lẻ, hình dạng và mức năng lượng khác nhau) sẽ **trộn lẫn lại với nhau** để tạo ra một bộ AO mới, giống hệt nhau về hình dạng và năng lượng, gọi là **AO lai hóa**. Đây không phải là một quá trình vật lý tách biệt xảy ra trước khi liên kết hình thành, mà là một **mô hình toán học** giúp giải thích tại sao các liên kết quanh một nguyên tử trung tâm lại phân bố đối xứng, đều đặn trong không gian — thay vì lệch lạc theo đúng hình dạng "méo mó" của các AO s, p riêng lẻ ban đầu.
- **Lai hóa sp³**: 1 AO s trộn với 3 AO p → 4 AO lai hóa giống hệt nhau, hướng ra 4 đỉnh của một hình tứ diện đều (góc giữa chúng ~109,5°). Đây là kiểu lai hóa của Carbon trong ankan (4 liên kết đơn), giải thích vì sao mạch ankan có dạng "zic-zắc" trong không gian chứ không thẳng hàng.
- **Lai hóa sp²**: 1 AO s trộn với 2 AO p → 3 AO lai hóa nằm trong một mặt phẳng, góc ~120°; AO p còn lại (chưa lai hóa) nằm vuông góc với mặt phẳng đó, dùng để tạo liên kết π. Đây là kiểu lai hóa của Carbon mang liên kết đôi (anken) — giải thích vì sao phân tử anken phẳng và vì sao liên kết đôi C=C không thể tự xoay tự do (phần π chắn ngang).
- **Lai hóa sp**: 1 AO s trộn với 1 AO p → 2 AO lai hóa thẳng hàng, góc 180°; 2 AO p còn lại tạo 2 liên kết π vuông góc nhau. Đây là kiểu lai hóa của Carbon mang liên kết ba (ankin) — giải thích vì sao phân tử ankin có dạng thẳng hàng tại vị trí liên kết ba.

### Thuyết VSEPR và hình dạng phân tử
VSEPR (thuyết đẩy giữa các cặp electron lớp vỏ hóa trị) dự đoán hình dạng không gian của một phân tử dựa trên nguyên tắc đơn giản: các cặp electron (dù là cặp liên kết hay cặp electron riêng/không liên kết) xung quanh một nguyên tử trung tâm đều **mang điện tích âm nên đẩy nhau**, và chúng sẽ tự sắp xếp sao cho **khoảng cách giữa chúng là xa nhau nhất có thể** trong không gian ba chiều — giống như việc bơm nhiều quả bóng bay buộc chung một điểm, chúng sẽ tự tỏa ra đều các hướng để chiếm ít không gian chung nhất.

Điều thú vị và hay bị bỏ sót: **cặp electron riêng (không liên kết) đẩy mạnh hơn** cặp electron liên kết (vì cặp riêng chỉ bị một hạt nhân hút, "phình to" hơn, chiếm nhiều không gian góc hơn). Đây là lý do phân tử nước (O có 2 cặp liên kết O-H và 2 cặp electron riêng) có góc liên kết H-O-H chỉ khoảng 104,5° thay vì đúng 109,5° như lai hóa sp³ lý thuyết — hai cặp electron riêng "đẩy" hai liên kết O-H ép sát lại gần nhau hơn một chút.

### Liên kết cho – nhận (liên kết phối trí)
Là một trường hợp đặc biệt của liên kết cộng hóa trị: thay vì **mỗi nguyên tử góp 1 electron** vào cặp electron chung (kiểu thông thường), liên kết cho – nhận hình thành khi **một nguyên tử góp trọn cả cặp electron** (nguyên tử này phải có sẵn cặp electron riêng chưa dùng), còn nguyên tử kia chỉ "nhận" cặp đó vào một AO trống của mình. Ví dụ: trong ion NH₄⁺, nguyên tử N của NH₃ có sẵn 1 cặp electron riêng; khi NH₃ gặp H⁺ (ion không còn electron nào, chỉ là một hạt nhân trần), cặp electron riêng đó được N "nhường hẳn" để tạo liên kết với H⁺, hình thành liên kết N→H thứ tư. Về bản chất, liên kết cho-nhận hình thành xong thì **không còn phân biệt được** với 3 liên kết N-H thông thường kia nữa (cả 4 liên kết N-H trong NH₄⁺ hoàn toàn giống hệt nhau) — sự khác biệt chỉ nằm ở *nguồn gốc hình thành*, không nằm ở bản chất liên kết sau khi đã tạo xong.

### Tương tác Van der Waals
Đây là loại lực hút liên phân tử **yếu nhất** trong tất cả (yếu hơn cả liên kết hydro), nhưng tồn tại ở **mọi phân tử**, kể cả những phân tử hoàn toàn không phân cực (như khí hiếm, hay các phân tử hydrocarbon). Bản chất của nó: electron trong một phân tử luôn chuyển động, nên tại một thời điểm bất kỳ, sự phân bố electron có thể bị lệch tạm thời về một phía, tạo ra một **lưỡng cực tức thời** (dù trung bình theo thời gian, phân tử vẫn không phân cực). Lưỡng cực tức thời này lại "cảm ứng" lên phân tử bên cạnh, khiến phân tử đó cũng hình thành một lưỡng cực tạm thời tương ứng (ngược chiều) — hai lưỡng cực tạm thời này hút nhau yếu ớt. Vì tương tác này quá yếu, nó chỉ đủ sức giữ các phân tử lại với nhau khi phân tử đủ lớn (nhiều electron) hoặc ở nhiệt độ rất thấp — đây là lý do vì sao trong cùng dãy đồng đẳng ankan, phân tử càng lớn (càng nhiều electron) thì nhiệt độ sôi càng cao (tương tác Van der Waals càng mạnh), dù bản thân các phân tử ankan không hề phân cực và không có liên kết hydro.

**→ Quan hệ:** Mục này lấp đầy "khoảng trống không gian" giữa Phần I (liên kết là electron được tổ chức ra sao) và Phần V (tính chất hữu cơ phụ thuộc cấu tạo): sự lai hóa quyết định **hình học phân tử**, hình học phân tử cùng với độ phân cực của liên kết quyết định phân tử có phân cực toàn phần hay không, và độ phân cực đó cùng với tương tác Van der Waals/liên kết hydro lại quyết định trực tiếp **nhiệt độ sôi, độ tan** — những tính chất vật lý mà Phần V hay nhắc đến nhưng chưa giải thích gốc rễ.

---

## PHẦN III – BỔ SUNG: Định lượng hóa Nhiệt hóa học & Tốc độ phản ứng

*(Mọc ra từ III.2 và III.3 file gốc — file gốc mới giảng về bản chất ΔH và tốc độ phản ứng một cách định tính; phần này bổ sung công cụ để TÍNH được chúng bằng số liệu cụ thể.)*

### Phương trình nhiệt hóa học
Là phương trình phản ứng được viết kèm theo **ba thông tin bắt buộc** mà phương trình hóa học thông thường không có: trạng thái của chất (rắn/lỏng/khí/dung dịch, vì cùng một chất ở các trạng thái khác nhau có năng lượng khác nhau), hệ số cân bằng tỉ lệ với giá trị ΔH đi kèm, và giá trị **biến thiên enthalpy chuẩn** (ΔH°) của đúng phản ứng với hệ số đó. Ví dụ: C(s) + O₂(g) → CO₂(g), ΔH° = -393,5 kJ. Lưu ý quan trọng hay bị hiểu nhầm: nếu nhân đôi toàn bộ hệ số phương trình, giá trị ΔH cũng phải **nhân đôi theo** — vì ΔH tỉ lệ thuận với lượng chất phản ứng, không phải một hằng số cố định gắn liền với "loại phản ứng".

### Enthalpy tạo thành (ΔfH°)
Là biến thiên enthalpy của phản ứng tạo thành **đúng 1 mol một chất** từ các **đơn chất bền vững nhất** của những nguyên tố cấu thành chất đó, ở điều kiện chuẩn. Quy ước: enthalpy tạo thành của **đơn chất bền vững nhất** luôn được gán bằng **0** (vì đó là "điểm xuất phát", không có sự tạo thành nào xảy ra). Đây là lý do bảng enthalpy tạo thành chuẩn trở thành một "ngân hàng dữ liệu" dùng để tính ΔH của bất kỳ phản ứng nào mà không cần đo thực nghiệm trực tiếp.

### Định luật Hess và cách tính ΔH phản ứng
Định luật Hess phát biểu: **ΔH của một phản ứng chỉ phụ thuộc vào trạng thái đầu và trạng thái cuối, không phụ thuộc vào việc phản ứng đi qua bao nhiêu bước trung gian**. Về bản chất, đây chỉ là một hệ quả của việc enthalpy là một **hàm trạng thái** (giống như độ cao của một ngọn núi: dù bạn leo theo đường nào để lên tới đỉnh, độ cao bạn đạt được so với chân núi vẫn là một con số cố định, không phụ thuộc đường đi). Nhờ định luật này, ta có công thức tính nhanh:
$$\Delta H^{\circ}_{pứ} = \sum \Delta_f H^{\circ}_{(sản\ phẩm)} - \sum \Delta_f H^{\circ}_{(chất\ phản\ ứng)}$$
(mỗi giá trị nhân với hệ số cân bằng tương ứng) — công thức này **thực chất chính là một bài toán bảo toàn năng lượng theo "lộ trình vòng"**: thay vì đi thẳng từ chất phản ứng sang sản phẩm, ta tưởng tượng đi "vòng" qua các đơn chất bền (phân hủy chất phản ứng về đơn chất, rồi tổng hợp đơn chất đó thành sản phẩm), và vì ΔH không phụ thuộc đường đi nên kết quả hai lộ trình phải bằng nhau.

### Biểu thức tốc độ phản ứng (định luật tác dụng khối lượng)
Với phản ứng đơn giản dạng aA + bB → sản phẩm, tốc độ phản ứng tức thời tại một thời điểm được biểu diễn bằng công thức:
$$v = k \cdot [A]^{m} \cdot [B]^{n}$$
trong đó [A], [B] là nồng độ mol tại thời điểm xét, **k là hằng số tốc độ** (một con số đặc trưng riêng cho mỗi phản ứng ở một nhiệt độ xác định — k càng lớn thì phản ứng vốn dĩ xảy ra càng nhanh, độc lập với nồng độ), còn **m, n là bậc riêng phần** của phản ứng theo từng chất (**bậc phản ứng không nhất thiết bằng hệ số cân bằng a, b** trong phương trình — đây là điểm hay gây nhầm lẫn nhất; bậc phản ứng là một đại lượng thực nghiệm, phải đo đạc mới biết chính xác, trừ phản ứng đơn giản một giai đoạn). Tổng (m+n) gọi là **bậc phản ứng toàn phần**. Công thức này chính là phiên bản "định lượng hóa" của quy luật định tính đã nêu ở file gốc (nồng độ tăng → tốc độ tăng) — nó cho biết tốc độ tăng theo **đúng tỉ lệ lũy thừa nào**, chứ không chỉ nói chung chung là "tăng".

**→ Quan hệ:** Hai mục này không đưa ra lý thuyết mới nào về bản chất phản ứng — chúng chỉ là bước "gắn con số" vào đúng hai câu hỏi định tính mà file gốc đã đặt ra ở III.2 và III.3: ΔH tỏa/thu bao nhiêu kJ chính xác (dùng định luật Hess), và tốc độ nhanh/chậm theo đúng công thức toán nào (dùng biểu thức tốc độ). Đây là nền tảng trực tiếp cho các bài toán tính toán ở Phần VI.

---

## PHẦN IV – BỔ SUNG: Hóa vô cơ còn thiếu

*(Mọc ra từ Phần IV file gốc — các nhóm nguyên tố/chủ đề mà file gốc liệt kê tên nhưng chưa khai triển, hoặc hoàn toàn chưa nhắc tới.)`

### Nhóm Nitơ – chi tiết: Ammonia, muối Ammonium, Axit Nitric
- **Ammonia (NH₃)**: Phân tử hình chóp (do lai hóa sp³ của N, có 1 cặp electron riêng — xem Phần I-bổ sung), tan rất tốt trong nước nhờ tạo liên kết hydro. Thể hiện **tính bazơ yếu** (nhận proton theo Bronsted-Lowry, tạo NH₄⁺ + OH⁻) và đồng thời thể hiện **tính khử** (vì N trong NH₃ đang ở số oxi hóa thấp nhất, -3, nên dễ bị oxi hóa lên các mức cao hơn khi gặp chất oxi hóa mạnh, ví dụ cháy trong oxy tạo N₂ hoặc NO tùy điều kiện xúc tác).
- **Muối Ammonium (chứa NH₄⁺)**: Thể hiện tính axit yếu khi tan trong nước (đúng theo quy luật thủy phân muối đã học ở III.4 — gốc bazơ yếu NH₄⁺ phản ứng với nước sinh thêm H⁺). Đặc trưng là phản ứng với dung dịch kiềm khi đun nóng, giải phóng khí NH₃ có mùi khai — đây là phản ứng trao đổi ion kèm tạo chất khí thoát ra, dùng để nhận biết ion ammonium.
- **Axit Nitric (HNO₃)**: Là axit mạnh (điện li hoàn toàn), nhưng đặc biệt hơn hẳn các axit mạnh khác vì nguyên tử N trong gốc NO₃⁻ đang ở số oxi hóa **cao nhất** (+5) — nên ngoài vai trò axit thông thường (phản ứng với bazơ, oxit bazơ, muối cacbonat), HNO₃ còn thể hiện **tính oxi hóa mạnh** khi phản ứng với kim loại: thay vì khí H₂ thoát ra (như axit thông thường phản ứng với kim loại), N trong HNO₃ sẽ bị khử (nhận electron từ kim loại) xuống các mức oxi hóa thấp hơn, tạo ra các sản phẩm khử khác nhau (NO₂, NO, N₂O, N₂, hoặc thậm chí NH₄NO₃) tùy nồng độ axit và độ hoạt động của kim loại.

### Nhóm Lưu huỳnh – chi tiết: SO₂, Axit Sulfuric, Mưa axit
- **Lưu huỳnh đioxit (SO₂)**: S đang ở số oxi hóa trung gian (+4, giữa -2 và +6), nên vừa có **tính khử** (dễ bị oxi hóa tiếp lên SO₃, +6) vừa có **tính oxi hóa** (có thể bị khử xuống S hoặc H₂S) tùy chất phản ứng cùng — một ví dụ điển hình khác của nguyên lý "số oxi hóa trung gian → lưỡng tính oxi hóa-khử" đã nêu ở file gốc. SO₂ là một trong các tác nhân chính gây ra **mưa axit** (SO₂ trong khí quyển bị oxi hóa thành SO₃, hợp với hơi nước tạo H₂SO₄ rơi xuống cùng mưa).
- **Axit Sulfuric đặc (H₂SO₄ đặc)**: Khác hẳn với H₂SO₄ loãng (chỉ là axit mạnh thông thường), H₂SO₄ đặc thể hiện **tính oxi hóa mạnh** (do S ở +6) và đặc biệt có **tính háo nước cực mạnh** (hút ẩm, thậm chí có thể "rút" nguyên tử H và O ra khỏi hợp chất hữu cơ như đường theo đúng tỉ lệ tạo nước, để lại cacbon đen — đây là lý do H₂SO₄ đặc gây bỏng nặng và than hóa các vật liệu hữu cơ khi tiếp xúc).

### Nước cứng
Là nước có chứa hàm lượng đáng kể các ion kim loại kiềm thổ (chủ yếu Ca²⁺, Mg²⁺) hòa tan. Nước cứng gây nhiều phiền toái thực tế: làm xà phòng khó tạo bọt (ion Ca²⁺, Mg²⁺ phản ứng với xà phòng tạo kết tủa không tan), và khi đun nóng, các ion này kết hợp với gốc cacbonat tạo kết tủa CaCO₃/MgCO₃ bám cặn vào thành ấm, ống dẫn nước (đúng theo nguyên lý phản ứng trao đổi ion tạo kết tủa đã học ở III.4). Có hai loại: **nước cứng tạm thời** (chứa gốc HCO₃⁻, có thể làm mềm bằng cách đun sôi để đẩy cân bằng giải phóng CO₂ và tạo kết tủa cacbonat) và **nước cứng vĩnh cửu** (chứa gốc Cl⁻, SO₄²⁻, không mất đi khi đun sôi, phải xử lý bằng hóa chất như Na₂CO₃ để kết tủa hết Ca²⁺/Mg²⁺).

### Một số kim loại chuyển tiếp khác: Crom, Đồng
- **Crom (Cr)**: Giống Fe, Cr có nhiều mức số oxi hóa phổ biến (phổ biến nhất +2, +3, +6), do cùng nguyên nhân cấu hình electron phân lớp d linh hoạt đã nêu ở file gốc. Hợp chất Cr(+6) (như CrO₃, muối cromat/đicromat) có tính oxi hóa rất mạnh, trong khi Cr(+3) tương đối bền.
- **Đồng (Cu)**: Có tính khử yếu hơn hẳn Fe (đứng sau H trong dãy điện hóa), nên Cu không phản ứng được với axit loãng thông thường (HCl, H₂SO₄ loãng) để giải phóng khí H₂ — đây là một ứng dụng trực tiếp, cụ thể của dãy điện hóa đã học ở III.1 (kim loại đứng sau H không đẩy được H ra khỏi axit).

### Điều chế kim loại
Đây là vế "ứng dụng ngược" của khái niệm tính khử của kim loại đã học: muốn điều chế một kim loại từ hợp chất của nó (ion kim loại Mⁿ⁺ trong quặng), về bản chất ta phải **khử** ion đó (cho nó nhận lại electron để trở về kim loại tự do, số oxi hóa 0) — nguyên lý chọn phương pháp phụ thuộc trực tiếp vào **độ hoạt động (tính khử)** của kim loại đó, lấy ngay từ vị trí trong dãy điện hóa:
- **Phương pháp thủy luyện** (dùng kim loại có tính khử mạnh hơn để đẩy kim loại cần điều chế ra khỏi dung dịch muối của nó) — áp dụng với kim loại có tính khử yếu, trung bình (như Cu, Ag).
- **Phương pháp nhiệt luyện** (dùng chất khử hóa học như CO, H₂, Al ở nhiệt độ cao để khử oxit kim loại) — áp dụng với kim loại có tính khử trung bình (như Fe, Zn).
- **Phương pháp điện phân** (dùng dòng điện cưỡng ép, đã học ở III.1) — bắt buộc phải dùng với kim loại có tính khử rất mạnh (như Na, K, Ca, Al), vì không có chất khử hóa học thông thường nào đủ mạnh để khử được chúng.

### Nhận biết một số ion và chất vô cơ
Đây là phần ứng dụng trực tiếp, thực hành của phản ứng trao đổi ion (III.4): để xác định một dung dịch có chứa ion nào, ta cho nó phản ứng với một thuốc thử thích hợp sao cho tạo ra **dấu hiệu quan sát được bằng mắt thường** (kết tủa có màu đặc trưng, khí thoát ra có mùi/màu đặc trưng, hoặc đổi màu). Ví dụ: ion Cl⁻ nhận biết bằng dung dịch AgNO₃ (tạo kết tủa trắng AgCl); ion SO₄²⁻ nhận biết bằng dung dịch BaCl₂ (tạo kết tủa trắng BaSO₄ không tan trong axit); ion Fe³⁺ có màu vàng nâu đặc trưng trong dung dịch; khí NH₃ nhận biết bằng mùi khai và làm xanh giấy quỳ ẩm.

### Phức chất (sơ lược)
Phức chất là hợp chất trong đó một ion kim loại chuyển tiếp (gọi là **nguyên tử/ion trung tâm**) liên kết với một số phân tử hoặc ion khác (gọi là **phối tử**, ligand) bằng chính **liên kết cho – nhận** đã nói ở Phần I-bổ sung: phối tử là bên có sẵn cặp electron riêng, góp hẳn cặp đó cho obitan trống của ion kim loại trung tâm. Ví dụ: ion Cu²⁺ (không màu khi cô lập) khi kết hợp với 4 phân tử NH₃ (mỗi NH₃ góp cặp electron riêng trên N) tạo thành phức chất [Cu(NH₃)₄]²⁺ có màu xanh lam đặc trưng — đây là phản ứng thường dùng để nhận biết ion Cu²⁺. Khả năng tạo phức chất màu sắc đa dạng chính là lý do các kim loại chuyển tiếp thường cho hợp chất có màu sắc phong phú hơn hẳn kim loại nhóm A.

**→ Quan hệ:** Toàn bộ Phần IV-bổ sung không đưa ra nguyên lý mới nào — mỗi mục chỉ là việc "gọi tên cụ thể" một tình huống đã được quy luật ở Phần I-III dự đoán sẵn: số oxi hóa trung gian → lưỡng tính oxi hóa-khử (SO₂ lặp lại đúng mẫu đã thấy ở Fe, ở nhóm O-S trong file gốc); tính khử mạnh/yếu → chọn phương pháp điều chế tương ứng (lấy thẳng từ dãy điện hóa III.1); phản ứng trao đổi ion tạo kết tủa/khí/màu đặc trưng → dùng làm công cụ nhận biết (ứng dụng ngược của III.4); cặp electron riêng + obitan trống → liên kết cho-nhận lặp lại dưới dạng phức chất.

---

## PHẦN V – BỔ SUNG: Dẫn xuất Halogen & Lipid (Chất béo)

*(Mọc ra từ V.2 — hydrocarbon — và V.3 — este — ở file gốc.)*

### Dẫn xuất halogen của hydrocarbon
Là hợp chất hữu cơ trong đó một hay nhiều nguyên tử H của hydrocarbon được **thay thế** bởi nguyên tử halogen (thường gặp nhất là Cl, Br). Vì liên kết C-halogen phân cực khá rõ (halogen có độ âm điện lớn hơn hẳn C — nhắc lại Phần I), nguyên tử carbon mang halogen trở thành một "điểm yếu", dễ bị tấn công bởi các tác nhân khác, nên dẫn xuất halogen có hai phản ứng đặc trưng:
- **Phản ứng thế**: nguyên tử halogen bị thay thế bởi một nhóm nguyên tử khác (ví dụ thế bằng nhóm -OH khi phản ứng với dung dịch kiềm, tạo lại ancol) — đây là phản ứng **ngược chiều** với chính phản ứng điều chế dẫn xuất halogen từ ancol, cho thấy mối liên hệ hai chiều giữa hai nhóm chất.
- **Phản ứng tách** (tách HX): trong điều kiện có bazơ mạnh và đun nóng, phân tử dẫn xuất halogen có thể "tách" ra đồng thời nguyên tử halogen và một nguyên tử H ở carbon bên cạnh, hình thành một **liên kết đôi C=C mới** — đây chính là một con đường điều chế anken trong phòng thí nghiệm, cho thấy dẫn xuất halogen là "cầu nối" biến hydrocarbon no thành hydrocarbon không no.

### Lipid (Chất béo / Triglixerit)
Chất béo là một loại **este đặc biệt**, được tạo thành từ phản ứng este hóa (đã học ở V.3 file gốc) giữa **glixerol** (một ancol đa chức, có 3 nhóm -OH) và **axit béo** (các axit cacboxylic mạch carbon rất dài, thường không phân nhánh) — vì glixerol có 3 nhóm -OH nên nó phản ứng với 3 phân tử axit béo (có thể giống hoặc khác nhau), tạo ra một phân tử este có 3 "nhánh" axit béo, gọi là triglixerit.
- Axit béo **no** (toàn liên kết đơn trong mạch carbon) tạo ra chất béo thường **ở thể rắn** ở nhiệt độ thường (mỡ động vật) — vì mạch no thẳng, các phân tử dễ xếp khít vào nhau.
- Axit béo **không no** (có liên kết đôi) tạo ra chất béo thường **ở thể lỏng** ở nhiệt độ thường (dầu thực vật) — vì liên kết đôi tạo ra "khúc gấp" trong mạch, khiến các phân tử khó xếp khít, lực hút liên phân tử yếu hơn.

#### Phản ứng xà phòng hóa
Là phản ứng thủy phân este đặc biệt (lặp lại đúng nguyên lý thủy phân este trong môi trường bazơ đã học ở V.3 file gốc), áp dụng riêng cho chất béo: chất béo + dung dịch kiềm (NaOH/KOH), đun nóng → glixerol + muối của axit béo (chính là **xà phòng**). Phản ứng gần như một chiều (không thuận nghịch), vì muối axit béo (xà phòng) rất bền trong môi trường kiềm, không dễ phản ứng ngược trở lại — đúng theo quy luật đã nêu ở file gốc về thủy phân este trong môi trường bazơ.

**→ Quan hệ:** Hai mục này không mang lý thuyết mới — dẫn xuất halogen chỉ là phiên bản "có thêm nguyên tử halogen phân cực" của hydrocarbon (V.2), còn lipid chỉ đơn thuần là một **trường hợp cụ thể, quy mô lớn hơn** của phản ứng este hóa/thủy phân este đã học trọn vẹn ở V.3 — khác biệt duy nhất là ancol tham gia có 3 nhóm chức (glixerol) thay vì 1 nhóm chức, nên tạo ra một phân tử "ba nhánh" thay vì một phân tử đơn giản.

---

## PHẦN VII — Hóa học, đời sống và vấn đề kinh tế – xã hội – môi trường

*(Đây là mảng hoàn toàn mới so với file gốc: ứng dụng thực tiễn của các nguyên lý đã học vào các vấn đề thời sự — pin, phân bón, nhiên liệu, vật liệu.)*

### Pin và Ắc quy (nguồn điện hóa học thực tế)
Đây chính là **ứng dụng thực tế, thương mại hóa** của khái niệm "pin điện hóa" đã học ở III.1 file gốc — không có nguyên lý mới nào ở đây, chỉ là việc chọn đúng cặp chất khử/chất oxi hóa cụ thể để tối ưu hiệu năng:
- **Pin (nguồn điện một lần)**: ví dụ pin Zn-MnO₂ (pin khô thông dụng) — phản ứng oxi hóa-khử chỉ xảy ra được **một chiều**, khi chất phản ứng dùng hết thì pin hết điện vĩnh viễn, không nạp lại được.
- **Ắc quy (nguồn điện có thể sạc lại)**: ví dụ ắc quy chì-axit (dùng trong xe hơi) — phản ứng oxi hóa-khử ở đây có thể bị **đảo ngược chiều** khi cấp điện từ ngoài vào (chính là một dạng điện phân, đã học ở III.1): quá trình sạc "cưỡng ép" phản ứng chạy ngược trở lại thành chất ban đầu, tái tạo lại khả năng phát điện cho ắc quy.

### Nhiên liệu và vấn đề năng lượng
Nhiên liệu (than, dầu mỏ, khí gas, hydro...) là các chất khi cháy (phản ứng với oxy) giải phóng một lượng nhiệt lớn — về bản chất đây chính là phản ứng tỏa nhiệt mạnh (ΔH rất âm) đã học ở III.2, với giá trị **năng suất tỏa nhiệt** (nhiệt lượng tỏa ra khi đốt cháy hoàn toàn 1 kg hay 1 mol nhiên liệu) là tiêu chí quan trọng để so sánh và lựa chọn loại nhiên liệu. Vấn đề môi trường đi kèm: đốt cháy nhiên liệu hóa thạch (chứa C, H, và tạp chất S, N) luôn sinh ra CO₂ (gây hiệu ứng nhà kính) và các oxit của lưu huỳnh, nitơ (tiền thân trực tiếp của mưa axit — nhắc lại Phần IV-bổ sung).

### Phân bón hóa học
Là các hợp chất cung cấp những nguyên tố dinh dưỡng thiết yếu cho cây trồng, được phân loại theo chính nguyên tố dinh dưỡng chủ đạo mà chúng cung cấp (nhắc lại trực tiếp từ nhóm Nitơ – Photpho ở Phần IV file gốc):
- **Phân đạm**: cung cấp Nitơ (dưới dạng muối ammonium, muối nitrat, hoặc ure — ure khi vào đất bị thủy phân dần giải phóng NH₃/NH₄⁺ cho cây hấp thụ).
- **Phân lân**: cung cấp Photpho (thường dưới dạng muối photphat).
- **Phân kali**: cung cấp Kali (dưới dạng muối kali tan, ví dụ KCl, K₂SO₄).
- Chỉ tiêu đánh giá chất lượng phân bón (độ dinh dưỡng) được tính dựa trên **hàm lượng phần trăm khối lượng** của nguyên tố dinh dưỡng tương ứng (hoặc oxit tương ứng) có trong phân bón — đây là một bài toán áp dụng trực tiếp phương pháp bảo toàn nguyên tố đã học ở Phần VI file gốc.

### Vật liệu polime trong đời sống và vấn đề ô nhiễm nhựa
Nhắc lại và mở rộng mục V.6 file gốc theo hướng ứng dụng – xã hội: vì các polime tổng hợp (chất dẻo, nhựa) thường có mạch carbon rất bền, ít phản ứng (tương tự tính trơ của ankan mạch no đã học ở V.2), nên chúng **phân hủy cực kỳ chậm** trong tự nhiên (có thể mất hàng trăm năm), gây ra vấn đề **ô nhiễm rác thải nhựa** kéo dài trên diện rộng — đây là động lực cho xu hướng phát triển **polime phân hủy sinh học** (được thiết kế với một số liên kết kém bền hơn xen vào mạch, như liên kết este, giúp vi sinh vật dễ phân cắt mạch hơn hẳn polime gốc hydrocarbon thuần túy).

**→ Quan hệ:** Toàn bộ Phần VII không đưa ra một khái niệm hóa học nào thực sự mới — nó là bằng chứng rõ ràng nhất cho thấy **bốn nguyên lý ở Phần III file gốc (đặc biệt là III.1 và III.2) đủ sức giải thích trọn vẹn các vấn đề công nghệ, kinh tế, môi trường của đời sống thực tế**: pin/ắc quy chỉ là ứng dụng của pin điện hóa và điện phân; nhiên liệu chỉ là ứng dụng của phản ứng tỏa nhiệt; phân bón chỉ là ứng dụng của nhóm N-P và phép tính bảo toàn nguyên tố; ô nhiễm nhựa chỉ là hệ quả trực tiếp của độ bền liên kết C-C đã học ở V.2. Đây chính là minh chứng cho nguyên tắc cốt lõi xuyên suốt toàn bộ bản đồ tri thức: **nắm chắc gốc, mọi "ngọn" đều tự suy ra được.**

---

## SƠ ĐỒ BỔ SUNG (lồng vào sơ đồ tổng quát của file gốc)

```
PHẦN I (gốc) ──┬── I-BS: Lai hóa sp/sp²/sp³ → VSEPR → hình dạng phân tử
               └── I-BS: Liên kết cho-nhận, tương tác Van der Waals
                         │
PHẦN III (gốc) ┬── III-BS: Phương trình nhiệt hóa học, ΔfH°, định luật Hess
               └── III-BS: Biểu thức tốc độ v = k[A]^m[B]^n, bậc phản ứng
                         │
        ┌────────────────┴────────────────┐
        ▼                                   ▼
PHẦN IV (gốc) + IV-BS:              PHẦN V (gốc) + V-BS:
  NH₃, muối amoni, HNO₃               Dẫn xuất halogen (cầu nối
  SO₂, H₂SO₄ đặc, mưa axit            hydrocarbon no ↔ không no)
  Nước cứng, Cr, Cu                   Lipid = este 3 nhánh của
  Điều chế kim loại                   glixerol + axit béo
  Nhận biết ion, Phức chất
        │                                   │
        └─────────────────┬─────────────────┘
                           ▼
              PHẦN VII (mới): Hóa học – Đời sống
        Pin/ắc quy (= III.1) · Nhiên liệu (= III.2)
        Phân bón (= IV + VI) · Vật liệu polime (= V.2, V.6)
```

**Nguyên tắc cốt lõi (nhắc lại, mở rộng):** Phần bổ sung này không phá vỡ cấu trúc "từ gốc ra ngọn" của bản đồ gốc — nó chỉ lấp đầy các "cành con" mà bản đồ gốc đã dựng khung nhưng chưa vẽ hết lá. Học xong cả hai file, bạn có một hệ thống suy luận trọn vẹn: từ nguyên tử (Phần 0) → electron và liên kết (Phần I, I-BS, II) → bốn nguyên lý phản ứng định tính và định lượng (Phần III, III-BS) → áp dụng vào vô cơ và hữu cơ, kể cả các nhóm chất đặc thù (Phần IV, IV-BS, V, V-BS) → công cụ tính toán (Phần VI) → và cuối cùng là ứng dụng vào chính đời sống thực tế (Phần VII).
