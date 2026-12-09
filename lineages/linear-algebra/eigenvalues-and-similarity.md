# 特征值、特征向量与相似对角化

> 章节定位：[特征值、特征向量与相似矩阵](../../chapters/linear-algebra/05-eigenvalues-similarity.md) · 返回 [知识脉络总览](../README.md)

把 $n$ 阶矩阵 $A$ 看作 $\mathbb{R}^n$（或 $\mathbb{C}^n$）上的线性变换，在标准坐标基下计算高次幂 $A^k\mathbf{x}$ 时，各分量相互耦合。本章的核心线索是：**寻找在 $A$ 作用下只发生伸缩的不变方向，并尝试用这些方向重构一组坐标基，使变换简化为对角伸缩**；当不变方向不够凑成一组基时，再用特征矩阵的秩刻画相似不变量。

---

## 一、不变方向 $A\mathbf{x}=\lambda\mathbf{x}$、特征方程与快速结构

### 1. 不变方向与特征方程

先看一个 $2\times 2$ 矩阵 $A=\begin{pmatrix}3 & 1 \\ 0 & 2\end{pmatrix}$：它把一般向量 $(1,1)^{\mathrm{T}}$ 映为 $(4,2)^{\mathrm{T}}$，方向发生偏转；但对 $\mathbf{v}_1=(1,0)^{\mathrm{T}}$ 与 $\mathbf{v}_2=(1,-1)^{\mathrm{T}}$，却有

$$A\mathbf{v}_1 = 3\mathbf{v}_1, \qquad A\mathbf{v}_2 = 2\mathbf{v}_2,$$

方向留在原直线上，只发生了数乘伸缩。一般地，若存在数 $\lambda$ 与**非零向量** $\mathbf{x}$ 满足

$$A\mathbf{x} = \lambda\mathbf{x} \iff (\lambda E - A)\mathbf{x} = \mathbf{0},$$

则称 $\lambda$ 为 $A$ 的特征值，$\mathbf{x}$ 为对应于 $\lambda$ 的特征向量（要求 $\mathbf{x}\neq\mathbf{0}$，是因为零向量不携带方向信息）。齐次方程组 $(\lambda E - A)\mathbf{x}=\mathbf{0}$ 存在非零解当且仅当**特征方程**成立：

$$|\lambda E - A| = 0.$$

先求特征方程的根 $\lambda_i$，再代回 $(\lambda_i E - A)\mathbf{x}=\mathbf{0}$ 求基础解系，即得属于 $\lambda_i$ 的全部特征向量（基础解系的非零线性组合）。

> [!IMPORTANT]
> **已知特征向量逆向代入**：当题目已经给出具体特征向量 $\boldsymbol{\alpha}$ 求矩阵参数时，不要去展开 $|\lambda E - A|=0$，直接代入定义式 $A\boldsymbol{\alpha}=\lambda\boldsymbol{\alpha}$。选取不含参数且 $\boldsymbol{\alpha}$ 对应分量非零的行直接读出 $\lambda$，再回代其余行求未知参数，并用多余的无参分量做一致性检验。

### 2. 迹与行列式的特征值含义

将特征多项式分解为一次因式 $|\lambda E - A| = \prod_{i=1}^n (\lambda - \lambda_i)$，比较 $\lambda^{n-1}$ 项系数与常数项（取 $\lambda=0$），立刻得到

$$\sum_{i=1}^n \lambda_i = \operatorname{tr}(A), \qquad \prod_{i=1}^n \lambda_i = |A|.$$

这不仅说明 $|A|=0 \iff 0$ 是 $A$ 的特征值（存在非零方向被压扁为零），也是算出全部特征值后不可或缺的口算复核工具。

### 3. 三类免展开结构与矩阵多项式 $f(A)$

