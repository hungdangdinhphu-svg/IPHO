
$$(1) \quad \oiint_{\Sigma} \mathbf{E}(\mathbf{r}, t) \cdot d\mathbf{S} = \frac{Q_{\text{trong}}(t)}{\varepsilon_0} \qquad [\text{Gauss}]$$

$$(2) \quad \oiint_{\Sigma} \mathbf{B}(\mathbf{r}, t) \cdot d\mathbf{S} = 0 \qquad [\text{không có đơn cực từ}]$$

$$(3) \quad \oint_{C} \mathbf{E}(\mathbf{r}, t) \cdot d\mathbf{l} = -\frac{d\Phi_B(t)}{dt} \qquad [\text{Faraday}]$$

$$(4) \quad \oint_{C} \mathbf{B}(\mathbf{r}, t) \cdot d\mathbf{l} = \mu_0 I_{\text{trong}}(t) + \mu_0 \varepsilon_0 \frac{d\Phi_E(t)}{dt} \qquad [\text{Ampère–Maxwell}]$$

$$(5) \quad \mathbf{F}(t) = q\Bigl(\mathbf{E}(\mathbf{r}(t), t) + \mathbf{v}(t) \times \mathbf{B}(\mathbf{r}(t), t)\Bigr) \qquad [\text{Lorentz}]$$

$\Sigma$ : Tập hợp / mặt cong 2D, Đối tượng hình học (cố định trong bản này), Mặt kín định hướng bao quanh khối $V$ ($\Sigma = \partial V$, $\partial\Sigma = \emptyset$), pháp tuyến quy ước hướng ra ngoài.

$C$ : Tập hợp / đường 1D, Đối tượng hình học (cố định trong bản này), Đường cong kín định hướng, là biên của mặt tựa $S_C$ ($\partial S_C = C$).

$d\mathbf{S}$ : Vector vi phân, Phần tử tích phân mặt, $d\mathbf{S} = \mathbf{n}\,dS$, với $\mathbf{n}$ là pháp tuyến đơn vị định hướng của $\Sigma$ (ở (1), (2)) hoặc của $S_C$ (ở $\Phi_B, \Phi_E, I_{\text{trong}}$).

$\mathbf{r}$ : Vector ($\mathbb{R}^3$)


$\mathbf{E}(\mathbf{r}, t)$ : Trường vector ($\mathbb{R}^3$), Hàm (của $\mathbf{r}, t$)

$\mathbf{B}(\mathbf{r}, t)$ : Trường vector ($\mathbb{R}^3$), Hàm (của $\mathbf{r}, t$)

$d\mathbf{l}$ : Vector vi phân, Phần tử tích phân đường

$\mathbf{F}(t)$ : Vector ($\mathbb{R}^3$), Hàm (của $t$)

$\mathbf{v}(t)$ : Vector ($\mathbb{R}^3$), Hàm (của $t$)



---

