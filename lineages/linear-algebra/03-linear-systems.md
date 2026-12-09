# 线性方程组解的结构与公共解同解

> 章节定位：[线性方程组](../../chapters/linear-algebra/04-linear-systems.md) · 返回 [知识脉络总览](../README.md)

线性方程组 $A\mathbf{x}=\mathbf{b}$ 是连接矩阵运算、向量空间与特征值理论的枢纽。对 $m\times n$ 矩阵 $A=(\boldsymbol{\alpha}_1,\boldsymbol{\alpha}_2,\dots,\boldsymbol{\alpha}_n)$，方程 $A\mathbf{x}=\mathbf{b}$ 有两种互补视角：按行看，每一行是一条超平面约束，解集是约束的交集；按列看，

$$A\mathbf{x} = x_1\boldsymbol{\alpha}_1 + x_2\boldsymbol{\alpha}_2 + \cdots + x_n\boldsymbol{\alpha}_n = \mathbf{b},$$

方程有解当且仅当右端向量 $\mathbf{b}$ 落在 $A$ 的列空间 $\operatorname{Col}A$ 内。抓牢这一结构，齐次零空间、非齐次平移、矩阵方程、伴随方程、公共解同解与正规方程便串成一条完整脉络。

---

## 一、齐次零空间 $\operatorname{Nul}A$ 与自由变量 $n - r(A)$

齐次方程组 $A\mathbf{x}=\mathbf{0}$ 的全体解对加法和数乘封闭（若 $A\mathbf{x}_1=\mathbf{0}, A\mathbf{x}_2=\mathbf{0}$，则 $A(k_1\mathbf{x}_1+k_2\mathbf{x}_2)=\mathbf{0}$），构成 $\mathbb{R}^n$ 的子空间，称为 $A$ 的**零空间**（或解空间）$\operatorname{Nul}A$。

初等行变换等价于对原方程做可逆线性组合，不改变解集。把 $A$ 化为行最简形后，出现 $r = r(A)$ 个非零行：每个首非零元所在列称为**主元列**（对应**主未知量**），其余 $n - r(A)$ 列称为**自由列**（对应**自由未知量**）。行最简形把每个主未知量唯一地表示为自由未知量的线性组合；依次令第 $i$ 个自由未知量取 $1$、其余自由未知量取 $0$，就得到 $n - r(A)$ 个解向量 $\boldsymbol{\xi}_1,\dots,\boldsymbol{\xi}_{n-r}$。它们在自由位置上构成单位矩阵，因而必然线性无关且能表出全体解，即**基础解系**，也是 $\operatorname{Nul}A$ 的一组基：

$$\dim\operatorname{Nul}A = n - r(A), \qquad \mathbf{x} = k_1\boldsymbol{\xi}_1 + \cdots + k_{n-r}\boldsymbol{\xi}_{n-r}\quad (k_i\in\mathbb{R}).$$

以 $A=\begin{pmatrix}1 & 2 & -1 \\ 0 & 0 & 0\end{pmatrix}$ 为例，矩阵只有 $1$ 个主元列（第 $1$ 列），$n-r(A)=3-1=2$ 个自由未知量 $x_2,x_3$。由 $x_1=-2x_2+x_3$，分别取 $(x_2,x_3)=(1,0)$ 与 $(0,1)$，即得二维零空间的一组基 $\boldsymbol{\xi}_1=(-2,1,0)^{\mathrm{T}}$、$\boldsymbol{\xi}_2=(1,0,1)^{\mathrm{T}}$。

- **列满秩判别**：$A\mathbf{x}=\mathbf{0}$ 只有零解 $\iff \dim\operatorname{Nul}A = 0 \iff r(A) = n$；$A\mathbf{x}=\mathbf{0}$ 有非零解 $\iff r(A) < n$。

---

## 二、非齐次平移结构与解的判定

