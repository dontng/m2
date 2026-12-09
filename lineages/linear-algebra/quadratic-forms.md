# 二次型、正交化与谱定理

> 脉络编号：`la-05` · 返回 [知识脉络总览](../README.md) · 对应章节：[二次型](../../chapters/linear-algebra/06-quadratic-forms.md)

前面各章分别讨论了矩阵的秩、线性空间与特征值；本章把几何度量（内积与正交）引入对称矩阵，说明如何通过旋转坐标系消除交叉项、如何在一般可逆变换下分类二次型，以及如何判定正定性与求解瑞利商最值。

---

## 一、内积、正交矩阵与实对称矩阵谱定理

### 1. 内积、正交投影与正交矩阵

在 $\mathbb{R}^n$ 中，列向量 $\mathbf{u}, \mathbf{v}$ 的标准内积为 $\mathbf{u}^{\mathrm{T}}\mathbf{v} = \sum_{i=1}^n u_i v_i$，范数为 $\|\mathbf{x}\| = \sqrt{\mathbf{x}^{\mathrm{T}}\mathbf{x}}$，非零向量夹角满足 $\cos\theta = \frac{\mathbf{u}^{\mathrm{T}}\mathbf{v}}{\|\mathbf{u}\|\|\mathbf{v}\|}$；当 $\mathbf{u}^{\mathrm{T}}\mathbf{v} = 0$ 时称两向量**正交**。

若要把线性无关组 $\boldsymbol{\alpha}_1, \boldsymbol{\alpha}_2, \dots, \boldsymbol{\alpha}_k$ 变成两两正交的向量组 $\boldsymbol{\beta}_1, \boldsymbol{\beta}_2, \dots, \boldsymbol{\beta}_k$，本质是每次减去新向量在已构造正交基方向上的正交投影（施密特正交化）：

$$\boldsymbol{\beta}_1 = \boldsymbol{\alpha}_1, \qquad \boldsymbol{\beta}_2 = \boldsymbol{\alpha}_2 - \frac{\boldsymbol{\beta}_1^{\mathrm{T}}\boldsymbol{\alpha}_2}{\boldsymbol{\beta}_1^{\mathrm{T}}\boldsymbol{\beta}_1}\boldsymbol{\beta}_1, \qquad \boldsymbol{\beta}_m = \boldsymbol{\alpha}_m - \sum_{i=1}^{m-1}\frac{\boldsymbol{\beta}_i^{\mathrm{T}}\boldsymbol{\alpha}_m}{\boldsymbol{\beta}_i^{\mathrm{T}}\boldsymbol{\beta}_i}\boldsymbol{\beta}_i.$$

再令 $\mathbf{q}_i = \frac{\boldsymbol{\beta}_i}{\|\boldsymbol{\beta}_i\|}$，即得标准正交向量组。

若 $n$ 阶实方阵 $Q = (\mathbf{q}_1, \dots, \mathbf{q}_n)$ 的列向量组构成 $\mathbb{R}^n$ 的标准正交基（$\mathbf{q}_i^{\mathrm{T}}\mathbf{q}_j = \delta_{ij}$），按分块矩阵乘法即得

$$Q^{\mathrm{T}}Q = E \iff Q^{-1} = Q^{\mathrm{T}}.$$

满足此式的实方阵称为**正交矩阵**。正交变换 $\mathbf{x} = Q\mathbf{y}$ 在几何上是高维空间中的**刚体运动（旋转、反射及其复合）**，核心性质是严格保持内积不变：

$$(Q\mathbf{y}_1)^{\mathrm{T}}(Q\mathbf{y}_2) = \mathbf{y}_1^{\mathrm{T}}(Q^{\mathrm{T}}Q)\mathbf{y}_2 = \mathbf{y}_1^{\mathrm{T}}\mathbf{y}_2.$$

内积不变立即推出**保长度**（$\|Q\mathbf{y}\| = \|\mathbf{y}\|$）与**保夹角**。

### 2. 实对称矩阵的谱定理