```py

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from matplotlib.animation import FuncAnimation

# ==================== SETUP ====================
fig = plt.figure(figsize=(16, 14))
gs = fig.add_gridspec(3, 2, hspace=0.45, wspace=0.30)

ax1 = fig.add_subplot(gs[0, 0])   # Gauss
ax2 = fig.add_subplot(gs[0, 1])   # No monopoles
ax3 = fig.add_subplot(gs[1, 0])   # Faraday
ax4 = fig.add_subplot(gs[1, 1])   # Ampère–Maxwell
ax5 = fig.add_subplot(gs[2, 0])   # Lorentz
ax6 = fig.add_subplot(gs[2, 1])   # Info

FPS = 20
DURATION = 15
N_FRAMES = FPS * DURATION
theta = np.linspace(0, 2 * np.pi, 200)

# ==================== PANEL 2 (TĨNH): KHÔNG CÓ ĐƠN CỰC TỪ ====================
ax2.set_xlim(-2, 2); ax2.set_ylim(-2, 2)
ax2.set_aspect('equal')
ax2.set_title(r"(2) $\oiint_\Sigma \mathbf{B}\cdot d\mathbf{S} = 0$  [Không có đơn cực từ]",
              fontsize=11)
ax2.set_xlabel('x'); ax2.set_ylabel('y')

X, Y = np.meshgrid(np.linspace(-2, 2, 25), np.linspace(-2, 2, 25))
r2 = X**2 + Y**2 + 0.01
r = np.sqrt(r2)
rdotm = Y
Bx = 3 * rdotm * X / r**5
By = 3 * rdotm * Y / r**5 - 1 / r**3
Bmag = np.sqrt(Bx**2 + By**2) + 1e-10
ax2.streamplot(X, Y, Bx / Bmag, By / Bmag,
               color='steelblue', density=1.0, arrowsize=1.2)

ax2.add_patch(Circle((0, 0.3), 0.18, color='red', alpha=0.75, zorder=5))
ax2.text(0, 0.3, 'N', ha='center', va='center', color='white',
         fontweight='bold', zorder=6, fontsize=11)
ax2.add_patch(Circle((0, -0.3), 0.18, color='blue', alpha=0.75, zorder=5))
ax2.text(0, -0.3, 'S', ha='center', va='center', color='white',
         fontweight='bold', zorder=6, fontsize=11)

ax2.plot(0.9 * np.cos(theta), 0.9 * np.sin(theta), 'r--', lw=1.5, alpha=0.8)
ax2.text(1.30, 1.40, 'Φ_B = 0\ntrên mọi mặt kín', fontsize=9,
         bbox=dict(boxstyle='round', facecolor='lightyellow'))
ax2.text(-1.85, -1.75, 'Mọi đường sức khép kín', fontsize=9, style='italic')

# ==================== PANEL 6 (INFO, TĨNH) ====================
ax6.axis('off')
ax6.text(0.5, 0.55,
         "PHƯƠNG TRÌNH MAXWELL (dạng tích phân)\n\n"
         "(1) Gauss:          Φ_E = Q_trong / ε₀\n"
         "(2) Không đơn cực: Φ_B = 0\n"
         "(3) Faraday:         ∮E·dl = − dΦ_B/dt\n"
         "(4) Ampère–Maxwell:  ∮B·dl = μ₀I + μ₀ε₀ dΦ_E/dt\n"
         "(5) Lorentz:         F = q(E + v×B)",
         ha='center', va='center', fontsize=10, family='monospace',
         transform=ax6.transAxes,
         bbox=dict(boxstyle='round', facecolor='lightgray', alpha=0.5))


# ==================== HÀM UPDATE ====================
def update(frame):
    t = frame / FPS

    # ---------------- PANEL 1: GAUSS ----------------
    ax1.clear()
    ax1.set_xlim(-1.4, 1.4); ax1.set_ylim(-1.4, 1.4)
    ax1.set_aspect('equal')
    ax1.set_title(r"(1) $\oiint_\Sigma \mathbf{E}\cdot d\mathbf{S} = Q_{\rm trong}/\varepsilon_0$",
                  fontsize=11)
    ax1.set_xlabel('x'); ax1.set_ylabel('y')

    R = 0.6
    ax1.plot(R * np.cos(theta), R * np.sin(theta), 'r-', lw=2.5)
    ax1.text(R * np.cos(np.pi / 4) + 0.03, R * np.sin(np.pi / 4) + 0.03,
             'Σ', color='r', fontsize=13, fontweight='bold')

    # 3 điện tích cố định + 1 di động dao động vào/ra mặt Gauss
    charges = [
        (np.array([0.25, 0.15]),  +1),
        (np.array([0.15, -0.35]), +1),
        (np.array([-0.20, 0.10]), -1),
        (np.array([0.95 * np.sin(t * 0.7), 0.55 * np.cos(t * 0.5)]), +1),
    ]

    Q_in = 0
    for pos, q in charges:
        if np.linalg.norm(pos) < R:
            Q_in += q
        color = 'red' if q > 0 else 'blue'
        ax1.plot(pos[0], pos[1], 'o', ms=15, color=color,
                 mec='k', zorder=5)
        ax1.text(pos[0], pos[1], '+' if q > 0 else '−',
                 color='white', ha='center', va='center',
                 fontsize=12, fontweight='bold', zorder=6)
        # mũi tên điện trường tỏa / hội tụ
        for ang in np.linspace(0, 2 * np.pi, 8, endpoint=False):
            d = np.array([np.cos(ang), np.sin(ang)])
            if q > 0:
                s, e = pos + 0.20 * d, pos + 0.38 * d
            else:
                s, e = pos + 0.38 * d, pos + 0.20 * d
            ax1.annotate('', xy=e, xytext=s,
                         arrowprops=dict(arrowstyle='->',
                                         color='orange', lw=0.7, alpha=0.45))

    ax1.text(0, -1.32,
             f'Q_trong = {Q_in:+.0f} e    ⇒    Φ_E = {Q_in:+.0f} e/ε₀',
             ha='center', fontsize=10,
             bbox=dict(boxstyle='round', facecolor='lightyellow'))

    # ---------------- PANEL 3: FARADAY ----------------
    ax3.clear()
    ax3.set_xlim(-1.5, 1.5); ax3.set_ylim(-1.5, 1.5)
    ax3.set_aspect('equal')
    ax3.set_title(r"(3) $\oint_C \mathbf{E}\cdot d\mathbf{l} = -d\Phi_B/dt$",
                  fontsize=11)
    ax3.set_xlabel('x'); ax3.set_ylabel('y')

    R_loop = 0.85
    ax3.plot(R_loop * np.cos(theta), R_loop * np.sin(theta), 'k-', lw=2.5)
    ax3.text(R_loop * np.cos(np.pi / 4) + 0.05,
             R_loop * np.sin(np.pi / 4) + 0.05,
             'C', fontsize=13, fontweight='bold')

    omega_f = 1.0
    B_t = np.sin(t * omega_f)          # B(t) vuông góc trang giấy
    dB_dt = omega_f * np.cos(t * omega_f)

    # Vẽ dấu chấm (B hướng ra) / dấu chéo (B hướng vào)
    for x in np.linspace(-0.6, 0.6, 4):
        for y in np.linspace(-0.6, 0.6, 4):
            if x**2 + y**2 < 0.7**2:
                if B_t > 0:
                    ax3.plot(x, y, '.', color='green',
                             ms=4 + 10 * abs(B_t), alpha=0.75)
                elif B_t < 0:
                    s = 0.09
                    ax3.plot([x - s, x + s], [y - s, y + s],
                             'g-', lw=1.5, alpha=0.75)
                    ax3.plot([x - s, x + s], [y + s, y - s],
                             'g-', lw=1.5, alpha=0.75)

    # Điện trường cảm ứng tuần hoàn (E ∝ −dΦ/dt)
    if abs(dB_dt) > 0.05:
        sign = -np.sign(dB_dt)         # dấu chiều E
        for ang in np.linspace(0, 2 * np.pi, 12, endpoint=False):
            r_e = 0.5
            px, py = r_e * np.cos(ang), r_e * np.sin(ang)
            tx, ty = -np.sin(ang), np.cos(ang)
            scale = 0.18 * min(abs(dB_dt), 1.0)
            ax3.annotate('',
                         xy=(px + scale * tx * sign,
                             py + scale * ty * sign),
                         xytext=(px, py),
                         arrowprops=dict(arrowstyle='->',
                                         color='orange', lw=2))

    ax3.text(0, -1.40,
             f'B(t) = B₀ sin(ωt)    dΦ/dt = {dB_dt:+.2f}',
             ha='center', fontsize=10,
             bbox=dict(boxstyle='round', facecolor='lightyellow'))
    if abs(dB_dt) > 0.05:
        d_txt = "CW (ngược chiều kim)" if dB_dt > 0 else "CCW (cùng chiều kim)"
        ax3.text(0, 1.30,
                 f'EMF = −dΦ/dt {"< 0 →" if dB_dt > 0 else "> 0 →"} {d_txt}',
                 ha='center', fontsize=9, color='darkred')

    # ---------------- PANEL 4: AMPÈRE–MAXWELL ----------------
    ax4.clear()
    ax4.set_xlim(-1.6, 1.6); ax4.set_ylim(-1.5, 1.5)
    ax4.set_aspect('equal')
    ax4.set_title(r"(4) $\oint_C \mathbf{B}\cdot d\mathbf{l} = \mu_0 I + \mu_0\varepsilon_0 d\Phi_E/dt$",
                  fontsize=10)
    ax4.set_xlabel('x'); ax4.set_ylabel('y')

    plate_x1, plate_x2 = -0.4, 0.4
    ax4.plot([plate_x1, plate_x1], [-0.6, 0.6], 'k-', lw=4)
    ax4.plot([plate_x2, plate_x2], [-0.6, 0.6], 'k-', lw=4)

    Q_t = np.sin(t * 1.0)
    if Q_t > 0:
        ax4.text(plate_x1 - 0.18, 0, '+', fontsize=22,
                 ha='center', fontweight='bold', color='red')
        ax4.text(plate_x2 + 0.18, 0, '−', fontsize=22,
                 ha='center', fontweight='bold', color='blue')
    elif Q_t < 0:
        ax4.text(plate_x1 - 0.18, 0, '−', fontsize=22,
                 ha='center', fontweight='bold', color='blue')
        ax4.text(plate_x2 + 0.18, 0, '+', fontsize=22,
                 ha='center', fontweight='bold', color='red')

    ax4.plot([-1.4, plate_x1], [0, 0], 'k-', lw=2)
    ax4.plot([plate_x2, 1.4], [0, 0], 'k-', lw=2)

    I_t = np.cos(t * 1.0)
    if abs(I_t) > 0.1:
        sign = np.sign(I_t)
        ax4.annotate('', xy=(-1.0 + 0.30 * sign, 0.10),
                     xytext=(-1.0, 0.10),
                     arrowprops=dict(arrowstyle='->',
                                     color='blue', lw=2))
        ax4.text(-1.0, 0.25, 'I', color='blue',
                 fontsize=10, ha='center')

    # Dòng điện dịch trong khe
    if abs(I_t) > 0.1:
        for y in np.linspace(-0.4, 0.4, 3):
            ax4.annotate('', xy=(0.15, y), xytext=(-0.15, y),
                         arrowprops=dict(arrowstyle='->',
                                         color='orange',
                                         lw=1.5, alpha=0.6))
        ax4.text(0, 0.68, 'I_d = ε₀ dΦ_E/dt',
                 ha='center', fontsize=9, color='orange')

    # Đường tròn B quanh dây
    for r_loop, ls, alpha in [(0.55, '--', 0.5),
                              (0.85, '--', 0.35)]:
        ax4.plot(r_loop * np.cos(theta) - 1.0,
                 r_loop * np.sin(theta),
                 'purple', lw=1.5, alpha=alpha, ls=ls)

    # Mũi tên B tuần hoàn quanh dây
    if abs(I_t) > 0.1:
        sign = np.sign(I_t)
        for ang in np.linspace(0, 2 * np.pi, 6, endpoint=False):
            r_b = 0.7
            cx, cy = -1.0, 0
            px, py = cx + r_b * np.cos(ang), cy + r_b * np.sin(ang)
            tx, ty = -np.sin(ang), np.cos(ang)
            scale = 0.15
            ax4.annotate('',
                         xy=(px + scale * tx * sign,
                             py + scale * ty * sign),
                         xytext=(px, py),
                         arrowprops=dict(arrowstyle='->',
                                         color='purple', lw=1.3))

    ax4.text(0, -1.40,
             f'I(t) = I₀ cos(ωt) = {I_t:+.2f}',
             ha='center', fontsize=10,
             bbox=dict(boxstyle='round', facecolor='lightyellow'))

    # ---------------- PANEL 5: LORENTZ ----------------
    ax5.clear()
    ax5.set_xlim(-1.5, 1.5); ax5.set_ylim(-1.5, 1.5)
    ax5.set_aspect('equal')
    ax5.set_title(r"(5) $\mathbf{F} = q(\mathbf{E} + \mathbf{v}\times\mathbf{B})$",
                  fontsize=11)
    ax5.set_xlabel('x'); ax5.set_ylabel('y')

    # Từ trường đều hướng vào trang giấy (⊗)
    for x in np.linspace(-1.3, 1.3, 5):
        for y in np.linspace(-1.3, 1.3, 5):
            s = 0.06
            ax5.plot([x - s, x + s], [y - s, y + s],
                     'g-', lw=1, alpha=0.4)
            ax5.plot([x - s, x + s], [y + s, y - s],
                     'g-', lw=1, alpha=0.4)
    ax5.text(1.10, 1.30, 'B ⊗', fontsize=11,
             color='green', fontweight='bold')

    omega_c = 2.0
    R_orbit = 0.5
    phi = omega_c * t
    px = R_orbit * np.cos(phi)
    py = R_orbit * np.sin(phi)
    vx = -R_orbit * omega_c * np.sin(phi)
    vy = R_orbit * omega_c * np.cos(phi)

    # F = q v×B (B vào trang: −B ẑ) → F ∝ (−vy, vx)
    fx = -vy
    fy = vx

    vmag = np.sqrt(vx**2 + vy**2)
    fmag = np.sqrt(fx**2 + fy**2)
    v_len = 0.35
    f_len = 0.35
    vx_u, vy_u = vx / vmag * v_len, vy / vmag * v_len
    fx_u, fy_u = fx / fmag * f_len, fy / fmag * f_len

    # Vệt quỹ đạo
    theta_trail = np.linspace(phi - 1.5, phi, 40)
    ax5.plot(R_orbit * np.cos(theta_trail),
             R_orbit * np.sin(theta_trail),
             'r--', alpha=0.3, lw=1.5)

    # Hạt
    ax5.plot(px, py, 'o', ms=15, color='red',
             mec='k', zorder=5)
    ax5.text(px, py, '+', color='white',
             ha='center', va='center',
             fontsize=12, fontweight='bold', zorder=6)

    # Vector vận tốc
    ax5.annotate('', xy=(px + vx_u, py + vy_u), xytext=(px, py),
                 arrowprops=dict(arrowstyle='->',
                                 color='blue', lw=2.5))
    ax5.text(px + 1.35 * vx_u, py + 1.35 * vy_u,
             'v', color='blue', fontsize=12,
             fontweight='bold', ha='center')

    # Vector lực
    ax5.annotate('', xy=(px + fx_u, py + fy_u), xytext=(px, py),
                 arrowprops=dict(arrowstyle='->',
                                 color='red', lw=2.5))
    ax5.text(px + 1.35 * fx_u, py + 1.35 * fy_u,
             'F', color='red', fontsize=12,
             fontweight='bold', ha='center')

    ax5.text(0, -1.40,
             'B hướng vào trang giấy (⊗), q > 0, chuyển động tròn đều',
             ha='center', fontsize=10,
             bbox=dict(boxstyle='round', facecolor='lightyellow'))

    return []




# ==================== CHẠY ANIMATION ====================
anim = FuncAnimation(fig, update, frames=N_FRAMES,
                     interval=1000 / FPS, blit=False, repeat=True)

plt.show()


```


