# 向量组与矩阵的秩

> 返回：[知识脉络总览](../README.md) · 章节题单：[向量组与矩阵的秩](../../chapters/linear-algebra/03-vectors-rank.md)

向量组与矩阵的秩其实是同一件事的两种语言：把一列列向量拼成矩阵 $A$，线性表出就是矩阵乘法，线性相关就是齐次方程存在非零解，而“秩”就是这组向量里真正独立、互不冗余的信息维数。抓牢“向量表出 $\leftrightarrow$ 矩阵乘法 $A = BC$”和“秩是线性变换的信息上限”这两根主线，绝大多数抽象推论都能一步落笔。

---

## 一、张成空间与线性表出（$A = BC$）

给定向量组 $\boldsymbol{\alpha}_1, \dots, \boldsymbol{\alpha}_s \in \mathbb{R}^m$，它们所有线性组合的集合称为张成空间 $\operatorname{span}(\boldsymbol{\alpha}_1, \dots, \boldsymbol{\alpha}_s)$。

- **单个向量的表出与增广矩阵判别**：向量 $\boldsymbol{\beta}$ 能由 $\boldsymbol{\alpha}_1, \dots, \boldsymbol{\alpha}_s$ 线性表出，等价于非齐次方程组 $A\mathbf{x} = \boldsymbol{\beta}$（其中 $A = (\boldsymbol{\alpha}_1, \dots, \boldsymbol{\alpha}_s)$）有解，即 **$r(A) = r(A, \boldsymbol{\beta})$**。
- **整个向量组的表出就是矩阵乘法**：若矩阵 $A$ 的每一列都能由矩阵 $B$ 的各列线性表出，把每组组合系数依次排成矩阵 $C$ 的各列，就得到矩阵等式
  $$A = BC.$$
  这个等式同时带来三条直接结论：
  1. $r(A) = r(BC) \le r(B)$（被表出者的秩绝不会超过表出者）；
  2. 设矩阵 $B$ 的各列由 $A$ 与 $C$ 控制：若改为对称写成 $C = AB$，则 $C$ 的列被 $A$ 表出，故 $r(A, AB) = r(A)$；
  3. **转置之后切换成“行表出”与“同解包含”**：对 $A = BC$ 两边转置得
     $$A^T = C^T B^T.$$
     于是对任意列向量 $\mathbf{x}$，只要 $B^T\mathbf{x} = \mathbf{0}$，必有 $A^T\mathbf{x} = C^T(B^T\mathbf{x}) = \mathbf{0}$！也就是说，**$A$ 的列可由 $B$ 的列线性表出 $\implies B^T\mathbf{x}=\mathbf{0}$ 的解一定是 $A^T\mathbf{x}=\mathbf{0}$ 的解**（反过来，若 $B^T\mathbf{x}=\mathbf{0}$ 与 $A^T\mathbf{x}=\mathbf{0}$ 同解，则对应行向量组彼此可互表）。

用个极简的 $2\times 2$ 例子验证：设 $B = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$、$A = \begin{pmatrix} 1 & 2 \\ 1 & 2 \end{pmatrix}$，显然 $A = B \begin{pmatrix} 1 & 2 \\ 1 & 2 \end{pmatrix}$，$A$ 的列能被 $B$ 的列线性表出；转置后 $B^T \mathbf{x} = \mathbf{0}$ 只有零解，而 $A^T \mathbf{x} = \mathbf{0}$ 有非零解 $(-1, 1)^T$，前者解集确实被后者包含。

---

## 二、线性无关的判定与核心定理

向量组 $\boldsymbol{\alpha}_1, \dots, \boldsymbol{\alpha}_s$ 线性无关，是指方程 $x_1\boldsymbol{\alpha}_1 + \cdots + x_s\boldsymbol{\alpha}_s = \mathbf{0}$ **只有零解**，拼成矩阵 $A = (\boldsymbol{\alpha}_1, \dots, \boldsymbol{\alpha}_s)$ 即等价于 **$r(A) = s$（列满秩）**。

判断相关性时，记住下面几条没有废话的结构律：

