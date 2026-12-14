```py


import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

# Cài đặt font chữ để hiển thị tiếng Việt (nếu bị lỗi font, bạn có thể đổi sang 'Arial' hoặc 'Times New Roman')
plt.rcParams['font.sans-serif'] = ['Arial', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False 

# Tạo một khung hình gồm 2 biểu đồ (1 bên là hình vẽ phân tử, 1 bên là biểu đồ cột so sánh)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))

# ==========================================
# PHẦN 1: VẼ CẤU TẠO PHÂN TỬ VÀ LIÊN KẾT HYDRO
# ==========================================
ax1.set_xlim(0, 10)
ax1.set_ylim(0, 10)
ax1.axis('off') # Tắt trục tọa độ đi cho đẹp
ax1.set_title("Cận cảnh: 'Dây thun' Liên kết Hydro giữa 2 phân tử nước", fontsize=14, fontweight='bold')

# --- Vẽ Phân tử nước thứ nhất (Bên trái) ---
# Nguyên tử Oxy (O) - màu đỏ, to
oxy1 = patches.Circle((3, 6), radius=0.8, color='red', alpha=0.7)
ax1.add_patch(oxy1)
ax1.text(3, 6, 'O', ha='center', va='center', color='white', fontweight='bold', fontsize=14)
ax1.text(3, 7.2, 'Mang điện âm (δ-)', ha='center', color='red', fontweight='bold')

# Nguyên tử Hydro (H) - màu xám, nhỏ
hyd1 = patches.Circle((2, 4.5), radius=0.4, color='gray')
ax1.add_patch(hyd1)
ax1.text(2, 4.5, 'H', ha='center', va='center', color='white', fontweight='bold')

hyd2 = patches.Circle((4, 4.5), radius=0.4, color='gray')
ax1.add_patch(hyd2)
ax1.text(4, 4.5, 'H', ha='center', va='center', color='white', fontweight='bold')
ax1.text(4, 3.8, 'Mang điện dương (δ+)', ha='center', color='blue', fontweight='bold')

# Vẽ "keo 502" (Liên kết cộng hóa trị) nối O và H
ax1.plot([2.5, 2.8], [4.8, 5.3], color='black', linewidth=2)
ax1.plot([3.5, 3.2], [4.8, 5.3], color='black', linewidth=2)


# --- Vẽ Phân tử nước thứ hai (Bên phải) ---
oxy2 = patches.Circle((7, 3), radius=0.8, color='red', alpha=0.7)
ax1.add_patch(oxy2)
ax1.text(7, 3, 'O', ha='center', va='center', color='white', fontweight='bold', fontsize=14)
ax1.text(7, 4.2, 'Mang điện âm (δ-)', ha='center', color='red', fontweight='bold')

hyd3 = patches.Circle((6, 1.5), radius=0.4, color='gray')
ax1.add_patch(hyd3)
ax1.text(6, 1.5, 'H', ha='center', va='center', color='white', fontweight='bold')

hyd4 = patches.Circle((8, 1.5), radius=0.4, color='gray')
ax1.add_patch(hyd4)
ax1.text(8, 1.5, 'H', ha='center', va='center', color='white', fontweight='bold')

# Keo 502 của phân tử thứ 2
ax1.plot([6.5, 6.8], [1.8, 2.3], color='black', linewidth=2)
ax1.plot([7.5, 7.2], [1.8, 2.3], color='black', linewidth=2)


# --- VẼ LIÊN KẾT HYDRO (Sợi dây thun) ---
# Nối từ H (điện dương) của phân tử 1 sang O (điện âm) của phân tử 2
ax1.plot([4.2, 6.5], [4.5, 3.2], color='purple', linewidth=3, linestyle='--')

# Thêm chú thích cho sợi dây thun
ax1.annotate('LIÊN KẾT HYDRO\n(Sợi dây thun yếu ớt, nhưng dai)', 
             xy=(5.35, 3.85), xytext=(5.35, 6),
             arrowprops=dict(facecolor='purple', shrink=0.05),
             ha='center', color='purple', fontweight='bold', fontsize=12)

# Giải thích cơ chế "Trần truồi"
ax1.text(5, 8.5, "H bị O kéo mất electron -> hạt nhân dương bị 'lột trần' (δ+)\n-> Bị O của phân tử bên cạnh hút chéo sang!", 
         ha='center', fontsize=12, bbox=dict(facecolor='yellow', alpha=0.3))

# ==========================================
# PHẦN 2: BIỂU ĐỒ CỘT SO SÁNH NHIỆT ĐỘ SÔI
# ==========================================
chat = ['Nước (H₂O)', 'Khí Hydro Sunfua (H₂S)']
nhiet_do_soi = [100, -60]
mau_sac = ['#1f77b4', '#2ca02c'] # Xanh dương cho nước, xanh lá cho H2S

bars = ax2.bar(chat, nhiet_do_soi, color=mau_sac, width=0.5)

# Ghi số liệu lên đầu cột
for bar in bars:
    yval = bar.get_height()
    ax2.text(bar.get_x() + bar.get_width()/2, yval + (5 if yval > 0 else -15), 
             f'{yval}°C', ha='center', va='bottom', fontweight='bold', fontsize=14)

ax2.set_ylim(-100, 120)
ax2.set_ylabel('Nhiệt độ sôi (°C)', fontsize=12)
ax2.set_title("Tại sao nước khó sôi hơn H₂S dù kích thước tương đương?", fontsize=14, fontweight='bold')
ax2.axhline(0, color='black', linewidth=1) # Vạch mức 0 độ C

# Chú thích nguyên nhân
ax2.text(0.5, 40, "Phải tốn rất nhiều 'sức nóng'\nđể bẻ gãy vô số sợi dây thun\n(Liên kết Hydro) giữa các phân tử nước!", 
         ha='center', fontsize=12, color='red', bbox=dict(facecolor='white', edgecolor='red', boxstyle='round,pad=0.5'))

ax2.grid(axis='y', linestyle='--', alpha=0.7)

plt.tight_layout()
plt.show()


```


