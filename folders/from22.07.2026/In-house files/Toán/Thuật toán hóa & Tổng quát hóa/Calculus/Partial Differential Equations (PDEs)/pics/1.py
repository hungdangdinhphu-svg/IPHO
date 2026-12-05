
import matplotlib.animation as animation
import matplotlib.pyplot as plt
import numpy as np

# Thiết lập figure với 2 khung hình: Mặt phẳng phức (trái) & Sóng chiếu (phải)
fig, (ax_complex, ax_wave) = plt.subplots(1, 2, figsize=(12, 5.5))
plt.subplots_adjust(wspace=0.28)

# --- 1. Cấu hình Mặt phẳng phức ---
theta_full = np.linspace(0, 2 * np.pi, 300)
ax_complex.plot(
    np.cos(theta_full),
    np.sin(theta_full),
    color="gray",
    linestyle="--",
    alpha=0.5,
)
ax_complex.axhline(0, color="black", linewidth=0.8, alpha=0.4)
ax_complex.axvline(0, color="black", linewidth=0.8, alpha=0.4)
ax_complex.set_xlim(-1.6, 1.6)
ax_complex.set_ylim(-1.6, 1.6)
ax_complex.set_aspect("equal")
ax_complex.set_title(
    r"Mặt phẳng phức: $z(\theta) = e^{i\theta}$", fontsize=12, fontweight="bold"
)
ax_complex.set_xlabel("Trục thực Re (cos θ)")
ax_complex.set_ylabel("Trục ảo Im (sin θ)")
ax_complex.grid(True, linestyle=":", alpha=0.5)

# Các đối tượng động trên mặt phẳng phức
(point,) = ax_complex.plot([], [], "bo", markersize=8, zorder=5)
(trail,) = ax_complex.plot([], [], "b-", linewidth=2, alpha=0.6)
(proj_cos,) = ax_complex.plot([], [], "g--", linewidth=1.2)
(proj_sin,) = ax_complex.plot([], [], "m--", linewidth=1.2)

# Vector vị trí z(theta) (xanh) và Vector vận tốc i*z(theta) (đỏ)
quiver_pos = ax_complex.quiver(
    0,
    0,
    1,
    0,
    angles="xy",
    scale_units="xy",
    scale=1,
    color="royalblue",
    width=0.012,
    label=r"Vị trí $z = e^{i\theta}$",
)
quiver_vel = ax_complex.quiver(
    1,
    0,
    0,
    1,
    angles="xy",
    scale_units="xy",
    scale=1,
    color="crimson",
    width=0.012,
    label=r"Vận tốc $\frac{dz}{d\theta} = i \cdot z$ (vuông góc 90°)",
)
angle_text = ax_complex.text(-1.5, 1.38, "", fontsize=10, fontweight="bold")
ax_complex.legend(loc="lower left", fontsize=8.5)

# --- 2. Cấu hình Đồ thị sóng cos & sin ---
ax_wave.axhline(0, color="black", linewidth=0.8, alpha=0.4)
ax_wave.set_xlim(0, 2 * np.pi)
ax_wave.set_ylim(-1.6, 1.6)
ax_wave.set_title(
    r"Bóng chiếu theo góc $\theta$", fontsize=12, fontweight="bold"
)
ax_wave.set_xlabel(r"Góc $\theta$ (radian)")
ax_wave.set_xticks([0, np.pi / 2, np.pi, 3 * np.pi / 2, 2 * np.pi])
ax_wave.set_xticklabels(["0", "π/2", "π", "3π/2", "2π"])
ax_wave.grid(True, linestyle=":", alpha=0.5)

(line_cos,) = ax_wave.plot(
    [], [], color="green", linewidth=2, label=r"$\cos\theta = \mathrm{Re}(e^{i\theta})$"
)
(line_sin,) = ax_wave.plot(
    [], [], color="magenta", linewidth=2, label=r"$\sin\theta = \mathrm{Im}(e^{i\theta})$"
)
(dot_cos,) = ax_wave.plot([], [], "go", markersize=7)
(dot_sin,) = ax_wave.plot([], [], "mo", markersize=7)
ax_wave.legend(loc="upper right", fontsize=9)

# Dữ liệu lưu vết
thetas_hist, cos_hist, sin_hist = [], [], []


def init():
    thetas_hist.clear()
    cos_hist.clear()
    sin_hist.clear()
    return (
        point,
        trail,
        proj_cos,
        proj_sin,
        quiver_pos,
        quiver_vel,
        line_cos,
        line_sin,
        dot_cos,
        dot_sin,
        angle_text,
    )


def update(frame):
    theta = frame
    if theta == 0:
        thetas_hist.clear()
        cos_hist.clear()
        sin_hist.clear()

    z = np.exp(1j * theta)
    dz = 1j * z  # Đạo hàm = nhân thêm i (xoay 90 độ)

    x, y = z.real, z.imag
    vx, vy = dz.real, dz.imag

    thetas_hist.append(theta)
    cos_hist.append(x)
    sin_hist.append(y)

    # Cập nhật mặt phẳng phức
    point.set_data([x], [y])
    trail.set_data(cos_hist, sin_hist)
    proj_cos.set_data([x, x], [0, y])
    proj_sin.set_data([0, x], [y, y])

    quiver_pos.set_UVC(x, y)
    quiver_vel.set_offsets([x, y])
    quiver_vel.set_UVC(vx * 0.65, vy * 0.65)  # Thu ngắn mũi tên vận tốc chút cho gọn khung
    angle_text.set_text(
        f"θ = {theta:.2f} rad ({np.degrees(theta):.0f}°)\ne^(iθ) = {x:.2f} + {y:.2f}i"
    )

    # Cập nhật đồ thị sóng
    line_cos.set_data(thetas_hist, cos_hist)
    line_sin.set_data(thetas_hist, sin_hist)
    dot_cos.set_data([theta], [x])
    dot_sin.set_data([theta], [y])

    return (
        point,
        trail,
        proj_cos,
        proj_sin,
        quiver_pos,
        quiver_vel,
        line_cos,
        line_sin,
        dot_cos,
        dot_sin,
        angle_text,
    )


frames = np.linspace(0, 2 * np.pi, 180)
ani = animation.FuncAnimation(
    fig, update, frames=frames, init_func=init, interval=30, blit=True
)
plt.show()