- **维数上限与替换定理**：若 $r$ 个向量可由 $s$ 个向量线性表出，且这 $r$ 个向量线性无关，则必有 **$r \le s$**（用少向量绝对拼不出更多的独立方向）。特别地，$\mathbb{R}^n$ 中任意多于 $n$ 个向量必线性相关。
- **表出唯一性定理**：$\boldsymbol{\beta}$ 能由线性无关组 $\boldsymbol{\alpha}_1, \dots, \boldsymbol{\alpha}_s$ 线性表出，则**表出系数唯一**（若存在两组系数相减即得非零线性关系，矛盾）。
- **添维保无关，减维保相关（接长与截短）**：给每个向量末尾追加相同维度的分量（“接长”），原来线性无关的组**仍然线性无关**；砍掉若干分量（“截短”），原来线性相关的组**仍然线性相关**。逆向不成立。
- **整体与部分**：部分相关则整体必相关；整体无关则任意非空部分必无关。
- **添一个无关向量的条件**：若 $\boldsymbol{\alpha}_1, \dots, \boldsymbol{\alpha}_s$ 线性无关，而 $\boldsymbol{\beta}$ **不能**由它们线性表出，则 $\boldsymbol{\alpha}_1, \dots, \boldsymbol{\alpha}_s, \boldsymbol{\beta}$ 仍线性无关。
- **两两正交的非零向量组必线性无关**：若非零向量 $\boldsymbol{\alpha}_1, \dots, \boldsymbol{\alpha}_s$ 满足 $\boldsymbol{\alpha}_i^T \boldsymbol{\alpha}_j = 0$（$i \neq j$），则对 $\sum k_i \boldsymbol{\alpha}_i = \mathbf{0}$ 两边左乘 $\boldsymbol{\alpha}_j^T$ 立得 $k_j \|\boldsymbol{\alpha}_j\|^2 = 0 \implies k_j = 0$。

---

## 三、基、极大线性无关组与向量组等价

- **极大线性无关组（子空间的基）**：从向量组中挑出一个自身线性无关、且能表出组内全部向量的子组。同一向量组的极大无关组不唯一，但所含向量个数一定相同，等于向量组的秩 $r$。
- **实操求法（只做初等行变换）**：把向量组按**列**拼成矩阵 $A$，做**初等行变换**化为行最简形。原因在于初等行变换等价于左乘可逆矩阵 $P$，而 $A\mathbf{x} = \mathbf{0} \iff (PA)\mathbf{x} = \mathbf{0}$——**行变换完整保留了原列向量之间的全部线性关系**！因此，行最简形中主元所在的**原矩阵对应列**就是一个极大线性无关组，非主元列在行最简形里的坐标就是用主元列线性表出它的精确系数。

看一个 $2\times 3$ 的最小例子：设 $\boldsymbol{\alpha}_1 = (1, 2)^T$，$\boldsymbol{\alpha}_2 = (0, 1)^T$，$\boldsymbol{\alpha}_3 = (2, 7)^T$，拼成矩阵并做行变换：

$$
A = \begin{pmatrix} 1 & 0 & 2 \\ 2 & 1 & 7 \end{pmatrix} \xrightarrow{r_2 - 2r_1} \begin{pmatrix} 1 & 0 & 2 \\ 0 & 1 & 3 \end{pmatrix}.
$$

主元落在第 $1, 2$ 列，所以 $\{\boldsymbol{\alpha}_1, \boldsymbol{\alpha}_2\}$ 是极大线性无关组；第 $3$ 列化为 $(2, 3)^T$，直接读出表出关系 $\boldsymbol{\alpha}_3 = 2\boldsymbol{\alpha}_1 + 3\boldsymbol{\alpha}_2$（注意是读**原矩阵**的第 $1, 2$ 列作基，绝不是拿行最简形的列当原向量）。

