https://chat.deepseek.com/share/kx27ti5z3fm6xo0e9q

Dưới đây là bản tra cứu – giảng giải cho **toàn bộ thuật ngữ chuyên môn xuất hiện trong file** của bạn. Tôi hiểu “toàn bộ thuật ngữ” là các thuật ngữ toán học/PDE/giải tích số có mặt trong văn bản; các từ thông thường như “bản đồ”, “bẫy”, “lộ trình” không phải thuật ngữ PDE nên không đưa vào danh mục chính. Các tên sách/tác giả ở phần lộ trình đọc cũng không phải thuật ngữ PDE.

---

# I. DANH MỤC THUẬT NGỮ THEO NHÓM

## 1. Nền tảng PDE – ODE
PDE, ODE, biến độc lập, hàm nhiều biến, trường, quỹ đạo, cấu hình vô hạn chiều, siêu mặt nghiệm, đạo hàm riêng, đạo hàm toàn phần, đạo hàm có hướng, đa chỉ số, cấp PDE, nghiệm cổ điển, điều kiện đầu, điều kiện biên, bài toán Cauchy, bài toán biên, Picard–Lindelöf, Lipschitz, tồn tại–duy nhất địa phương, bài toán đặt đúng/đặt sai (well-posed/ill-posed), ổn định, phụ thuộc liên tục vào dữ liệu.

## 2. Ký hiệu và toán tử
$u_t,u_x,u_{xx},u_{xy}$, $\nabla u$, $\Delta u$, $\partial u/\partial n$, $D^\alpha$, vector pháp tuyến $n$, $\Omega$, $\partial\Omega$, $Q_T$, $\Gamma_T$, $C^k$, $C_c^\infty$, $L^p$, $W^{k,p}$, $H^k$, $H_0^1$.

## 3. Phân loại PDE
Tuyến tính thuần nhất, tuyến tính không thuần nhất, semilinear, quasilinear, fully nonlinear, số hạng nguồn, thuần nhất/không thuần nhất, elliptic, parabolic, hyperbolic, phân loại conic $B^2-AC$, Tricomi, đường đặc trưng, họ đặc trưng, miền phụ thuộc, miền ảnh hưởng, nón ánh sáng, vận tốc hữu hạn/vô hạn, thuận nghịch/không thuận nghịch thời gian, luật bảo toàn, thông lượng.

## 4. Điều kiện biên
Dirichlet, Neumann, Robin, hỗn hợp, thông lượng, đạo hàm pháp tuyến, làm nguội Newton, Stefan–Boltzmann, biên cách nhiệt, biên parabolic.

## 5. Phương pháp và định lý
Phương pháp đặc trưng, hệ Charpit, Hamilton–Jacobi, Hamiltonian, phương trình chính tắc, hàm tác dụng, quỹ đạo cổ điển, công thức d’Alembert, phương pháp năng lượng, bất đẳng thức Grönwall, nguyên lý cực đại yếu/mạnh, bổ đề Hopf, tính chất giá trị trung bình, bất đẳng thức Harnack, định lý Liouville, hàm Green, nghiệm cơ bản, phương pháp ảnh, nhân Poisson/công thức Poisson, nguyên lý Dirichlet, phiếm hàm năng lượng, phương pháp biến phân, phân ly biến số, bài toán trị riêng, hàm riêng/trị riêng, tính trực giao, chuỗi Fourier sine/cosine, Sturm–Liouville, phương trình Bessel/hàm Bessel, phương trình Legendre, biến đổi Fourier, biến đổi Fourier ngược, tích chập, Plancherel, nguyên lý bất định, phân bố/hàm suy rộng, hàm thử, giá compact, khả tích địa phương, Dirac delta, đạo hàm phân bố, đạo hàm yếu, nhúng Sobolev, Rellich–Kondrachov, nhúng compact, toán tử vết, bất đẳng thức Poincaré, dạng yếu, Lax–Milgram, dạng song tuyến tính bị chặn/cưỡng bức, Galerkin, FEM, chính quy elliptic, chính quy nội tại, thương sai phân, bootstrap, ước lượng Schauder, không gian Hölder, chính quy biên, kỳ dị góc, $C_0$-nửa nhóm, Hille–Yosida, công thức Duhamel, điểm bất động Banach, nghiệm nhớt, vanishing viscosity, nghiệm entropy, Rankine–Hugoniot, điều kiện entropy Lax, định lý Kružkov, bài toán Riemann, quạt giãn nở, sốc, điều kiện CFL, sai phân hữu hạn, phương pháp phổ, Chebyshev.

## 6. Phương trình/ví dụ điển hình
Vận chuyển/advection, nhiệt, sóng, Laplace, Poisson, Schrödinger, Burgers, phản ứng–khuếch tán, eikonal, Monge–Ampère, song điều hòa, Navier–Stokes, NLS, KdV, Einstein, Yang–Mills, Ricci flow.

---

# II. GIẢI THÍCH CHI TIẾT CHO SINH VIÊN ĐẠI HỌC

## 1. PDE, ODE và bức tranh lớn

**ODE – phương trình vi phân thường.** Là phương trình liên hệ hàm một biến $y=y(t)$ với các đạo hàm của nó theo $t$. Nghiệm là một **đường cong** trong không gian trạng thái. Ví dụ $y'=ay$ mô tả một hạt/đại lượng tiến hóa theo thời gian. Trực giác: “một quỹ đạo”.

**PDE – phương trình vi phân riêng.** Là phương trình liên hệ hàm nhiều biến $u=u(x,t)$ hoặc $u=u(x_1,\dots,x_n)$ với các đạo hàm riêng của nó. Nghiệm là một **trường**: tại mỗi thời điểm $t$, cả một hàm $u(\cdot,t)$ trên miền không gian $\Omega$ là một “cấu hình”. Trực giác: không phải một hạt, mà cả một mặt/trường biến dạng.

**Biến độc lập.** Các biến mà ta tự do thay đổi, thường là $x$ (không gian) và $t$ (thời gian). Trong PDE, phải nói rõ đạo hàm theo biến nào, giữ biến nào cố định.