- **秩 $1$ 矩阵 $A=\boldsymbol{\alpha}\boldsymbol{\beta}^{\mathrm{T}}$**（$\boldsymbol{\alpha},\boldsymbol{\beta}$ 为非零 $n$ 维列向量）：由 $r(A)=1$ 知 $\dim\operatorname{Nul}A = n-1$，故 $0$ 至少是 $n-1$ 重特征值；剩下的特征值由迹立刻确定为 $\lambda_1 = \operatorname{tr}(A) = \boldsymbol{\beta}^{\mathrm{T}}\boldsymbol{\alpha}$。当 $\boldsymbol{\beta}^{\mathrm{T}}\boldsymbol{\alpha}\neq 0$ 时，$A\boldsymbol{\alpha}=(\boldsymbol{\beta}^{\mathrm{T}}\boldsymbol{\alpha})\boldsymbol{\alpha}$，$\boldsymbol{\alpha}$ 即为对应特征向量。例如 $A=\begin{pmatrix}1\\2\end{pmatrix}(3,-1)=\begin{pmatrix}3&-1\\6&-2\end{pmatrix}$ 的特征值不需展开行列式，直接读出为 $0$ 与 $\operatorname{tr}(A)=1$。
- **分块三角矩阵**：若 $A=\begin{pmatrix}A_{11}&O\\A_{21}&A_{22}\end{pmatrix}$ 或 $\begin{pmatrix}A_{11}&A_{12}\\O&A_{22}\end{pmatrix}$（$A_{11},A_{22}$ 为方阵），则 $|\lambda E - A| = |\lambda E - A_{11}|\cdot|\lambda E - A_{22}|$，全部特征值恰好是主对角子块特征值的合并（含重数）。
- **矩阵多项式 $f(A)$**：由 $A\mathbf{x}=\lambda\mathbf{x}$ 反复左乘 $A$ 得 $A^k\mathbf{x}=\lambda^k\mathbf{x}$，故对任意多项式 $f(t)$ 有

$$f(A)\mathbf{x} = f(\lambda)\mathbf{x}.$$

  当 $A$ 可逆（$\lambda\neq 0$）时，还成立 $A^{-1}\mathbf{x}=\lambda^{-1}\mathbf{x}$ 与 $A^*\mathbf{x}=\frac{|A|}{\lambda}\mathbf{x}$，特征向量均保持不变。此外，若 $A$ 满足多项式方程 $g(A)=O$，则 $A$ 的一切特征值必为 $g(\lambda)=0$ 的根；注意这只约束特征值的候选范围，本身并不保证重根能否对角化（例如非零矩阵 $N=\begin{pmatrix}0&1\\0&0\end{pmatrix}$ 满足 $N^2=O$，特征值全为 $0$，但不可对角化）。

---

## 二、换基对角化：$P^{-1}AP=\Lambda \iff AP=P\Lambda$

若存在可逆矩阵 $P$ 使 $P^{-1}AP=\Lambda=\operatorname{diag}(\lambda_1,\dots,\lambda_n)$，则 $A=P\Lambda P^{-1}$ 从而 $A^k=P\Lambda^k P^{-1}$；求高次幂 $A^k$ 时，除了直接算 $P\Lambda^k P^{-1}$，也常利用特征多项式或零化多项式做余式降次（把 $t^k$ 除以特征多项式或无重根零化多项式，代入各特征值定出余式系数）。把 $P^{-1}AP=\Lambda$ 两端左乘 $P$，并将 $P=(\mathbf{p}_1,\dots,\mathbf{p}_n)$ 按列分块，立刻看清其几何与代数本质：

$$AP = P\Lambda \iff A\mathbf{p}_j = \lambda_j\mathbf{p}_j\qquad (j=1,2,\dots,n).$$

再加上“$P$ 可逆 $\iff \mathbf{p}_1,\dots,\mathbf{p}_n$ 线性无关”，即得核心结论：**$n$ 阶矩阵 $A$ 可相似对角化的充分必要条件是 $A$ 拥有 $n$ 个线性无关的特征向量**（即存在由 $A$ 的特征向量构成的基）。

