https://chatgpt.com/share/6b391e77-fc58-83ec-b4d7-8e6e1e4d2ca4

C4 là một trong những công cụ quan trọng nhất trong cơ học vì nó cho phép ta **loại bỏ việc phải biết toàn bộ diễn biến của chuyển động**. Thay vì giải phương trình Newton tại mọi thời điểm, ta chỉ cần biết trạng thái đầu, trạng thái cuối và công của những lực không được biểu diễn bằng thế năng.

Nhưng có một điểm cần hiểu thật chắc: **C4 không đơn giản là định luật bảo toàn cơ năng. C4 là một phương trình cân bằng năng lượng giữa hai trạng thái.** Bảo toàn cơ năng chỉ là trường hợp đặc biệt của nó.

# **1. Bản chất toán học của C4**

## **1.1. Xuất phát từ định lý động năng**

Xét một hệ \\(\Sigma\\) gồm một hoặc nhiều vật.

Định lý động năng cho hệ:

\\[ K_2-K_1=A\_{\text{tổng}} \\]

Trong đó:

- \\(K_1\\): tổng động năng của hệ ở trạng thái đầu.
- \\(K_2\\): tổng động năng của hệ ở trạng thái cuối.
- \\(A\_{\text{tổng}}\\): tổng công của tất cả các lực tác dụng lên hệ.

Ta phân loại các lực thành hai nhóm chính.

**Nhóm 1: Lực thế**

Là những lực có thể biểu diễn bằng thế năng \\(U\\):

\\[ \vec F=-\nabla U \\]

Công của lực thế khi vật chuyển từ trạng thái 1 sang trạng thái 2:

\\[ A\_{\text{thế}}=U_1-U_2 \\]

**Nhóm 2: Các lực còn lại**

Ta gọi tổng công của chúng là \\(A\_{\text{nt}}\\).

Do đó:

\\[ K_2-K_1=U_1-U_2+A\_{\text{nt}} \\]

Chuyển vế:

\\[ \boxed{K_1+U_1+A\_{\text{nt}}=K_2+U_2} \\]

Đặt:

\\[ E=K+U \\]

Ta có:

\\[ \boxed{E_1+A\_{\text{nt}}=E_2} \\]

Đây chính là phương trình C4.

## **1.2. Ý nghĩa của phương trình**

Phương trình trên nói rằng:

\\[ \boxed{\Delta E=A\_{\text{nt}}} \\]

Tức là:

- Nếu \\(A\_{\text{nt}}>0\\): cơ năng của hệ tăng.
- Nếu \\(A\_{\text{nt}}<0\\): cơ năng của hệ giảm.
- Nếu \\(A\_{\text{nt}}=0\\): cơ năng của hệ bảo toàn.

Vì vậy, cần phân biệt:

| Phát biểu               | Điều kiện                                            |
| ----------------------- | ---------------------------------------------------- |
| Áp dụng phương trình C4 | Có thể xác định thế năng và công của các lực còn lại |
| Cơ năng bảo toàn        | \\(A\_{\text{nt}}=0\\)                               |
| Động năng bảo toàn      | \\(K_2=K_1\\), không nhất thiết cơ năng bảo toàn     |

Một ví dụ rất quan trọng: vật trượt xuống mặt phẳng nghiêng có ma sát.

Nếu chọn hệ gồm vật và Trái Đất:

\\[ K_1+mgh_1+A\_{\text{ms}} = K_2+mgh_2 \\]

Do ma sát sinh công âm:

\\[ A\_{\text{ms}}<0 \\]

Cơ năng không bảo toàn, nhưng phương trình C4 vẫn hoàn toàn áp dụng được.

**Đây là điểm cốt lõi:** Không được đồng nhất C4 với điều kiện bảo toàn cơ năng.

# **2. Thế nào là lực thế?**

Đây là điều kiện đầu tiên cần kiểm tra trước khi đưa một lực vào \\(U\\).