一般方阵未必可对角化，即使可对角化也可能需要复特征值或斜交基。但实对称矩阵（$A^{\mathrm{T}} = A$）具有极其规整的结构，称为**谱定理**：

- **特征值全为实数**：若 $A\mathbf{v} = \lambda\mathbf{v}$（$\mathbf{v} \neq \mathbf{0}$），由 $\bar{\mathbf{v}}^{\mathrm{T}}A\mathbf{v} = (A^{\mathrm{T}}\bar{\mathbf{v}})^{\mathrm{T}}\mathbf{v} = \bar{\lambda}(\bar{\mathbf{v}}^{\mathrm{T}}\mathbf{v})$ 与 $\lambda(\bar{\mathbf{v}}^{\mathrm{T}}\mathbf{v})$ 相等，且 $\bar{\mathbf{v}}^{\mathrm{T}}\mathbf{v} > 0$，必有 $\lambda = \bar{\lambda} \in \mathbb{R}$。
- **不同特征值的特征向量必正交**：若 $A\mathbf{v}_1 = \lambda_1\mathbf{v}_1$，$A\mathbf{v}_2 = \lambda_2\mathbf{v}_2$ 且 $\lambda_1 \neq \lambda_2$，则
  $$\lambda_1(\mathbf{v}_1^{\mathrm{T}}\mathbf{v}_2) = (A\mathbf{v}_1)^{\mathrm{T}}\mathbf{v}_2 = \mathbf{v}_1^{\mathrm{T}}A^{\mathrm{T}}\mathbf{v}_2 = \mathbf{v}_1^{\mathrm{T}}(A\mathbf{v}_2) = \lambda_2(\mathbf{v}_1^{\mathrm{T}}\mathbf{v}_2) \implies \mathbf{v}_1^{\mathrm{T}}\mathbf{v}_2 = 0.$$
- **必可正交对角化**：每个 $k$ 重特征值 $\lambda_0$ 的特征子空间维数恰好为 $k$（即 $n - r(\lambda_0 E - A) = k$）。将各特征子空间的标准正交基合并，即拼出正交矩阵 $Q$ 使

$$Q^{\mathrm{T}}AQ = Q^{-1}AQ = \Lambda = \operatorname{diag}(\lambda_1, \lambda_2, \dots, \lambda_n).$$

> [!IMPORTANT]
> 构造正交矩阵 $Q$ 时有两点细节：
> 1. 不同特征值的特征向量已自动正交，但**同一个重特征值**下求出的基础解系未必正交，须先检查内积是否为 $0$，若不正交需做施密特正交化，最后全体单位化；
> 2. $Q$ 的列顺序严格对应 $\Lambda$ 对角元 $\lambda_1, \dots, \lambda_n$ 的顺序；若对 $Q$ 的某一列取负号（$-\mathbf{q}_i$），它仍是同一特征值 $\lambda_i$ 的单位特征向量，对应对角元不变。

---

## 二、二次型、主轴定理与合同变换

### 1. 二次型的对称矩阵表示与主轴定理

$n$ 元二次齐次多项式 $f(\mathbf{x}) = \sum_{i=1}^n a_{ii}x_i^2 + 2\sum_{1\le i<j\le n} a_{ij}x_ix_j$ 唯一对应一个 $n$ 阶实对称矩阵 $A = (a_{ij})$，使得

$$f(\mathbf{x}) = \mathbf{x}^{\mathrm{T}}A\mathbf{x}.$$

书写 $A$ 时，平方项 $x_i^2$ 的系数直接放到主对角元 $a_{ii}$，而交叉项 $c_{ij}x_ix_j$（$i \neq j$）的系数必须**除以 $2$** 对称填入 $a_{ij}$ 与 $a_{ji}$。