构造或检验 $P$ 使 $P^{-1}AP=\Lambda$ 时，须同时满足三项要求：

- **归属正确**：属于**同一特征值**的特征向量的非零线性组合仍是该特征值的特征向量；但**属于不同特征值的特征向量相加绝非特征向量**（若 $A\boldsymbol{\alpha}_1=\lambda_1\boldsymbol{\alpha}_1,\ A\boldsymbol{\alpha}_2=\lambda_2\boldsymbol{\alpha}_2$ 且 $\lambda_1\neq\lambda_2$，则 $A(\boldsymbol{\alpha}_1+\boldsymbol{\alpha}_2)=\lambda_1\boldsymbol{\alpha}_1+\lambda_2\boldsymbol{\alpha}_2$ 不能写成 $\mu(\boldsymbol{\alpha}_1+\boldsymbol{\alpha}_2)$）。
- **次序对齐**：$P$ 的第 $j$ 列 $\mathbf{p}_j$ 必须与 $\Lambda$ 第 $j$ 个对角元 $\lambda_j$ 严格对应，列与对角元须同步重排。
- **列线性无关**：属于不同特征值的特征向量必线性无关，且各个不同特征值各自内部的线性无关特征向量组并在一起整体仍线性无关（故有 $n$ 个互异特征值时自动可对角化）；在同一特征子空间内选取多列时，务必确认所选列不共线、不冗余。

---

## 三、重特征值与对角化判据：$n - r(\lambda_0 E - A) = k$

有重特征值时矩阵未必能对角化。看 $2\times 2$ 剪切矩阵 $S=\begin{pmatrix}1 & 1 \\ 0 & 1\end{pmatrix}$：它把 $(x,y)^{\mathrm{T}}$ 映为 $(x+y,y)^{\mathrm{T}}$，平面上只有 $x$ 轴（$y=0$）方向不变，凑不出第二条不共线的不变直线。代数上，$|\lambda E - S|=(\lambda-1)^2=0$（$\lambda=1$ 的**代数重数**为 $2$），但 $E-S=\begin{pmatrix}0&-1\\0&0\end{pmatrix}$ 的秩为 $1$，特征子空间维数（**几何重数**）仅为 $2-1=1 < 2$，故 $S$ 不可对角化；对照单位阵 $E_2$，$r(E_2-E_2)=0$，几何重数为 $2-0=2$。

对一般 $n$ 阶矩阵 $A$ 的任意 $k$ 重特征值 $\lambda_0$（代数重数为 $k$），其几何重数 $n - r(\lambda_0 E - A)$ 恒满足不等式

$$1 \le n - r(\lambda_0 E - A) \le k.$$

因此把各特征值的线性无关特征向量凑足 $n$ 个，等价于每一个特征值都不“缺额”：

> [!IMPORTANT]
> **$n$ 阶矩阵 $A$ 可相似对角化 $\iff$ 对 $A$ 的每一个 $k$ 重特征值 $\lambda_0$，几何重数等于代数重数：**
>
> $$n - r(\lambda_0 E - A) = k \iff r(\lambda_0 E - A) = n - k.$$
>
> 单特征值（$k=1$）自动满足 $1\le n-r(\lambda_0 E - A)\le 1$，无需检验；需要校验或用来定参数的，永远只有重特征值（$k\ge 2$）。

例如，两个特征值同为 $1,2,2$ 的上三角矩阵 $\begin{pmatrix}1&1&0\\0&2&0\\0&0&2\end{pmatrix}$ 与 $\begin{pmatrix}1&0&0\\0&2&1\\0&0&2\end{pmatrix}$，前者 $r(2E-M)=1=3-2$ 可对角化，后者 $r(2E-M)=2\neq 1$ 不可对角化——决定能否对角化的不是上三角里有没有非零元，而是非零元是否落在**相同特征值**对应的耦合块中。