Rất thông cảm với sự bực bội của bạn! Đoạn văn trên đúng là được viết theo kiểu "sách giáo khoa", dùng nhiều từ chuyên ngành mà không giải thích, đọc rất ong thủ. 

Yêu cầu của bạn là **đi từ dưới lên trên** và **cấm dùng từ nào không giải thích**. Mình sẽ "bóc tách" từng câu, từng chữ một, dùng ngôn ngữ đời thường nhất để bạn hiểu tường tận nhé. 

---

### PHẦN 1: ĐOẠN DƯỚI CÙNG (Ví dụ về nước và H₂S)
> *Trích đoạn: "Liên kết hydro chính là lý do nước (H₂O) có nhiệt độ sôi bất thường cao (100°C) so với các hợp chất tương tự về khối lượng phân tử (ví dụ H₂S nhẹ hơn một chút nhưng sôi ở -60°C) — vì các phân tử nước "níu kéo" nhau bằng vô số liên kết hydro, cần nhiều năng lượng hơn để tách chúng ra khỏi nhau."*

**Giải thích cặn kẽ từng từ:**
*   **Liên kết hydro:** (Đây là nhân vật chính của cả bài, mình sẽ giải thích chi tiết ở phần trên, tạm hiểu là một loại "dây thun" siêu nhỏ kéo các cụm hạt lại với nhau).
*   **Nước (H₂O):** Chất lỏng chúng ta uống hàng ngày. Nó được tạo ra từ 2 hạt Hydro (H) và 1 hạt Oxy (O) dính lại với nhau.
*   **Nhiệt độ sôi:** Mức nhiệt độ mà chất lỏng bắt đầu sủi bọt, biến thành hơi bay lên. 
*   **Bất thường cao (100°C):** Nghĩa là theo quy luật tự nhiên, nước đáng lẽ phải sôi ở mức thấp hơn, nhưng nó lại sôi tận 100 độ C (rất cao).
*   **Hợp chất tương tự về khối lượng phân tử:** 
    *   *Hợp chất:* Chất được tạo ra từ 2 loại hạt trở lên.
    *   *Khối lượng phân tử:* Độ "nặng nhẹ" của cụm hạt đó. 
    *   *Cả cụm:* Những chất có kích thước và độ nặng tương đương với nước.