**Hàm nhiều biến.** Hàm nhận nhiều đầu vào, ví dụ $u(x,t)$ là nhiệt độ tại vị trí $x$, thời điểm $t$.

**Trường.** Cách nói vật lý: mỗi điểm trong không gian được gán một giá trị. Nhiệt độ, áp suất, điện thế là trường vô hướng; vận tốc là trường vector.

**Quỹ đạo.** Nghiệm ODE như đường đi của một điểm theo thời gian.

**Cấu hình vô hạn chiều.** Tại mỗi $t$, hàm $u(\cdot,t)$ cần vô hạn giá trị (một giá trị tại mỗi $x$) để mô tả. Vì vậy PDE là bài toán trong không gian vô hạn chiều, khó hơn ODE.

**Siêu mặt nghiệm.** Đồ thị $(x,t,u(x,t))$ của nghiệm PDE là một mặt/siêu mặt trong không gian nhiều chiều.

**Đạo hàm riêng.** $\partial u/\partial x$ là đạo hàm theo $x$ khi giữ $t$ và các biến không gian khác cố định. Ký hiệu gọn $u_x$. Đạo hàm riêng tại một điểm chỉ phụ thuộc vào giá trị của $u$ tại điểm đó và các điểm lân cận vô cùng gần — đây là **tương tác cục bộ**.

**Đạo hàm toàn phần.** $du/dt$ là đạo hàm của $u$ dọc theo một đường cong/ quỹ đạo, có tính cả sự thay đổi của các biến. Ví dụ nếu $u=u(x(t),t)$ thì $du/dt=u_x x'(t)+u_t$. Không nhầm với đạo hàm riêng.

**Đạo hàm có hướng.** Đạo hàm theo một vector $v$: $D_vu=\nabla u\cdot v$. Đạo hàm pháp tuyến $\partial u/\partial n=\nabla u\cdot n$ là trường hợp đặc biệt.

**Đa chỉ số.** Vector $\alpha=(\alpha_1,\dots,\alpha_n)$ gồm các số nguyên không âm. Dùng để viết gọn đạo hàm cấp cao:
$$D^\alpha u=\frac{\partial^{|\alpha|}u}{\partial x_1^{\alpha_1}\cdots\partial x_n^{\alpha_n}},\quad |\alpha|=\alpha_1+\cdots+\alpha_n.$$
Ví dụ $n=2,\alpha=(1,2)$ thì $D^\alpha u=u_{x_1x_2x_2}$.

**Cấp PDE.** Bậc cao nhất của đạo hàm xuất hiện. Ví dụ $u_t+c u_x=0$ cấp 1; $u_t=u_{xx}$ cấp 2; $u_{tt}=c^2u_{xx}$ cấp 2; $\Delta^2u=0$ cấp 4. Cấp quyết định số điều kiện đầu/biên cần đặt.

**Nghiệm cổ điển.** Hàm đủ trơn (có các đạo hàm cần thiết liên tục) và thỏa phương trình tại từng điểm. Nhiều PDE thực tế không có nghiệm cổ điển toàn cục, phải dùng nghiệm yếu.

**Điều kiện đầu.** Dữ liệu tại $t=0$: $u(x,0)=g(x)$, có thể thêm $u_t(x,0)=h(x)$ cho PDE cấp 2 theo thời gian.

**Điều kiện biên.** Dữ liệu trên biên $\partial\Omega$ của miền không gian, cho mọi $t>0$.

**Bài toán Cauchy.** Bài toán chỉ có điều kiện đầu (thường trên toàn không gian), không có biên. Phù hợp với hyperbolic/parabolic, không phù hợp với elliptic.

**Bài toán biên.** Bài toán đặt điều kiện trên biên, thường cho elliptic.

**Picard–Lindelöf.** Định lý ODE: $y'=f(t,y)$ với $f$ Lipschitz thì có nghiệm duy nhất địa phương. Với PDE không có định lý tổng quát tương tự.

**Lipschitz.** Điều kiện $|f(t,y_1)-f(t,y_2)|\le L|y_1-y_2|$; đảm bảo không có hai nghiệm ODE tách ra quá nhanh.

**Tồn tại–duy nhất địa phương.** Chỉ đảm bảo nghiệm trong một khoảng thời gian nhỏ.

**Bài toán đặt đúng (well-posed) theo Hadamard.** Ba điều kiện: (1) tồn tại nghiệm; (2) duy nhất nghiệm; (3) nghiệm phụ thuộc liên tục vào dữ liệu. Điều kiện (3) cực quan trọng vì dữ liệu thực luôn có sai số.

**Bài toán đặt sai (ill-posed).** Vi phạm ít nhất một điều kiện. Ví dụ kinh điển: bài toán Cauchy cho phương trình Laplace. Dữ liệu $(0,\frac1n\sin nx)$ tiến về 0 nhưng nghiệm $u_n=\frac1{n^2}\sin(nx)\sinh(ny)$ bùng nổ khi $n\to\infty$ với $y>0$. Vậy tồn tại–duy nhất nhưng không ổn định.

**Ổn định.** Nhiễu nhỏ ở dữ liệu → nhiễu nhỏ ở nghiệm, theo một chuẩn phù hợp.

**Phụ thuộc liên tục vào dữ liệu.** Cùng nghĩa với ổn định.

---

## 2. Ký hiệu và toán tử — giải thích từng cái

**$u_t$.** $\partial u/\partial t$: đạo hàm theo thời gian, giữ $x$ cố định.

**$u_x$.** $\partial u/\partial x$: đạo hàm theo không gian, giữ $t$ cố định.

**$u_{xx}$.** $\partial^2u/\partial x^2$: đạo hàm cấp 2 theo $x$.

**$u_{xy}$.** $\partial^2u/\partial x\partial y$. Nếu $u$ đủ trơn, $u_{xy}=u_{yx}$ (định lý Schwarz).

