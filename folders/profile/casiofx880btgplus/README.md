 Bảng tính (Spreadsheet) của Casio fx-880BTG có kích thước tối đa là 45 hàng × 5 cột = 225 ô. Nếu mỗi ô chứa một số thực được lưu trữ với độ chính xác nội bộ khoảng 10 chữ số thập phân (hoặc 15 chữ số trong hệ thống tính toán cũ), tổng lượng dữ liệu lý thuyết lên tới khoảng 2.250 chữ số thập phân (tương đương ~7.475 bit hay ~935 byte dữ liệu thô).

 7.475 bit (hay 0,934375 KB).

 Còn phần Ma Trận (Matrix) của Casio fx-880BTG có thể chứa 10*4*4*4 = 640 chữ số. Khoảng ~0,26 KB.

Phần hệ cơ số n (Binary, Decimal, Hex,...), ta có thể dùng cấu trúc: (Mật khẩu-dạng số) xor (Tín hiệu, dữ liệu đã số hóa) = (Dữ liệu sau mã hóa) ; Và áp dụng xor ngược kèm với Mật khẩu để thu được tín hiệu ban đầu; Đây là cách mã hóa rất đáng quan tâm trên dòng máy tính này nhờ tốc độ (dễ thực hiện) và không thể bẻ ngược được do vấn đề về thông tin chứ không chỉ dựa vào việc bùng nổ tính toán do computation. Nhưng nó có trade-off là mật khẩu cần có độ dài ngang ngửa tín hiệu truyền đi.

Nhìn chung, cần đảm bảo rằng bạn không làm sai quy trình, thường thì vấn đề là bạn sẽ không tuân thủ quy trình mã hóa đúng cách mà tự ý chỉnh sửa cách thực hiện, dẫn đến lỗi phổ biến:

Nếu dùng cùng một mật khẩu $K$ để mã hóa hai tin nhắn $P_1$ và $P_2$, kẻ nghe lén chỉ cần lấy hai bản mã XOR với nhau: $$(P_1 \oplus K) \oplus (P_2 \oplus K) = P_1 \oplus P_2$$

Lúc này mật khẩu $K$ bị triệt tiêu hoàn toàn và dữ liệu gốc có thể bị phân tích tần suất để giải mã.

Một số thứ hay ho:



Màn hình chính của Casio fx-880BTG Plus chỉ hiển thị tối đa 10 chữ số (hoặc 12 chữ số ở chế độ chữ nhỏ), nhưng bộ nhớ ngầm bên trong sẽ lưu tới 23 chữ số cho mỗi kết quả để tính toán chính xác.
Để xem được các chữ số ẩn phía sau, bạn dùng phương pháp trừ đi phần đầu đã hiển thị.