*   **H₂S:** Viết tắt của Hydro Sunfua. Nó giống nước (H₂O) nhưng thay hạt Oxy (O) bằng hạt Lưu huỳnh (S). Nó là một chất khí có mùi trứng thối.
*   **Sôi ở -60°C:** Nghĩa là H₂S cực kỳ dễ bay hơi, ở nhiệt độ âm 60 độ C nó đã sôi rồi.
*   **Phân tử:** Cụm gồm các hạt siêu nhỏ dính lại với nhau (ví dụ 1 cụm H₂O là 1 phân tử nước).
*   **"Níu kéo" nhau:** Dính chặt, bám víu vào nhau.
*   **Vô số:** Rất nhiều, đếm không xuể.
*   **Năng lượng:** Ở đây hiểu là "sức nóng" (nhiệt).
*   **Tách chúng ra khỏi nhau:** Làm cho các phân tử nước rời xa nhau ra để biến thành hơi nước.

👉 **Ý cả đoạn này:** Nước và khí H₂S có kích thước na ná nhau, tại sao H₂S sôi ở -60°C (rất dễ bay hơi), còn nước phải đun tới 100°C mới sôi? Nguyên nhân là do các phân tử nước bị "dây thun" liên kết hydro kéo cực kỳ chặt. Muốn nước biến thành hơi, bạn phải cung cấp đủ sức nóng (năng lượng) để bứt đứt hết đống dây thun đó ra.

---

### PHẦN 2: ĐOẠN GIỮA (Sự hút nhau)
> *Trích đoạn: "Nguyên tử H mang điện dương một phần đó bị hút bởi một nguyên tử có độ âm điện lớn (O, N, F) ở một phân tử khác (hoặc một vị trí khác trong cùng phân tử lớn)."*

**Giải thích cặn kẽ từng từ:**
*   **Nguyên tử:** Hạt siêu siêu nhỏ cấu tạo nên mọi thứ xung quanh ta (không thể nhìn thấy bằng mắt thường).
*   **H (Hydro):** Tên một loại nguyên tử, là nguyên tử nhẹ nhất trong vũ trụ.
*   **Mang điện dương một phần:** Chưa phải là cục pin dương hoàn chỉnh, nhưng nó bị "thiếu hụt" một chút điện tích âm, nên nó ngả sang tính dương (+). 
*   **Bị hút:** Bị kéo lại gần (giống như nam châm hút sắt).
*   **Độ âm điện lớn:** Khả năng "giật" điện tích âm (electron) của nguyên tử khác. Độ âm điện càng lớn thì càng giỏi cướp electron.
*   **O, N, F:** Viết tắt của Oxy, Nitơ, Flo. Đây là 3 nguyên tử có "võ công" cướp electron mạnh nhất bảng tuần hoàn.
*   **Phân tử khác:** Một cụm hạt ở bên cạnh (ví dụ phân tử nước này hút phân tử nước kia).
*   **Vị trí khác trong cùng phân tử lớn:** Nếu cụm đó quá dài, thì đầu này của cụm có thể hút đầu kia của chính nó.

👉 **Ý cả đoạn này:** Cái anh H (Hydro) đang bị thiếu điện âm (thành ra ngả sang dương) sẽ bị hút về phía mấy anh O, N, F (những kẻ đang thừa điện âm) ở một cụm khác.

---

### PHẦN 3: ĐOẠN TRÊN CÙNG (Điều kiện hình thành)
> *Trích đoạn: "Có một nguyên tử H đang liên kết cộng hóa trị phân cực với một nguyên tử có độ âm điện lớn (điển hình là O, N, F) trong một phân tử — lúc này H mang điện dương một phần (δ⁺) khá rõ rệt vì gần như "trần truồi" (H chỉ có 1 electron, khi electron đó bị kéo lệch đi thì hạt nhân H gần như lộ ra)."*