**$\nabla u$.** Gradient: vector các đạo hàm riêng theo không gian:
$$\nabla u=(u_{x_1},\dots,u_{x_n}).$$
Chỉ theo không gian, không bao giờ theo $t$.

**$\Delta u$.** Laplacian:
$$\Delta u=\sum_{i=1}^n u_{x_ix_i}.$$
Là tổng đạo hàm cấp 2 theo không gian. Trong 1D, $\Delta u=u_{xx}$. Không phải $u_{tt}$.

**$\partial u/\partial n$.** Đạo hàm theo pháp tuyến ngoài:
$$\frac{\partial u}{\partial n}=\nabla u\cdot n,$$
với $n=n(x)$ là vector pháp tuyến đơn vị tại điểm biên. Đây là đạo hàm có hướng, không phải đạo hàm riêng theo một biến tên là $n$.

**$D^\alpha$.** Toán tử đạo hàm theo đa chỉ số.

**$n$.** Trong $\partial u/\partial n$, $n$ là vector pháp tuyến; trong $n$ chiều, $n$ là số chiều. Phải đọc ngữ cảnh.

**$\Omega$.** Miền không gian, thường mở, bị chặn.

**$\partial\Omega$.** Biên của $\Omega$.

**$Q_T$.** Trụ không-thời gian $\Omega\times(0,T]$.

**$\Gamma_T$.** Biên parabolic: đáy $\Omega\times\{0\}$ cộng mặt bên $\partial\Omega\times[0,T]$. Không gồm “nắp” $t=T$, vì với phương trình nhiệt, cực đại không thể xuất hiện mới ở $t=T$ nếu không xuất hiện từ trước.

**$C^k$.** Hàm có $k$ đạo hàm liên tục.

**$C_c^\infty$.** Hàm trơn vô hạn lần, có giá compact (bằng 0 ngoài một tập compact). Dùng làm hàm thử.

**$L^p$.** Không gian các hàm có $\int|u|^p<\infty$ (hoặc ess sup với $p=\infty$).

**$W^{k,p}$.** Không gian Sobolev: hàm trong $L^p$ có mọi đạo hàm yếu đến cấp $k$ cũng trong $L^p$.

**$H^k$.** $H^k=W^{k,2}$, là không gian Hilbert.

**$H_0^1$.** Bao đóng của $C_c^\infty$ trong $H^1$; không gian tự nhiên cho bài toán Dirichlet thuần nhất.

---

## 3. Phân loại PDE

**Tuyến tính thuần nhất.** $Lu=0$ với $L$ tuyến tính. Ví dụ $u_t-\Delta u=0$. Có nguyên lý chồng chất: nghiệm cộng nghiệm vẫn là nghiệm.

**Tuyến tính không thuần nhất.** $Lu=f$ với $f$ là nguồn độc lập với $u$. Nghiệm tổng quát = nghiệm riêng + nghiệm thuần nhất.

**Semilinear.** Đạo hàm cấp cao nhất tuyến tính, phi tuyến chỉ ở $u$ và đạo hàm cấp thấp. Ví dụ $u_t-\Delta u=u^3$.

**Quasilinear.** Hệ số của đạo hàm cấp cao nhất phụ thuộc $u$ và đạo hàm cấp thấp hơn, nhưng đạo hàm cấp cao nhất vẫn xuất hiện bậc 1. Ví dụ Burgers $u_t+u u_x=0$.

**Fully nonlinear.** Đạo hàm cấp cao nhất xuất hiện phi tuyến. Ví dụ Monge–Ampère $\det(D^2u)=f$, eikonal $|\nabla u|=1$.

**Số hạng nguồn.** $f(x,t)$ trong $Lu=f$; sinh thêm “vật chất/nhiệt/động lượng”.

**Thuần nhất/không thuần nhất.** Thuần nhất: không có nguồn độc lập với $u$. Không thuần nhất: có nguồn. Số 0 trong $Lu=0$ là hằng số hợp lệ, nghĩa là “không nguồn”.

**Elliptic.** $B^2-AC<0$. Nguyên mẫu $\Delta u=0$. Mô tả trạng thái cân bằng; bài toán biên; không có họ đặc trưng thực; nghiệm rất trơn.

**Parabolic.** $B^2-AC=0$. Nguyên mẫu $u_t=u_{xx}$. Mô tả khuếch tán; cần điều kiện đầu + biên; không thuận nghịch thời gian; làm trơn tức thời.

**Hyperbolic.** $B^2-AC>0$. Nguyên mẫu $u_{tt}=c^2u_{xx}$. Mô tả sóng; có hai họ đặc trưng thực; thông tin lan truyền vận tốc hữu hạn; cần điều kiện Cauchy.

**Phân loại conic $B^2-AC$.** Với $Au_{\xi\xi}+2Bu_{\xi\eta}+Cu_{\eta\eta}+\cdots=0$, dấu của $B^2-AC$ tương ứng ellipse/parabola/hyperbola, do đó có tên elliptic/parabolic/hyperbolic.

**Tricomi.** $y u_{xx}+u_{yy}=0$: elliptic khi $y>0$, hyperbolic khi $y<0$, parabolic trên $y=0$. Ví dụ loại thay đổi theo điểm.

**Đường đặc trưng.** Đường cong dọc đó PDE cấp 1 trở thành ODE. Với $a u_x+b u_y=c$, đường đặc trưng giải $dx/ds=a,dy/ds=b$.

**Họ đặc trưng.** Tập các đường đặc trưng. Hyperbolic có hai họ thực; elliptic không có thực; parabolic có một họ suy biến.

**Miền phụ thuộc.** Tập dữ liệu ban đầu ảnh hưởng đến $u(x_0,t_0)$. Với sóng 1D: đoạn $[x_0-ct_0,x_0+ct_0]$.

**Miền ảnh hưởng.** Tập điểm bị ảnh hưởng bởi dữ liệu tại $x_1$: các $(x,t)$ với $|x-x_1|\le ct$.