## **2.1. Định nghĩa**

Một lực được gọi là lực thế nếu công của nó khi vật đi từ A đến B không phụ thuộc đường đi, mà chỉ phụ thuộc vị trí đầu và cuối.

Tương đương:

\\[ \boxed{\oint \vec F\cdot d\vec r=0} \\]

Nghĩa là nếu vật đi theo một đường kín rồi trở về vị trí ban đầu, tổng công của lực bằng 0.

Ta có thể biểu diễn lực qua thế năng:

\\[ \boxed{\vec F=-\nabla U} \\]

Trong tọa độ Descartes:

\\[ F_x=-\frac{\partial U}{\partial x} \\]

\\[ F_y=-\frac{\partial U}{\partial y} \\]

\\[ F_z=-\frac{\partial U}{\partial z} \\]

Dấu âm có ý nghĩa: lực hướng về phía làm giảm thế năng.

## **2.2. Điều kiện xoáy**

Với trường lực đủ trơn trên một miền đơn liên:

\\[ \boxed{\nabla\times\vec F=0} \\]

là điều kiện tương đương để trường lực là trường thế.

Lưu ý quan trọng: điều kiện miền đơn liên không phải chi tiết trang trí. Nếu miền không đơn liên, \\(\nabla\times\vec F=0\\) chưa chắc đã đủ để kết luận lực thế.

Ngoài ra, C4 dạng quen thuộc cần thế năng không phụ thuộc tường minh vào thời gian. Nếu thế năng là \\(U(\vec r,t)\\), thì nói chung:

\\[ \Delta(K+U) = A\_{\text{nt}} + \int\_{t_1}^{t_2} \frac{\partial U}{\partial t}\\,dt \\]

Vì vậy, việc một lực viết được dưới dạng \\(-\nabla U\\) chưa tự động đảm bảo cơ năng bảo toàn.

## **2.3. Các thế năng trong tài liệu của bạn**

**Trọng trường đều**

\\[ U=mgh \\]

Hợp lệ khi xét gần mặt đất, gia tốc trọng trường \\(g\\) được xem như không đổi.

**Lực đàn hồi**

\\[ U=\frac12 kx^2 \\]

Với \\(x\\) là độ biến dạng so với chiều dài tự nhiên.

**Hấp dẫn Newton**

\\[ U=-\frac{GMm}{r} \\]

Với \\(r\\) là khoảng cách giữa hai vật. Mốc thế năng được chọn bằng 0 tại vô cực.

**Lực ly tâm trong hệ quay đều**

\\[ U\_{\text{lt}} = -\frac12m\omega^2r\_\perp^2 \\]

Đây là thế năng của lực quán tính ly tâm trong hệ quay có tốc độ góc không đổi quanh trục cố định.

**Lực quán tính trong hệ quy chiếu tịnh tiến có gia tốc không đổi**

Nếu hệ quy chiếu có gia tốc \\(\vec a_0\\), lực quán tính tác dụng lên vật là:

\\[ \vec F\_{\text{qt}}=-m\vec a_0 \\]

Do đó:

\\[ U\_{\text{qt}}=m\vec a_0\cdot\vec r \\]

Chú ý đây là thế năng tương ứng với lực quán tính, không phải lực quán tính.

Một lưu ý nâng cao: Trong hệ quay đều, lực Coriolis không sinh công vì luôn vuông góc với vận tốc tương đối:

\\[ \vec F_C\cdot\vec v\_{\text{rel}}=0 \\]

Nhưng nếu tốc độ góc thay đổi, sẽ xuất hiện lực Euler; không được tự động dùng nguyên công thức bảo toàn cơ năng như trường hợp quay đều.

# **3. Điều kiện Pre: Ba nhóm phải kiểm tra**

Trong tài liệu của bạn, C4 có ba điều kiện chính:

1. Lực không thế phải có công được xác định hoặc được xử lý.
2. Lực liên kết phải có tổng công bằng 0 hoặc phải tính công của chúng.
3. Không được bỏ qua các biến cố làm thay đổi đột ngột trạng thái chuyển động.

Ta đi từng nhóm.

## **3.1. Lực không thế: phải tính công**

Ví dụ vật trượt trên mặt phẳng ngang có ma sát.

Chọn hệ chỉ gồm vật.

Các lực tác dụng:

- Trọng lực \\(P\\).
- Phản lực \\(N\\).
- Ma sát trượt \\(f\\).

Nếu mặt phẳng nằm ngang và đứng yên:

\\[ A_P=0,\qquad A_N=0 \\]

Nhưng ma sát sinh công:

\\[ A_f=-fs \\]

Do đó:

\\[ K_2-K_1=-fs \\]

Nếu vật chuyển động với lực ma sát trượt không đổi:

\\[ \frac12mv_2^2-\frac12mv_1^2=-fs \\]

Bạn không cần giải phương trình Newton theo thời gian để tìm \\(v_2\\).

Đây chính là sức mạnh của C4.

**Một sai lầm thường gặp:** Có ma sát không có nghĩa là không dùng được C4. Có ma sát chỉ có nghĩa là bạn không được viết \\(E_1=E_2\\) nếu chưa tính đến công của ma sát.

## **3.2. Phản lực pháp tuyến: tại sao đôi khi bằng 0?**

Đây là một chỗ liên hệ trực tiếp với bảng “máy khử ẩn” bạn gửi.

Giả sử một vật trượt trên mặt phẳng nghiêng cố định.

Phản lực:

\\[ \vec N\perp\text{ mặt phẳng} \\]

Vận tốc của vật tại điểm tiếp xúc nằm dọc mặt phẳng:

\\[ \vec v\parallel\text{ mặt phẳng} \\]

Vì vậy:

\\[ \boxed{P_N=\vec N\cdot\vec v=0} \\]

Trong đó \\(P_N\\) là công suất tức thời của phản lực.

Suy ra:

\\[ A_N=\int\_{t_1}^{t_2}\vec N\cdot\vec v\\,dt=0 \\]

Vậy ta có thể bỏ qua công của \\(N\\) trong phương trình C4.

Nhưng tại sao tài liệu của bạn lại nhấn mạnh **ràng buộc di động**?

Hãy xét một vật trượt trên một cái nêm có thể chuyển động ngang.

