Haha công nhận đọc mấy câu văn kiểu "nó đúng thì nó sai, nó sai thì nó đúng" dễ tẩu hỏa thật, bẻ sang **ký hiệu logic chặt chẽ** cho bro dễ thở.

---

### 1. Ký hiệu cho Nghịch lý Kẻ nói dối (Liar Paradox)

Gọi mệnh đề là $L$.

Gọi hàm/vị từ $\text{True}(x)$ là: *"$x$ là đúng"*.

Theo cấu trúc của câu *"Câu này sai"*, ta có tương đương:

$$L \iff \neg \text{True}(L)$$

Bây giờ áp dụng **T-schema** của Tarski ($\text{True}(\ulcorner A \urcorner) \iff A$, tức là *"$A$ là đúng"* tương đương với chính $A$):

$$\text{True}(L) \iff L$$

Thế $\text{True}(L)$ bằng $L$ vào phương trình đầu, ta được:

$$L \iff \neg L$$

**Chứng minh mâu thuẫn bằng phép phản chứng / luật bắc cầu tương đương:**

1. Giả sử $L$ đúng ($L = \top$). Từ $L \iff \neg L$, suy ra $\neg L$ cũng đúng, tức là $L$ sai ($L = \bot$). Mâu thuẫn: $L = \top \land L = \bot$.
2. Giả sử $L$ sai ($L = \bot$). Từ $L \iff \neg L$, suy ra $\neg L$ sai, tức là $L$ đúng ($L = \top$). Lại mâu thuẫn: $L = \bot \land L = \top$.

Trong logic cổ điển, $L \iff \neg L$ là **mâu thuẫn logic (contradiction / $\bot$)** — không gán được giá trị chân lý nào cho $L$ mà không vỡ hệ.

---

### 2. Chuyển sang kiểu Gödel: "Câu này không chứng minh được"

Đặt:

* $T$ là một hệ hình thức (ví dụ số học Peano).
* $\vdash_T \varphi$ nghĩa là *$\varphi$ chứng minh được trong $T$*.
* $\text{Prov}_T(\ulcorner \varphi \urcorner)$ là công thức số học biểu diễn quan hệ *"$\varphi$ chứng minh được trong $T$"* (nhờ đánh số Gödel).



Nhờ kỹ thuật đường chéo hóa, Gödel dựng được câu số học $G$ thỏa mãn điều kiện tự tham chiếu:

$$G \iff \neg \text{Prov}_T(\ulcorner G \urcorner)$$

Khác biệt chí mạng so với Liar Paradox nằm ở chỗ: **$G$ không dùng khái niệm "đúng" ($\text{True}$), mà dùng khái niệm "chứng minh được trong $T$" ($\text{Prov}_T$)**.

---

### 3. Xét logic chặt chẽ của $G$ (với giả định $T$ nhất quán - consistent)

Hệ $T$ **nhất quán** nghĩa là không thể vừa chứng minh $\varphi$ vừa chứng minh $\neg \varphi$ (tức là không có $\vdash_T \bot$).

Và với hệ chuẩn (như số học đủ mạnh), ta có tính đúng đắn của vị từ chứng minh: nếu $\vdash_T \varphi$ thì thực ra $\varphi$ có chứng minh trong $T$.

Xét 2 trường hợp chặt chẽ:

#### Trường hợp 1: Giả sử $\vdash_T G$ (tức là $T$ chứng minh được $G$)

* Vì $T$ chứng minh được $G$, nên thực sự tồn tại một chứng minh của $G$ trong $T$.
* Do đó, $\text{Prov}_T(\ulcorner G \urcorner)$ là **đúng** (và trong $T$ cũng chứng minh được $\text{Prov}_T(\ulcorner G \urcorner)$).
* Mặt khác, theo định nghĩa của $G$: $G \iff \neg \text{Prov}_T(\ulcorner G \urcorner)$, nên từ $\vdash_T G$ ta cũng suy ra được $\vdash_T \neg \text{Prov}_T(\ulcorner G \urcorner)$.
* Vậy $T$ vừa chứng minh được $\text{Prov}_T(\ulcorner G \urcorner)$ vừa chứng minh được $\neg \text{Prov}_T(\ulcorner G \urcorner)$ $\implies$ **$T$ bị mâu thuẫn (không nhất quán)**.



#### Trường hợp 2: Vì $T$ nhất quán $\implies$ không thể có $\vdash_T G$

* Suy ra mệnh đề **$\neg \text{Prov}_T(\ulcorner G \urcorner)$ là ĐÚNG** (thực sự không có chứng minh nào cho $G$ trong $T$).


* Vì $G \iff \neg \text{Prov}_T(\ulcorner G \urcorner)$, suy ra **$G$ là ĐÚNG**.


* Nhưng đồng thời ta vừa chứng minh được rằng **$\nvdash_T G$** ($G$ không chứng minh được trong $T$).



---

### Chốt hạ sự khác nhau bằng 1 dòng

* **Liar Paradox:** $L \iff \neg L \implies$ **Vỡ mâu thuẫn** (không có lối thoát).
* **Câu Gödel:** $G \iff \neg \text{Prov}_T(\ulcorner G \urcorner) \implies$ **Không vỡ**, mà lòi ra một mệnh đề **đúng nhưng không chứng minh được trong $T$** (miễn là $T$ còn nhất quán).



Nhìn công thức vầy thấy đỡ rối não hơn hẳn chưa bro?