交叉项的几何本质是坐标轴与二次曲面的主轴未对齐。以二元二次型 $f(x_1,x_2) = 2x_1x_2$ 为例，矩阵 $A = \begin{pmatrix}0&1\\1&0\end{pmatrix}$ 的特征值为 $1, -1$，对应单位特征向量为 $\frac{1}{\sqrt{2}}(1,1)^{\mathrm{T}}$ 与 $\frac{1}{\sqrt{2}}(-1,1)^{\mathrm{T}}$；把坐标系旋转 $45^\circ$ 后，双曲线 $2x_1x_2 = 1$ 就化为标准双曲线 $y_1^2 - y_2^2 = 1$。

**主轴定理**将这一现象推广到一般 $n$ 维：对任意实二次型 $f(\mathbf{x}) = \mathbf{x}^{\mathrm{T}}A\mathbf{x}$，由谱定理存在正交矩阵 $Q$，在正交变换 $\mathbf{x} = Q\mathbf{y}$ 下消除所有交叉项，化为**标准形**：

$$f(\mathbf{x}) = (Q\mathbf{y})^{\mathrm{T}}A(Q\mathbf{y}) = \mathbf{y}^{\mathrm{T}}(Q^{\mathrm{T}}AQ)\mathbf{y} = \lambda_1 y_1^2 + \lambda_2 y_2^2 + \cdots + \lambda_n y_n^2,$$

其中 $\lambda_1, \dots, \lambda_n$ 为 $A$ 的全部特征值，$Q$ 的列向量给出各个主轴方向，且保持 $\mathbf{x}^{\mathrm{T}}\mathbf{x} = \mathbf{y}^{\mathrm{T}}\mathbf{y}$ 不变。

### 2. 配方法、合同变换与惯性定理

若只关心二次型的符号结构而不要求保长度，可采用任意**可逆线性变换** $\mathbf{x} = C\mathbf{y}$（$|C| \neq 0$），此时二次型矩阵变为 $B = C^{\mathrm{T}}AC$，称 $A$ 与 $B$ **合同**。实际计算中用**配方法**化标准形分两步走：

- **含平方项时**：把含某一变量 $x_i$ 的所有项集中配成完全平方，余下不含 $x_i$ 的部分继续对下一变量配方；
- **全为交叉项、无平方项时**（如 $2x_1x_2$）：先作可逆变换 $x_1 = z_1 + z_2,\ x_2 = z_1 - z_2$（其余变量不变），人为造出平方项 $2(z_1^2 - z_2^2)$ 后再继续配方；
- **写变换矩阵 $C$ 时注意方向**：配方通常直接得到 $\mathbf{y} = M\mathbf{x}$（$|M| \neq 0$），必须反解出 $\mathbf{x} = M^{-1}\mathbf{y}$，才是满足 $C^{\mathrm{T}}AC = \Lambda$ 的矩阵 $C = M^{-1}$。

得到标准形 $d_1 y_1^2 + \cdots + d_n y_n^2$ 后，对非零项作坐标伸缩（正项令 $z_i = \sqrt{d_i}\,y_i$，负项令 $z_j = \sqrt{-d_j}\,y_j$）并重排顺序，即得系数仅含 $+1, -1, 0$ 的**规范形**：

$$f = z_1^2 + \cdots + z_p^2 - z_{p+1}^2 - \cdots - z_{p+q}^2.$$

**惯性定理**：无论用何种可逆线性变换将实二次型化为标准形，正平方项个数 $p$（**正惯性指数**）与负平方项个数 $q$（**负惯性指数**）都是唯一确定的不变量，分别等于 $A$ 的正特征值个数与负特征值个数，且 $p + q = r(A)$。因此，同阶实对称矩阵 $A, B$ 合同的充要条件是它们具有相同的 $(p, q)$。

### 3. 等价、合同、相似与正交合同的层级辨析

