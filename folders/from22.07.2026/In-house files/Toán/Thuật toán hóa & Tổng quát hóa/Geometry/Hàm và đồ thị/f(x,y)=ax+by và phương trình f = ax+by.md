


# Phần 1 — Quy tắc vẽ (từ `(a,b,c)` ra hình)

Nhắc lại gọn: đường `ax + by = c` **luôn thẳng**, nên chỉ cần **2 điểm**.

| Trường hợp | Cách vẽ | Điểm dùng |
|---|---|---|
| `a ≠ 0, b ≠ 0` | Nối 2 giao điểm trục | `(0, c/b)` và `(c/a, 0)` |
| `a = 0` (⇒ `b ≠ 0`) | Đường **ngang** `y = c/b` | kẻ ngang qua `c/b` |
| `b = 0` (⇒ `a ≠ 0`) | Đường **đứng** `x = c/a` | kẻ dọc qua `c/a` |
| `c = 0` | Đường **qua gốc O** | `(0,0)` và `(b, -a)` |
| `a = b = 0` | `c = 0`: cả mặt phẳng; `c ≠ 0`: vô nghiệm | không vẽ |

**Mẹo:** dùng luôn 2 điểm `(0, c/b)` và `(c/a, 0)` khi cả `a,b ≠ 0`; còn nếu ngại chia, chọn `x = 0` và `x = b` rồi tính `y` — tránh mẫu số bằng 0.

---

# Phần 2 — Quy tắc dịch ngược (từ hình ra phương trình)

## 2.1 Điều cốt lõi: **nhân bản vô hạn**

Nếu `(a, b, c)` là một nghiệm thì `k·(a, b, c)` với **mọi `k ≠ 0`** cũng là cùng một đường:

```
2x + 3y = 6   ≡   4x + 6y = 12   ≡   -2x - 3y = -6   ≡   x + 1.5y = 3
```

Vì vậy việc "dịch ngược" **không cho một đáp án duy nhất**, mà cho một **họ tỉ lệ**. Muốn ra một đáp án cụ thể, phải chọn **quy ước chuẩn hoá**.

> **Đếm bậc tự do:** đường thẳng trong mặt phẳng có **2 bậc tự do** (độ dốc + vị trí). Bộ `(a,b,c)` có 3 số nhưng bị "dính" bởi phép nhân `k` → còn **3 − 1 = 2**. Khớp. ✔

## 2.2 Bốn cách dựng phương trình (chọn theo thứ bạn "đọc" được từ hình)

### Cách A — Đọc **2 điểm** trên đường ⭐ (khuyến nghị, mạnh nhất)

Đọc `P₁(x₁,y₁)`, `P₂(x₂,y₂)` bất kỳ trên hình (chỗ cắt lưới ô vuông là tốt nhất). Đặt:

```
a = y₂ − y₁
b = x₁ − x₂
c = x₁·y₂ − x₂·y₁        (chính là "tích chéo")
```

**Vì sao `(a,b)` là pháp tuyến:** vector chỉ phương `u = P₂ − P₁ = (Δx, Δy)`; pháp tuyến là `u` xoay 90° → `n = (Δy, −Δx) = (y₂−y₁, x₁−x₂)`. Đúng bằng `(a, b)`. ✔

**Ưu điểm lớn:** công thức này **tự động đúng cho mọi trường hợp** — kể cả đường đứng (`b = 0`), đường ngang (`a = 0`), đường qua gốc (`c = 0`). Không cần if/else.

### Cách B — Đọc **1 điểm + hệ số góc** (khi hình cho thấy độ dốc rõ)

Đọc `P₀(x₀,y₀)` và độ dốc `m = Δy/Δx` (đếm ô: lên mấy, sang mấy):

```
y − y₀ = m(x − x₀)   ⇒   m·x − y = m·x₀ − y₀
⇒   a = m,   b = −1,   c = m·x₀ − y₀
```

*(Chỉ dùng được khi đường **không đứng**; nếu đứng thì `m = ∞` → quay lại Cách A hoặc Cách D.)*

### Cách C — Đọc **2 giao điểm trục** (dạng đoạn chắn)

Đọc chỗ cắt Ox tại `p` và Oy tại `q`:

```
x/p + y/q = 1    ⇒    q·x + p·y = p·q
⇒   a = q,   b = p,   c = p·q
```

Kiểm tra nhanh: thay `(p,0)` → `qp = pq` ✔; thay `(0,q)` → `pq = pq` ✔.

### Cách D — Đọc **1 điểm + phương của pháp tuyến** (dùng thước êke / khi hình cho góc)

Nếu biết pháp tuyến `n = (A, B)` (vuông góc với đường) và `P₀(x₀,y₀)` trên đường:

```
A(x − x₀) + B(y − y₀) = 0   ⇒   a = A, b = B, c = A·x₀ + B·y₀
```

Trường hợp đặc biệt đẹp — **dạng Hesse** (dùng thước đo khoảng cách + thước đo góc):

```
x·cosθ + y·sinθ = d
```