ok.


---

Được, ta sẽ “mổ” từng chữ một. Bạn cứ tưởng tượng **E** và **B** là hai “trường mũi tên” trong không gian: tại mỗi điểm \(\mathbf r\) và mỗi thời điểm \(t\), có một mũi tên \(\mathbf E(\mathbf r,t)\) và một mũi tên \(\mathbf B(\mathbf r,t)\). Bốn phương trình đầu nói về **cách các mũi tên này xoay, tỏa, khép kín**; phương trình (5) nói **mũi tên đó đẩy điện tích ra sao**.

---

## 1. Đọc ký hiệu trước cho đỡ rối

- \(\mathbf r=(x,y,z)\): vị trí trong không gian 3D.
- \(t\): thời gian.
- \(\mathbf E(\mathbf r,t)\): vectơ điện trường tại điểm \(\mathbf r\), thời điểm \(t\). Đơn vị V/m.
- \(\mathbf B(\mathbf r,t)\): vectơ từ trường. Đơn vị Tesla, T.
- \(q\): điện tích, có thể dương hoặc âm. Đơn vị C.
- \(\mathbf v(t)=d\mathbf r(t)/dt\): vận tốc của điện tích.
- \(\mathbf F(t)\): lực tác dụng lên điện tích. Đơn vị N.

