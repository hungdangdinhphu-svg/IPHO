 Bảng tính (Spreadsheet) của Casio fx-880BTG có kích thước tối đa là 45 hàng × 5 cột = 225 ô. Nếu mỗi ô chứa một số thực được lưu trữ với độ chính xác nội bộ khoảng 10 chữ số thập phân (hoặc 15 chữ số trong hệ thống tính toán cũ), tổng lượng dữ liệu lý thuyết lên tới khoảng 2.250 chữ số thập phân (tương đương ~7.475 bit hay ~935 byte dữ liệu thô).

 7.475 bit (hay 0,934375 KB).

 Còn phần Ma Trận (Matrix) của Casio fx-880BTG có thể chứa 10*4*4*4 = 640 chữ số. Khoảng ~0,26 KB.

Phần hệ cơ số n (Binary, Decimal, Hex,...), ta có thể dùng cấu trúc: (Mật khẩu-dạng số) xor (Tín hiệu, dữ liệu đã số hóa) = (Dữ liệu sau mã hóa) ; Và áp dụng xor ngược kèm với Mật khẩu để thu được tín hiệu ban đầu; Đây là cách mã hóa rất đáng quan tâm trên dòng máy tính này nhờ tốc độ (dễ thực hiện) và không thể bẻ ngược được do vấn đề về thông tin chứ không chỉ dựa vào việc bùng nổ tính toán do computation. Nhưng nó có trade-off là mật khẩu cần có độ dài ngang ngửa tín hiệu truyền đi.

Nhìn chung, cần đảm bảo rằng bạn không làm sai quy trình, thường thì vấn đề là bạn sẽ không tuân thủ quy trình mã hóa đúng cách mà tự ý chỉnh sửa cách thực hiện, dẫn đến lỗi phổ biến:

Nếu dùng cùng một mật khẩu $K$ để mã hóa hai tin nhắn $P_1$ và $P_2$, kẻ nghe lén chỉ cần lấy hai bản mã XOR với nhau: $$(P_1 \oplus K) \oplus (P_2 \oplus K) = P_1 \oplus P_2$$

Lúc này mật khẩu $K$ bị triệt tiêu hoàn toàn và dữ liệu gốc có thể bị phân tích tần suất để giải mã.

Một số thứ hay ho:

$$C_1 = P_1 \oplus K$$

$$C_2 = P_2 \oplus K$$

$$C_1 \oplus C_2 = (P_1 \oplus K) \oplus (P_2 \oplus K)$$

Tính kết hợp (Associativity): $(A \oplus B) \oplus C = A \oplus (B \oplus C)$

Tính giao hoán (Commutativity): $A \oplus B = B \oplus A$

Tính tự nghịch đảo (Self-inverse): $X \oplus X = 0$ (vì $0 \oplus 0 = 0$ và $1 \oplus 1 = 0$)

Phần tử đơn vị (Identity): $X \oplus 0 = X$ (vì $0 \oplus 0 = 0$ và $1 \oplus 0 = 1$)

=> P_1 \oplus P_2$$ = $$C_1 \oplus C_2 

Khóa bí mật $K$ đã bị triệt tiêu hoàn toàn. Kẻ tấn công giờ đây nắm trong tay giá trị $D = P_1 \oplus P_2$ mà không cần biết bất kỳ bit nào của $K$.

Yếu tố ngẫu nhiên $K$ đã biến mất. $D$ bây giờ là sự chồng chập của hai thông điệp có cấu trúc ngôn ngữ. Ngôn ngữ tự nhiên (tiếng Việt, tiếng Anh, mã ASCII) có tính dư thừa thông tin (redundancy) rất cao: các chữ cái xuất hiện với tần suất chênh lệch lớn, luôn có dấu cách phân tách từ, và tuân theo quy tắc ngữ pháp.

Màn hình chính của Casio fx-880BTG Plus chỉ hiển thị tối đa 10 chữ số (hoặc 12 chữ số ở chế độ chữ nhỏ), nhưng bộ nhớ ngầm bên trong sẽ lưu tới 23 chữ số cho mỗi kết quả để tính toán chính xác.
Để xem được các chữ số ẩn phía sau, bạn dùng phương pháp trừ đi phần đầu đã hiển thị.

Ví dụ: 

Trường hợp A: Số thập phân dài (VD: $\sqrt{2}$, $\pi$, nghiệm phương trình)Giả sử màn hình đang hiện 10 chữ số cho $\sqrt{2}$ là 1.414213562:

Bước 1 (Chốt phần đầu): Ghi lại 9 chữ số đầu tiên là 1.41421356 (bỏ qua chữ số cuối cùng trên màn hình để tránh bẫy làm tròn).

Bước 2 (Trừ để đẩy số): Bấm Ans - 1.41421356 rồi nhấn EXE. Màn hình sẽ nhảy ra dạng mũ: 2.373095049 × 10^-9. Lúc này ông đã moi thêm đc 9 chữ số tiếp theo là 237309504!

Bước 3 (Moi nốt phần cuối): Tiếp tục lấy kết quả mới trừ đi phần đầu vừa lộ: Ans - 2.37309504 × 10^-9. Máy sẽ nhả nốt các chữ số còn lại cho tới chạm ngưỡng 23 chữ số.