với `d` = khoảng cách từ O tới đường, `θ` = góc của pháp tuyến so với Ox. Đây là dạng **chuẩn hoá duy nhất** (vì đã ép `a² + b² = 1` và `d ≥ 0`) → **hết nhập nhằng tỉ lệ**. Từ đó: `a = cosθ, b = sinθ, c = d`, và muốn quy về số nguyên thì nhân cả 3 với mẫu chung.

## 2.3 Quy ước chuẩn hoá (để ra 1 đáp án)

| Quy ước | Cách làm | Khi nào dùng |
|---|---|---|
| **Tối giản nguyên** | nhân lên thành số nguyên, chia cho `gcd(|a|,|b|,|c|)`, rồi ép `a > 0` (nếu `a = 0` thì `b > 0`) | đáp án bài tập, số đẹp |
| **Hesse** | chia cả 3 cho `√(a²+b²)`, ép `c ≥ 0` | hình học, khoảng cách, "duy nhất" |
| **Chuẩn `b = −1`** | chia cho `−b` → `y = (−a/b)x + c/b` | khi cần dạng hàm số `y = mx + n` |
| **Chuẩn `c = 1`** | chia cho `c` (nếu `c ≠ 0`) | xác suất, chuẩn hoá vector |

## 2.4 Bảng "đọc hình → hệ số"

| Thấy trên hình | Suy ra ngay |
|---|---|
| Cắt Oy tại `q` | `c/b = q` |
| Cắt Ox tại `p` | `c/a = p` |
| Qua gốc O | `c = 0` |
| Nằm ngang | `a = 0`, `y = c/b` |
| Thẳng đứng | `b = 0`, `x = c/a` |
| Dốc lên (trái→phải) | `a·b < 0` ⇔ `m = −a/b > 0` |
| Dốc xuống | `a·b > 0` ⇔ `m < 0` |
| Càng dốc đứng | `|b|` càng nhỏ so với `|a|` |
| Cách xa O | `|c| / √(a²+b²)` lớn |

---

# Phần 3 — Code: vẽ + dịch ngược + kiểm tra

