# 线性方程组解的结构与公共解同解

> 章节定位：[线性方程组](../../chapters/linear-algebra/04-linear-systems.md)

线性方程组 $A\mathbf{x}=\mathbf{b}$ 是线性代数的核心枢纽。如果只把求解过程看作机械的加减消元，很容易在含参讨论和抽象推理中迷失方向；真正决定解题效率的，是从**向量空间与线性映射**的角度看清解集的几何结构。

对于一个 $m\times n$ 矩阵 $A=(\boldsymbol{\alpha}_1,\boldsymbol{\alpha}_2,\dots,\boldsymbol{\alpha}_n)$，方程 $A\mathbf{x}=\mathbf{b}$ 有两种互补的理解方式：

- **按行看**：每一个方程都是一条关于未知量 $x_1,\dots,x_n$ 的线性约束（在几何上是一个超平面），整个方程组的解集就是所有这些约束的交集。
- **按列看**：矩阵乘积 $A\mathbf{x}$ 本质上是 $A$ 的各列以 $x_1,\dots,x_n$ 为权重的线性组合，即
  $$x_1\boldsymbol{\alpha}_1 + x_2\boldsymbol{\alpha}_2 + \cdots + x_n\boldsymbol{\alpha}_n = \mathbf{b}.$$
  于是“方程组是否有解”，就等价于“右端向量 $\mathbf{b}$ 是否落在 $A$ 的列空间 $\mathrm{Col}(A)$ 中”。

本章所有的核心问题——解的存在性与唯一性、基础解系与通解的构造、矩阵方程 $AB=E$ 的求解、伴随方程与抽象列关系的识别、公共解与同解的判定，以及无解时的最小二乘正规方程——都自然生长在这套统一的结构之上。

---

## 一、从齐次零空间到非齐次平移：解的代数与几何结构

### 1. 齐次方程组 $A\mathbf{x}=\mathbf{0}$ 与零空间

先从最干净的情形出发：右端为零向量的齐次线性方程组 $A\mathbf{x}=\mathbf{0}$。它至少包含零解 $\mathbf{x}=\mathbf{0}$。更重要的是，若 $\mathbf{x}_1,\mathbf{x}_2$ 都是它的解，则对任意实数 $k_1,k_2$，有
$$A(k_1\mathbf{x}_1 + k_2\mathbf{x}_2) = k_1 A\mathbf{x}_1 + k_2 A\mathbf{x}_2 = \mathbf{0}.$$
这意味着 $A\mathbf{x}=\mathbf{0}$ 的全体解对加法和数乘封闭，构成 $\mathbb{R}^n$ 的一个子空间，称为矩阵 $A$ 的**零空间**（也称解空间）。

如何刻画这个子空间的维数并找出一组基？初等行变换相当于对原方程组做可逆的线性组合，因此**不改变方程组的解集**。把系数矩阵 $A$ 通过初等行变换化为行最简形后，矩阵中会出现 $r = r(A)$ 个非零行，每个非零行的首非零元（主元）所在列称为**主元列**，对应**主未知量**；其余 $n - r(A)$ 列称为**自由列**，对应**自由未知量**。

行最简形把每个主未知量都唯一地表成了自由未知量的线性函数。这意味着：只要任意给定 $n - r(A)$ 个自由未知量的值，整个解向量就被唯一确定。特别地，如果依次令某一个自由未知量取 $1$、其余自由未知量取 $0$，就得到 $n - r(A)$ 个解向量 $\boldsymbol{\xi}_1,\boldsymbol{\xi}_2,\dots,\boldsymbol{\xi}_{n-r}$。它们在自由未知量对应的分量上恰好构成单位矩阵，因而必然线性无关，并且能线性表出全部解。这组向量就是零空间的一组基，在考研教材中称为**基础解系**。于是 $A\mathbf{x}=\mathbf{0}$ 的通解可以写成
$$\mathbf{x} = k_1\boldsymbol{\xi}_1 + k_2\boldsymbol{\xi}_2 + \cdots + k_{n-r}\boldsymbol{\xi}_{n-r}, \qquad k_1,\dots,k_{n-r}\in\mathbb{R}.$$

由此立刻得到一个极为核心的维数关系：
$$\dim\ker(A) = \text{自由未知量的个数} = n - r(A).$$
当且仅当 $r(A)=n$（列满秩）时，没有自由未知量，方程组 $A\mathbf{x}=\mathbf{0}$ 只有零解；只要 $r(A) < n$，就存在非零解，且非零解有无穷多个。

### 2. 非齐次方程组 $A\mathbf{x}=\mathbf{b}$ 的相容性与平移结构

现在把右端换成非零向量 $\mathbf{b}$。首先，方程组 $A\mathbf{x}=\mathbf{b}$ 并不一定有解。从列空间的角度看，$\mathbf{b}$ 能由 $A$ 的列线性表出，当且仅当把 $\mathbf{b}$ 拼到 $A$ 旁边构成增广矩阵 $(A\mid\mathbf{b})$ 后，列空间的维数没有增加，即
$$r(A) = r(A\mid\mathbf{b}).$$
从行阶梯形的角度看，这等价于消元后增广矩阵中**不会出现形如 $(0,0,\dots,0\mid c)$（$c\neq 0$）的矛盾行**。

一旦方程组相容（有解），假设我们已经找到了一个**特解** $\boldsymbol{\eta}^*$（满足 $A\boldsymbol{\eta}^*=\mathbf{b}$）。那么任意其他解 $\mathbf{x}$ 与 $\boldsymbol{\eta}^*$ 之间满足什么关系？两式相减即可看出：
$$A(\mathbf{x}-\boldsymbol{\eta}^*) = A\mathbf{x} - A\boldsymbol{\eta}^* = \mathbf{b} - \mathbf{b} = \mathbf{0}.$$
也就是说，任意两个非齐次解的差必然落在齐次零空间中；反过来，把齐次方程组的任意解 $\mathbf{x}_h$ 加到特解 $\boldsymbol{\eta}^*$ 上，依然满足 $A(\boldsymbol{\eta}^*+\mathbf{x}_h)=\mathbf{b}+\mathbf{0}=\mathbf{b}$。

