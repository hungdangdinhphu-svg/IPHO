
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