### Mặt kín \(\Sigma\)

\(\Sigma\) là một mặt 2D **kín**, ví dụ mặt cầu, mặt hộp, mặt bong bóng. Nó bao một khối 3D \(V\). Ký hiệu

\[
\Sigma=\partial V,\qquad \partial\Sigma=\varnothing
\]

nghĩa là: \(\Sigma\) là biên của khối \(V\), còn bản thân mặt kín không có “mép” — giống mặt cầu không có đường viền. Pháp tuyến \(\mathbf n\) của \(\Sigma\) được quy ước **hướng ra ngoài**.

### Đường kín \(C\) và mặt tựa \(S_C\)

\(C\) là một đường cong 1D kín, ví dụ một vòng dây, một đường tròn. Nó là biên của một mặt 2D \(S_C\):

\[
\partial S_C=C.
\]

\(S_C\) là “mặt tựa” của \(C\): bạn có thể tưởng tượng \(C\) là vành mũ, còn \(S_C\) là cái màng căng trên vành đó. \(S_C\) không duy nhất: cùng một \(C\), có thể chọn mặt phẳng, mặt cong, cái chảo, miễn là biên là \(C\).

Chiều của \(C\) và pháp tuyến \(\mathbf n\) của \(S_C\) liên hệ bằng **quy tắc bàn tay phải**: nếu các ngón tay quay theo chiều \(C\), ngón cái chỉ chiều \(\mathbf n\).