对非齐次方程组 $A\mathbf{x}=\mathbf{b}$，将 $\mathbf{b}$ 拼入构成增广矩阵 $(A\mid\mathbf{b})$。向量 $\mathbf{b}\in\operatorname{Col}A$ 当且仅当拼入 $\mathbf{b}$ 后列空间维数不增加，即 $r(A)=r(A\mid\mathbf{b})$（行阶梯形中不出现 $(0,\dots,0\mid c)$ 且 $c\neq 0$ 的矛盾行）。

若存在特解 $\boldsymbol{\eta}^*$ 满足 $A\boldsymbol{\eta}^*=\mathbf{b}$，则任意解 $\mathbf{x}$ 与之作差满足 $A(\mathbf{x}-\boldsymbol{\eta}^*)=\mathbf{b}-\mathbf{b}=\mathbf{0}$，即任意两解之差落在 $\operatorname{Nul}A$ 中；反之，把 $\operatorname{Nul}A$ 中任意向量加到 $\boldsymbol{\eta}^*$ 上仍满足 $A(\boldsymbol{\eta}^*+\mathbf{x}_h)=\mathbf{b}$。于是解集是零空间沿 $\boldsymbol{\eta}^*$ 的一次**整体平移**：

$$\mathbf{x} = \boldsymbol{\eta}^* + k_1\boldsymbol{\xi}_1 + \cdots + k_{n-r}\boldsymbol{\xi}_{n-r}\qquad (k_i\in\mathbb{R}).$$

由此完整给出三类解的存在唯一性准则：

- **无解**：$r(A) < r(A\mid\mathbf{b})$（$\mathbf{b}\notin\operatorname{Col}A$）；
- **有唯一解**：$r(A) = r(A\mid\mathbf{b}) = n$（$\operatorname{Nul}A=\{\mathbf{0}\}$，解集为单点 $\boldsymbol{\eta}^*$）；
- **有无穷多解**：$r(A) = r(A\mid\mathbf{b}) < n$（$\dim\operatorname{Nul}A \ge 1$，解集为过 $\boldsymbol{\eta}^*$ 的仿射子空间）。

> [!IMPORTANT]
> **“存在两个不同解”的精确等价翻译**：若 $\boldsymbol{\eta}_1\neq\boldsymbol{\eta}_2$ 均为 $A\mathbf{x}=\mathbf{b}$ 的解，则 $\boldsymbol{\eta}_1-\boldsymbol{\eta}_2\neq\mathbf{0}$ 属于 $\operatorname{Nul}A$，从而 $\boldsymbol{\eta}_1+k(\boldsymbol{\eta}_1-\boldsymbol{\eta}_2)$ 对一切实数 $k$ 都是解。故“存在两个不同解”完全等价于“有无穷多解”，即 $r(A)=r(A\mid\mathbf{b})<n$。

> [!WARNING]
> **含参方阵方程组的奇异边界**：当 $A$ 为 $n$ 阶方阵时，$|A|\neq 0$ 必有唯一解 $\mathbf{x}=A^{-1}\mathbf{b}$；只有 $|A|=0$ 才可能无解或无穷多解。求出 $|A|=0$ 的全部参数根后，**不能直接凭经验舍根或断定无穷多解**，必须把每个奇异根分别代回增广矩阵 $(A\mid\mathbf{b})$，逐一检查是否出现矛盾行。

例如，对 $\begin{pmatrix}1 & 1 \\ a & 1\end{pmatrix}\mathbf{x}=\begin{pmatrix}1 \\ b\end{pmatrix}$，先算行列式得 $1-a=0 \implies a=1$。当 $a\neq 1$ 时必有唯一解；代入奇异根 $a=1$ 后，增广阵化为 $\left(\begin{array}{cc|c}1 & 1 & 1 \\ 0 & 0 & b-1\end{array}\right)$，立刻分出两支：$b=1$ 时无穷多解，$b\neq 1$ 时矛盾无解。

---

## 三、按列拆解矩阵方程 $AB=E$ 与抽象列关系

### 1. 矩阵方程 $AB=E$ 与 $AB=C$ 的按列视角

设 $A$ 为 $m\times n$ 矩阵，$B=(\mathbf{b}_1,\dots,\mathbf{b}_p)$，$C=(\mathbf{c}_1,\dots,\mathbf{c}_p)$。按列分块后，矩阵方程 $AB=C$ 完全等价于 $p$ 个共享系数矩阵 $A$ 的非齐次方程组：