- **等价**（$PAQ = B$，$P, Q$ 可逆）：对应初等行、列变换，仅保持**秩**相等。
- **合同**（$C^{\mathrm{T}}AC = B$，$C$ 可逆）：对应可逆坐标变换下的二次型矩阵，保持**秩**与实对称矩阵的**正负惯性指数 $(p, q)$**，但一般不保持特征值的具体数值。
- **相似**（$P^{-1}AP = B$，$P$ 可逆）：对应同一线性变换在不同基下的矩阵，保持**特征多项式、全部特征值（含重数）、迹、行列式与秩**。对实对称矩阵而言，相似必合同（特征值相同则正负个数必相同），但合同未必相似。
- **正交合同 / 正交相似**（$Q^{\mathrm{T}}AQ = Q^{-1}AQ = B$，$Q$ 正交）：同时满足合同与相似。对实对称矩阵而言，**相似等价于正交相似**（特征值相同即可正交对角化到同一对角阵 $\Lambda$，进而由正交阵乘积建立正交相似）。

---

## 三、惯性指数判定、正定性与瑞利商最值

### 1. 求 $(p, q)$ 的两大核心路径

- **平方和形式必须先验线性无关性**：遇到 $f = \sum_{i=1}^k c_i L_i(\mathbf{x})^2$ 时，惯性定理要求变换 $\mathbf{y} = M\mathbf{x}$ **可逆**。若各线性形式 $L_i$ 线性相关，绝对不能直接数 $c_i$ 的正负个数。
  - 例：对三元二次型 $f = (x_1 - x_2)^2 + (x_2 - x_3)^2 - (x_1 - x_3)^2$，因 $(x_1 - x_2) + (x_2 - x_3) = x_1 - x_3$ 线性相关，应取前两个并补 $x_3$ 组成可逆变换 $y_1 = x_1 - x_2,\ y_2 = x_2 - x_3,\ y_3 = x_3$（变换矩阵行列式为 $1 \neq 0$），代入降维得 $f = y_1^2 + y_2^2 - (y_1 + y_2)^2 = -2y_1 y_2$，故 $(p, q) = (1, 1)$ 而非 $(2, 1)$。
  - 一般地，降维成二元二次型 $a y_1^2 + 2b y_1 y_2 + c y_2^2$ 后，若 $2$ 阶矩阵行列式 $ac - b^2 < 0$，则必为一正一负，直接得 $(p, q) = (1, 1)$。
- **抽象矩阵多项式路径**：若实对称矩阵 $A$ 满足 $g(A) = O$，则每个特征值必满足 $g(\lambda) = 0$；再结合 $|A| = \prod \lambda_i$、$\operatorname{tr}(A) = \sum \lambda_i$ 或 $r(A)$ 锁定各特征值的重数，即可读出 $(p, q)$。

> [!WARNING]
> 看到多个平方项代数和时，**第一步永远是检查线性形式是否线性无关**；看到抽象矩阵行列式 $|A| > 0$ 时，只能推出负特征值有**偶数个**（$0$ 个或 $2$ 个等），不能直接误判为正定。

### 2. 正定、半正定与 $A^{\mathrm{T}}A$

实二次型 $f(\mathbf{x}) = \mathbf{x}^{\mathrm{T}}A\mathbf{x}$（$A^{\mathrm{T}} = A$）称为**正定**的，若对一切 $\mathbf{x} \neq \mathbf{0}$ 有 $f(\mathbf{x}) > 0$；若对一切 $\mathbf{x}$ 有 $f(\mathbf{x}) \ge 0$，则称为**半正定**。实对称矩阵 $A$ 正定的充要条件彼此等价：

- 全部特征值 $\lambda_i > 0$（半正定等价于全部 $\lambda_i \ge 0$）；
- 正惯性指数 $p = n$，即 $A$ 与单位矩阵 $E$ 合同（存在可逆阵 $D$ 使 $A = D^{\mathrm{T}}D$）；
- 各阶**顺序主子式** $\Delta_1, \dots, \Delta_n$ 全大于 $0$（注意：顺序主子式全大于等于 $0$ **不能**推出半正定，例如 $\operatorname{diag}(0, -1)$ 的顺序主子式均为 $0$；半正定要求**全部主子式**非负）；
- **常用必要条件与保正定性**：若 $A$ 正定，则主对角元 $a_{ii} = \mathbf{e}_i^{\mathrm{T}}A\mathbf{e}_i > 0$ 且 $|A| > 0$（可快速排除非正定选项）；此外，对任意可逆矩阵 $C$，$A$ 正定 $\iff C^{\mathrm{T}}AC$ 正定，且 $A$ 正定时 $A^{-1}$ 与 $A^* = |A|A^{-1}$ 同样正定（特征值为 $1/\lambda_i > 0$ 与 $|A|/\lambda_i > 0$）。