**Nón ánh sáng.** Biên của miền ảnh hưởng/phụ thuộc, $|x-x_1|=ct$. Trong tương đối hẹp, $c$ là tốc độ ánh sáng.

**Vận tốc hữu hạn/vô hạn.** Sóng hyperbolic: hữu hạn $c$. Nhiệt parabolic: nhiệt lan truyền tức thời đến mọi điểm với $t>0$ (vận tốc vô hạn theo mô hình).

**Thuận nghịch/không thuận nghịch thời gian.** Sóng: đối xứng $t\to -t$. Nhiệt: không; bài toán ngược nhiệt là ill-posed.

**Luật bảo toàn.** $u_t+\partial_xF(u)=0$. Dạng tích phân nói rằng tổng $u$ trong đoạn chỉ thay đổi do thông lượng qua hai đầu.

**Thông lượng.** $F(u)$: lượng $u$ chảy qua một điểm/đơn vị thời gian.

---

## 4. Điều kiện biên

**Dirichlet.** $u=h$ trên $\partial\Omega$: áp đặt giá trị. Ví dụ giữ nhiệt độ đầu dây cố định.

**Neumann.** $\partial u/\partial n=h$ trên $\partial\Omega$: áp đặt thông lượng. $h=0$ là biên cách nhiệt/không thấm.

**Robin.** $\alpha u+\beta\partial u/\partial n=h$: trao đổi với môi trường ngoài theo quy luật tỉ lệ.

**Hỗn hợp.** Điều kiện khác nhau trên các phần khác nhau của biên.

**Thông lượng.** Lượng “vật chất/nhiệt” qua biên hoặc qua một mặt.

**Đạo hàm pháp tuyến.** $\nabla u\cdot n$. Luôn nhớ $n$ thay đổi theo điểm biên.

**Làm nguội Newton.** Dòng nhiệt qua biên tỉ lệ với hiệu nhiệt độ: $-k\partial u/\partial n=\gamma(u-u_{\text{ngoài}})$, viết lại thành Robin.

**Stefan–Boltzmann.** Bức xạ nhiệt phi tuyến: $\partial u/\partial n=\sigma(u^4-u_{\text{ngoài}}^4)$, là Robin phi tuyến.

**Biên cách nhiệt.** Neumann thuần nhất $\partial u/\partial n=0$.

**Biên parabolic.** $\Gamma_T$ như trên; là “biên thật sự” cho nguyên lý cực đại của phương trình nhiệt.

---

## 5. Phương pháp đặc trưng và PDE cấp 1

**Phương pháp đặc trưng.** Biến PDE cấp 1 thành ODE dọc đường cong. Ý tưởng: đạo hàm toàn phần dọc đường $(x(s),y(s))$ là $du/ds=u_x x'(s)+u_y y'(s)$. Chọn $x'=a,y'=b$ để vế trái PDE thành $du/ds$.

**Vận chuyển/advection.** $u_t+c u_x=0$: hình dạng ban đầu tịnh tiến với vận tốc $c$, không biến dạng. Nghiệm $u=g(x-ct)$.

**Hệ đặc trưng.** Hệ ODE cho $x(s),y(s),u(s)$.

**Hệ Charpit.** Hệ đặc trưng cho PDE cấp 1 fully nonlinear $F(x,y,u,p,q)=0$ với $p=u_x,q=u_y$:
$$x'=F_p,\ y'=F_q,\ u'=pF_p+qF_q,\ p'=-F_x-pF_u,\ q'=-F_y-qF_u.$$

**Hamilton–Jacobi.** $u_t+H(x,\nabla u)=0$. Nghiệm $u$ là hàm tác dụng trong cơ học; đường đặc trưng là quỹ đạo cổ điển.

**Hamiltonian.** Hàm $H$ xác định năng lượng/động lực; phương trình chính tắc $x'=H_p,p'=-H_x$.

**Phương trình chính tắc.** Hệ Hamilton cho $(x,p)$.

**Hàm tác dụng.** Trong cơ học, $u$ thường là action; gradient của nó là động lượng.

**Quỹ đạo cổ điển.** Đường đặc trưng của Hamilton–Jacobi.

**Burgers.** $u_t+u u_x=0$. Tốc độ đặc trưng phụ thuộc nghiệm, nên đặc trưng có thể cắt nhau → sốc.

**Sốc.** Điểm mà nghiệm cổ điển không còn tồn tại vì hai giá trị khác nhau “đụng nhau”. Với Burgers, nếu $g'<0$, sốc hình thành tại $t^*=-1/\min g'$.

**Nghiệm ẩn.** Burgers có nghiệm $u=g(x-u t)$ — phương trình ẩn cho $u$.

**Rankine–Hugoniot.** Điều kiện tốc độ sốc:
$$s'=\frac{F(u_R)-F(u_L)}{u_R-u_L}.$$

**Nghiệm yếu.** Hàm thỏa PDE theo nghĩa tích phân với mọi hàm thử, không cần đạo hàm cổ điển.

**Nghiệm entropy.** Tiêu chuẩn chọn nghiệm yếu vật lý duy nhất cho luật bảo toàn; loại sốc không vật lý.

**Điều kiện entropy Lax.** Tốc độ đặc trưng bên trái > tốc độ sốc > tốc độ đặc trưng bên phải.

**Định lý Kružkov.** Tồn tại duy nhất nghiệm entropy cho luật bảo toàn vô hướng.

**Bài toán Riemann.** Điều kiện đầu là hai hằng số khác nhau hai bên một điểm; dùng để hiểu sốc và quạt giãn nở.

**Quạt giãn nở.** Vùng nghiệm trơn nối hai trạng thái, thay vì sốc.

---

## 6. Phương trình sóng

**Phương trình sóng.** $u_{tt}=c^2u_{xx}$ (1D). Mô tả dây rung, âm thanh, ánh sáng (trong mô hình tuyến tính).