$$A\mathbf{b}_j = \mathbf{c}_j \qquad (j=1,2,\dots,p).$$

因此 $AB=C$ 有解 $\iff$ 每列 $\mathbf{c}_j\in\operatorname{Col}A \iff r(A)=r(A\mid C)$（等价地，$A$ 的所有行线性关系在 $C$ 中同步成立）。

特别地，当 $m < n$ 且求满足 $AB = E_m$ 的 $n\times m$ 矩阵 $B$ 时，将大增广矩阵 $(A\mid E_m)$ **一次性**化为行最简形。若 $r(A)=m$（行满秩），左半部分同时给出 $\operatorname{Nul}A$ 的基础解系 $\boldsymbol{\xi}_1,\dots,\boldsymbol{\xi}_{n-m}$，右半部分在令全部自由变量取 $0$ 后直接读出各列特解 $\boldsymbol{\eta}_1,\dots,\boldsymbol{\eta}_m$，每列分别加上齐次通解即得全部 $B$。

例如，设 $A=\begin{pmatrix}1 & 0 & 1 \\ 0 & 1 & 2\end{pmatrix}$，它本身已是行最简形，故 $(A\mid E_2)=\left(\begin{array}{ccc|cc}1 & 0 & 1 & 1 & 0 \\ 0 & 1 & 2 & 0 & 1\end{array}\right)$。由此直接读出齐次基础解系 $\boldsymbol{\xi}=(-1,-2,1)^{\mathrm{T}}$ 及两列特解 $\boldsymbol{\eta}_1=(1,0,0)^{\mathrm{T}},\,\boldsymbol{\eta}_2=(0,1,0)^{\mathrm{T}}$，从而全部右逆为

$$B = \begin{pmatrix}1-k_1 & -k_2 \\ -2k_1 & 1-2k_2 \\ k_1 & k_2\end{pmatrix}\qquad (k_1,k_2\in\mathbb{R}).$$

> [!WARNING]
> 求解 $AB=E_m$ 时，每一列 $\mathbf{b}_j = \boldsymbol{\eta}_j + \sum_{i=1}^{n-m} k_{ij}\boldsymbol{\xi}_i$ 对应各自独立的方程 $A\mathbf{b}_j=\mathbf{e}_j$，各列的自由参数 $k_{ij}$ 必须**相互独立**（如上例中的 $k_1,k_2$），绝不能整块矩阵共用同一组自由参数。此外，当 $m<n$ 且 $r(A)=m$ 时，$A$ 有无穷多个右逆 $B$，但不存在左逆 $C$ 使 $CA=E_n$（因为 $r(CA)\le r(A)=m<n$）。

### 2. 从抽象列向量线性关系直接读出通解

当题设给出 $A=(\boldsymbol{\alpha}_1,\dots,\boldsymbol{\alpha}_n)$ 的列关系时，回到 $A\mathbf{x}=\sum_{j=1}^n x_j\boldsymbol{\alpha}_j$：

- 任何零线性组合 $\sum_{j=1}^n c_j\boldsymbol{\alpha}_j=\mathbf{0}$ 直接给出 $\mathbf{c}=(c_1,\dots,c_n)^{\mathrm{T}}\in\operatorname{Nul}A$；
- 任何表出式 $\mathbf{b}=\sum_{j=1}^n d_j\boldsymbol{\alpha}_j$ 直接给出特解 $\boldsymbol{\eta}^*=(d_1,\dots,d_n)^{\mathrm{T}}$。

唯一不可省略的验证是**核对维数**：必须先确定 $r(A)$ 从而定出 $\dim\operatorname{Nul}A = n - r(A)$，确认找到的线性无关齐次解个数恰好等于 $n - r(A)$，才能合成为通解。

---

## 四、伴随方程、公共解同解与正规方程

### 1. 伴随方程 $A^*\mathbf{x}=\mathbf{0}$ 的解空间