> [!WARNING]
> **“矩阵等价”与“向量组等价”绝对不能混为一谈**：
> - **矩阵等价**（存在可逆矩阵 $P, Q$ 使 $PAQ = B$）：对两个同型矩阵，充要条件仅仅是 **$r(A) = r(B)$**，两个矩阵的列空间可以风马牛不相及；
> - **向量组等价**（向量组 $\mathrm{I}$ 与 $\mathrm{II}$ 能**互相**线性表出）：要求张成同一个子空间，充要条件是 **$r(\mathrm{I}) = r(\mathrm{II}) = r(\mathrm{I}, \mathrm{II})$**（三秩相等）！
> - **常见推论陷阱**：仅有 $r(\mathrm{I}) = r(\mathrm{II})$ 推不出向量组等价（例如 $\mathbb{R}^3$ 中两条不同直线各自秩为 1，但互不表出）；但若已知“$\mathrm{I}$ 可由 $\mathrm{II}$ 线性表出”（即 $r(\mathrm{I}, \mathrm{II}) = r(\mathrm{II})$），再补上 **$r(\mathrm{I}) = r(\mathrm{II})$**，就立刻等价。

---

## 四、矩阵的秩与核心秩不等式

对任意 $m\times n$ 矩阵 $A$，以下四个数值恒相等，统称为矩阵的秩 $r(A)$：行秩、列秩、最大非零子式的阶数、行阶梯形中非零行的行数。行秩与列秩之所以必然相等，是因为化到行阶梯形时，含主元的 $r$ 行既是行空间的基，而主元所在的 $r$ 列也恰好是原矩阵列空间的基——两者计数的是同一批主元。初等变换与左右乘可逆矩阵不改变秩：$r(PAQ) = r(A)$。

以下是真题推演最常调用的秩恒等式与秩不等式（按物理含义记忆）：

- **转置与 Gram 矩阵不丢秩**：对实矩阵，$r(A) = r(A^T) = r(A^T A) = r(AA^T)$（因为 $A\mathbf{x} = \mathbf{0}$ 与 $A^T A\mathbf{x} = \mathbf{0}$ 同解：若 $A^T A\mathbf{x}=\mathbf{0}$，左乘 $\mathbf{x}^T$ 得 $\|A\mathbf{x}\|^2 = 0 \implies A\mathbf{x} = \mathbf{0}$）。
- **乘法不增秩**：$r(AB) \le \min(r(A), r(B))$（线性映射不会凭空增加自由度）。
- **加法与拼块下界**：$r(A + B) \le r(A) + r(B)$；$\max(r(A), r(B)) \le r(A, B) \le r(A) + r(B)$。
- **西尔维斯特不等式与零乘积约束**：若 $A_{m\times n}$、$B_{n\times p}$，则 $r(AB) \ge r(A) + r(B) - n$。特别地，当 **$AB = O$** 时，立刻得到

$$
r(A) + r(B) \le n.
$$

  几何原因非常直白：$B$ 的每一列都在 $A\mathbf{x} = \mathbf{0}$ 的解空间内，而解空间维数恰为 $n - r(A)$。同理，当方阵满足 $A^2 = E$ 或 $A^2 = A$ 时，写成 $(E - A)(E + A) = O$ 或 $A(E - A) = O$，也能直接套出 $r(E - A) + r(E + A) \le n$ 或 $r(A) + r(E - A) = n$。
- **秩 1 矩阵与满秩分解**：若非零列向量 $\boldsymbol{\alpha}, \boldsymbol{\beta}$ 构成 $A = \boldsymbol{\alpha}\boldsymbol{\beta}^T$，则每一列都是 $\boldsymbol{\alpha}$ 的倍数，必有 $r(A) = 1$，且 $A^k = (\boldsymbol{\beta}^T\boldsymbol{\alpha})^{k-1}A$。推广到一般情形，若 $r(A_{m\times n}) = r > 0$，则 $A$ 可分解为一个列满秩矩阵与一个行满秩矩阵的乘积 $A = G_{m\times r} H_{r\times n}$（其中 $r(G) = r(H) = r$）。借助结合律，高次幂立刻降维成 $r\times r$ 小矩阵的幂：

$$
A^k = G(HG)^{k-1}H.
$$