**Công thức d’Alembert.** Với $u(x,0)=g,u_t(x,0)=h$:
$$u(x,t)=\frac{g(x-ct)+g(x+ct)}2+\frac1{2c}\int_{x-ct}^{x+ct}h(s)ds.$$
Nghiệm là tổng sóng phải $F(x-ct)$ và sóng trái $G(x+ct)$.

**Sóng phải/sóng trái.** Hai thành phần truyền với vận tốc $+c$ và $-c$.

**Phương pháp năng lượng.** Định nghĩa
$$E(t)=\frac12\int(u_t^2+c^2u_x^2)dx,$$
chứng minh $E'(t)=0$, từ đó suy ra duy nhất nghiệm. Đây là kỹ thuật mẫu cho nhiều PDE.

**Bất đẳng thức Grönwall.** Công cụ chặn nghiệm theo thời gian khi có bất đẳng thức vi phân; thường dùng trong ước lượng năng lượng.

**Kirchhoff.** Công thức nghiệm sóng 3D; nghiệm chỉ phụ thuộc dữ liệu trên mặt cầu bán kính $ct$.

**Poisson (sóng).** Công thức nghiệm sóng 2D; phụ thuộc dữ liệu trên cả đĩa bán kính $ct$, có “đuôi” wake.

**Nguyên lý Huygens.** Trong 3D, sóng truyền sắc nét, không để lại đuôi; trong 2D, có đuôi. Đây là khác biệt kỳ diệu giữa không gian chẵn/lẻ chiều.

---

## 7. Phương trình nhiệt

**Phương trình nhiệt.** $u_t=\Delta u$ (hoặc $u_t=\alpha\Delta u$). Mô tả khuếch tán.

**Nhân nhiệt (heat kernel).**
$$\Phi(x,t)=\frac1{(4\pi t)^{n/2}}e^{-|x|^2/(4t)},\quad t>0.$$
Là mật độ Gauss; nghiệm với dữ liệu $g$ là tích chập $u=\Phi(\cdot,t)*g$.

**Gauss.** Hàm mũ của bình phương; xuất hiện tự nhiên vì phương trình nhiệt bất biến dưới scaling $x\to\lambda x,t\to\lambda^2t$.

**Tích chập.** $(f*g)(x)=\int f(x-y)g(y)dy$. Biến đổi Fourier biến tích chập thành tích.

**Dirac delta.** $\delta$ là phân bố, không phải hàm thường; $\langle\delta,\varphi\rangle=\varphi(0)$. Nhân nhiệt tiến về $\delta$ khi $t\to0^+$.

**Lan truyền tức thời.** Với $g\ge0$ có giá compact, $u(x,t)>0$ với mọi $x$ và mọi $t>0$ nhỏ. Mô hình nhiệt có vận tốc lan truyền vô hạn.

**Nguyên lý cực đại yếu.** Nếu $u_t-\Delta u\le0$ trong $Q_T$, thì $\max_{\overline{Q_T}}u=\max_{\Gamma_T}u$. Cực đại đạt trên biên parabolic.

**Nguyên lý cực đại mạnh.** Nếu $u$ đạt cực đại tại điểm trong $Q_T$, thì $u$ hằng. Chứng minh dùng bổ đề Hopf hoặc tính chất giá trị trung bình.

**Bổ đề Hopf.** Nếu $u$ đạt cực đại tại biên và không hằng, thì đạo hàm pháp tuyến tại điểm cực đại có dấu xác định. Dùng để chứng minh nguyên lý cực đại mạnh.

**Tính làm trơn tức thời.** Với $t>0$, nghiệm nhiệt trơn vô hạn bất kể dữ liệu ban đầu gồ ghề (miễn khả tích). Đây là lý do bài toán ngược nhiệt ill-posed.

**Feynman–Kac.** $u(x,t)=\mathbb E[g(x+B(t))]$ với $B(t)$ là chuyển động Brown. Nối PDE nhiệt với xác suất.

**Chuyển động Brown.** Quá trình ngẫu nhiên có mật độ Gauss với phương sai $2t$ mỗi chiều.

---

## 8. Laplace, Poisson, hàm điều hòa

**Phương trình Laplace.** $\Delta u=0$.

**Phương trình Poisson.** $-\Delta u=f$.

**Hàm điều hòa.** Hàm $C^2$ thỏa $\Delta u=0$. Ví dụ $x_1$, $\log|x|$ trong 2D, $|x|^{2-n}$ trong $n\ge3$ (ngoài gốc).

**Tính chất giá trị trung bình.** $u$ điều hòa khi và chỉ khi
$$u(x_0)=\frac1{|\partial B|}\int_{\partial B}u\,dS=\frac1{|B|}\int_Bu\,dy.$$
Nghĩa là giá trị tại tâm bằng trung bình trên mặt cầu/hình cầu.

**Bất đẳng thức Harnack.** Hai điểm trong miền compact, giá trị của hàm điều hòa không âm so sánh được bởi hằng số chỉ phụ thuộc miền. Hệ quả: không có “gai nhọn” bất thường.

**Định lý Liouville.** Hàm điều hòa bị chặn trên toàn $\mathbb R^n$ là hằng.

**Tính giải tích.** Hàm điều hòa tự động giải tích thực; có thể khai triển Taylor.

**Hàm Green.** $G(x,y)$ là nghiệm cơ bản của $-\Delta$ đã hiệu chỉnh để triệt tiêu trên biên. Nghiệm $-\Delta u=f,u|_{\partial\Omega}=0$ là $u(x)=\int_\Omega G(x,y)f(y)dy$.

**Nghiệm cơ bản.** Phân bố $\Phi$ thỏa $L\Phi=\delta$. Với $-\Delta$, $\Phi$ là $1/(n(n-2)\alpha(n)|x|^{n-2})$ trong $n\ge3$.

**Phương pháp ảnh.** Xây Green bằng cách phản chiếu điểm qua biên. Ví dụ nửa không gian: $G=\Phi(y-x)-\Phi(y-x^*)$ với $x^*$ là ảnh qua mặt phẳng biên.