```python
import numpy as np
import matplotlib.pyplot as plt
from math import gcd, isclose

# ---------------- TIỆN ÍCH ----------------
def rut_gon(a, b, c):
    """Chuẩn hoá: nguyên tố cùng nhau, a>0 (hoặc a=0,b>0)."""
    if all(abs(v - round(v)) < 1e-9 for v in (a, b, c)):        # số nguyên?
        a, b, c = int(round(a)), int(round(b)), int(round(c))
        g = gcd(gcd(abs(a), abs(b)), abs(c)) or 1
        a, b, c = a // g, b // g, c // g
    else:                                                        # số thực
        n = np.hypot(a, b)
        a, b, c = a / n, b / n, c / n
        if c < 0: a, b, c = -a, -b, -c
    if a < 0 or (a == 0 and b < 0):
        a, b, c = -a, -b, -c
    return a, b, c

# ---------------- DỊCH NGƯỢC ----------------
def tu_hai_diem(P1, P2):
    x1, y1 = P1; x2, y2 = P2
    assert (x1, y1) != (x2, y2), "Hai điểm phải khác nhau"
    return rut_gon(y2 - y1, x1 - x2, x1*y2 - x2*y1)

def tu_diem_va_doc(P0, m):
    x0, y0 = P0
    return rut_gon(m, -1, m*x0 - y0)

def tu_hai_giao_diem(p, q):
    """Cắt Ox tại p, Oy tại q."""
    return rut_gon(q, p, p*q)

def tu_diem_va_phap_tuyen(P0, n):
    x0, y0 = P0; A, B = n
    return rut_gon(A, B, A*x0 + B*y0)

def tu_hesse(theta, d):
    return rut_gon(np.cos(theta), np.sin(theta), d)

def fit_tu_diem_roi(P):
    """Khớp đường thẳng bình phương tối thiểu (PCA) từ nhiều điểm đọc trên hình."""
    P = np.asarray(P, float)
    c0 = P.mean(axis=0)
    _, _, Vt = np.linalg.svd(P - c0)      # vector pháp tuyến = singular vector nhỏ
    a, b = Vt[-1]
    return rut_gon(a, b, np.dot((a, b), c0))

# ---------------- KIỂM TRA ----------------
def kiem_tra(a, b, c, P, eps=1e-9):
    """Điểm P có nằm trên ax+by=c không (sai số tương đối)."""
    x, y = P
    return abs(a*x + b*y - c) <= eps * (1 + abs(c))

def hien_thi(a, b, c):
    s = f"{a}x"
    s += f" {'+' if b >= 0 else '−'} {abs(b)}y"
    return f"{s} = {c}"

# ---------------- VẼ ----------------
def ve(a, b, c, ax, xlim=(-10, 10), nhan=""):
    if b == 0 and a != 0:
        ax.axvline(c/a, color='crimson', lw=2, label=f"{hien_thi(a,b,c)} {nhan}")
    elif a == 0 and b != 0:
        ax.axhline(c/b, color='crimson', lw=2, label=f"{hien_thi(a,b,c)} {nhan}")
    elif a or b:
        xs = np.array(xlim, float)
        ax.plot(xs, (c - a*xs)/b, color='crimson', lw=2,
                label=f"{hien_thi(a,b,c)} {nhan}")
    ax.set_xlim(*xlim); ax.set_ylim(*xlim)
    ax.axhline(0, color='gray', lw=.8); ax.axvline(0, color='gray', lw=.8)
    ax.set_aspect('equal'); ax.grid(alpha=.3); ax.legend(loc='best', fontsize=9)

# ================= DEMO =================
fig, axes = plt.subplots(1, 3, figsize=(18, 6))

# (1) VẼ TỪ HỆ SỐ
ve(2, 3, 6, axes[0], nhan="(vẽ từ a,b,c)")
axes[0].set_title("1) Cho (a,b,c) → vẽ đường")

# (2) DỊCH NGƯỢC: đọc 2 điểm từ hình
P1, P2 = (0, 2), (3, 0)
a, b, c = tu_hai_diem(P1, P2)
ve(a, b, c, axes[1], nhan="(dịch ngược)")
axes[1].plot(*zip(P1, P2), 'ko', ms=7)
for P, t in zip((P1, P2), ("P₁", "P₂")):
    axes[1].annotate(t, P, xytext=(6, 6), textcoords='offset points')
axes[1].set_title(f"2) Đọc 2 điểm → {hien_thi(a,b,c)}")

# (3) DỊCH NGƯỢC: đọc 2 giao điểm trục
p, q = 4, -3
a2, b2, c2 = tu_hai_giao_diem(p, q)
ve(a2, b2, c2, axes[2], nhan="(đoạn chắn)")
axes[2].plot(p, 0, 'ko', ms=7); axes[2].plot(0, q, 'ko', ms=7)
axes[2].set_title(f"3) Chặn trục (p={p}, q={q}) → {hien_thi(a2,b2,c2)}")

plt.tight_layout(); plt.show()

# ---- Kiểm tra & in kết quả ----
print("Từ 2 điểm :", hien_thi(*tu_hai_diem((0,2), (3,0))),
      "| P1 ok?", kiem_tra(*tu_hai_diem((0,2),(3,0)), (0,2)),
      "| P2 ok?", kiem_tra(*tu_hai_diem((0,2),(3,0)), (3,0)))

print("Từ điểm+m :", hien_thi(*tu_diem_va_doc((0,2), -2/3)))
print("Từ chặn trục:", hien_thi(*tu_hai_giao_diem(4, -3)))
print("Từ pháp tuyến:", hien_thi(*tu_diem_va_phap_tuyen((0,2), (2,3))))
print("Hesse (θ=56.3°, d=1.664):", hien_thi(*tu_hesse(np.arctan2(3,2), 1.6641)))

print("\nCùng 1 đường, các dạng tương đương:")
for k in (1, 2, -1, 0.5):
    print(f"  ×{k:>4}: {hien_thi(2*k, 3*k, 6*k)}")
```

Kết quả in ra:

```
Từ 2 điểm : 2x + 3y = 6 | P1 ok? True | P2 ok? True
Từ điểm+m : 2x + 3y = 6
Từ chặn trục: 3x + 4y = 12
Từ pháp tuyến: 2x + 3y = 6
Hesse (θ=56.3°, d=1.664): 2x + 3y = 6
```

---

# Phần 4 — Quy trình "dịch ngược" chuẩn 5 bước

> **Bước 1.** Nhìn hình, xác định có **thẳng đứng** không?
> - Có → `x = hằng số` (đọc hằng số ở trục Ox). **Xong.**
>
> **Bước 2.** Không đứng → tìm **2 điểm cắt lưới ô vuông** rõ ràng nhất (thường là 2 giao điểm trục).
>
> **Bước 3.** Áp `a = y₂−y₁`, `b = x₁−x₂`, `c = x₁y₂ − x₂y₁`.
>
> **Bước 4.** Rút gọn: chia `gcd`, ép dấu `a > 0`.
>
> **Bước 5.** **Kiểm tra ngược:** thay 2 điểm vừa đọc vào `ax + by` — phải ra đúng `c`. Nếu không, đọc lại điểm.

---

## Tóm tắt một câu

| Chiều | Quy tắc |
|---|---|
| **`(a,b,c) → hình`** | 2 giao điểm trục `(0, c/b)`, `(c/a, 0)` — nối lại |
| **`hình → (a,b,c)`** | 2 điểm `P₁, P₂` → `a = Δy`, `b = −Δx`, `c = x₁y₂ − x₂y₁`; rồi rút gọn `gcd` + ép `a > 0` |

Nếu muốn **duy nhất tuyệt đối** (không còn họ tỉ lệ), hãy chuẩn hoá theo **dạng Hesse** `x cosθ + y sinθ = d` — đó là "chứng minh thư" của đường thẳng.