- **分块矩阵的秩**：$r\begin{pmatrix} A & O \\ O & B \end{pmatrix} = r(A) + r(B)$；而对于分块三角矩阵 $\begin{pmatrix} A & C \\ O & B \end{pmatrix}$，只能保证秩 **$\ge r(A) + r(B)$**（当 $C \neq O$ 时可能严格大于）。

> [!IMPORTANT]
> **从 $A^2 = |A|E$ 或 $A(A - A^*) = O$ 反推秩**：只要看到 $A(A - A^*) = O$，立刻展开为 $A^2 = AA^* = |A|E$。分两路讨论：若 $|A| \neq 0$，$A$ 满秩 $r(A) = n$；若 $|A| = 0$，则 $A^2 = O$，套用 $r(A) + r(A) \le n$ 立刻锁死 $r(A) \le \lfloor n/2 \rfloor$，再用题中其它非零条件排除 $r=0$。

---

## 关联真题归拢

- **向量组线性相关、表出与等价**：
  - [2010-7](../../chapters/linear-algebra/03-vectors-rank.md#q2010-7)：向量组表出与维数上限（$r \le s$）
  - [2011-22](../../chapters/linear-algebra/03-vectors-rank.md#q2011-22)：向量线性表出的唯一性与含参条件
  - [2012-7](../../chapters/linear-algebra/03-vectors-rank.md#q2012-7)：极大线性无关组判定（行变换不改变列关系）
  - [2013-7](../../chapters/linear-algebra/03-vectors-rank.md#q2013-7)：$C = AB$ 下矩阵乘法与列/行向量组等价
  - [2014-8](../../chapters/linear-algebra/03-vectors-rank.md#q2014-8)：添加向量与线性无关充要条件辨析
  - [2019-22](../../chapters/linear-algebra/03-vectors-rank.md#q2019-22)：两向量组等价（三秩相等）与互相线性表出
  - [2021-9](../../chapters/linear-algebra/03-vectors-rank.md#q2021-9)（[sprint10](../../sprint10/2021.md)）：$A = BC$ 转置为 $A^T = C^T B^T$ 与方程解包含关系
  - [2022-10](../../chapters/linear-algebra/03-vectors-rank.md#q2022-10)（[sprint10](../../sprint10/2022.md)）：含参向量组线性表出与无解判定
  - [2023-10](../../chapters/linear-algebra/03-vectors-rank.md#q2023-10)（[sprint10](../../sprint10/2023.md)）：三维空间向量的张成、相关与正交分解
  - [2024-16](../../chapters/linear-algebra/03-vectors-rank.md#q2024-16)（[sprint10](../../sprint10/2024.md)）：4 维向量组秩为 2（任意两向量无关）的参数求解
- **矩阵的秩、秩不等式与满秩分解**：
  - [2016-14](../../chapters/linear-algebra/03-vectors-rank.md#q2016-14)：同型矩阵等价 $\iff r(A) = r(B)$
  - [2018-8](../../chapters/linear-algebra/03-vectors-rank.md#q2018-8)：列拼装秩等式 $r(A, AB) = r(A)$ 与分块矩阵的秩
  - [2019-7](../../chapters/linear-algebra/03-vectors-rank.md#q2019-7)：由基础解系维数反推 $r(A)$ 与伴随矩阵的秩 $r(A^*)$
  - [2024-9](../../chapters/linear-algebra/03-vectors-rank.md#q2024-9)（[sprint10](../../sprint10/2024.md)）：$A(A-A^*)=O \iff A^2 = |A|E$ 与 $A^2=O$ 的秩上限
  - [2025-10](../../chapters/linear-algebra/03-vectors-rank.md#q2025-10)（[sprint10](../../sprint10/2025.md)）：矩阵乘积 $ABA, BAB$ 的秩与方程公共非零解
  - [2026-22](../../chapters/linear-algebra/03-vectors-rank.md#q2026-22)（[sprint10](../../sprint10/2026.md)）：极大无关组求法与满秩分解 $A = GH$ 降维求 $A^{10}$