对 $n$ 阶不可逆矩阵 $A$，当 $r(A)=n-1$ 时：由 $|A|=0$ 得 $A^*A=|A|E=O$，按列看即 $A$ 的每一列 $\boldsymbol{\alpha}_j$ 都满足 $A^*\boldsymbol{\alpha}_j=\mathbf{0}$（全部列都在 $\operatorname{Nul}(A^*)$ 内）。同时，$r(A)=n-1$ 保证 $A$ 存在非零 $n-1$ 阶子式，故 $r(A^*)\ge 1$；再由 $A^*A=O$ 得 $r(A^*)+r(A)\le n$，两头夹击得

$$r(A^*) = 1 \implies \dim\operatorname{Nul}(A^*) = n - r(A^*) = n - 1.$$

于是只需从 $A$ 的 $n$ 列中挑出 $n-1$ 个线性无关的列，就构成 $A^*\mathbf{x}=\mathbf{0}$ 的基础解系。

> [!WARNING]
> 若已知某个代数余子式 $A_{ij}\neq 0$，它是划去第 $i$ 行、**第 $j$ 列**后的 $n-1$ 阶子式（带符号）非零，说明去掉第 $j$ 列后余下的 $n-1$ 个截短列线性无关，从而补回第 $i$ 行后的完整列向量（除 $\boldsymbol{\alpha}_j$ 外的其余 $n-1$ 列）线性无关。注意划去的是**列下标 $j$**，切勿误划第 $i$ 列。

### 2. 公共解与同解：子空间的交与相等

设同元齐次方程组 $A\mathbf{x}=\mathbf{0}$ 与 $B\mathbf{x}=\mathbf{0}$ 的解空间分别为 $S_A, S_B$：

- **公共解（$S_A \cap S_B$）**：要么把两矩阵上下拼接为 $\begin{pmatrix}A\\B\end{pmatrix}\mathbf{x}=\mathbf{0}$ 联立消元；要么将其中一个方程组的通解 $\mathbf{x}=k_1\boldsymbol{\xi}_1+\cdots+k_s\boldsymbol{\xi}_s$ 代入另一个方程组，解出参数 $k_i$ 的约束关系再回代。
- **同解（$S_A = S_B$）**：由于 $S_A \cap S_B$ 同时包含于 $S_A$ 和 $S_B$，有限维子空间相等当且仅当维数全相等，即

$$r(A) = r(B) = r\begin{pmatrix}A\\B\end{pmatrix}.$$

  证明两方程组同解时，常采用更轻便的“**单向包含 + 等秩**”路线：先证 $S_A\subseteq S_B$（由 $A\mathbf{x}=\mathbf{0}$ 推出 $B\mathbf{x}=\mathbf{0}$），再证 $r(A)=r(B)$（即 $\dim S_A=\dim S_B$），从而 $S_A=S_B$。

### 3. 无解时的最小二乘：正规方程 $A^{\mathrm{T}}A\mathbf{x}=A^{\mathrm{T}}\mathbf{b}$

当 $A\mathbf{x}=\mathbf{b}$ 无解（$\mathbf{b}\notin\operatorname{Col}A$）时，退而寻找使误差平方 $\|A\mathbf{x}-\mathbf{b}\|^2$ 最小的**最小二乘解**。几何上，$\operatorname{Col}A$ 中距离 $\mathbf{b}$ 最近的点 $A\mathbf{x}$ 是 $\mathbf{b}$ 在 $\operatorname{Col}A$ 上的正交投影，其特征是残差 $\mathbf{b}-A\mathbf{x}$ 与 $A$ 的每一列正交：

$$A^{\mathrm{T}}(\mathbf{b}-A\mathbf{x}) = \mathbf{0} \iff A^{\mathrm{T}}A\mathbf{x} = A^{\mathrm{T}}\mathbf{b}.$$

