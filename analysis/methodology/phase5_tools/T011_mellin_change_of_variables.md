# T011 Mellin 换元

## 数学定义

\[
\int_0^\infty G(e^u)e^{-su}\,du=\int_1^\infty G(y)\,y^{-s-1}\,dy.
\]

## 出处

`poleData_change`，`poleData.lean` 第 114–135 行。

## 适用条件

`G` 是使得两边积分存在的可测函数。证明用指数映射把 `(0,∞)` 映到 `(1,∞)`，雅可比是 `e^u`，再写成复幂 `y^{-s-1}`。

## 推导

源码第 117–126 行给出图像等式，第 127–135 行用 `integral_image_eq_integral_abs_deriv_smul` 和 `cpow_def_of_ne_zero`。

## 在证明中的作用

把 `gm F` 的 Laplace 变换换成 `Gchi` 的 Mellin 变换，从而接上 `mellin_Gchi_of_ne_one` 和 `mellin_Gchi_modOne`。

## 能否脱离当前证明

这是 Mellin 变换的标准换元，不依赖 Dirichlet 特征。

## 边界

`y=0` 不在积分里。`Re s` 的收敛由调用方保证；本引理只改写积分。

## 文献对照

Dirichlet 级数与 Perron / Mellin 公式里的 `y^{-s} dy/y` 是同一换元。这里多一个 `y^{-1}` 来自 `G` 已经是累积和而不是 Dirichlet 级数系数。

## 原创性

已有积分换元，用在这对 `Gchi` 上。

## 验证状态

源码级。