对于任意 $m \times n$ 实矩阵 $A$，构造 $A^{\mathrm{T}}A$ 与 $AA^{\mathrm{T}}$ 时恒有长度平方恒等式：

$$\mathbf{x}^{\mathrm{T}}(A^{\mathrm{T}}A)\mathbf{x} = \|A\mathbf{x}\|^2 \ge 0, \qquad \mathbf{x}^{\mathrm{T}}(AA^{\mathrm{T}})\mathbf{x} = \|A^{\mathrm{T}}\mathbf{x}\|^2 \ge 0.$$

由此直接推出：$A^{\mathrm{T}}A$ 与 $AA^{\mathrm{T}}$ 均为实对称**半正定矩阵**（负惯性指数 $q = 0$）；且由 $A^{\mathrm{T}}A\mathbf{x} = \mathbf{0} \iff \|A\mathbf{x}\|^2 = 0 \iff A\mathbf{x} = \mathbf{0}$ 得 $r(A^{\mathrm{T}}A) = r(AA^{\mathrm{T}}) = r(A)$，因此它们的**正惯性指数恰好等于 $r(A)$**。特别地，$A^{\mathrm{T}}A$ 正定当且仅当 $A$ 列满秩，$AA^{\mathrm{T}}$ 正定当且仅当 $A$ 行满秩。

### 3. 瑞利商最值定理

设 $n$ 阶实对称矩阵 $A$ 的特征值为 $\lambda_1 \le \lambda_2 \le \cdots \le \lambda_n$，则**瑞利商** $R(\mathbf{x}) = \frac{\mathbf{x}^{\mathrm{T}}A\mathbf{x}}{\mathbf{x}^{\mathrm{T}}\mathbf{x}}$ 满足

$$\min_{\mathbf{x} \neq \mathbf{0}} \frac{\mathbf{x}^{\mathrm{T}}A\mathbf{x}}{\mathbf{x}^{\mathrm{T}}\mathbf{x}} = \lambda_1, \qquad \max_{\mathbf{x} \neq \mathbf{0}} \frac{\mathbf{x}^{\mathrm{T}}A\mathbf{x}}{\mathbf{x}^{\mathrm{T}}\mathbf{x}} = \lambda_n.$$

完整证明必须包含“上下界”与“等号可达”两步：

1. **上下界放缩**：由谱定理取正交矩阵 $Q = (\mathbf{q}_1, \dots, \mathbf{q}_n)$ 使 $Q^{\mathrm{T}}AQ = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$，作正交变换 $\mathbf{x} = Q\mathbf{y}$（$\mathbf{x} \neq \mathbf{0} \iff \mathbf{y} \neq \mathbf{0}$）。因 $Q^{\mathrm{T}}Q = E$ 保内积，分母 $\mathbf{x}^{\mathrm{T}}\mathbf{x} = \mathbf{y}^{\mathrm{T}}\mathbf{y} = \sum_{i=1}^n y_i^2 > 0$，于是
   $$\lambda_1 = \frac{\lambda_1(y_1^2 + \cdots + y_n^2)}{y_1^2 + \cdots + y_n^2} \le \frac{\lambda_1 y_1^2 + \cdots + \lambda_n y_n^2}{y_1^2 + \cdots + y_n^2} \le \frac{\lambda_n(y_1^2 + \cdots + y_n^2)}{y_1^2 + \cdots + y_n^2} = \lambda_n.$$
2. **等号可达性**：取 $\mathbf{x}_1 = Q(1,0,\dots,0)^{\mathrm{T}} = \mathbf{q}_1 \neq \mathbf{0}$ 即得 $R(\mathbf{x}_1) = \lambda_1$；取 $\mathbf{x}_n = Q(0,\dots,0,1)^{\mathrm{T}} = \mathbf{q}_n \neq \mathbf{0}$ 即得 $R(\mathbf{x}_n) = \lambda_n$。