因此，非齐次方程组 $A\mathbf{x}=\mathbf{b}$ 的全部解，在几何上就是把齐次解空间沿向量 $\boldsymbol{\eta}^*$ 做一次**整体平移**：
$$\mathbf{x} = \boldsymbol{\eta}^* + k_1\boldsymbol{\xi}_1 + k_2\boldsymbol{\xi}_2 + \cdots + k_{n-r}\boldsymbol{\xi}_{n-r}, \qquad k_1,\dots,k_{n-r}\in\mathbb{R}.$$
这一结构彻底解释了非齐次方程组解的三种可能情形：

- **无解**：当 $r(A) < r(A\mid\mathbf{b})$ 时，$\mathbf{b}$ 不在 $A$ 的列空间内，解集为空集。
- **有唯一解**：当 $r(A) = r(A\mid\mathbf{b}) = n$ 时，对应的齐次零空间只有零向量 $\mathbf{0}$，平移后的解集就是一个孤立的点 $\boldsymbol{\eta}^*$。
- **有无穷多解**：当 $r(A) = r(A\mid\mathbf{b}) < n$ 时，齐次零空间的维数 $n-r(A) \ge 1$，平移后的解集是一条直线、一个平面或更高维的仿射子空间，包含无穷多个解。

> [!IMPORTANT]
> 考研真题中经常出现“方程组 $A\mathbf{x}=\mathbf{b}$ 存在两个不同的解”这一条件。结合平移结构立刻可以翻译：若 $\boldsymbol{\eta}_1 \neq \boldsymbol{\eta}_2$ 均为解，则 $\boldsymbol{\eta}_1-\boldsymbol{\eta}_2 \neq \mathbf{0}$ 是齐次方程组 $A\mathbf{x}=\mathbf{0}$ 的非零解，于是 $\boldsymbol{\eta}_1 + k(\boldsymbol{\eta}_1-\boldsymbol{\eta}_2)$ 对一切实数 $k$ 都是解。因此，“存在两个不同的解”与“有无穷多解”完全等价，即 $r(A) = r(A\mid\mathbf{b}) < n$。

---

## 二、含参方阵方程组的讨论：奇异边界与相容性检验

当系数矩阵 $A$ 是 $n$ 阶方阵时，解的分类出现了一条极其清晰的边界——行列式 $|A|$ 是否为零。

- 只要 $|A|\neq 0$，矩阵 $A$ 可逆且 $r(A)=n$，此时 $A$ 的列向量张成整个 $\mathbb{R}^n$，无论右端 $\mathbf{b}$ 取什么向量，方程组 $A\mathbf{x}=\mathbf{b}$ 必然有**唯一解** $\mathbf{x}=A^{-1}\mathbf{b}$。
- 只有当 $|A|=0$ 时，$r(A) < n$，列空间退化为 $\mathbb{R}^n$ 的真子空间。此时方程组才会进入分岔：若 $\mathbf{b}$ 恰好落在这个退化的列空间里，则有**无穷多解**；若 $\mathbf{b}$ 落在外面，则**无解**。

> [!WARNING]
> 面对含参方阵方程组，第一步应当先计算 $|A|$ 并令 $|A|=0$ 锁定全部奇异参数值。但千万不能停在这一步——令 $|A|=0$ 只能保证“没有唯一解”，究竟是“无解”还是“无穷多解”，必须把每一个奇异根**分别代回增广矩阵 $(A\mid\mathbf{b})$**，通过行变换逐一检查是否出现矛盾行。

### 例 1：[2022 年第 9 题](../../chapters/linear-algebra/04-linear-systems.md#q2022-9)（选择题）

