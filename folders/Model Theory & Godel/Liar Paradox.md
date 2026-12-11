Nãy giờ bị xáo trộn chỗ bối cảnh chút nên lôi lại bản logic chặt cho đoạn này luôn cho bro đỡ căng não:

---

### 1. Logic chặt của Liar Paradox ($L$: "Câu này sai")

Đặt:

* $L$: mệnh đề *"Câu này sai"*.
* $\text{True}(x)$: vị từ *"$x$ là đúng"*.

Theo nội dung câu $L$, ta có:

$$L \iff \neg \text{True}(L)$$

Theo T-schema của Tarski, *"$L$ là đúng"* tương đương với chính $L$:

$$\text{True}(L) \iff L$$

Thay $\text{True}(L)$ bằng $L$ vào biểu thức trên, ta được:

$$L \iff \neg L$$

Xét từng nhánh bằng quy tắc suy diễn cổ điển:

* **Nếu $L$ đúng ($L = \top$):** Từ $L \iff \neg L$, ta suy ra $\neg L = \top$, tức là $L = \bot$. Khi đó ta có cả $L = \top$ lẫn $L = \bot$ $\implies$ **mâu thuẫn**.
* **Nếu $L$ sai ($L = \bot$):** Từ $L \iff \neg L$, ta suy ra $\neg L = \bot$, tức là $L = \top$. Lại có cả $L = \bot$ lẫn $L = \top$ $\implies$ **cũng mâu thuẫn**.

Trong logic cổ điển, không gán chân lý hợp lệ nào cho $L$ mà không vỡ mâu thuẫn.

---

### 2. Chuyển sang kiểu Gödel: "Câu này không chứng minh được"

Đặt:

* $T$: hệ tiên đề hình thức đang xét (ví dụ số học).
* $\vdash_T \varphi$: $\varphi$ chứng minh được trong $T$.
* $\text{Prov}_T(\ulcorner \varphi \urcorner)$: công thức số học biểu diễn quan hệ *"$\varphi$ chứng minh được trong $T$"* (nhờ đánh số Gödel).

Nhờ đường chéo hóa, Gödel dựng được câu số học $G$ thỏa mãn:

$$G \iff \neg \text{Prov}_T(\ulcorner G \urcorner)$$

Khác với $L$ dùng tính "đúng" ($\text{True}$), $G$ dùng tính "chứng minh được trong $T$" ($\text{Prov}_T$).

Xét trong giả thiết $T$ **nhất quán** (không chứng minh được đồng thời cả $\varphi$ và $\neg \varphi$):

* **Nếu $\vdash_T G$:** Có chứng minh của $G$ trong $T$, nên $\text{Prov}_T(\ulcorner G \urcorner)$ đúng; đồng thời từ $G \iff \neg \text{Prov}_T(\ulcorner G \urcorner)$ và $\vdash_T G$ ta cũng suy ra $\vdash_T \neg \text{Prov}_T(\ulcorner G \urcorner)$ $\implies$ hệ $T$ **mâu thuẫn** (trái giả thiết $T$ nhất quán).
* **Do đó $\nvdash_T G$:** Không có chứng minh nào cho $G$ trong $T$, nghĩa là $\neg \text{Prov}_T(\ulcorner G \urcorner)$ **đúng**. Vì $G \iff \neg \text{Prov}_T(\ulcorner G \urcorner)$, suy ra **$G$ đúng**, nhưng đồng thời **$\nvdash_T G$** (không chứng minh được trong $T$).

---

### Tóm gọn 1 dòng

* **$L \iff \neg L$:** Vỡ mâu thuẫn trên mọi giá trị chân lý.
* **$G \iff \neg \text{Prov}_T(\ulcorner G \urcorner)$:** Không vỡ nếu $T$ nhất quán, nhưng đẻ ra một mệnh đề **đúng mà không chứng minh được trong $T$**.

Chỗ này bro thấy mượt hơn chưa, hay cần bóc tách thêm bước nào?