### Vi phân

\[
d\mathbf S=\mathbf n\,dS
\]

là vectơ diện tích của một mảnh mặt nhỏ: \(dS\) là diện tích nhỏ, \(\mathbf n\) là pháp tuyến đơn vị. Vì có hướng nên \(d\mathbf S\) là vectơ.

\[
d\mathbf l
\]

là vectơ độ dài nhỏ dọc theo \(C\), hướng theo chiều đã chọn của \(C\).

Dấu \(\oiint_\Sigma\) là tích phân trên mặt kín; \(\oint_C\) là tích phân trên đường kín.

---

## 2. Hai khái niệm quan trọng: thông lượng và lưu số

### Thông lượng: “trường xuyên qua mặt bao nhiêu?”

Với một mặt \(S\),

\[
\Phi_E=\int_S \mathbf E\cdot d\mathbf S,\qquad
\Phi_B=\int_S \mathbf B\cdot d\mathbf S.
\]

\(\mathbf E\cdot d\mathbf S\) là hình chiếu của \(\mathbf E\) lên pháp tuyến, nhân diện tích nhỏ. Cộng tất cả mảnh nhỏ lại được thông lượng.

- Nếu \(\mathbf E\) chĩa ra ngoài mặt kín: thông lượng dương.
- Nếu chĩa vào trong: thông lượng âm.
- Nếu trường nằm song song với mặt: đóng góp bằng 0.

