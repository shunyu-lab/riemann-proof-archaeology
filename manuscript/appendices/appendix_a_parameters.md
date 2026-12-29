# 附录 A 参数、常数与指数账

## A.1 窗口参数

| 符号 | 含义 | 进入最终指数? |
|---|---|---|
| \(eD\) | `CoreAtH` 的除法误差指数 | 是，作为 \(eD+eL\) |
| \(eL\) | `CoreAtH` 的损失误差指数 | 是，作为 \(eD+eL\) |
| \(CErr\) | \(C.eDiv+C.eLoss+3\) | 间接，收成 \(eD+eL+3\) |
| \(K\) | `CoreAtH` 常数 | 否，只影响阈值 |
| \(KBig\) | 窗口大常数 | 否，只影响阈值 |
| \(cHH\) | host 常数 | 否，只影响阈值 |
| \(eK\) | 误差常数 | 否，只影响阈值 |
| \(CL\) | 窗口长度常数 | 否，只影响阈值 |
| \(\Lambda.o\) | `Level` 指数 / `Frame` 的 \(\varphi.o\) | 否，被最后的 \(x^\varepsilon\) 吸收 |

## A.2 `core_gm` 的指数 7

\[
7=(eD+eL+3\text{ 的第一份 }3)+3\text{ 的第二份 }+1\text{ 的最后一份}.
\tag{A.1}
\]

- 第一份 3：`CErr` 的 `C.eDiv+C.eLoss+1+1+1`。
- 第二份 3：`proposition_size_bound` 的 \(13/8+1+3/8\)。
- 最后一份 1：\(x^\varepsilon\ge1+4\Lambda.o\)。

## A.3 三个阈值

\[
x_1=\max(x_1^{\mathrm{core}},x_2,x_3).
\tag{A.2}
\]

- \(x_1^{\mathrm{core}}\)：`ch_core` 的阈值，且需 \(x^{3\varepsilon/8}\ge26\)、\(x^{1/4}\ge|M|A_1\)；
- \(x_2\)：`large_x_eventually` 的阈值；
- \(x_3\)：\(x^\varepsilon\ge1+4\Lambda.o\) 的阈值。

## A.4 第 16 章右尾参数

\[
\ell=2+\frac6\delta,\qquad
M=\ell(1+\delta),\qquad
\sigma=M(2+\ell),
\]
\[
k=\left\lceil\left(1+\frac\delta2\right)\sigma U\right\rceil,\qquad
V=(1+\delta)U.
\tag{A.3}
\]

关键恒等式：
\[
\left(1+\frac\delta2\right)(2+\ell)=M-1,
\tag{A.4}
\]
\[
\left(1+\frac\delta2\right)(\ell-2)=\ell+1.
\tag{A.5}
\]

## A.5 留数

\[
c=S\cdot\frac{-1}{\rho(\rho-1)},\qquad
S=\sum_i\frac{a_i}{2}(m_{1,i}+m_{2,i})>0.
\tag{A.6}
\]
实极点 \(0<\rho<1\) 时，\(\rho(\rho-1)<0\)，故 \(c>0\)。