例如，方程组 $\begin{pmatrix}1\\1\end{pmatrix}x=\begin{pmatrix}1\\3\end{pmatrix}$ 无解，正规方程 $A^{\mathrm{T}}Ax=A^{\mathrm{T}}\mathbf{b}$ 给出 $2x=4 \implies x=2$，此时投影点 $A\mathbf{x}=(2,2)^{\mathrm{T}}$，残差 $\mathbf{b}-A\mathbf{x}=(-1,1)^{\mathrm{T}}$ 恰与列向量 $(1,1)^{\mathrm{T}}$ 正交。一般地，正规方程组有两条核心性质：

- **齐次同解与秩不变**：$\operatorname{Nul}(A^{\mathrm{T}}A)=\operatorname{Nul}A$，因而 $r(A^{\mathrm{T}}A)=r(A)$。（由 $A^{\mathrm{T}}A\mathbf{x}=\mathbf{0}$ 左乘 $\mathbf{x}^{\mathrm{T}}$ 得 $\|A\mathbf{x}\|^2=0 \implies A\mathbf{x}=\mathbf{0}$。）
- **永远相容**：由于 $r(A^{\mathrm{T}}A)\le r(A^{\mathrm{T}}A\mid A^{\mathrm{T}}\mathbf{b})=r\big(A^{\mathrm{T}}(A\mid\mathbf{b})\big)\le r(A^{\mathrm{T}})=r(A)=r(A^{\mathrm{T}}A)$，必有 $r(A^{\mathrm{T}}A)=r(A^{\mathrm{T}}A\mid A^{\mathrm{T}}\mathbf{b})$。列满秩（$r(A)=n$）时 $A^{\mathrm{T}}A$ 可逆，有唯一最小二乘解；$r(A)<n$ 时有无穷多解。

---

## 关联真题归拢

- [2026 年第 9 题](../../chapters/linear-algebra/04-linear-systems.md#q2026-9)（[冲刺快解](../../sprint10/2026.md)）：矩阵方程 $AB=C$ 的存在性与行线性关系同步传递。
- [2025 年第 16 题](../../chapters/linear-algebra/04-linear-systems.md#q2025-16)（[冲刺快解](../../sprint10/2025.md)）：由抽象列向量线性关系先定 $r(A)$ 与 $\dim\operatorname{Nul}A$，再直读特解与通解。
- [2022 年第 9 题](../../chapters/linear-algebra/04-linear-systems.md#q2022-9)（[冲刺快解](../../sprint10/2022.md)）：含参方阵方程组以 $|A|=0$ 分界，逐一检验奇异分支是否矛盾。
- [2020 年第 7 题](../../chapters/linear-algebra/04-linear-systems.md#q2020-7)：$r(A)=n-1$ 时伴随方程 $A^*\mathbf{x}=\mathbf{0}$ 的维数判定与利用 $A_{12}\neq 0$ 选基。
- [2017 年第 22 题](../../chapters/linear-algebra/04-linear-systems.md#q2017-22)：结合特征值定秩 $r(A)$ 后，由列关系直读通解。
- [2016 年第 22 题](../../chapters/linear-algebra/04-linear-systems.md#q2016-22)：含参方程组无解判定，以及无解情形下正规方程 $A^{\mathrm{T}}A\mathbf{x}=A^{\mathrm{T}}\boldsymbol{\beta}$ 的求解。
- [2014 年第 22 题](../../chapters/linear-algebra/04-linear-systems.md#q2014-22)：一次性行变换 $(A\mid E)$ 求齐次基础解系及 $AB=E$ 的全部右逆（各列独立自由参数）。
- [2012 年第 22 题](../../chapters/linear-algebra/04-linear-systems.md#q2012-22)：先令 $|A|=0$ 锁定参数候选，再回代 $(A\mid\mathbf{b})$ 筛除无解分支并求通解。
- [2011 年第 8 题](../../chapters/linear-algebra/04-linear-systems.md#q2011-8)：结合 $A\mathbf{x}=\mathbf{0}$ 的基础解系锁定 $r(A^*)=1$ 与列相关关系，确定 $A^*\mathbf{x}=\mathbf{0}$ 基础解系。
- [2010 年第 22 题](../../chapters/linear-algebra/04-linear-systems.md#q2010-22)：“存在两个不同解”转化为无穷多解，逐一代入 $|A|=0$ 根求参数与通解。