Với mặt kín, \(\Phi\) là **thông lượng ròng hướng ra ngoài**.

### Lưu số: “trường đẩy dọc theo vòng bao nhiêu?”

\[
\oint_C \mathbf E\cdot d\mathbf l,\qquad
\oint_C \mathbf B\cdot d\mathbf l.
\]

\(\mathbf E\cdot d\mathbf l\) là hình chiếu của \(\mathbf E\) lên hướng dọc theo \(C\), nhân độ dài nhỏ. Cộng vòng lại được lưu số. Nó đo mức độ trường “xoáy” theo vòng \(C\).

---

## 3. Phương trình (1): Gauss cho điện trường

\[
\oiint_\Sigma \mathbf E\cdot d\mathbf S
=\frac{Q_{\text{trong}}(t)}{\varepsilon_0}.
\]

Dịch bằng lời:

> Thông lượng điện trường ròng đi ra khỏi một mặt kín \(\Sigma\) tỉ lệ thuận với tổng điện tích nằm **bên trong** mặt đó.

Trong đó

\[
Q_{\text{trong}}(t)=\int_V \rho(\mathbf r,t)\,dV
\]

là tổng đại số điện tích trong khối \(V\) mà \(\Sigma\) bao quanh. \(\varepsilon_0\) là hằng số điện môi chân không.

Ý nghĩa:

- Điện tích dương là “nguồn” của \(\mathbf E\): đường sức điện đi ra.
- Điện tích âm là “hút” \(\mathbf E\): đường sức đi vào.
- Điện tích ở ngoài \(\Sigma\) vẫn tạo ra \(\mathbf E\), nhưng đóng góp vào thông lượng ròng qua mặt kín bằng 0: chỗ này đi vào, chỗ kia đi ra, triệt tiêu.
- Phương trình không nói \(\mathbf E=0\) khi không có điện tích trong. Nó chỉ nói **thông lượng ròng bằng 0**.

Nếu \(\Sigma\) cố định, \(Q_{\text{trong}}(t)\) thay đổi khi có dòng điện chạy qua mặt \(\Sigma\) vào/ra khối \(V\).

---

## 4. Phương trình (2): Gauss cho từ trường

\[
\oiint_\Sigma \mathbf B\cdot d\mathbf S=0.
\]

Dịch:

> Thông lượng từ trường ròng qua bất kỳ mặt kín nào luôn bằng 0.

Đây là câu “không có đơn cực từ”: không có “điện tích từ” dương/âm đứng riêng lẻ làm nguồn/hút \(\mathbf B\). Đường sức từ không có điểm bắt đầu hay kết thúc; chúng khép kín hoặc đi vô hạn.

Đừng nhầm: phương trình không nói \(\mathbf B=0\). Nó chỉ nói **tổng thông lượng ròng qua mặt kín bằng 0**. Có thể có từ trường mạnh, nhưng cái gì đi vào mặt kín thì cũng có cái đi ra.

---

## 5. Phương trình (3): Faraday

\[
\oint_C \mathbf E\cdot d\mathbf l
=-\frac{d\Phi_B(t)}{dt},
\]

với

\[
\Phi_B(t)=\int_{S_C}\mathbf B(\mathbf r,t)\cdot d\mathbf S,
\]

và \(S_C\) là mặt tựa có biên \(C\), \(\mathbf n\) chọn theo quy tắc bàn tay phải với chiều \(C\).

Dịch:

> Lưu số của điện trường dọc theo một vòng kín \(C\) bằng âm tốc độ biến thiên của từ thông qua mặt \(S_C\) căng trên vòng đó.

Ý nghĩa:

- Nếu từ thông qua \(S_C\) biến thiên, nó sinh ra một điện trường “xoáy” dọc theo \(C\).
- Dấu trừ là **định luật Lenz**: điện trường cảm ứng chống lại sự biến thiên từ thông.
- Nếu \(\mathbf B\) tĩnh, \(\Phi_B\) không đổi, thì \(\oint_C \mathbf E\cdot d\mathbf l=0\). Khi đó \(\mathbf E\) là trường tĩnh điện thông thường, có thế điện.
- Nếu \(\mathbf B\) biến thiên, \(\mathbf E\) không còn là trường thế đơn thuần; nó có thành phần xoáy.

Ví dụ dấu: nếu \(\mathbf n\) hướng ra khỏi trang giấy, \(C\) quay ngược chiều kim đồng hồ, và \(\mathbf B\) hướng ra ngoài đang tăng, thì \(\Phi_B\) dương và tăng, \(d\Phi_B/dt>0\), nên lưu số \(\mathbf E\) âm: điện trường cảm ứng quay theo chiều kim đồng hồ, chống lại sự tăng.

---

## 6. Phương trình (4): Ampère–Maxwell

\[
\oint_C \mathbf B\cdot d\mathbf l
=
\mu_0 I_{\text{trong}}(t)
+\mu_0\varepsilon_0\frac{d\Phi_E(t)}{dt}.
\]

Trong đó

\[
I_{\text{trong}}(t)=\int_{S_C}\mathbf J\cdot d\mathbf S
\]

là dòng điện dẫn có dấu xuyên qua mặt \(S_C\), và

\[
\Phi_E(t)=\int_{S_C}\mathbf E(\mathbf r,t)\cdot d\mathbf S.
\]

Dịch:

> Lưu số của từ trường dọc theo vòng kín \(C\) được tạo bởi hai thứ: dòng điện dẫn xuyên qua mặt \(S_C\), và tốc độ biến thiên của thông lượng điện trường qua \(S_C\).

Hai số hạng:

1. \(\mu_0 I_{\text{trong}}\): dòng điện thường, ví dụ electron chạy trong dây.
2. \(\mu_0\varepsilon_0\,d\Phi_E/dt\): **dòng điện dịch**. Nó không phải dòng hạt điện tích thật, mà là tác dụng của điện trường biến thiên. Nó cứu định luật Ampère trong trường hợp tụ điện đang nạp/xả: giữa hai bản tụ không có dòng dẫn, nhưng \(\mathbf E\) biến thiên nên vẫn tạo ra \(\mathbf B\).

Hằng số:

\[
\mu_0\varepsilon_0=\frac{1}{c^2},
\]

với \(c\) là tốc độ ánh sáng. Đây là dấu hiệu cho thấy điện và từ là hai mặt của điện từ trường.

Dấu và chiều:

- \(I_{\text{trong}}\) có dấu: dòng theo chiều \(\mathbf n\) của \(S_C\) là dương, ngược chiều là âm.
- \(\mathbf n\) của \(S_C\) chọn theo bàn tay phải với chiều \(C\).
- Nếu đổi chiều \(C\), cả hai vế của (4) đổi dấu; phương trình vẫn đúng.
- \(I_{\text{trong}}\) không nhất thiết là “dòng nằm bên trong vòng dây” theo nghĩa đời thường; nó là **dòng xuyên qua mặt \(S_C\)** căng trên \(C\). Cùng một \(C\), chọn \(S_C\) khác nhau thì \(I\) và \(d\Phi_E/dt\) có thể đổi riêng lẻ, nhưng tổ hợp của chúng giữ nguyên, nhờ bảo toàn điện tích.

Nếu trường tĩnh và không có dòng điện, (4) thành \(\oint \mathbf B\cdot d\mathbf l=0\). Nếu có dòng ổn định, nó thành định luật Ampère quen thuộc.

---

## 7. Phương trình (5): lực Lorentz

\[
\mathbf F(t)
=
q\left(
\mathbf E(\mathbf r(t),t)
+\mathbf v(t)\times\mathbf B(\mathbf r(t),t)
\right).
\]

Dịch:

> Lực lên một điện tích điểm \(q\) tại vị trí \(\mathbf r(t)\), chuyển động với vận tốc \(\mathbf v(t)\), là tổng của lực điện và lực từ.