若改用一般非正交的可逆变换 $\mathbf{x} = C\mathbf{y}$，分母会变为 $\mathbf{y}^{\mathrm{T}}(C^{\mathrm{T}}C)\mathbf{y} \neq \mathbf{y}^{\mathrm{T}}\mathbf{y}$，夹逼放缩随之失效；这正是极值问题中正交变换不可替代的原因。

---

## 关联真题归拢

- [2026 年第 16 题](../../chapters/linear-algebra/06-quadratic-forms.md#q2026-16)（[近 6 年快解](../../sprint10/2026.md)）：$AA^{\mathrm{T}}$ 半正定性与 $r(AA^{\mathrm{T}}) = r(A)$ 定参数
- [2025 年第 22 题](../../chapters/linear-algebra/06-quadratic-forms.md#q2025-22)（[近 6 年快解](../../sprint10/2025.md)）：实对称矩阵合同（惯性指数）与正交相似（特征值与 $Q$）辨析
- [2024 年第 22 题](../../chapters/linear-algebra/06-quadratic-forms.md#q2024-22)（[近 6 年快解](../../sprint10/2024.md)）：解空间包含关系与秩 $1$ 实对称矩阵正交对角化
- [2023 年第 9 题](../../chapters/linear-algebra/06-quadratic-forms.md#q2023-9)（[近 6 年快解](../../sprint10/2023.md)）：平方和线性相关性检验与降维求规范形
- [2022 年第 22 题](../../chapters/linear-algebra/06-quadratic-forms.md#q2022-22)（[近 6 年快解](../../sprint10/2022.md)）：主轴定理化标准形与瑞利商最小值完整证明
- [2021 年第 8 题](../../chapters/linear-algebra/06-quadratic-forms.md#q2021-8)（[近 6 年快解](../../sprint10/2021.md)）：平方和线性相关陷阱与正负惯性指数
- [2020 年第 22 题](../../chapters/linear-algebra/06-quadratic-forms.md#q2020-22)：可逆线性变换与矩阵合同（惯性指数定参与配方法对齐）
- [2019 年第 8 题](../../chapters/linear-algebra/06-quadratic-forms.md#q2019-8)：矩阵多项式方程结合 $|A|$ 确定特征值重数与规范形
- [2018 年第 22 题](../../chapters/linear-algebra/06-quadratic-forms.md#q2018-22)：平方和二次型 $C^{\mathrm{T}}C$ 的零解空间与规范形
- [2017 年第 23 题](../../chapters/linear-algebra/06-quadratic-forms.md#q2017-23)：退化二次型由 $|A|=0$ 定参及正交矩阵列次序
- [2016 年第 8 题](../../chapters/linear-algebra/06-quadratic-forms.md#q2016-8)：由正负惯性指数与特征值求参数范围
- [2015 年第 8 题](../../chapters/linear-algebra/06-quadratic-forms.md#q2015-8)：正交矩阵列向量重排与符号对标准形的影响
- [2014 年第 14 题](../../chapters/linear-algebra/06-quadratic-forms.md#q2014-14)：配方法直接读出标准形与负惯性指数边界
- [2013 年第 23 题](../../chapters/linear-algebra/06-quadratic-forms.md#q2013-23)：$2\boldsymbol{\alpha}\boldsymbol{\alpha}^{\mathrm{T}}+\boldsymbol{\beta}\boldsymbol{\beta}^{\mathrm{T}}$ 矩阵表示与标准正交基扩充
- [2012 年第 23 题](../../chapters/linear-algebra/06-quadratic-forms.md#q2012-23)：$r(A^{\mathrm{T}}A) = r(A)$ 定参与正交变换化标准形
- [2011 年第 14 题](../../chapters/linear-algebra/06-quadratic-forms.md#q2011-14)：配方法合并交叉项并检验变换可逆性求正惯性指数