**Nhân Poisson.** Với hình cầu $B(0,R)$:
$$K(x,y)=\frac{R^2-|x|^2}{n\alpha(n)R|x-y|^n}.$$
Nghiệm Dirichlet là $u(x)=\int_{\partial B}K(x,y)h(y)dS(y)$.

**Công thức Poisson.** Công thức nghiệm bài toán Dirichlet trên hình cầu bằng nhân Poisson.

**Nguyên lý Dirichlet.** Nghiệm $-\Delta u=0,u|_{\partial\Omega}=h$ là hàm cực tiểu phiếm hàm năng lượng
$$J[w]=\frac12\int_\Omega|\nabla w|^2dx$$
trong các $w$ có cùng dữ liệu biên.

**Phiếm hàm năng lượng.** Hàm nhận vào một hàm $w$ và trả về một số (năng lượng). Bài toán PDE tương đương bài toán tối ưu.

**Phương pháp biến phân.** Giải PDE bằng cách tìm cực tiểu/cực trị của phiếm hàm, thay vì giải trực tiếp.

---

## 9. Phân ly biến số và chuỗi Fourier

**Phân ly biến số.** Giả sử $u(x,t)=X(x)T(t)$, thay vào PDE, chia hai vế để được một vế chỉ $x$, một vế chỉ $t$, suy ra cả hai bằng hằng số $-\lambda$.

**Bài toán trị riêng.** $X''=-\lambda X$ với điều kiện biên. Chỉ có nghiệm khác 0 với các $\lambda$ rời rạc.

**Trị riêng/hàm riêng.** $\lambda$ là trị riêng; $X$ là hàm riêng. Ví dụ $X_k=\sin(k\pi x/L)$, $\lambda_k=(k\pi/L)^2$.

**Tính trực giao.** $\int_0^L\sin(k\pi x/L)\sin(j\pi x/L)dx=0$ nếu $k\ne j$, bằng $L/2$ nếu $k=j$. Nhờ đó tính hệ số Fourier bằng tích phân.

**Chuỗi Fourier sine/cosine.** Khai triển hàm trên $(0,L)$ theo $\sin(k\pi x/L)$ hoặc $\cos(k\pi x/L)$.