> [!WARNING]
> **含参重根的分类边界**：若条件给出“$n$ 阶矩阵仅有 $m$ 个不同特征值且可相似对角化”，而求出的特征值含自由参数（例如特征值为 $1, 3, b$ 且仅有 $2$ 个不同特征值），则参数与已有各单根重合的**每一种可能分支**（$b=1$ 与 $b=3$）都必须分别代入 $r(\lambda_0 E - A) = n - k$ 讨论，切忌漏支。

---

## 四、相似不变量与不可对角化矩阵的判定

矩阵 $A$ 与 $B$ 相似（$P^{-1}AP=B$，记作 $A\sim B$），意味着两者是**同一个线性变换在不同基下的矩阵表示**。所有不依赖基选择的内在性质在相似下均保持不变：

- **特征多项式相同**：$|\lambda E - B| = |P^{-1}(\lambda E - A)P| = |\lambda E - A|$，从而特征值（含重数）、迹 $\operatorname{tr}(A)=\operatorname{tr}(B)$ 与行列式 $|A|=|B|$ 全相等。
- **特征矩阵秩相同**：对任意多项式 $f(t)$ 有 $f(B)=P^{-1}f(A)P$，故 $r(f(A))=r(f(B))$。特别地，对任意数 $\lambda$ 及正整数 $m$，恒有

$$r(\lambda E - A) = r(\lambda E - B), \qquad r\big((\lambda E - A)^m\big) = r\big((\lambda E - B)^m\big).$$

- **变换保持**：$A\sim B$ 时，用同一个 $P$ 可得 $A^{-1}\sim B^{-1}$（可逆时）及 $A+A^{-1}\sim B+B^{-1}$；取转置用 $(P^{\mathrm{T}})^{-1}$ 可得 $A^{\mathrm{T}}\sim B^{\mathrm{T}}$，但一般 $P\neq (P^{\mathrm{T}})^{-1}$，故 $A+A^{\mathrm{T}}$ 与 $B+B^{\mathrm{T}}$ 未必相似。

判定两矩阵是否相似时，必须区分能否对角化：

- **均可对角化时**（如实对称矩阵，或各有 $n$ 个互异特征值）：特征值（含重数）相同 $\iff$ 两者均相似于同一对角阵 $\Lambda \iff A\sim B$。
- **不可对角化时**：特征值、迹、行列式甚至矩阵自身的秩全部相等，仍不足以断定相似。例如 $A=\begin{pmatrix}1&1&0\\0&1&1\\0&0&1\end{pmatrix}$ 与 $B=\begin{pmatrix}1&1&0\\0&1&0\\0&0&1\end{pmatrix}$ 特征值全为 $1,1,1$，迹、行列式与自身秩均为 $3,1,3$，但 $r(E-A)=2\neq 1=r(E-B)$，故必不相似。一般地，比较重特征值 $\lambda_0$ 处的 $r(\lambda_0 E - A)$ 与 $r(\lambda_0 E - B)$ 是最直接的筛选判据；对于 $3$ 阶且仅有单个三重特征值 $\lambda_0$ 的矩阵，$r(\lambda_0 E - A)$ 取 $0,1,2$ 唯一对应不同的标准块结构，该秩相等即可判定相似。

---

## 关联真题归拢