- \(\mathbf E\) và \(\mathbf B\) được lấy **tại đúng vị trí và thời điểm của điện tích**.
- \(q\mathbf E\): lực điện. Cùng chiều \(\mathbf E\) nếu \(q>0\), ngược chiều nếu \(q<0\).
- \(q\,\mathbf v\times\mathbf B\): lực từ. Nó vuông góc với cả \(\mathbf v\) và \(\mathbf B\).
- Lực từ không sinh công: \(\mathbf v\cdot(\mathbf v\times\mathbf B)=0\). Nó làm đổi hướng chuyển động, không làm tăng/giảm tốc độ theo nghĩa công cơ học.
- Nếu \(q\) âm, toàn bộ biểu thức trong ngoặc bị nhân bởi số âm, nên chiều lực đảo.

Phương trình (5) là phương trình **lực**, không phải phương trình trường. Bốn phương trình đầu nói trường \(\mathbf E,\mathbf B\) được tạo và biến đổi thế nào; (5) nói trường tác động lên điện tích thế nào.

---

## 8. Bảng “ngóc ngách” về dấu và hướng

1. **Mặt kín \(\Sigma\)**: pháp tuyến luôn hướng ra ngoài. Đổi hướng pháp tuyến sẽ đổi dấu thông lượng, nhưng quy ước là ra ngoài.
2. **Đường kín \(C\)**: phải chọn chiều. Mặt \(S_C\) có pháp tuyến \(\mathbf n\) theo quy tắc bàn tay phải với chiều \(C\).
3. **Faraday**: dấu trừ là Lenz, không phải lỗi. Nếu \(\Phi_B\) tăng theo \(\mathbf n\), điện trường cảm ứng “chống lại” chiều tăng đó.
4. **Ampère–Maxwell**: dòng dương là dòng theo chiều \(\mathbf n\). Nếu đổi chiều \(C\), cả hai vế đổi dấu.
5. **\(S_C\) không duy nhất**: chọn mặt nào cũng được, miễn biên là \(C\). Với Faraday, từ thông qua các mặt khác nhau cùng biên là như nhau vì \(\nabla\cdot\mathbf B=0\). Với Ampère–Maxwell, tổ hợp dòng dẫn + dòng dịch giữ nguyên nhờ bảo toàn điện tích.
6. **Bản này \(\Sigma,C\) cố định**: nên \(d\Phi/dt\) chỉ là đạo hàm theo thời gian của trường qua mặt cố định. Nếu vòng dây hoặc mặt chuyển động, Faraday có thêm số hạng “chuyển động”; bản này không có.

---

## 9. Nhìn bằng dạng vi phân để nối kiến thức

Nếu trường đủ trơn, bốn phương trình tích phân tương đương:

\[
\nabla\cdot\mathbf E=\frac{\rho}{\varepsilon_0},
\qquad
\nabla\cdot\mathbf B=0,
\]

\[
\nabla\times\mathbf E=-\frac{\partial\mathbf B}{\partial t},
\qquad
\nabla\times\mathbf B
=\mu_0\mathbf J+\mu_0\varepsilon_0\frac{\partial\mathbf E}{\partial t}.
\]

Đọc nhanh:

- \(\nabla\cdot\mathbf E=\rho/\varepsilon_0\): điện tích là nguồn của \(\mathbf E\).
- \(\nabla\cdot\mathbf B=0\): không có nguồn từ.
- \(\nabla\times\mathbf E=-\partial\mathbf B/\partial t\): \(\mathbf B\) biến thiên tạo \(\mathbf E\) xoáy.
- \(\nabla\times\mathbf B=\mu_0\mathbf J+\mu_0\varepsilon_0\partial\mathbf E/\partial t\): dòng điện và \(\mathbf E\) biến thiên tạo \(\mathbf B\) xoáy.

---

## 10. Tóm tắt bằng 5 câu

1. **Gauss điện**: điện tích trong mặt kín tạo thông lượng \(\mathbf E\) ròng ra ngoài.
2. **Gauss từ**: không có đơn cực từ, nên thông lượng \(\mathbf B\) ròng qua mặt kín luôn 0.
3. **Faraday**: từ thông biến thiên tạo điện trường xoáy; dấu trừ là chống lại biến thiên.
4. **Ampère–Maxwell**: dòng điện dẫn và điện trường biến thiên tạo từ trường xoáy.
5. **Lorentz**: điện tích chịu lực \(q\mathbf E+q\mathbf v\times\mathbf B\).

Nếu bạn muốn, bước tiếp theo mình có thể giảng riêng từng phương trình bằng hình ảnh vật lý và ví dụ cụ thể: tụ điện, vòng dây, nam châm, dây dẫn.

https://chat.deepseek.com/share/eonk44nq2f8376i5vo
