**Sturm–Liouville.** Lớp bài toán $-(pX')'+qX=\lambda wX$ với điều kiện biên phù hợp; có dãy trị riêng thực tăng đến vô cùng và hệ hàm riêng trực giao đầy đủ.

**Phương trình Bessel.** Xuất hiện khi phân ly trong tọa độ cực: $r^2R''+rR'-m^2R=0$. Nghiệm là hàm Bessel $J_m(kr)$.

**Hàm Bessel.** Các hàm đặc biệt giải phương trình Bessel; zero của chúng xác định trị riêng trên hình tròn.

**Phương trình Legendre.** Xuất hiện khi phân ly trong tọa độ cầu; nghiệm là đa thức/hàm Legendre.

---

## 10. Biến đổi Fourier

**Biến đổi Fourier.**
$$\hat g(\xi)=\int_{\mathbb R^n}g(x)e^{-i\xi\cdot x}dx.$$
Biến hàm theo $x$ thành hàm theo tần số $\xi$.

**Biến đổi Fourier ngược.**
$$g(x)=\frac1{(2\pi)^n}\int\hat g(\xi)e^{i\xi\cdot x}d\xi.$$

**Đạo hàm → nhân.** $\widehat{\partial_j g}(\xi)=i\xi_j\hat g(\xi)$. Nhờ đó PDE biến thành ODE/phương trình đại số theo $\xi$.

**Tích chập → tích.** $\widehat{g*h}=\hat g\cdot\hat h$.

**Plancherel.** $\|g\|_{L^2}=(2\pi)^{-n/2}\|\hat g\|_{L^2}$ (tùy quy ước). Bảo toàn năng lượng qua Fourier.

**Phương trình Schrödinger.** $i\psi_t=-\Delta\psi$. Fourier cho $\hat\psi_t=-i|\xi|^2\hat\psi$, nghiệm dao động $e^{-i|\xi|^2t}$; thuận nghịch thời gian.

**So sánh nhiệt–Schrödinger.** Nhiệt có $e^{-|\xi|^2t}$ tắt dần; Schrödinger có $e^{-i|\xi|^2t}$ dao động. Đây là lý do toán học của tính không thuận nghịch/ thuận nghịch.

**Nguyên lý bất định.** Hàm tập trung mạnh trong $x$ thì Fourier trải rộng trong $\xi$; công thức dạng $\int x^2|g|^2\cdot\int\xi^2|\hat g|^2\ge$ hằng số. Là nền của Heisenberg.

---

## 11. Phân bố, đạo hàm yếu

**Phân bố/hàm suy rộng.** Phiếm hàm tuyến tính liên tục trên $C_c^\infty$. Ký hiệu $\langle T,\varphi\rangle$. Mở rộng khái niệm hàm để đạo hàm mọi cấp và delta tồn tại.

**Hàm thử.** Hàm $\varphi\in C_c^\infty$ dùng để “thử” phân bố.

**Giá compact.** Hàm bằng 0 ngoài một tập compact; tập đóng bị chặn.

**Khả tích địa phương.** Hàm khả tích trên mọi tập compact.

**Dirac delta.** $\langle\delta,\varphi\rangle=\varphi(0)$. Không sinh từ hàm khả tích địa phương.

**Đạo hàm phân bố.** $\langle T',\varphi\rangle=-\langle T,\varphi'\rangle$. Mọi phân bố khả vi vô hạn.

**Đạo hàm yếu.** $f$ có đạo hàm yếu $g$ nếu $\int f\partial_j\varphi=-\int g\varphi$ với mọi $\varphi\in C_c^\infty$. Ví dụ $|x|$ có đạo hàm yếu $\operatorname{sign}x$.

**Bẫy nhân phân bố.** $\delta\cdot\delta$, $\delta\cdot H$ không định nghĩa; chỉ nhân phân bố với hàm trơn $C^\infty$.

---

## 12. Không gian Sobolev

**Không gian Sobolev $W^{k,p}$.** Hàm trong $L^p$ có mọi đạo hàm yếu đến cấp $k$ trong $L^p$. Chuẩn
$$\|u\|_{W^{k,p}}=\left(\sum_{|\alpha|\le k}\int|D^\alpha u|^p\right)^{1/p}.$$

**$H^k$.** $W^{k,2}$; là Hilbert.

**Nhúng Sobolev.** Nếu $k-n/p>m$ thì $W^{k,p}\hookrightarrow C^m$. Ví dụ $H^1$ trong 3D không đảm bảo liên tục; $H^2$ trong 3D thì liên tục Hölder.

**Rellich–Kondrachov.** Trên miền bị chặn, nhúng $W^{k,p}\hookrightarrow L^q$ với $q<$ số mũ tới hạn là compact: dãy bị chặn có dãy con hội tụ. Dùng trong phương pháp biến phân.

**Nhúng compact.** Toán tử nhúng biến tập bị chặn thành tập compact (mọi dãy có dãy con hội tụ).

**Toán tử vết.** Ánh xạ $T:W^{1,p}(\Omega)\to L^p(\partial\Omega)$ cho “giá trị trên biên” của hàm Sobolev. Vì hàm chỉ xác định hầu khắp nơi, vết là khái niệm thay thế.

**Bất đẳng thức Poincaré.** Trên $H_0^1$, $\int|\nabla u|^2\ge \gamma\int|u|^2$. Đảm bảo dạng song tuyến tính cưỡng bức.

**$H_0^1$.** Không gian cho bài toán Dirichlet thuần nhất; điều kiện biên được mã hóa trong không gian.

---

## 13. Dạng yếu, Lax–Milgram, Galerkin, FEM

**Dạng yếu.** Nhân PDE với hàm thử, tích phân từng phần, chuyển đạo hàm sang hàm thử. Ví dụ $-\Delta u=f,u|_{\partial\Omega}=0$ thành
$$\int_\Omega\nabla u\cdot\nabla\varphi=\int_\Omega f\varphi\quad\forall\varphi\in H_0^1.$$

**Lax–Milgram.** Nếu $B$ song tuyến tính, bị chặn và cưỡng bức trên Hilbert $H$, thì với mọi $f\in H^*$ tồn tại duy nhất $u\in H$: $B[u,\varphi]=\langle f,\varphi\rangle$. Là công cụ tồn tại–duy nhất nghiệm yếu elliptic.

**Bị chặn.** $|B[u,v]|\le C\|u\|\|v\|$.

**Cưỡng bức.** $B[u,u]\ge\gamma\|u\|^2$.

**Galerkin.** Chọn không gian hữu hạn chiều $H_m\subset H$, giải bài toán hữu hạn chiều, rồi cho $m\to\infty$ để suy ra nghiệm yếu.

**FEM – phương pháp phần tử hữu hạn.** Galerkin với $H_m$ là các đa thức từng mảnh trên lưới. Xử lý biên phức tạp tốt; nền tảng của tính toán kết cấu, nhiệt, chất lỏng.

---

## 14. Chính quy elliptic, bootstrap, Schauder

**Chính quy nội tại.** Nếu $u\in H^1$ giải yếu $-\Delta u=f$ với $f\in L^2$, thì thực ra $u\in H^2_{\text{loc}}$ và có ước lượng $\|u\|_{H^2(\Omega')}\le C(\|f\|_{L^2}+\|u\|_{L^2})$.

**Thương sai phân.** $D^h_k u=[u(x+he_k)-u(x)]/h$; dùng để chứng minh đạo hàm cấp cao hơn tồn tại bằng cách lấy giới hạn $h\to0$.

**Bootstrap.** Nếu biết $u\in H^1$, chính quy cho $u\in H^2$; nếu $f$ trơn hơn, lặp để $u\in H^3,H^4,\dots$, cuối cùng $u\in C^\infty$. Nghĩa là nghiệm yếu với dữ liệu trơn tự động là nghiệm cổ điển trơn.

**Ước lượng Schauder.** Ước lượng trong không gian Hölder $C^{k,\alpha}$, mạnh hơn $L^2$; dùng cho hệ số Hölder và biên trơn.

**Không gian Hölder.** Hàm liên tục với đạo hàm đến cấp $k$ và đạo hàm cấp $k$ Hölder liên tục.

**Chính quy biên.** Độ trơn của nghiệm sát biên phụ thuộc độ trơn của $\partial\Omega$ và dữ liệu biên.

**Kỳ dị góc.** Tại góc nhọn của miền (ví dụ hình vuông), nghiệm có thể có kỳ dị dù $f=0$; cần xử lý riêng.

---

## 15. Nửa nhóm, Hille–Yosida, Duhamel

**$C_0$-nửa nhóm.** Họ toán tử $S(t)$ thỏa $S(0)=I$, $S(t+s)=S(t)S(s)$, $S(t)g\to g$ khi $t\to0^+$. Mô tả nghiệm $u(t)=S(t)g$ của PDE tiến hóa tuyến tính.

**Hille–Yosida.** Định lý cho điều kiện để toán tử $A$ sinh $C_0$-nửa nhóm $e^{tA}$. Với $A=\Delta$, $S(t)$ là tích chập với nhân nhiệt.

**Công thức Duhamel.** Nghiệm phương trình không thuần nhất $u_t=Au+F(u)$:
$$u(t)=S(t)g+\int_0^tS(t-s)F(u(s))ds.$$
Dùng để đưa về phương trình tích phân và giải bằng điểm bất động.

**Điểm bất động Banach.** Nếu ánh xạ co trên không gian đầy đủ, có duy nhất điểm bất động. Dùng chứng minh tồn tại địa phương cho PDE phi tuyến.

---

## 16. Cauchy–Kovalevskaya và phi tuyến

**Cauchy–Kovalevskaya.** Nếu hệ số và dữ liệu giải tích thực, siêu mặt không đặc trưng, thì tồn tại nghiệm giải tích duy nhất địa phương. Nhưng không đảm bảo ổn định/well-posed.

**Bài học.** Cauchy–Kovalevskaya cho Laplace vẫn có nghiệm giải tích địa phương, nhưng bài toán Cauchy cho Laplace vẫn ill-posed. Phải khớp loại bài toán với loại PDE.

**Luật bảo toàn.** $u_t+\partial_xF(u)=0$; dạng tích phân thể hiện bảo toàn.

**Nghiệm yếu.** Như trên; không duy nhất cho luật bảo toàn.

**Nghiệm entropy.** Tiêu chuẩn chọn nghiệm vật lý duy nhất.

**Rankine–Hugoniot.** Điều kiện tốc độ sốc.

**Điều kiện entropy Lax.** Điều kiện chọn sốc.

**Định lý Kružkov.** Tồn tại duy nhất nghiệm entropy cho luật bảo toàn vô hướng.

**Nghiệm nhớt (viscosity solution).** Khái niệm nghiệm cho Hamilton–Jacobi/fully nonlinear, không cần đạo hàm cổ điển. Kiểm tra bất đẳng thức tại điểm tiếp xúc với hàm thử trơn: $u$ là subsolution nếu tại cực đại địa phương của $u-\varphi$ có $\varphi_t+H(x,\nabla\varphi)\le0$; supersolution ngược dấu; solution nếu cả hai.

**Vanishing viscosity.** Thêm $\varepsilon\Delta u$ vào phương trình, giải $u^\varepsilon$, cho $\varepsilon\to0$; giới hạn là nghiệm nhớt.

**Navier–Stokes.** Phương trình chất lỏng nhớt; 3D tồn tại–duy nhất toàn cục là bài toán Millennium.

**NLS.** Phương trình Schrödinger phi tuyến; ví dụ $i\psi_t=-\Delta\psi+|\psi|^2\psi$.

**KdV.** Phương trình Korteweg–de Vries; mô tả sóng nước nông, soliton.

**Einstein, Yang–Mills, Ricci flow.** Các lớp PDE phi tuyến hình học/vật lý; mỗi lớp có công cụ riêng, không có lý thuyết thống nhất.

---

## 17. Phương pháp số

**Sai phân hữu hạn.** Xấp xỉ đạo hàm bằng tỉ sai phân: $u_{xx}\approx[u(x+h)-2u(x)+u(x-h)]/h^2$. Đơn giản, khó xử lý biên phức tạp.

**Điều kiện CFL.** Điều kiện ổn định của sơ đồ hiện. Với advection $c\Delta t/\Delta x\le1$. Với nhiệt hiện, chính xác hơn là $\Delta t\le\Delta x^2/(2\alpha)$ (file ghi $\Delta t\le\Delta x/(2c)$ là chưa chính xác cho nhiệt; cần phân biệt advection và diffusion).

**Phương pháp phổ.** Dùng cơ sở toàn cục như Fourier hoặc Chebyshev; hội tụ rất nhanh khi nghiệm trơn.

**Chebyshev.** Họ đa thức trực giao dùng trong phương pháp phổ; tập trung điểm lưới gần biên để giảm hiện tượng Gibbs.

**FEM.** Như trên; đa thức từng mảnh trên lưới, dựa trên dạng yếu.

---

## 18. Các phương trình/ví dụ điển hình

**Vận chuyển/advection.** $u_t+c u_x=0$: tịnh tiến.

**Nhiệt.** $u_t=\Delta u$: khuếch tán, làm trơn, không thuận nghịch.

**Sóng.** $u_{tt}=c^2\Delta u$: lan truyền hữu hạn, thuận nghịch.

**Laplace.** $\Delta u=0$: cân bằng, điều hòa.

**Poisson.** $-\Delta u=f$: cân bằng có nguồn.

**Schrödinger.** $i\psi_t=-\Delta\psi$: cơ học lượng tử, thuận nghịch.

**Burgers.** $u_t+u u_x=0$: sốc.

**Phản ứng–khuếch tán.** $u_t-\Delta u=f(u)$: khuếch tán + phản ứng phi tuyến.

**Eikonal.** $|\nabla u|=1$: thời gian đi lại, quang học hình học.

**Monge–Ampère.** $\det(D^2u)=f$: hình học, tối ưu.

**Song điều hòa.** $\Delta^2u=0$: màng mỏng, đàn hồi.

**Navier–Stokes.** Chất lỏng nhớt.

**NLS.** Schrödinger phi tuyến.

**KdV.** Sóng nước nông, soliton.

**Einstein/Yang–Mills/Ricci flow.** PDE phi tuyến hình học.

---

# III. TÓM TẮT CÁC BẪY KÝ HIỆU QUAN TRỌNG NHẤT

1. $\Delta u$ là Laplacian theo **không gian**, không phải $u_{tt}$.
2. $\nabla u$ chỉ theo không gian.
3. $\partial u/\partial n=\nabla u\cdot n$ là đạo hàm có hướng, không phải đạo hàm riêng theo biến $n$.
4. $u_t=\Delta u$ trong 1D là $u_t=u_{xx}$: một đạo hàm theo $t$, một theo $x$; không phải cùng một phép toán.
5. $\delta(x)$ là phân bố, không phải hàm số.
6. Không nhân phân bố tùy tiện: $\delta\cdot\delta$ vô nghĩa.
7. $H^1$ trong 3D không đảm bảo liên tục; cần $H^2$ để nhúng vào $C^0$.
8. Nghiệm yếu không phải “nghiệm giả”: nếu dữ liệu trơn, nó là nghiệm cổ điển nhờ bootstrap.
9. Bài toán Cauchy cho elliptic là đặt sai; phải dùng bài toán biên.
10. Phương trình nhiệt không thuận nghịch thời gian; bài toán ngược nhiệt là ill-posed.

---

Nếu bạn muốn, tôi có thể chuyển bản này thành **flashcard ôn thi** hoặc **bảng thuật ngữ có số thứ tự để tra cứu từng mục**.