- [2026 年第 10 题](../../chapters/linear-algebra/05-eigenvalues-similarity.md#q2026-10)（[冲刺快解](../../sprint10/2026.md)）：由 $N^2=O$ 定零特征值与秩不等式 $r(N)=1$，确定零特征空间维数。
- [2025 年第 8 题](../../chapters/linear-algebra/05-eigenvalues-similarity.md#q2025-8)（[冲刺快解](../../sprint10/2025.md)）：分块对角化拆分特征值，结合迹与行列式确定特征值符号与参数范围。
- [2024 年第 10 题](../../chapters/linear-algebra/05-eigenvalues-similarity.md#q2024-10)（[冲刺快解](../../sprint10/2024.md)）：$AB=BA$ 保持 $A$ 的特征子空间不变，区分一维特征子空间与重根情形。
- [2023 年第 22 题](../../chapters/linear-algebra/05-eigenvalues-similarity.md#q2023-22)（[冲刺快解](../../sprint10/2023.md)）：求三阶矩阵特征值（含迹与行列式复核）、特征向量并构造 $P^{-1}AP=\Lambda$。
- [2021 年第 22 题](../../chapters/linear-algebra/05-eigenvalues-similarity.md#q2021-22)（[冲刺快解](../../sprint10/2021.md)）：分块三角阵读特征值，“仅有 $2$ 个不同特征值”分支讨论并用 $r(\lambda_0 E - A)=n-k$ 定参。
- [2020 年第 8 题](../../chapters/linear-algebra/05-eigenvalues-similarity.md#q2020-8)：由 $AP=P\Lambda$ 检验特征向量归属、列次序对齐及可逆性。
- [2020 年第 23 题](../../chapters/linear-algebra/05-eigenvalues-similarity.md#q2020-23)：利用 $AP=PB$ 化为已知非对角矩阵，再由特征值互异判定可对角化。
- [2019 年第 23 题](../../chapters/linear-algebra/05-eigenvalues-similarity.md#q2019-23)：利用相似矩阵特征值与迹求参，按列展开 $AP=PB$ 构造相似变换矩阵 $P$。
- [2018 年第 7 题](../../chapters/linear-algebra/05-eigenvalues-similarity.md#q2018-7)：不可对角化三重特征值矩阵，用特征矩阵秩 $r(M-E)$ 判定相似。
- [2017 年第 8 题](../../chapters/linear-algebra/05-eigenvalues-similarity.md#q2017-8)：上三角矩阵对重根检验 $r(2E-M)=n-k$ 判定是否与对角阵相似。
- [2017 年第 14 题](../../chapters/linear-algebra/05-eigenvalues-similarity.md#q2017-14)：已知具体特征向量直接代入 $A\boldsymbol{\alpha}=\lambda\boldsymbol{\alpha}$ 确定特征值与参数。
- [2016 年第 7 题](../../chapters/linear-algebra/05-eigenvalues-similarity.md#q2016-7)：相似矩阵在逆、加法与转置下的变换矩阵是否一致（$A+A^{\mathrm{T}}$ 反例）。
- [2016 年第 23 题](../../chapters/linear-algebra/05-eigenvalues-similarity.md#q2016-23)：互异特征值对角化及矩阵多项式降次求高次幂 $A^{99}$。
- [2014 年第 23 题](../../chapters/linear-algebra/05-eigenvalues-similarity.md#q2014-23)：秩 $1$ 矩阵特征值分布与借助共同对角阵传递证相似。
- [2013 年第 8 题](../../chapters/linear-algebra/05-eigenvalues-similarity.md#q2013-8)：实对称矩阵可对角化，比较特征多项式系数与 $\operatorname{tr}(A^2)$ 判定相似。
- [2012 年第 8 题](../../chapters/linear-algebra/05-eigenvalues-similarity.md#q2012-8)：同一特征值的线性组合保持特征向量性质，$AP=P\Lambda$ 的列变换视角。
- [2011 年第 23 题](../../chapters/linear-algebra/05-eigenvalues-similarity.md#q2011-23)：按列读出特征向量与特征值，结合秩与实对称正交性反求矩阵 $A$。
- [2010 年第 8 题](../../chapters/linear-algebra/05-eigenvalues-similarity.md#q2010-8)：由矩阵方程 $A^2+A=O$ 定特征值候选集，再用实对称可对角化与秩定重数。
- [2010 年第 23 题](../../chapters/linear-algebra/05-eigenvalues-similarity.md#q2010-23)：由 $Q^{\mathrm{T}}AQ=\Lambda$ 第 $1$ 列反向代入 $A\boldsymbol{\alpha}_1=\lambda_1\boldsymbol{\alpha}_1$ 定参并完成实对称正交对角化。