**原题**（[在章节题单中查看](../../chapters/linear-algebra/04-linear-systems.md#q2022-9)）：

<img src="../../chapters/bank/2022/q09.png" alt="03 (2022)" width="722" style="display: block; width: 45.14em; max-width: 100%; height: auto; margin: 14px 0;">

**题干表述**：设矩阵
$$A = \begin{pmatrix} 1 & 1 & 1 \\ 1 & a & a^2 \\ 1 & b & b^2 \end{pmatrix}, \qquad \mathbf{b} = \begin{pmatrix} 1 \\ 2 \\ 4 \end{pmatrix},$$
则线性方程组 $A\mathbf{x}=\mathbf{b}$ 的解的情况为：（A）无解；（B）有解；（C）有无穷多解或无解；（D）有唯一解或无解。

#### 分析与推导

首先观察系数矩阵 $A$ 的结构：它是 $3$ 阶方阵，且每一行分别是 $1, a, b$ 的 $0, 1, 2$ 次幂，即 $3$ 阶范德蒙矩阵的转置。按方阵方程组的标准入口，先写出它的行列式：
$$|A| = \begin{vmatrix} 1 & 1 & 1 \\ 1 & a & a^2 \\ 1 & b & b^2 \end{vmatrix} = (a-1)(b-1)(b-a).$$

据此按 $|A|$ 是否为零分成两种情形讨论：

1. **当 $|A|\neq 0$（即 $1, a, b$ 互不相等）时**：$r(A)=3=r(A\mid\mathbf{b})$，矩阵 $A$ 可逆，方程组有**唯一解**。这一步已经排除了（A）和（C）。
2. **当 $|A|=0$（即 $a=1$、$b=1$ 或 $a=b$）时**：把这三个奇异分支分别代回原方程组，观察对应行的冲突情况：
   - 若 $a=1$，第 $1$ 个方程为 $x_1+x_2+x_3=1$，第 $2$ 个方程为 $x_1+x_2+x_3=2$，左端完全相同而右端 $1\neq 2$，方程组**无解**；
   - 若 $b=1$，第 $1$ 个方程为 $x_1+x_2+x_3=1$，第 $3$ 个方程为 $x_1+x_2+x_3=4$，右端 $1\neq 4$，方程组**无解**；
   - 若 $a=b$，第 $2$ 个方程为 $x_1+ax_2+a^2x_3=2$，第 $3$ 个方程为 $x_1+ax_2+a^2x_3=4$，右端 $2\neq 4$，方程组同样**无解**。

由此可见，只要 $A$ 的某两行相同，右端向量 $\mathbf{b}=(1,2,4)^{\mathrm{T}}$ 的三个互不相等的分量就会立刻制造出矛盾方程，使得“无穷多解”根本没有机会出现。因此，无论实数 $a,b$ 如何取值，方程组只可能**有唯一解或无解**，应选 **（D）**。

#### 错项辨析与条件变式

本题若仅靠代入一两组特值试探，很容易误选（B）（如只试了 $a=2,b=3$）或误选（A）（如只试了 $a=1$）；误选（C）则是忽略了 $1,a,b$ 互异时 $|A|\neq 0$ 必有唯一解。

- **条件变式**：若把右端向量改为 $\mathbf{b}=(1,1,4)^{\mathrm{T}}$（第 $1,2$ 分量相等），结论会如何变化？此时三种情况都有可能出现：当 $1,a,b$ 互异时有唯一解；当 $b=1$ 或 $a=b\neq 1$ 时无解；而当 $a=1$ 且 $b\neq 1$ 时，第 $1,2$ 两个方程完全重合（均为 $x_1+x_2+x_3=1$），与第 $3$ 个方程联立得 $r(A)=r(A\mid\mathbf{b})=2 < 3$，此时就出现了**无穷多解**。

---

### 例 2：[2010 年第 22 题](../../chapters/linear-algebra/04-linear-systems.md#q2010-22)（解答题，满分 11 分）

**原题**（[在章节题单中查看](../../chapters/linear-algebra/04-linear-systems.md#q2010-22)）：

<img src="../../chapters/bank/2010/q22.png" alt="11 (2010)" width="629" style="display: block; width: 39.32em; max-width: 100%; height: auto; margin: 14px 0;">

**题干表述**：设
$$A = \begin{pmatrix} \lambda & 1 & 1 \\ 0 & \lambda - 1 & 0 \\ 1 & 1 & \lambda \end{pmatrix}, \qquad \mathbf{b} = \begin{pmatrix} a \\ 1 \\ 1 \end{pmatrix},$$
已知线性方程组 $A\mathbf{x}=\mathbf{b}$ 存在两个不同的解。（I）求 $\lambda, a$；（II）求方程组 $A\mathbf{x}=\mathbf{b}$ 的通解。

#### 分析与推导

**第（I）问**：由前面的解集平移结构可知，$A\mathbf{x}=\mathbf{b}$ 存在两个不同的解等价于方程组有无穷多解，即 $r(A)=r(A\mid\mathbf{b}) < 3$。对于 $3$ 阶方阵 $A$，这首先要求 $|A|=0$。

观察到 $A$ 的第 $2$ 行有两个零元素，直接按第 $2$ 行展开计算行列式：
$$|A| = (\lambda - 1)\begin{vmatrix} \lambda & 1 \\ 1 & \lambda \end{vmatrix} = (\lambda - 1)(\lambda^2 - 1) = (\lambda - 1)^2(\lambda + 1).$$
令 $|A|=0$，得到两个候选值：$\lambda = 1$ 或 $\lambda = -1$。下面将这两个值分别代回增广矩阵 $(A\mid\mathbf{b})$ 检验相容性：

1. **当 $\lambda = 1$ 时**：增广矩阵的第 $2$ 行为 $(0, 0, 0 \mid 1)$，对应矛盾方程 $0 = 1$，方程组无解，故舍去 $\lambda = 1$。
2. **当 $\lambda = -1$ 时**：对增广矩阵施以初等行变换，
   $$(A\mid\mathbf{b}) = \left(\begin{array}{ccc|c} -1 & 1 & 1 & a \\ 0 & -2 & 0 & 1 \\ 1 & 1 & -1 & 1 \end{array}\right) \xrightarrow{r_1+r_3} \left(\begin{array}{ccc|c} 0 & 2 & 0 & a+1 \\ 0 & -2 & 0 & 1 \\ 1 & 1 & -1 & 1 \end{array}\right) \xrightarrow{r_1+r_2} \left(\begin{array}{ccc|c} 0 & 0 & 0 & a+2 \\ 0 & -2 & 0 & 1 \\ 1 & 1 & -1 & 1 \end{array}\right).$$
   为使 $r(A)=r(A\mid\mathbf{b})=2 < 3$，必须且只需 $a + 2 = 0$，即 $a = -2$。

综上，所求参数为 $\lambda = -1$，$a = -2$。

**第（II）问**：将 $\lambda = -1, a = -2$ 代入上面的阶梯形，进一步化为行最简形：
$$\left(\begin{array}{ccc|c} 1 & 1 & -1 & 1 \\ 0 & -2 & 0 & 1 \\ 0 & 0 & 0 & 0 \end{array}\right) \xrightarrow{-\frac{1}{2}r_2} \left(\begin{array}{ccc|c} 1 & 1 & -1 & 1 \\ 0 & 1 & 0 & -\frac{1}{2} \\ 0 & 0 & 0 & 0 \end{array}\right) \xrightarrow{r_1-r_2} \left(\begin{array}{ccc|c} 1 & 0 & -1 & \frac{3}{2} \\ 0 & 1 & 0 & -\frac{1}{2} \\ 0 & 0 & 0 & 0 \end{array}\right).$$
主未知量为 $x_1, x_2$，自由未知量为 $x_3$。同解方程组为
$$\begin{cases} x_1 = \dfrac{3}{2} + x_3, \\ x_2 = -\dfrac{1}{2}. \end{cases}$$
令自由未知量 $x_3 = k$（$k\in\mathbb{R}$），即得方程组 $A\mathbf{x}=\mathbf{b}$ 的通解：
$$\mathbf{x} = \begin{pmatrix} \frac{3}{2} \\ -\frac{1}{2} \\ 0 \end{pmatrix} + k\begin{pmatrix} 1 \\ 0 \\ 1 \end{pmatrix}, \qquad k\in\mathbb{R}.$$

#### 条件变式

- **变式**：若将题干中的 $\mathbf{b}=(a,1,1)^{\mathrm{T}}$ 改为 $\mathbf{b}=(a,0,1)^{\mathrm{T}}$，再求方程组存在两个不同解时的 $\lambda, a$。此时 $\lambda = 1$ 不再产生矛盾行：第 $2$ 行化为全零行 $(0,0,0\mid 0)$，第 $1,3$ 行分别是 $(1,1,1\mid a)$ 与 $(1,1,1\mid 1)$，于是当 $\lambda=1, a=1$ 时有 $r(A)=r(A\mid\mathbf{b})=1 < 3$（二维解空间）；而当 $\lambda=-1$ 时，由 $r_1+r_3$ 得 $(0,2,0\mid a+1)$，再与第 $2$ 行 $(0,-2,0\mid 0)$ 相加，得 $a=-1$（一维解空间）。这个变式再次提醒我们：绝不能凭经验直接舍去某个根，必须逐一代入增广矩阵核验。

---

## 三、矩阵方程 $AB=E$ 与抽象列关系的通解构造

理解了“按列看矩阵乘法”之后，两类看似棘手的考研题型——矩阵方程与抽象列向量方程组——都会变得非常透明。

### 1. 按列拆解矩阵方程 $AB = E$

设 $A$ 是 $m\times n$ 矩阵，且 $m < n$（行数少于列数），$E$ 是 $m$ 阶单位矩阵。要求所有满足 $AB = E$ 的 $n\times m$ 矩阵 $B$，只需把 $B$ 和 $E$ 同时按列分块：
$$B = (\mathbf{b}_1, \mathbf{b}_2, \dots, \mathbf{b}_m), \qquad E = (\mathbf{e}_1, \mathbf{e}_2, \dots, \mathbf{e}_m).$$
根据矩阵乘法的分块规则，等式 $AB = E$ 完全等价于 $m$ 个共享同一个系数矩阵 $A$ 的非齐次线性方程组：
$$A\mathbf{b}_1 = \mathbf{e}_1, \quad A\mathbf{b}_2 = \mathbf{e}_2, \quad \dots, \quad A\mathbf{b}_m = \mathbf{e}_m.$$

既然它们的系数矩阵完全相同，就可以把增广部分拼在一起，对大增广矩阵 $(A\mid E)$ **一次性**施以初等行变换，化为行最简形。若 $r(A)=m$（行满秩），左半部分不会出现全零行，从而每个方程组 $A\mathbf{b}_j = \mathbf{e}_j$ 都相容；直接令所有自由未知量为 $0$，就能从右半部分同时读出各列的一个特解 $\boldsymbol{\eta}_1,\dots,\boldsymbol{\eta}_m$，而左半部分同时给出了齐次方程组 $A\mathbf{x}=\mathbf{0}$ 的基础解系 $\boldsymbol{\xi}_1,\dots,\boldsymbol{\xi}_{n-m}$。

> [!WARNING]
> 求解 $AB=E$ 时最常见的错误，是给 $B$ 的所有列乘上**同一个**自由参数。事实上，每一列 $\mathbf{b}_j$ 求解的是各自独立的方程 $A\mathbf{b}_j=\mathbf{e}_j$，它们加上齐次通解时所用的系数彼此毫无约束，必须为每一列分配**相互独立**的自由参数。若只写一个公共参数，会漏掉绝大多数解矩阵。

顺带一提，当 $m < n$ 且 $r(A)=m$ 时，$A$ 存在无穷多个右逆 $B$（满足 $AB=E_m$），但绝不存在左逆 $C$（满足 $CA=E_n$），因为秩不等式给出 $r(CA)\le r(A)=m < n = r(E_n)$。

### 例 3：[2014 年第 22 题](../../chapters/linear-algebra/04-linear-systems.md#q2014-22)（解答题，满分 11 分）

**原题**（[在章节题单中查看](../../chapters/linear-algebra/04-linear-systems.md#q2014-22)）：

<img src="../../chapters/bank/2014/q22.png" alt="08 (2014)" width="411" style="display: block; width: 25.68em; max-width: 100%; height: auto; margin: 14px 0;">

**题干表述**：设
$$A = \begin{pmatrix} 1 & -2 & 3 & -4 \\ 0 & 1 & -1 & 1 \\ 1 & 2 & 0 & 3 \end{pmatrix},$$
$E$ 为三阶单位矩阵。（1）求方程组 $A\mathbf{x}=\mathbf{0}$ 的一个基础解系；（2）求满足 $AB=E$ 的所有矩阵。

#### 分析与推导

由于第（1）问需要把 $A$ 化为行最简形，而第（2）问需要把 $(A\mid E)$ 化为行最简形，直接构造增广矩阵 $(A\mid E)$ 并一次性消元即可同时完成两问：
$$\begin{aligned}
(A\mid E) &= \left(\begin{array}{cccc|ccc} 1 & -2 & 3 & -4 & 1 & 0 & 0 \\ 0 & 1 & -1 & 1 & 0 & 1 & 0 \\ 1 & 2 & 0 & 3 & 0 & 0 & 1 \end{array}\right) \xrightarrow{r_3-r_1} \left(\begin{array}{cccc|ccc} 1 & -2 & 3 & -4 & 1 & 0 & 0 \\ 0 & 1 & -1 & 1 & 0 & 1 & 0 \\ 0 & 4 & -3 & 7 & -1 & 0 & 1 \end{array}\right) \\
&\xrightarrow{r_3-4r_2} \left(\begin{array}{cccc|ccc} 1 & -2 & 3 & -4 & 1 & 0 & 0 \\ 0 & 1 & -1 & 1 & 0 & 1 & 0 \\ 0 & 0 & 1 & 3 & -1 & -4 & 1 \end{array}\right) \xrightarrow[r_1-3r_3]{r_2+r_3} \left(\begin{array}{cccc|ccc} 1 & -2 & 0 & -13 & 4 & 12 & -3 \\ 0 & 1 & 0 & 4 & -1 & -3 & 1 \\ 0 & 0 & 1 & 3 & -1 & -4 & 1 \end{array}\right) \\
&\xrightarrow{r_1+2r_2} \left(\begin{array}{cccc|ccc} 1 & 0 & 0 & -5 & 2 & 6 & -1 \\ 0 & 1 & 0 & 4 & -1 & -3 & 1 \\ 0 & 0 & 1 & 3 & -1 & -4 & 1 \end{array}\right).
\end{aligned}$$

**第（1）问**：由左半部分的行最简形可知 $r(A)=3$，自由未知量的个数为 $4 - 3 = 1$，取 $x_4$ 为自由未知量。同解齐次方程组为
$$x_1 = 5x_4, \qquad x_2 = -4x_4, \qquad x_3 = -3x_4.$$
令 $x_4 = 1$，得 $A\mathbf{x}=\mathbf{0}$ 的一个基础解系为
$$\boldsymbol{\xi} = \begin{pmatrix} 5 \\ -4 \\ -3 \\ 1 \end{pmatrix}.$$

**第（2）问**：设 $B=(\mathbf{b}_1,\mathbf{b}_2,\mathbf{b}_3)$ 为 $4\times 3$ 矩阵，则 $AB=E$ 等价于 $A\mathbf{b}_j=\mathbf{e}_j$（$j=1,2,3$）。在上面的行最简形中令自由未知量 $x_4 = 0$，立即读出三个方程组各自的一个特解：
$$\boldsymbol{\eta}_1 = \begin{pmatrix} 2 \\ -1 \\ -1 \\ 0 \end{pmatrix}, \qquad \boldsymbol{\eta}_2 = \begin{pmatrix} 6 \\ -3 \\ -4 \\ 0 \end{pmatrix}, \qquad \boldsymbol{\eta}_3 = \begin{pmatrix} -1 \\ 1 \\ 1 \\ 0 \end{pmatrix}.$$
将每一列加上齐次通解 $k_j\boldsymbol{\xi}$（其中 $k_1,k_2,k_3$ 为相互独立的任意实数），得到满足 $AB=E$ 的全部矩阵：
$$B = \begin{pmatrix} 2+5k_1 & 6+5k_2 & -1+5k_3 \\ -1-4k_1 & -3-4k_2 & 1-4k_3 \\ -1-3k_1 & -4-3k_2 & 1-3k_3 \\ k_1 & k_2 & k_3 \end{pmatrix}, \qquad k_1,k_2,k_3\in\mathbb{R}.$$

#### 条件变式

- **变式**：是否存在 $4\times 3$ 矩阵 $C$ 使得 $CA = E_4$（$4$ 阶单位矩阵）？答案是不存在。因为 $r(CA)\le r(A)=3 < 4 = r(E_4)$，秩的界限直接封死了左逆的存在性。

---

### 2. 从抽象列向量的线性关系直接读出通解

另一类高频题型并不给出矩阵 $A$ 的具体元素，而是把 $A$ 按列记为 $A=(\boldsymbol{\alpha}_1,\dots,\boldsymbol{\alpha}_n)$，给出列向量之间的若干线性关系。此时回到本章开头的按列视角：
$$A\mathbf{x} = x_1\boldsymbol{\alpha}_1 + x_2\boldsymbol{\alpha}_2 + \cdots + x_n\boldsymbol{\alpha}_n.$$

由此可以直接完成两件事：
- 任何一条零线性组合 $c_1\boldsymbol{\alpha}_1 + \cdots + c_n\boldsymbol{\alpha}_n = \mathbf{0}$，其系数组成的列向量 $(c_1,\dots,c_n)^{\mathrm{T}}$ 就是齐次方程组 $A\mathbf{x}=\mathbf{0}$ 的一个解；
- 任何一条把右端写成列组合的等式 $\mathbf{b} = d_1\boldsymbol{\alpha}_1 + \cdots + d_n\boldsymbol{\alpha}_n$，其系数组成的列向量 $(d_1,\dots,d_n)^{\mathrm{T}}$ 就是非齐次方程组 $A\mathbf{x}=\mathbf{b}$ 的一个特解。

唯一不可省略的验证步骤是**数清维数**：在宣称找到的齐次解构成基础解系之前，必须先由已知条件确定 $r(A)$，从而确定零空间维数 $n - r(A)$，确认手头的线性无关齐次解个数恰好等于 $n - r(A)$。

### 例 4：[2025 年第 16 题](../../chapters/linear-algebra/04-linear-systems.md#q2025-16)（填空题）

**原题**（[在章节题单中查看](../../chapters/linear-algebra/04-linear-systems.md#q2025-16)）：

<img src="../../chapters/bank/2025/q16.png" alt="02 (2025)" width="738" style="display: block; width: 46.11em; max-width: 100%; height: auto; margin: 14px 0;">

**题干表述**：设矩阵 $A=(\boldsymbol{\alpha}_1,\boldsymbol{\alpha}_2,\boldsymbol{\alpha}_3,\boldsymbol{\alpha}_4)$。若 $\boldsymbol{\alpha}_1,\boldsymbol{\alpha}_2,\boldsymbol{\alpha}_3$ 线性无关，且 $\boldsymbol{\alpha}_1+\boldsymbol{\alpha}_2=\boldsymbol{\alpha}_3+\boldsymbol{\alpha}_4$，则方程组 $A\mathbf{x}=\boldsymbol{\alpha}_1+4\boldsymbol{\alpha}_4$ 的通解为______。

#### 分析与推导

1. **确定矩阵的秩与零空间维数**：由 $\boldsymbol{\alpha}_1+\boldsymbol{\alpha}_2=\boldsymbol{\alpha}_3+\boldsymbol{\alpha}_4$ 得 $\boldsymbol{\alpha}_4 = \boldsymbol{\alpha}_1+\boldsymbol{\alpha}_2-\boldsymbol{\alpha}_3$，说明 $\boldsymbol{\alpha}_4$ 可由 $\boldsymbol{\alpha}_1,\boldsymbol{\alpha}_2,\boldsymbol{\alpha}_3$ 线性表出。又已知 $\boldsymbol{\alpha}_1,\boldsymbol{\alpha}_2,\boldsymbol{\alpha}_3$ 线性无关，故它们是 $A$ 的列向量组的一个极大线性无关组，从而 $r(A)=3$。因此，齐次方程组 $A\mathbf{x}=\mathbf{0}$ 的基础解系恰含 $4 - 3 = 1$ 个向量。
2. **读出齐次基础解系**：将已知等式移项整理为
   $$1\cdot\boldsymbol{\alpha}_1 + 1\cdot\boldsymbol{\alpha}_2 + (-1)\cdot\boldsymbol{\alpha}_3 + (-1)\cdot\boldsymbol{\alpha}_4 = \mathbf{0},$$
   即 $A(1,1,-1,-1)^{\mathrm{T}} = \mathbf{0}$。由于零空间是一维的，这个非零向量
   $$\boldsymbol{\xi} = \begin{pmatrix} 1 \\ 1 \\ -1 \\ -1 \end{pmatrix}$$
   就是 $A\mathbf{x}=\mathbf{0}$ 的一个基础解系。
3. **读出非齐次特解并合成通解**：右端向量 $\boldsymbol{\alpha}_1+4\boldsymbol{\alpha}_4$ 直接写成列组合就是
   $$A\begin{pmatrix} 1 \\ 0 \\ 0 \\ 4 \end{pmatrix} = \boldsymbol{\alpha}_1 + 4\boldsymbol{\alpha}_4,$$
   故 $\boldsymbol{\eta}^* = (1,0,0,4)^{\mathrm{T}}$ 是方程组的一个特解。于是所求通解为
   $$\mathbf{x} = \begin{pmatrix} 1 \\ 0 \\ 0 \\ 4 \end{pmatrix} + k\begin{pmatrix} 1 \\ 1 \\ -1 \\ -1 \end{pmatrix}, \qquad k\in\mathbb{R}.$$

注：若先把 $\boldsymbol{\alpha}_4 = \boldsymbol{\alpha}_1+\boldsymbol{\alpha}_2-\boldsymbol{\alpha}_3$ 代入右端，化为 $5\boldsymbol{\alpha}_1+4\boldsymbol{\alpha}_2-4\boldsymbol{\alpha}_3$，由此写出的特解 $(5,4,-4,0)^{\mathrm{T}}$ 与 $(1,0,0,4)^{\mathrm{T}}$ 仅相差 $4\boldsymbol{\xi}$，表示的是完全相同的解集，在阅卷中同等有效。

#### 条件变式

- **变式**：如果把题干中的“$\boldsymbol{\alpha}_1,\boldsymbol{\alpha}_2,\boldsymbol{\alpha}_3$ 线性无关”删去，上述表达式还能称为通解吗？**不能。** 缺少线性无关条件后，只能知道 $r(A)\le 3$，零空间维数 $4-r(A)$ 可能是 $2$、$3$ 甚至 $4$，仅凭单个向量 $\boldsymbol{\xi}=(1,1,-1,-1)^{\mathrm{T}}$ 无法张成整个齐次解空间。

---

## 四、进阶结构：伴随方程、公共解与同解、最小二乘正规方程

在掌握了基础的解集结构后，考研数二还会围绕三类高频进阶结构做延伸考查。它们本质上依然是“秩、零空间与正交性”的自然推论。

### 1. 伴随方程 $A^*\mathbf{x}=\mathbf{0}$ 的解空间

设 $A$ 为 $n$ 阶方阵，伴随矩阵 $A^*$ 满足核心恒等式
$$A^*A = AA^* = |A|E.$$
当 $A$ 不可逆且 $r(A)=n-1$ 时，$|A|=0$，上式变为 $A^*A = O$。按列解读这一乘积：矩阵 $A$ 的每一列 $\boldsymbol{\alpha}_1,\boldsymbol{\alpha}_2,\dots,\boldsymbol{\alpha}_n$ 都满足 $A^*\boldsymbol{\alpha}_j = \mathbf{0}$，也就是说，**$A$ 的全部列向量都是 $A^*\mathbf{x}=\mathbf{0}$ 的解**。

那么 $A^*\mathbf{x}=\mathbf{0}$ 的零空间究竟有多大？由于 $r(A)=n-1$，$A$ 至少有一个非零的 $n-1$ 阶子式，因此 $A^*$ 至少有一个非零元素，即 $r(A^*)\ge 1$。另一方面，由 $A^*A=O$ 和矩阵乘积的秩不等式可得 $r(A^*)+r(A)\le n$，即 $r(A^*)\le n - (n-1) = 1$。两头夹击得出
$$r(A^*) = 1, \qquad \dim\ker(A^*) = n - r(A^*) = n - 1.$$

于是问题简化为：从 $A$ 的 $n$ 个列向量中挑出 $n-1$ 个线性无关的列，它们立刻构成 $A^*\mathbf{x}=\mathbf{0}$ 的基础解系。题干中若给出某个代数余子式 $A_{ij}\neq 0$，它恰好完成了这一定位：$A_{ij}$ 是划去 $A$ 的**第 $i$ 行、第 $j$ 列**后余下的 $n-1$ 阶子式（带符号）。该子式非零，说明删去第 $j$ 列后余下的 $n-1$ 个截短列向量线性无关；而向量组“部分无关则整体必无关”，把被划去的第 $i$ 行补回去后，对应的那 $n-1$ 个完整列向量依然线性无关。

> [!WARNING]
> 利用 $A_{ij}\neq 0$ 挑选 $A$ 的线性无关列时，划去的是**第 $j$ 列**（列下标），而不是第 $i$ 列（行下标）。例如，$A_{12}\neq 0$ 划去的是第 $1$ 行和第 $2$ 列，因此余下线性无关的是第 $1,3,\dots,n$ 列。

### 2. 公共解与同解：子空间的交与相等

设有两个同元齐次线性方程组 $A\mathbf{x}=\mathbf{0}$ 与 $B\mathbf{x}=\mathbf{0}$，记它们的解空间分别为 $S_A$ 与 $S_B$。

- **公共解**：同时满足两个方程组的向量，其全体构成交子空间 $S_A \cap S_B$。计算公共解有两条直接路径：
  1. **联立求解**：把两个系数矩阵上下拼成 $\begin{pmatrix} A \\ B \end{pmatrix}\mathbf{x}=\mathbf{0}$，直接做初等行变换求出基础解系；
  2. **代入求解**：若其中一个方程组（比如 $A\mathbf{x}=\mathbf{0}$）的通解 $\mathbf{x}=k_1\boldsymbol{\xi}_1+\cdots+k_s\boldsymbol{\xi}_s$ 已经求出或容易写出，直接将其代入另一个方程组 $B\mathbf{x}=\mathbf{0}$，解出参数 $k_1,\dots,k_s$ 之间的线性关系，再回代即得公共解。

- **同解**：两个方程组的解空间完全相等，即 $S_A = S_B$。由于交空间满足 $S_A \cap S_B \subseteq S_A$ 且 $S_A \cap S_B \subseteq S_B$，两个有限维子空间相等当且仅当它们与交空间的维数全都相等：
  $$n - r(A) = n - r(B) = n - r\begin{pmatrix} A \\ B \end{pmatrix},$$
  即同解的充要秩判据为
  $$r(A) = r(B) = r\begin{pmatrix} A \\ B \end{pmatrix}.$$
  在实际证明两方程组同解时，这一判据常以更轻便的形式出现：只需先证明单向包含（例如 $A\mathbf{x}=\mathbf{0}$ 的任意解都满足 $B\mathbf{x}=\mathbf{0}$，即 $S_A \subseteq S_B$），再证明两系数矩阵的秩相等（$r(A)=r(B)$，从而 $\dim S_A = \dim S_B$），有限维子空间“包含且同维必相等”，即可断言两方程组同解。

### 3. 无解时的退而求其次：最小二乘与正规方程 $A^{\mathrm{T}}A\mathbf{x}=A^{\mathrm{T}}\mathbf{b}$

当方程组 $A\mathbf{x}=\mathbf{b}$ 无解时，向量 $\mathbf{b}$ 落在列空间 $\mathrm{Col}(A)$ 之外，不存在 $\mathbf{x}$ 使残差 $A\mathbf{x}-\mathbf{b}$ 等于 $\mathbf{0}$。此时最自然的替代目标，是寻找使误差长度平方 $\|A\mathbf{x}-\mathbf{b}\|^2$ 最小的 $\mathbf{x}$（称为最小二乘解）。

从几何上看，列空间 $\mathrm{Col}(A)$ 中距离 $\mathbf{b}$ 最近的点 $\hat{\mathbf{b}}=A\mathbf{x}$，正是 $\mathbf{b}$ 在 $\mathrm{Col}(A)$ 上的**正交投影**。投影的特征是残差向量 $\mathbf{b}-A\mathbf{x}$ 与 $A$ 的每一列都正交，写成矩阵形式就是
$$A^{\mathrm{T}}(\mathbf{b}-A\mathbf{x}) = \mathbf{0} \iff A^{\mathrm{T}}A\mathbf{x} = A^{\mathrm{T}}\mathbf{b}.$$
这个方程组称为原方程组的**正规方程组**。它有两条贯穿考研计算与证明的基本性质：

1. **齐次同解与秩不变**：$A^{\mathrm{T}}A\mathbf{x}=\mathbf{0}$ 与 $A\mathbf{x}=\mathbf{0}$ 同解，从而 $r(A^{\mathrm{T}}A)=r(A)$。证明非常简洁：若 $A\mathbf{x}=\mathbf{0}$，显然有 $A^{\mathrm{T}}A\mathbf{x}=\mathbf{0}$；反之，若 $A^{\mathrm{T}}A\mathbf{x}=\mathbf{0}$，两边左乘 $\mathbf{x}^{\mathrm{T}}$ 得
   $$\mathbf{x}^{\mathrm{T}}A^{\mathrm{T}}A\mathbf{x} = (A\mathbf{x})^{\mathrm{T}}(A\mathbf{x}) = \|A\mathbf{x}\|^2 = 0,$$
   从而 $A\mathbf{x}=\mathbf{0}$。两齐次方程组解空间相同，故 $r(A^{\mathrm{T}}A)=r(A)$。
2. **永远有解**：即使原方程组 $A\mathbf{x}=\mathbf{b}$ 无解，正规方程组 $A^{\mathrm{T}}A\mathbf{x}=A^{\mathrm{T}}\mathbf{b}$ 也**恒有解**。几何上，任何向量在子空间上的正交投影总是存在的；代数上，一方面 $r(A^{\mathrm{T}}A) \le r(A^{\mathrm{T}}A\mid A^{\mathrm{T}}\mathbf{b})$，另一方面
   $$r(A^{\mathrm{T}}A\mid A^{\mathrm{T}}\mathbf{b}) = r\big(A^{\mathrm{T}}(A\mid\mathbf{b})\big) \le r(A^{\mathrm{T}}) = r(A) = r(A^{\mathrm{T}}A),$$
   由此必有 $r(A^{\mathrm{T}}A)=r(A^{\mathrm{T}}A\mid A^{\mathrm{T}}\mathbf{b})$。当 $A$ 列满秩（$r(A)=n$）时，$A^{\mathrm{T}}A$ 可逆，最小二乘解唯一；当 $r(A)<n$ 时，正规方程组有无穷多解。

---

## 五、真题回练与掌握标准

下面两道真题分别对应第四节中的伴随方程 $A^*\mathbf{x}=\mathbf{0}$ 与正规方程 $A^{\mathrm{T}}A\mathbf{x}=A^{\mathrm{T}}\boldsymbol{\beta}$，建议先独立写出完整推导，再展开核对。

### 1. 真题回练一：[2020 年第 7 题](../../chapters/linear-algebra/04-linear-systems.md#q2020-7)（选择题）

<img src="../../chapters/bank/2020/q07.png" alt="04 (2020)" width="722" style="display: block; width: 45.11em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>点击核对思路与答案</summary>

1. **定 $r(A^*)$ 与零空间维数**：$A$ 为 $4$ 阶不可逆矩阵，故 $|A|=0$ 且 $r(A)\le 3$；又代数余子式 $A_{12}\neq 0$，说明 $A$ 存在非零的 $3$ 阶子式，故 $r(A)\ge 3$。于是 $r(A)=3$，从而 $r(A^*)=1$，方程组 $A^*\mathbf{x}=\mathbf{0}$ 的基础解系含 $4 - 1 = 3$ 个线性无关的解向量。
2. **找解向量**：由 $A^*A = |A|E = O$ 可知，$A$ 的全部列向量 $\boldsymbol{\alpha}_1,\boldsymbol{\alpha}_2,\boldsymbol{\alpha}_3,\boldsymbol{\alpha}_4$ 都是 $A^*\mathbf{x}=\mathbf{0}$ 的解。
3. **用 $A_{12}\neq 0$ 锁定 $3$ 个线性无关列**：$A_{12}$ 是划去 $A$ 的**第 $1$ 行、第 $2$ 列**后余下的 $3$ 阶子式（带符号），其非零说明第 $1,3,4$ 列对应的 $3$ 维截短向量线性无关，从而完整列向量 $\boldsymbol{\alpha}_1,\boldsymbol{\alpha}_3,\boldsymbol{\alpha}_4$ 线性无关，构成 $A^*\mathbf{x}=\mathbf{0}$ 的基础解系。
4. **答案**：**（C）**（$\mathbf{x} = k_1\boldsymbol{\alpha}_1 + k_2\boldsymbol{\alpha}_3 + k_3\boldsymbol{\alpha}_4$，其中 $k_1,k_2,k_3$ 为任意常数）。

</details>

### 2. 真题回练二：[2016 年第 22 题](../../chapters/linear-algebra/04-linear-systems.md#q2016-22)（解答题，满分 11 分）

<img src="../../chapters/bank/2016/q22.png" alt="06 (2016)" width="615" style="display: block; width: 38.46em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>点击核对思路与答案</summary>

- **第（1）问**：对增广矩阵 $(A\mid\boldsymbol{\beta})$ 做初等行变换：
  $$\begin{aligned}
  \left(\begin{array}{ccc|c} 1 & 1 & 1-a & 0 \\ 1 & 0 & a & 1 \\ a+1 & 1 & a+1 & 2a-2 \end{array}\right)
  &\xrightarrow[r_3-(a+1)r_1]{r_2-r_1} \left(\begin{array}{ccc|c} 1 & 1 & 1-a & 0 \\ 0 & -1 & 2a-1 & 1 \\ 0 & -a & a^2+a & 2a-2 \end{array}\right) \\
  &\xrightarrow{r_3-ar_2} \left(\begin{array}{ccc|c} 1 & 1 & 1-a & 0 \\ 0 & -1 & 2a-1 & 1 \\ 0 & 0 & -a(a-2) & a-2 \end{array}\right).
  \end{aligned}$$
  方程组 $A\mathbf{x}=\boldsymbol{\beta}$ 无解当且仅当 $-a(a-2)=0$ 且 $a-2\neq 0$，解得 **$a = 0$**（注意当 $a=2$ 时最后一行全为零，方程组有无穷多解，必须排除）。

- **第（2）问**：将 $a=0$ 代入，得
  $$A = \begin{pmatrix} 1 & 1 & 1 \\ 1 & 0 & 0 \\ 1 & 1 & 1 \end{pmatrix}, \qquad \boldsymbol{\beta} = \begin{pmatrix} 0 \\ 1 \\ -2 \end{pmatrix}.$$
  计算正规方程组的系数矩阵与右端向量：
  $$A^{\mathrm{T}}A = \begin{pmatrix} 3 & 2 & 2 \\ 2 & 2 & 2 \\ 2 & 2 & 2 \end{pmatrix}, \qquad A^{\mathrm{T}}\boldsymbol{\beta} = \begin{pmatrix} -1 \\ -2 \\ -2 \end{pmatrix}.$$
  对增广矩阵 $(A^{\mathrm{T}}A\mid A^{\mathrm{T}}\boldsymbol{\beta})$ 施以初等行变换化为行最简形：
  $$\left(\begin{array}{ccc|c} 3 & 2 & 2 & -1 \\ 2 & 2 & 2 & -2 \\ 2 & 2 & 2 & -2 \end{array}\right) \xrightarrow[r_3-r_2]{r_1-r_2} \left(\begin{array}{ccc|c} 1 & 0 & 0 & 1 \\ 2 & 2 & 2 & -2 \\ 0 & 0 & 0 & 0 \end{array}\right) \xrightarrow{\frac{1}{2}r_2 - r_1} \left(\begin{array}{ccc|c} 1 & 0 & 0 & 1 \\ 0 & 1 & 1 & -2 \\ 0 & 0 & 0 & 0 \end{array}\right).$$
  取自由未知量 $x_3 = k$（$k\in\mathbb{R}$），得 $x_1 = 1$，$x_2 = -2 - k$，因此通解为
  $$\mathbf{x} = \begin{pmatrix} 1 \\ -2 \\ 0 \end{pmatrix} + k\begin{pmatrix} 0 \\ -1 \\ 1 \end{pmatrix}, \qquad k\in\mathbb{R}.$$
  （这正是第四节性质的直接体现：原方程组 $A\mathbf{x}=\boldsymbol{\beta}$ 虽然无解，但正规方程组 $A^{\mathrm{T}}A\mathbf{x}=A^{\mathrm{T}}\boldsymbol{\beta}$ 仍有解，且因 $r(A^{\mathrm{T}}A)=r(A)=2 < 3$ 而有无穷多个最小二乘解。）

</details>

### 掌握标准

合上讲义，面对一道新的线性方程组试题时，能够独立做到以下五点即达到掌握要求：

1. **含参方阵分界讨论**：先由 $|A|=0$ 找出全部奇异参数值，再把每一个奇异根分别代回增广矩阵 $(A\mid\mathbf{b})$，准确区分“无解”与“无穷多解”，并将“存在两个不同解”准确等价转化为 $r(A)=r(A\mid\mathbf{b})<n$；
2. **矩阵方程按列求解**：遇到 $AB=E$ 型方程时，通过 $(A\mid E)$ 一次化行最简形同时读出基础解系与各列特解，并为每一列分配相互独立的自由参数；
3. **抽象列关系直读通解**：先确定 $r(A)$ 与基础解系维数 $n-r(A)$，再由列向量线性关系直接写出齐次基础解系与非齐次特解；
4. **伴随方程解空间识别**：能由 $A^*A=|A|E$ 与 $r(A)=n-1\implies r(A^*)=1$ 得出解空间维数为 $n-1$，并依据 $A_{ij}\neq 0$ 准确划去第 $j$ 列找到 $n-1$ 个线性无关列；
5. **公共解、同解与正规方程**：会用联立或代入法求公共解，会用“包含 + 等秩”证明同解，并理解正规方程 $A^{\mathrm{T}}A\mathbf{x}=A^{\mathrm{T}}\mathbf{b}$ 恒有解且与 $A\mathbf{x}=\mathbf{0}$ 共享零空间的几何与代数原因。