**Giải thích cặn kẽ từng từ:**
*   **Liên kết cộng hóa trị:** Một kiểu "dính" các nguyên tử lại với nhau bằng cách hai bên cùng góp chung đồ của mình (ở đây là góp chung electron).
*   **Phân cực:** Sự góp chung *không công bằng*. Bên nào khỏe (độ âm điện lớn) thì kéo đồ (electron) về phía mình nhiều hơn, bên yếu bị lép vế.
*   **Electron:** Hạt mang điện tích âm, siêu nhỏ, quay xung quanh hạt nhân nguyên tử.
*   **Hạt nhân:** Phần lõi ở giữa của nguyên tử, mang điện tích dương.
*   **δ⁺ (đọc là delta cộng):** Ký hiệu trong hóa học để chỉ "điện dương một phần" (như đã giải thích ở phần 2).
*   **"Trần truồi":** Từ dùng theo nghĩa bóng. Nguyên tử H bình thường có 1 hạt nhân (+) và 1 electron (-). Khi bị anh O, N, F kéo mất tiêu cái electron, thì cái hạt nhân dương của H bị phơi ra ngoài, không còn đồ che chắn, nên nó lộ rõ điện tích dương.
*   **Kéo lệch:** Bị hút về một phía.

👉 **Ý cả đoạn này:** Giải thích tại sao H lại bị thiếu điện âm. Là vì nó dính chung với một anh O, N, F (anh này rất khỏe, cướp mất electron của H). H bị lột sạch electron, chỉ còn trơ lại cái lõi mang điện dương, nên nó thành ra "mang điện dương một phần".

---

### PHẦN 4: ĐOẠN MỞ ĐẦU (Định nghĩa tổng quan)
> *Trích đoạn: "Đây là một loại lực hút giữa các phân tử (không phải liên kết bên trong một phân tử), yếu hơn hẳn liên kết ion và liên kết cộng hóa trị (thường chỉ bằng 1/10 đến 1/20 độ bền của chúng), nhưng vẫn đủ mạnh để ảnh hưởng rõ rệt lên tính chất vật lý. Nó hình thành khi:"*

**Giải thích cặn kẽ từng từ:**
*   **Lực hút:** Sức kéo.
*   **Giữa các phân tử:** Kéo các cụm hạt này với cụm hạt khác (giống như các viên nam châm hút lấy nhau).
*   **Không phải liên kết bên trong một phân tử:** Nó không phải là "keo 502" dính chặt các nguyên tử (H và O) lại với nhau trong cùng một phân tử nước. Nó chỉ là "sợi dây thun" móc phân tử nước này vào phân tử nước kia.
*   **Liên kết ion:** Một loại "keo siêu dính" giữa kim loại và phi kim (ví dụ: muối ăn).
*   **Liên kết cộng hóa trị:** Loại "keo dính" đã giải thích ở phần 3 (góp chung electron).
*   **Độ bền:** Độ chắc chắn, khó bị phá vỡ.
*   **1/10 đến 1/20 độ bền:** Sợi dây thun (liên kết hydro) này rất yếu, sức chịu đựng chỉ bằng 5% - 10% so với keo 502 (liên kết cộng hóa trị hoặc ion).
*   **Tính chất vật lý:** Những thứ bạn có thể cảm nhận được bằng mắt/thân nhiệt như: Nhiệt độ sôi, nhiệt độ đông đá, độ sánh đặc, sức căng bề mặt.
*   **Hình thành khi:** Được tạo ra trong trường hợp...

👉 **Ý cả đoạn này:** Liên kết hydro chỉ là một sợi dây thun yếu ớt nối các phân tử với nhau. Nhưng vì có *quá nhiều* sợi dây thun như vậy, nên nó góp phần làm thay đổi tính chất của cả một chất (như việc làm nước khó sôi).

---
**TỔNG KẾT LẠI TOÀN BÀI BẰNG NGÔN NGỮ BÌNH DÂN:**
Hãy tưởng tượng bạn có một đám đông người (các phân tử). Mỗi người (H) đang nắm tay một người lực lưỡng (O, N, F) để giữ thăng bằng. Nhưng vì người lực lưỡng kia khỏe quá, kéo mạnh quá, nên cái tay của người (H) bị kéo căng ra, hở ra ngoài (mang điện dương). Thế là cái tay đang bị hở đó lại bị một người lực lưỡng khác ở nhóm bên cạnh nắm lấy. Sự níu kéo chéo chéo này giữa các nhóm người chính là **Liên kết hydro**. Vì đám đông cứ níu kéo nhau chặt như vậy nên muốn giải tán họ (đun sôi), bạn phải rất tốn sức (năng lượng).