[Solved A wedge with mass M rests on a frictionless, | Chegg.com](https://images.openai.com/static-rsc-4/bo_CMW4wFdDk6s5kz19yUKHmA4TCIYudmbKHXa163XBgwkT3BM2qivfIkuTJmcG6N5rUAE2asS73jBdcJ4eDfYFWojvFprbot292avhuzyX_MTQBlRzjRdgT2BKGbRz6W9co4lJL_0aSlbfreRPywmiatOGGqdKe-3Ja0OiJjns?purpose=inline)

[chegg.com](https://www.chegg.com/homework-help/questions-and-answers/wedge-mass-m-rests-frictionless-horizontal-tabletop-block-mass-m-placed-wedge-friction-blo-q88061005?utm_source=chatgpt.com)

Ta chọn hệ chỉ gồm vật trượt.

Lúc này mặt nghiêng cũng đang chuyển động. Vận tốc của vật không nhất thiết vuông góc với phản lực nữa:

\\[ \vec N\cdot\vec v\_{\text{vật}}\ne0 \\]

Vì thế:

\\[ A_N\ne0 \\]

Nếu bạn chỉ xét vật trượt, phản lực của nêm có thể truyền năng lượng cho vật.

**Cách khử công của phản lực:** Chọn hệ gồm cả vật trượt và nêm.

Khi đó ta có hai lực tương tác:

- Phản lực của nêm lên vật: \\(\vec N\\).
- Phản lực của vật lên nêm: \\(-\vec N\\).

Công suất tổng của hai lực tại vùng tiếp xúc:

\\[ P\_{\text{tổng}} = \vec N\cdot\vec v_1 - \vec N\cdot\vec v_2 \\]

Hay:

\\[ P\_{\text{tổng}} = \vec N\cdot(\vec v_1-\vec v_2) \\]

Vì tiếp xúc lý tưởng không xuyên thấu nhau, vận tốc tương đối theo phương pháp tuyến bằng 0:

\\[ (\vec v_1-\vec v_2)\cdot\vec n=0 \\]

Mà \\(\vec N\\) cùng phương với \\(\vec n\\), nên:

\\[ \boxed{P\_{\text{tổng}}=0} \\]

Và:

\\[ \boxed{A\_{N,\text{tổng}}=0} \\]

Đây chính là ý tưởng ở bước 3 trong thuật toán của bạn.

Tuy nhiên, cần nhớ một điều: nếu nêm bị kéo bởi một lực ngoài, hoặc bị động cơ làm chuyển động, công của lực kéo vẫn phải được tính. Việc đưa nêm vào hệ không tự động loại bỏ mọi công bên ngoài.

## **3.3. Sức căng dây: tại sao cần chọn cả hệ?**

Xét hai vật nối bằng dây không dãn qua ròng rọc lý tưởng.

[Solved 1. (60 points) Comparing Physics 170 techniques with | Chegg.com](https://images.openai.com/static-rsc-4/hxy6jpbcm3hkAYw_IFJxhurhZtDILx90LvtYtIb-jpSIAfE2W7hKRJ_Qvjsw6z49qP6xyZVP6JZvOQsnSLLgpueS9Efil39lW5zPhfic7YfXx8fcrD6Lf7d1XU1IxaF3dbYF8jzk76II6Yt47v2kZUwIV--laOBlBjoqRecmj-M?purpose=inline)

[chegg.com](https://www.chegg.com/homework-help/questions-and-answers/1-60-points-comparing-physics-170-techniques-lagrangian-approach-atwood-machine-re-visit-t-q32519248?utm_source=chatgpt.com)

Nếu chọn hệ chỉ gồm vật 1, lực căng dây sinh công lên vật 1.

Nếu chọn hệ chỉ gồm vật 2, lực căng dây cũng sinh công lên vật 2.

Nhưng nếu chọn cả hai vật, lực căng dây là lực tương tác nội bộ của hệ.

Với dây lý tưởng, không dãn và ròng rọc lý tưởng, công tổng của các lực căng ở hai đầu dây bằng 0.

Có thể hiểu từ điều kiện chiều dài dây không đổi.

Với hai vật chuyển động dọc theo hai nhánh dây:

\\[ v_1+v_2=0 \\]

nếu quy ước chiều dương của hai vận tốc cùng hướng tăng chiều dài hai nhánh.

Công suất tổng của lực căng:

\\[ P_T=-Tv_1-Tv_2 \\]

Suy ra:

\\[ \boxed{P_T=0} \\]

Dấu của từng số hạng sẽ phụ thuộc cách chọn chiều dương, nhưng kết quả quan trọng là tổng công suất bằng 0.

**Điểm cần phân biệt:** Không phải mọi lực nội đều có tổng công bằng 0.

Chẳng hạn, lực ma sát giữa hai vật có thể chuyển cơ năng thành nhiệt năng. Lực đàn hồi bên trong hệ có thể làm thay đổi động năng, nhưng khi xét đầy đủ hệ, năng lượng đàn hồi phải được đưa vào thế năng.

Do đó, đừng sử dụng quy tắc:

> Lực nội triệt tiêu nên không cần xét công.

Quy tắc đúng phải là:

> Phải xét tổng công của các lực nội hoặc biểu diễn chúng bằng thế năng tương ứng. Chỉ được bỏ qua khi đã chứng minh tổng công bằng 0.

# **4. Tại sao phải chia giai đoạn khi có va chạm hoặc dây căng đột ngột?**

Đây là một trong những điểm dễ mắc sai lầm nhất khi sử dụng C4.

Xét một vật nối với dây đang bị chùng. Khi dây đột ngột căng, vận tốc của vật có thể thay đổi rất nhanh trong một khoảng thời gian rất ngắn.

Trong mô hình dây lý tưởng không dãn, thời điểm dây căng có thể được mô tả bằng một xung lực.

Khi đó:

- Định lý động năng thông thường vẫn có thể viết dưới dạng tổng quát, nhưng phải xử lý đúng công của xung lực và sự biến đổi trong trạng thái.
- Những lực xung có thể làm động năng biến đổi đột ngột.
- Không được mặc định rằng cơ năng trước và sau sự kiện bằng nhau.

Ta nên chia quá trình thành:

\\[ \tau_1 \longrightarrow \tau\_\* \longrightarrow \tau_2 \\]

Trong đó \\(\tau\_\*\\) là thời điểm xảy ra biến cố.

Ở giai đoạn trước và sau biến cố, có thể dùng C4 riêng nếu đủ điều kiện.

Tại chính biến cố, sử dụng C6 (định lý xung lượng – động lượng), kết hợp với mô hình va chạm nếu cần.

Ví dụ:

| Sự kiện                      | Công cụ cần chú ý                                     |
| ---------------------------- | ----------------------------------------------------- |
| Va chạm mềm                  | Động lượng, hệ số đàn hồi hoặc mô hình mất năng lượng |
| Dây chùng chuyển sang căng   | Xung lượng – động lượng                               |
| Vật dính vào vật khác        | Động lượng; cơ năng thường không bảo toàn             |
| Vật va chạm đàn hồi lý tưởng | Động lượng và động năng được bảo toàn cho hệ cô lập   |

Lưu ý: Va chạm đàn hồi lý tưởng là một trường hợp đặc biệt. Không phải cứ có va chạm là cơ năng mất đi.

# **5. Giải thích toàn bộ thuật toán ALG-C4**

Bây giờ ta chuyển từ lý thuyết sang đúng cấu trúc công cụ mà bạn đang xây dựng.

## **Bước 1. Chọn hệ&#x20;**\\(\Sigma\\)**&#x20;và hai trạng thái**

Đây là thao tác quan trọng nhất.

Bạn phải xác định:

- Hệ gồm những vật nào?
- Trạng thái đầu là gì?
- Trạng thái cuối là gì?

Ví dụ, bài toán có một vật trượt trên nêm di động.

Bạn có thể chọn:

\\[ \Sigma_1=\\{\text{vật trượt}\\} \\]

hoặc:

\\[ \Sigma_2=\\{\text{vật trượt},\text{nêm}\\} \\]

Hai cách chọn này dẫn đến hai phương trình năng lượng khác nhau.

Với \\(\Sigma_1\\), phản lực của nêm có thể sinh công.

Với \\(\Sigma_2\\), phản lực trở thành lực tương tác trong hệ và tổng công của cặp phản lực bằng 0 đối với tiếp xúc lý tưởng.

Vì vậy, việc chọn hệ không chỉ là một thao tác hình thức. Nó quyết định lực nào trở thành lực ngoài, lực nào trở thành lực nội.

## **Bước 2. Quét toàn bộ lực tác dụng**

Đây là bước sử dụng D1 trong hệ thống của bạn.

Với từng vật, lập danh sách tất cả lực:

\\[ \mathcal F=\\{\vec F_1,\vec F_2,\ldots,\vec F_n\\} \\]

Rồi phân loại:

| Loại lực                        | Cách xử lý                          |
| ------------------------------- | ----------------------------------- |
| Lực thế                         | Đưa vào \\(U\\)                     |
| Lực không thế                   | Tính công \\(A\_{\text{nt}}\\)      |
| Phản lực của ràng buộc đứng yên | Kiểm tra công, thường bằng 0        |
| Lực căng dây                    | Xét cả hệ để kiểm tra tổng công     |
| Phản lực của ràng buộc di động  | Kiểm tra công trên vật hoặc toàn hệ |

Đặc biệt, không được chỉ nhìn tên lực để phân loại. Phản lực pháp tuyến không phải lúc nào cũng sinh công bằng 0.

## **Bước 3. Kiểm tra ràng buộc di động**

Đây là bước xác định xem có lực nào đang truyền năng lượng qua ranh giới hệ hay không.

Ví dụ:

- Vật trên nêm di động.
- Vật trượt trong ống quay.
- Vật tiếp xúc với băng tải đang chuyển động.

Trong các bài toán này, phản lực có thể sinh công đối với vật đang xét.

Ta thử mở rộng hệ để đưa vật tạo ra ràng buộc vào trong \\(\Sigma\\).

Nếu tổng công của cặp lực tương tác bằng 0, ta khử được ẩn công của phản lực.

Tuy nhiên, phải kiểm tra các lực bên ngoài tác dụng lên hệ mới. Đây là một thao tác mở rộng hệ, không phải phép biến mất năng lượng.

## **Bước 4. Kiểm tra sự kiện gián đoạn**

Tìm các thời điểm có khả năng xảy ra:

- Va chạm.
- Dây căng đột ngột.
- Vật dính vào vật khác.
- Vật dừng do va vào vật cản.
- Ràng buộc được thiết lập hoặc bị phá vỡ đột ngột.

Nếu tồn tại, chia quá trình thành các đoạn.

Không được viết một phương trình bảo toàn cơ năng xuyên qua một biến cố làm mất cơ năng mà không có số hạng bổ sung.

## **Bước 5. Viết phương trình**

Sau khi xử lý tất cả lực:

\\[ \boxed{K_1+U_1+A\_{\text{nt}}=K_2+U_2} \\]

Khi cần, thay biểu thức động năng và thế năng:

\\[ \frac12\sum_i m_iv\_{i1}^2 + U_1 + A\_{\text{nt}} = \frac12\sum_i m_iv\_{i2}^2 + U_2 \\]

Nếu có vật rắn quay, nhớ đưa cả động năng quay vào:

\\[ K=\frac12mv\_{\text{CM}}^2+\frac12I\_{\text{CM}}\omega^2 \\]

Đó là phần thường bị bỏ sót khi bài toán có ròng rọc, bánh xe hoặc vật lăn.

# **6. C4 có thể khử những ẩn nào?**

Đây là phần đáng chú ý nhất nếu ta nhìn C4 dưới góc độ “nguyên lý khử ẩn” trong bảng 1.6 của bạn.

C4 có thể khử được nhiều đại lượng mà không cần xác định trực tiếp chúng.

| Đại lượng cần tìm                     | C4 có thể giúp như thế nào?                    |
| ------------------------------------- | ---------------------------------------------- |
| Vận tốc tại vị trí nào đó             | Liên hệ động năng đầu và cuối                  |
| Độ cao cực đại                        | Dùng điều kiện \\(v=0\\) tại điểm cực đại      |
| Độ nén cực đại của lò xo              | Dùng điều kiện \\(v=0\\) và thế năng đàn hồi   |
| Vận tốc sau khi trượt một quãng đường | Dùng công của lực ma sát và thế năng           |
| Vận tốc trong hệ có nhiều vật         | Chọn hệ sao cho công nội lực bị khử            |
| Thời gian chuyển động                 | Thường phải kết hợp thêm quan hệ \\(v=dx/dt\\) |

Ví dụ về thời gian:

Một vật chuyển động một chiều dưới tác dụng của lực \\(F(x)\\). Ta có:

\\[ \frac12mv^2-\frac12mv_0^2 = \int\_{x_0}^{x}F(\xi)\\,d\xi \\]

Suy ra:

\\[ v(x)=\sqrt{v_0^2+\frac2m\int\_{x_0}^{x}F(\xi)\\,d\xi} \\]

Sau đó:

\\[ dt=\frac{dx}{v(x)} \\]

Và:

\\[ \boxed{t=\int\_{x_0}^{x_1}\frac{dx}{v(x)}} \\]

Như vậy, C4 giúp khử thời gian ở bước đầu, sau đó ta có thể khôi phục thời gian bằng tích phân.

Điều này giải thích vì sao C4 rất hữu ích trong các bài toán chỉ cần quan hệ giữa vị trí và vận tốc.

# **7. Những điểm cần chỉnh trong bản C4 hiện tại**

Mình thấy cấu trúc của bạn khá tốt, nhưng có một số điểm cần làm chặt hơn trước khi đưa vào thư viện công cụ.

**Thứ nhất: Dom chưa hoàn toàn chính xác.**

Bạn ghi:

> Hệ quán tính (hoặc hệ có tính thế của lực quán tính).

Nên viết rõ hơn:

- Trong hệ quán tính, xét các lực có thế năng không phụ thuộc tường minh vào thời gian.
- Trong hệ phi quán tính, chỉ được đưa lực quán tính vào thế năng khi lực đó thực sự có thế năng thích hợp và phải xử lý các lực phi quán tính còn lại.
- Trong hệ quay đều, có thể sử dụng thế năng ly tâm; lực Coriolis không sinh công.

Không thể xem mọi hệ phi quán tính đều có thể dùng C4 theo cách thông thường.

**Thứ hai: Điều kiện (i) nên được viết chặt hơn.**

Bạn ghi:

> Lực không thế có công tổng bằng 0 hoặc được tính vào \\(A\_{\text{nt}}\\).

Nên sửa thành:

> Mọi lực tác dụng lên hệ phải được phân loại đầy đủ. Công của các lực có thế năng được biểu diễn bằng độ biến thiên thế năng; tổng công của những lực không được biểu diễn bằng thế năng phải được tính vào \\(A\_{\text{nt}}\\).

Cách này tránh việc hiểu nhầm rằng một lực không thế có thể bị bỏ qua khi công của nó chưa được tính.

**Thứ ba: Điều kiện dây không dãn cần giới hạn rõ.**

Bạn ghi:

> Dây không dãn của cả hệ.

Nên bổ sung:

> Dây lý tưởng, không dãn, các liên kết và ròng rọc lý tưởng; chọn hệ bao gồm các vật trao đổi công qua dây và kiểm tra tổng công của lực căng.

Nếu ròng rọc có khối lượng, ma sát trục hoặc dây có khối lượng, không được mặc định áp dụng ngay kết quả tổng công bằng 0 theo mô hình đơn giản.

**Thứ tư: Mệnh đề về mọi hệ quán tính cần được giới hạn.**

Bạn ghi:

> C4 đúng trong mọi hệ quán tính nhưng số \\(\Delta K\\) khác nhau.

Phát biểu này chưa đúng trong mọi trường hợp.

Đối với một hệ cô lập có tổng động lượng không đổi và thế năng chỉ phụ thuộc cấu hình tương đối giữa các vật, bảo toàn cơ năng vẫn có thể được xét trong mọi hệ quán tính Galilei.

Nhưng đối với một vật chịu thế năng của trường ngoài cố định trong một hệ quy chiếu, khi chuyển sang hệ quán tính chuyển động tương đối, thế năng có thể phụ thuộc tường minh vào thời gian. Khi đó không được mặc định cơ năng vẫn bảo toàn.

# **8. Phiên bản Pre mình đề xuất cho C4**

Mình sẽ chỉnh phần điều kiện theo hướng có thể kiểm tra được bằng thuật toán, thay vì chỉ liệt kê điều kiện vật lý.

**Pre — điều kiện áp dụng C4**

**(P1) Xác định hệ và trạng thái**

Chọn hệ \\(\Sigma\\), trạng thái đầu \\(\tau_1\\), trạng thái cuối \\(\tau_2\\).

**(P2) Tính đầy đủ lực**

Liệt kê mọi lực tác dụng lên từng vật thuộc \\(\Sigma\\), không bỏ sót lực ngoài, lực nội, phản lực và lực quán tính nếu đang dùng hệ phi quán tính.

**(P3) Phân loại năng lượng**

- Mọi lực thế được biểu diễn bằng thế năng \\(U\\).
- Mọi lực còn lại được tính công vào \\(A\_{\text{nt}}\\).
- Không đếm trùng công của lực đã được biểu diễn bằng thế năng.

**(P4) Kiểm tra lực liên kết**

- Chứng minh tổng công của lực liên kết bằng 0; hoặc
- Tính công của chúng; hoặc
- Mở rộng hệ để chuyển chúng thành lực nội và kiểm tra tổng công của cặp lực.

**(P5) Kiểm tra tính liên tục của giai đoạn**

Không mặc định bảo toàn cơ năng xuyên qua va chạm không đàn hồi, dây căng đột ngột hoặc biến cố có xung lực. Chia giai đoạn và xử lý riêng biến cố.

**(P6) Kiểm tra tính hợp lệ của thế năng**

Trong dạng C4 thông thường, các thế năng được sử dụng phải không phụ thuộc tường minh vào thời gian trong hệ quy chiếu đang xét. Nếu có phụ thuộc thời gian, phải thêm số hạng tương ứng.

**Post**

\\[ \boxed{E_1+A\_{\text{nt}}=E_2} \\]

# **9. Liên hệ với nguyên lý khử ẩn trong bảng 1.6**

Đây là cách mình nghĩ bạn nên ghi nhớ C4 trong thư viện công cụ của mình:

## **C4 — Thế năng và cơ năng**

Máy khử ẩn trạng thái

**Ẩn đầu vào thường gặp**

Vận tốc, vị trí, độ biến dạng lò xo, độ cao, động năng quay.

**Ẩn được khử**

Các lực không cần tính trực tiếp, đặc biệt là phản lực và lực căng dây khi tổng công bằng 0.

**Cơ chế khử**

Thay phương trình động lực học theo thời gian bằng phương trình đại số giữa hai trạng thái:

\\[ E_1+A\_{\text{nt}}=E_2 \\]

**Điều kiện then chốt**

Chọn đúng hệ, phân loại lực đầy đủ, xử lý đúng công của lực liên kết và không bỏ qua biến cố làm thay đổi năng lượng.

**Giới hạn**

C4 thường chỉ tạo ra một phương trình vô hướng. Nó không tự cung cấp gia tốc tức thời, lực tức thời hay toàn bộ quy luật \\(x(t)\\).

Điểm rất đáng chú ý là: **C4 không khử lực bằng cách làm cho lực biến mất khỏi vật lý; nó khử sự cần thiết phải biết một số lực bằng cách chuyển bài toán sang ngôn ngữ năng lượng.**

Ví dụ, khi chọn cả vật và nêm, ta không cần tìm phản lực \\(N\\) để tính năng lượng toàn hệ. Nhưng \\(N\\) vẫn tồn tại và vẫn quyết định gia tốc của từng vật.

Đó là sự khác biệt giữa:

- **Khử một đại lượng khỏi phương trình cần giải.**
- **Chứng minh đại lượng ấy không tồn tại.**

Hai việc này hoàn toàn khác nhau.

Với triết lý “mỗi định luật bảo toàn là một máy khử ẩn”, mình nghĩ C4 nên được định nghĩa ngắn gọn trong hệ thống của bạn là:

> **C4 là công cụ chuyển bài toán động lực học từ mô tả lực và quá trình theo thời gian sang quan hệ năng lượng giữa các trạng thái, qua đó loại bỏ những ẩn lực hoặc ẩn quá trình không cần thiết cho mục tiêu đang xét.**
