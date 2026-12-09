# 向量组线性相关性与矩阵的秩

> 章节定位：[向量组的线性相关性与矩阵的秩](../../chapters/linear-algebra/03-vectors-rank.md)

在前面的章节里，矩阵主要作为数表与运算对象出现；从这一章开始，我们换一个更具结构感的视角来观察矩阵——**把矩阵看作一列列（或一行行）向量的集合**。一旦建立起这个视角，线性相关、线性表出、极大线性无关组、矩阵的秩与向量组等价这五个看似分散的概念，就会从两条最基本的矩阵乘法恒等式中自然生长出来，彼此严密扣合。

---

## 一、从矩阵乘法出发：线性无关、线性表出与子空间包含

### 1. $A\mathbf{x}$ 的列视角：线性相关与线性无关的本质

设 $A = (\boldsymbol{\alpha}_1, \boldsymbol{\alpha}_2, \dots, \boldsymbol{\alpha}_n)$ 是一个 $m \times n$ 矩阵，其中 $\boldsymbol{\alpha}_1, \dots, \boldsymbol{\alpha}_n \in \mathbb{R}^m$ 是它的 $n$ 个列向量。对任意列向量 $\mathbf{x} = (x_1, x_2, \dots, x_n)^{\mathrm{T}} \in \mathbb{R}^n$，矩阵与向量的乘积正是 $A$ 的各列以 $x_1, \dots, x_n$ 为权重的线性组合：

$$A\mathbf{x} = x_1\boldsymbol{\alpha}_1 + x_2\boldsymbol{\alpha}_2 + \dots + x_n\boldsymbol{\alpha}_n.$$

由此，关于向量组 $\boldsymbol{\alpha}_1, \dots, \boldsymbol{\alpha}_n$ 的核心性质可以直接翻译为线性方程组的语言：

- **列空间与生成子空间**：当 $\mathbf{x}$ 取遍 $\mathbb{R}^n$ 时，所有线性组合 $A\mathbf{x}$ 构成的集合称为 $A$ 的**列空间**，记作 $\operatorname{Col}(A) = \operatorname{span}\{\boldsymbol{\alpha}_1, \dots, \boldsymbol{\alpha}_n\}$。单个向量 $\mathbf{b} \in \mathbb{R}^m$ 可由 $\boldsymbol{\alpha}_1, \dots, \boldsymbol{\alpha}_n$ 线性表出，等价于 $\mathbf{b} \in \operatorname{Col}(A)$，也等价于非齐次线性方程组 $A\mathbf{x} = \mathbf{b}$ 有解。
- **线性无关与线性相关**：考虑齐次线性方程组 $A\mathbf{x} = \mathbf{0}$，它永远有零解 $\mathbf{x} = \mathbf{0}$。如果它**只有零解**，即由 $x_1\boldsymbol{\alpha}_1 + \dots + x_n\boldsymbol{\alpha}_n = \mathbf{0}$ 必推得 $x_1 = \dots = x_n = 0$，则称向量组 $\boldsymbol{\alpha}_1, \dots, \boldsymbol{\alpha}_n$ **线性无关**；如果它存在**非零解**，则称该向量组**线性相关**。

线性相关的几何与代数含义都很直观：若存在不全为零的数 $x_1, \dots, x_n$ 使 $x_1\boldsymbol{\alpha}_1 + \dots + x_n\boldsymbol{\alpha}_n = \mathbf{0}$，不妨设 $x_k \neq 0$，移项除以 $x_k$ 即可将 $\boldsymbol{\alpha}_k$ 写成其余向量的线性组合。换言之，**线性相关意味着向量组中至少存在一个冗余向量**，把它删去后，其余向量张成的列空间丝毫不会缩小；而**线性无关则意味着每个向量都提供了新的方向，缺一不可**。

### 2. $C = AB$ 的列视角与行视角：线性表出与转置方程的解空间

现在把单个向量的线性表出推广到两个向量组之间。设向量组 $\text{I}$ 为 $\boldsymbol{\alpha}_1, \dots, \boldsymbol{\alpha}_r \in \mathbb{R}^m$，向量组 $\text{II}$ 为 $\boldsymbol{\beta}_1, \dots, \boldsymbol{\beta}_s \in \mathbb{R}^m$，将它们分别按列拼成矩阵

$$A = (\boldsymbol{\alpha}_1, \dots, \boldsymbol{\alpha}_r)_{m \times r}, \qquad B = (\boldsymbol{\beta}_1, \dots, \boldsymbol{\beta}_s)_{m \times s}.$$

说“向量组 $\text{I}$ 可由向量组 $\text{II}$ 线性表出”，意思是 $A$ 的每一列 $\boldsymbol{\alpha}_j$ 都可以写成 $B$ 的各列的线性组合，即对每个 $j = 1, \dots, r$，都存在系数列向量 $\mathbf{c}_j \in \mathbb{R}^s$ 使得 $\boldsymbol{\alpha}_j = B\mathbf{c}_j$。把这 $r$ 个等式并排合写成一个矩阵等式，令 $C = (\mathbf{c}_1, \dots, \mathbf{c}_r)_{s \times r}$，立刻得到：

$$A = BC.$$

从子空间的角度看，$A = BC$ 说的正是**列空间的包含关系**：

$$\operatorname{Col}(A) \subseteq \operatorname{Col}(B).$$

因为矩阵乘法 $BC$ 的每一列都是 $B$ 的列的线性组合，所以 $A$ 的所有列都落在 $B$ 的列空间内部。

接下来对 $A = BC$ 两边取转置，事情会呈现出另一面极其有用的结构：

$$A^{\mathrm{T}} = (BC)^{\mathrm{T}} = C^{\mathrm{T}} B^{\mathrm{T}}.$$

考察齐次线性方程组 $B^{\mathrm{T}}\mathbf{x} = \mathbf{0}$ 与 $A^{\mathrm{T}}\mathbf{x} = \mathbf{0}$。若 $\mathbf{x} \in \mathbb{R}^m$ 满足 $B^{\mathrm{T}}\mathbf{x} = \mathbf{0}$，只需在两边左乘 $C^{\mathrm{T}}$，便有

$$A^{\mathrm{T}}\mathbf{x} = C^{\mathrm{T}}(B^{\mathrm{T}}\mathbf{x}) = C^{\mathrm{T}}\mathbf{0} = \mathbf{0}.$$

因此，**$B^{\mathrm{T}}\mathbf{x} = \mathbf{0}$ 的每一个解必然也是 $A^{\mathrm{T}}\mathbf{x} = \mathbf{0}$ 的解**。这件事有非常清晰的几何解释：方程 $B^{\mathrm{T}}\mathbf{x} = \mathbf{0}$ 表示 $\mathbf{x}$ 与 $\boldsymbol{\beta}_1, \dots, \boldsymbol{\beta}_s$ 全部正交，从而与整个列空间 $\operatorname{Col}(B)$ 正交；既然每个 $\boldsymbol{\alpha}_j$ 都落在 $\operatorname{Col}(B)$ 内，那么 $\mathbf{x}$ 自然也与每个 $\boldsymbol{\alpha}_j$ 正交，即满足 $A^{\mathrm{T}}\mathbf{x} = \mathbf{0}$。

对称地，从矩阵乘法的**行视角**来看，若矩阵 $A$ 的行向量组可由矩阵 $B$ 的行向量组线性表出，则 $A$ 的每一行都是 $B$ 各行的线性组合，等价于存在矩阵 $C$ 使得

$$A = CB \quad \bigl(\text{即 } \operatorname{Row}(A) \subseteq \operatorname{Row}(B)\bigr).$$

此时无需转置，直接由 $B\mathbf{x} = \mathbf{0}$ 左乘 $C$ 就能推出 $A\mathbf{x} = C(B\mathbf{x}) = \mathbf{0}$，即 $B\mathbf{x} = \mathbf{0}$ 的解均为 $A\mathbf{x} = \mathbf{0}$ 的解。

> [!IMPORTANT]
> **左右顺序与解空间包含方向**：
> - **列表出（右乘系数矩阵）**：$A$ 的列可由 $B$ 的列线性表出 $\iff \exists C$ 使 $A = BC \iff \operatorname{Col}(A) \subseteq \operatorname{Col}(B) \implies$ $B^{\mathrm{T}}\mathbf{x} = \mathbf{0}$ 的解均为 $A^{\mathrm{T}}\mathbf{x} = \mathbf{0}$ 的解。
> - **行表出（左乘系数矩阵）**：$A$ 的行可由 $B$ 的行线性表出 $\iff \exists C$ 使 $A = CB \iff \operatorname{Row}(A) \subseteq \operatorname{Row}(B) \implies$ $B\mathbf{x} = \mathbf{0}$ 的解均为 $A\mathbf{x} = \mathbf{0}$ 的解。
>
> 记忆的核心并非口诀，而是矩阵乘法的位置规律：**右乘做列组合，左乘做行组合**；谁被包含在里面，谁的正交约束就更弱，对应的齐次方程解空间就更大。

---

## 二、极大线性无关组、矩阵的秩与基本不等式

### 1. 极大线性无关组与矩阵的秩

给定一个非零向量组 $\boldsymbol{\alpha}_1, \dots, \boldsymbol{\alpha}_n$，如果其中存在冗余向量，我们就删去它；不断重复，直到剩下的部分组满足两条性质：其本身线性无关，且原向量组中的每一个向量都可由它线性表出。这样的部分组称为原向量组的一个**极大线性无关组**。

从子空间的角度看，极大线性无关组就是列空间 $\operatorname{Col}(A)$ 的一组**基**。同一个向量组可以有不同的极大线性无关组，但它们所含向量的个数完全相同，等于 $\operatorname{Col}(A)$ 的维数。这个共同的个数称为向量组的**秩**，同时也是矩阵 $A = (\boldsymbol{\alpha}_1, \dots, \boldsymbol{\alpha}_n)$ 的**列秩**。

如何实际求出极大线性无关组和秩？关键在于**初等行变换不改变列向量之间的线性关系**。设 $P$ 是可逆矩阵，对 $A$ 实施初等行变换相当于左乘 $P$ 得到 $PA$。虽然 $PA$ 的列向量与 $A$ 的列向量不同，但对任意 $\mathbf{x} \in \mathbb{R}^n$，由于 $P$ 可逆，始终有

$$A\mathbf{x} = \mathbf{0} \iff PA\mathbf{x} = \mathbf{0}.$$

这意味着：**$A$ 的某些列满足的任意线性关系，在 $PA$ 的对应列之间原封不动地成立**。因此，把 $A$ 通过初等行变换化为行阶梯形（或行最简形）后：

1. 非零行的个数（即主元个数）等于列空间的维数，也就是矩阵的秩 $r(A)$；
2. 主元所在的列在**原矩阵 $A$** 中对应的列向量，就构成一个极大线性无关组；
3. 在行最简形中，非主元列的各个分量直接给出了对应列向量由主元列线性表出的精确系数。

同时，行阶梯形的非零行也构成了 $A$ 的行空间 $\operatorname{Row}(A)$ 的一组基，因此**矩阵的行秩恒等于列秩**，统称为矩阵的秩 $r(A)$，从而立刻有 $r(A^{\mathrm{T}}) = r(A)$。

### 2. 秩的基本不等式与常用恒等式

在考研真题中，绝大多数关于秩的抽象推导都建立在下面三条基本事实之上。理解它们的证明，比孤立记忆结论可靠得多。

#### （1）矩阵乘积的秩：$r(AB) \le \min(r(A), r(B))$

从列空间与行空间出发，这条不等式几乎是一步到位的：

- $AB$ 的每一列都是 $A$ 各列的线性组合，故 $\operatorname{Col}(AB) \subseteq \operatorname{Col}(A)$，取维数得 $r(AB) \le r(A)$；
- $AB$ 的每一行都是 $B$ 各行的线性组合，故 $\operatorname{Row}(AB) \subseteq \operatorname{Row}(B)$，取维数得 $r(AB) \le r(B)$。

合起来即 $r(AB) \le \min(r(A), r(B))$。把它应用到线性表出关系 $A = BC$ 上，立即推出两个高频结论：

- **秩的单调性**：若向量组 $\text{I}$ 可由向量组 $\text{II}$ 线性表出，则 $r(\text{I}) = r(A) = r(BC) \le r(B) = r(\text{II})$。
- **向量个数的制约**：设 $\text{I}$ 有 $r$ 个向量、$\text{II}$ 有 $s$ 个向量，且 $\text{I}$ 可由 $\text{II}$ 线性表出。因为 $r(\text{II}) \le s$，所以始终有 $r(\text{I}) \le r(\text{II}) \le s$。特别地，**若 $\text{I}$ 线性无关，则 $r = r(\text{I}) \le s$**；其逆否命题是：**若 $r > s$，则 $\text{I}$ 必线性相关**（即无法用较少向量线性表出较多线性无关的向量）。

#### （2）实矩阵的 $r(A^{\mathrm{T}}A) = r(A)$

对任意实矩阵 $A_{m \times n}$，有 $r(A^{\mathrm{T}}A) = r(A) = r(A^{\mathrm{T}}) = r(AA^{\mathrm{T}})$。其根本原因在于齐次线性方程组 $A^{\mathrm{T}}A\mathbf{x} = \mathbf{0}$ 与 $A\mathbf{x} = \mathbf{0}$ **同解**：

- 显然，若 $A\mathbf{x} = \mathbf{0}$，左乘 $A^{\mathrm{T}}$ 即得 $A^{\mathrm{T}}A\mathbf{x} = \mathbf{0}$；
- 反之，若 $A^{\mathrm{T}}A\mathbf{x} = \mathbf{0}$，两边左乘 $\mathbf{x}^{\mathrm{T}}$，得
  $$\mathbf{x}^{\mathrm{T}}A^{\mathrm{T}}A\mathbf{x} = (A\mathbf{x})^{\mathrm{T}}(A\mathbf{x}) = \|A\mathbf{x}\|^2 = 0.$$
  因为 $A$ 是实矩阵，$A\mathbf{x}$ 的各分量平方和为零当且仅当每个分量皆为零，即 $A\mathbf{x} = \mathbf{0}$。

既然 $A^{\mathrm{T}}A$ 与 $A$ 列数同为 $n$，且对应的齐次方程解空间完全相同（维数同为 $n - r$），它们的秩必然相等：$r(A^{\mathrm{T}}A) = r(A)$。将 $A$ 换为 $A^{\mathrm{T}}$ 便同理得 $r(AA^{\mathrm{T}}) = r(A^{\mathrm{T}}) = r(A)$。

#### （3）分块矩阵消零块求秩与低阶反例检验

左乘或右乘可逆矩阵不改变矩阵的秩。处理分块矩阵时，只要发现某一块是另一块的左乘或右乘倍式，就可以构造可逆分块初等矩阵将其消为零块：

$$(A, AB)\begin{pmatrix} E & -B \\ O & E \end{pmatrix} = (A, O) \implies r(A, AB) = r(A, O) = r(A),$$

$$\begin{pmatrix} E & O \\ -B & E \end{pmatrix}\begin{pmatrix} A \\ BA \end{pmatrix} = \begin{pmatrix} A \\ O \end{pmatrix} \implies r\begin{pmatrix} A \\ BA \end{pmatrix} = r\begin{pmatrix} A \\ O \end{pmatrix} = r(A).$$

这两条等式与列空间、行空间视角完全呼应：$(A, AB)$ 是在 $A$ 的右侧拼接 $AB$ 的列，而 $\operatorname{Col}(AB) \subseteq \operatorname{Col}(A)$，不会增加列空间的维数；$\begin{pmatrix} A \\ BA \end{pmatrix}$ 是在 $A$ 的下方拼接 $BA$ 的行，而 $\operatorname{Row}(BA) \subseteq \operatorname{Row}(A)$，不会增加行空间的维数。

对于一般的水平分块 $(A, B)$，只有不等式

$$\max\bigl(r(A), r(B)\bigr) \le r(A, B) \le r(A) + r(B),$$

通常不能直接化简为等式。当需要判断一个抽象分块秩等式是否恒成立时，若无法通过分块初等变换证明，最直接的检验手段是代入最简单的 $2$ 阶 $0$-$1$ 矩阵

$$E_{11} = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}, \quad E_{12} = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}, \quad E_{21} = \begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix}, \quad E_{22} = \begin{pmatrix} 0 & 0 \\ 0 & 1 \end{pmatrix}$$

进行构造性反证。

### 3. 向量组等价

若两个同维向量组 $\text{I}$（列拼为 $A$）与 $\text{II}$（列拼为 $B$）可以**相互线性表出**，则称它们**等价**。在子空间语言中，这等价于它们张成完全相同的列空间：

$$\operatorname{Col}(A) = \operatorname{Col}(B).$$

把“相互包含”翻译成秩的条件，就是常用的等价判别式：

$$\text{I 与 II 等价} \iff r(A) = r(B) = r(A, B).$$

理解这一充要条件并不难：因为 $r(A, B)$ 是合并向量组张成的空间维数，它同时不小于 $r(A)$ 与 $r(B)$；当 $r(A) = r(A, B)$ 时，说明把 $B$ 的列并入 $A$ 后维数未增，故 $\operatorname{Col}(B) \subseteq \operatorname{Col}(A)$；同理 $r(B) = r(A, B)$ 说明 $\operatorname{Col}(A) \subseteq \operatorname{Col}(B)$，两者合起来恰好就是 $\operatorname{Col}(A) = \operatorname{Col}(B)$。

> [!WARNING]
> **切勿把“秩相等”等同于“向量组等价”**：
> 条件 $r(A) = r(B)$ 只说明 $\operatorname{Col}(A)$ 与 $\operatorname{Col}(B)$ 的**维数相同**，并不保证它们是**同一个子空间**（例如 $\mathbb{R}^3$ 中两条过原点但方向不同的直线，维数都是 $1$，却互不包含）。只有当“$r(A) = r(B) = r(A, B)$”，或者“已知其中一个可由另一个线性表出，且 $r(A) = r(B)$”时，两个向量组才等价。

---

## 三、真题精讲

下面结合四道代表性真题，展示如何把上述概念与矩阵语言落到具体解题步骤中。

### 例 1：[2010 年第 7 题](../../chapters/linear-algebra/03-vectors-rank.md#q2010-7)（选择题）

**原题**（[在章节题单中查看](../../chapters/linear-algebra/03-vectors-rank.md#q2010-7)）：

<img src="../../chapters/bank/2010/q07.png" alt="16 (2010)" width="690" style="display: block; width: 43.14em; max-width: 100%; height: auto; margin: 14px 0;">

#### 条件翻译

将向量组 $\text{I}$ 的 $r$ 个向量按列拼成矩阵 $A$，将向量组 $\text{II}$ 的 $s$ 个向量按列拼成矩阵 $B$。题干“向量组 $\text{I}$ 可由向量组 $\text{II}$ 线性表示”直接等价于存在矩阵 $C$ 使得 $A = BC$（即 $\operatorname{Col}(A) \subseteq \operatorname{Col}(B)$）。由秩的乘积不等式，立刻得到一条无条件成立的秩链：

$$r(\text{I}) = r(A) = r(BC) \le r(B) = r(\text{II}) \le s.$$

#### 严谨推导

检查选项（A）：若向量组 $\text{I}$ 线性无关，则其秩等于它所含向量的个数，即 $r(\text{I}) = r$。代入上面的秩链，直接推出

$$r = r(\text{I}) \le r(\text{II}) \le s \implies r \le s.$$

因此 **（A）恒成立**。

#### 干扰项分析与反例

其余三个选项都试图在不恰当的前提上推断 $r$ 与 $s$ 的大小关系，用最简单的 $1$ 维或 $2$ 维向量即可构造反例：

- **（B）若 $\text{I}$ 线性相关，则 $r > s$（错）**：$\text{I}$ 线性相关只意味着 $r(\text{I}) < r$，它对 $r$ 与 $s$ 的相对大小没有下界限制。反例：取 $\text{I} = \{\mathbf{0}\}$（$r = 1$，线性相关），$\text{II} = \{\mathbf{e}_1\}$（$s = 1$）。显然 $\text{I}$ 可由 $\text{II}$ 线性表示，但 $r = s = 1$，不满足 $r > s$。
- **（C）若 $\text{II}$ 线性无关，则 $r \le s$（错）**：$\text{II}$ 线性无关只保证 $r(\text{II}) = s$，但被表示的向量组 $\text{I}$ 可以把同一个向量重复放入任意多次，从而让 $r$ 远大于 $s$。反例：取 $\text{II} = \{\mathbf{e}_1\}$（$s = 1$，线性无关），$\text{I} = \{\mathbf{e}_1, 2\mathbf{e}_1\}$（$r = 2$），此时 $\text{I}$ 可由 $\text{II}$ 线性表示，但 $r = 2 > s = 1$。
- **（D）若 $\text{II}$ 线性相关，则 $r > s$（错）**：$\text{II}$ 自身有冗余向量，并不妨碍 $\text{I}$ 只取其中更少的向量。反例：取 $\text{II} = \{\mathbf{e}_1, \mathbf{e}_1\}$（$s = 2$，线性相关），$\text{I} = \{\mathbf{e}_1\}$（$r = 1$），此时 $r = 1 < s = 2$。

#### 条件变式

如果在原题条件中进一步加上“**且向量组 $\text{I}$ 与 $\text{II}$ 等价**”，那么命题“若 $\text{II}$ 线性无关，则 $r \le s$”是否成立？

**仍然不成立。** 上面用于反驳（C）的反例 $\text{II} = \{\mathbf{e}_1\}$、$\text{I} = \{\mathbf{e}_1, 2\mathbf{e}_1\}$ 依然彼此等价（张成同一条直线），而 $r = 2 > s = 1$。向量组等价只保证 $r(\text{I}) = r(\text{II})$，并不限制冗余向量的个数；只有当“**$\text{I}$ 与 $\text{II}$ 等价，且两者各自都线性无关**”时，才能推出 $r = r(\text{I}) = r(\text{II}) = s$。

---

### 例 2：[2018 年第 8 题](../../chapters/linear-algebra/03-vectors-rank.md#q2018-8)（选择题）

**原题**（[在章节题单中查看](../../chapters/linear-algebra/03-vectors-rank.md#q2018-8)）：

<img src="../../chapters/bank/2018/q08.png" alt="10 (2018)" width="589" style="display: block; width: 36.79em; max-width: 100%; height: auto; margin: 14px 0;">

#### 条件翻译

本题要求在一般 $n$ 阶矩阵 $A, B$ 的条件下，辨别水平分块矩阵秩的恒等式。水平拼接两个矩阵 $(M, N)$，其秩等于合并后的列空间 $\operatorname{Col}(M) + \operatorname{Col}(N)$ 的维数；从初等变换角度看，右乘可逆分块矩阵不改变秩。观察（A）中的 $(A, AB)$，右侧分块 $AB$ 的每一列都是 $A$ 各列的线性组合，因此可以直接用分块初等列变换消去 $AB$。

#### 严谨推导

对 $n \times 2n$ 分块矩阵 $(A, AB)$ 右乘 $2n$ 阶可逆分块矩阵 $\begin{pmatrix} E & -B \\ O & E \end{pmatrix}$：

$$(A, AB)\begin{pmatrix} E & -B \\ O & E \end{pmatrix} = (A, -AB + AB) = (A, O).$$

由于右乘可逆矩阵不改变矩阵的秩，立刻得到

$$r(A, AB) = r(A, O) = r(A).$$

因此 **（A）恒成立**。从列空间的角度同样一目了然：因为 $\operatorname{Col}(AB) \subseteq \operatorname{Col}(A)$，把 $AB$ 的列并入 $A$ 后，列空间保持为 $\operatorname{Col}(A)$ 不变，维数自然仍为 $r(A)$。

#### 干扰项分析与反例

其余三个选项各自混淆了一类基本结构，用 $2$ 阶 $0$-$1$ 矩阵即可逐一证伪：

- **（B）$r(A, BA) = r(A)$（错）**：$BA$ 是对 $A$ **左乘** $B$，得到的是 $A$ 的**行**的线性组合，而非列的线性组合，因此 $\operatorname{Col}(BA)$ 未必包含于 $\operatorname{Col}(A)$。反例：取
  $$A = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}, \qquad B = \begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix},$$
  则 $BA = \begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix}$，于是 $r(A) = 1$，而
  $$r(A, BA) = r\begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 0 & 1 & 0 \end{pmatrix} = 2 \neq 1.$$
- **（C）$r(A, B) = \max\{r(A), r(B)\}$（错）**：水平拼接的秩是两个列空间之和的维数，而非两维数之最大值；当两列空间交集为零时，秩会相加。反例：取
  $$A = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}, \qquad B = \begin{pmatrix} 0 & 0 \\ 0 & 1 \end{pmatrix},$$
  则 $\max\{r(A), r(B)\} = 1$，但 $r(A, B) = 2$。
- **（D）$r(A, B) = r(A^{\mathrm{T}}, B^{\mathrm{T}})$（错）**：虽然单个矩阵满足 $r(A) = r(A^{\mathrm{T}})$ 且 $r(B) = r(B^{\mathrm{T}})$，但水平拼接 $(A, B)$ 衡量的是**列空间之和** $\operatorname{Col}(A) + \operatorname{Col}(B)$ 的维数，而 $(A^{\mathrm{T}}, B^{\mathrm{T}})$ 衡量的是**行空间之和** $\operatorname{Row}(A) + \operatorname{Row}(B)$ 的维数，两者并不必然相等。反例：取
  $$A = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}, \qquad B = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix},$$
  则 $A$ 与 $B$ 的非零元均在第 $1$ 行，故 $r(A, B) = 1$；但 $A^{\mathrm{T}} = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$，$B^{\mathrm{T}} = \begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix}$，非零元分别位于第 $1$ 行和第 $2$ 行，故 $r(A^{\mathrm{T}}, B^{\mathrm{T}}) = 2 \neq 1$。

#### 条件变式

1. 若将（B）中的水平拼接 $(A, BA)$ 改为**竖直拼接** $\begin{pmatrix} A \\ BA \end{pmatrix}$，等式 $r\begin{pmatrix} A \\ BA \end{pmatrix} = r(A)$ 是否恒成立？
   **恒成立。** 左乘可逆分块矩阵 $\begin{pmatrix} E & O \\ -B & E \end{pmatrix}\begin{pmatrix} A \\ BA \end{pmatrix} = \begin{pmatrix} A \\ O \end{pmatrix}$，即得 $r\begin{pmatrix} A \\ BA \end{pmatrix} = r(A)$。
2. （D）的正确转置形式是什么？
   对整体分块矩阵 $(A, B)$ 取转置得 $(A, B)^{\mathrm{T}} = \begin{pmatrix} A^{\mathrm{T}} \\ B^{\mathrm{T}} \end{pmatrix}$，由 $r(M) = r(M^{\mathrm{T}})$ 知
   $$r(A, B) = r\begin{pmatrix} A^{\mathrm{T}} \\ B^{\mathrm{T}} \end{pmatrix},$$
   而不是 $r(A^{\mathrm{T}}, B^{\mathrm{T}})$。

---

### 例 3：[2021 年第 9 题](../../chapters/linear-algebra/03-vectors-rank.md#q2021-9)（选择题）

**原题**（[在章节题单中查看](../../chapters/linear-algebra/03-vectors-rank.md#q2021-9)）：

<img src="../../chapters/bank/2021/q09.png" alt="07 (2021)" width="737" style="display: block; width: 46.04em; max-width: 100%; height: auto; margin: 14px 0;">

#### 条件翻译

题干给出两个 $3$ 阶矩阵 $A = (\boldsymbol{\alpha}_1, \boldsymbol{\alpha}_2, \boldsymbol{\alpha}_3)$ 与 $B = (\boldsymbol{\beta}_1, \boldsymbol{\beta}_2, \boldsymbol{\beta}_3)$，且列向量组 $\boldsymbol{\alpha}_1, \boldsymbol{\alpha}_2, \boldsymbol{\alpha}_3$ 可由 $\boldsymbol{\beta}_1, \boldsymbol{\beta}_2, \boldsymbol{\beta}_3$ 线性表出。按照第一章建立的矩阵翻译规则，立刻写出：

$$\exists 3\text{ 阶矩阵 } C, \quad \text{使得} \quad A = BC.$$

四个选项都在比较 $A\mathbf{x} = \mathbf{0}$、$B\mathbf{x} = \mathbf{0}$、$A^{\mathrm{T}}\mathbf{x} = \mathbf{0}$、$B^{\mathrm{T}}\mathbf{x} = \mathbf{0}$ 的解空间包含关系。因为系数矩阵 $C$ 位于**右侧**，直接右乘 $\mathbf{x}$ 无法把 $B\mathbf{x}$ 或 $A\mathbf{x}$ 单独隔离出来；只需两边取转置，把系数矩阵换到**左侧**，解空间包含关系便自然浮现。

#### 严谨推导

对 $A = BC$ 两边取转置，得

$$A^{\mathrm{T}} = (BC)^{\mathrm{T}} = C^{\mathrm{T}} B^{\mathrm{T}}.$$

设 $\mathbf{x} \in \mathbb{R}^3$ 是方程组 $B^{\mathrm{T}}\mathbf{x} = \mathbf{0}$ 的任意解。在等式 $B^{\mathrm{T}}\mathbf{x} = \mathbf{0}$ 两边左乘 $C^{\mathrm{T}}$，得

$$A^{\mathrm{T}}\mathbf{x} = C^{\mathrm{T}}(B^{\mathrm{T}}\mathbf{x}) = C^{\mathrm{T}}\mathbf{0} = \mathbf{0}.$$

这表明 $\mathbf{x}$ 必是 $A^{\mathrm{T}}\mathbf{x} = \mathbf{0}$ 的解。因此 **$B^{\mathrm{T}}\mathbf{x} = \mathbf{0}$ 的解均为 $A^{\mathrm{T}}\mathbf{x} = \mathbf{0}$ 的解**，应选 **（D）**。

从正交补的几何意义核对方向：$B^{\mathrm{T}}\mathbf{x} = \mathbf{0}$ 意味着 $\mathbf{x}$ 与 $\boldsymbol{\beta}_1, \boldsymbol{\beta}_2, \boldsymbol{\beta}_3$ 全部正交；既然每个 $\boldsymbol{\alpha}_j$ 都是 $\boldsymbol{\beta}_1, \boldsymbol{\beta}_2, \boldsymbol{\beta}_3$ 的线性组合，那么 $\mathbf{x}$ 必然也与每个 $\boldsymbol{\alpha}_j$ 正交，即 $A^{\mathrm{T}}\mathbf{x} = \mathbf{0}$。这一几何直觉能彻底避免把包含方向记反。

#### 干扰项分析与反例

- **（A）与（B）（错）**：取特例 $A = O$，$B = E$（零矩阵的列显然可由单位矩阵的列线性表出，对应 $C = O$）。此时 $A\mathbf{x} = \mathbf{0}$ 与 $A^{\mathrm{T}}\mathbf{x} = \mathbf{0}$ 的解空间均为整个 $\mathbb{R}^3$，而 $B\mathbf{x} = \mathbf{0}$ 与 $B^{\mathrm{T}}\mathbf{x} = \mathbf{0}$ 都只有零解 $\mathbf{0}$。显然 $\mathbb{R}^3$ 不包含于 $\{\mathbf{0}\}$，一次即可排除（A）与（B）。
- **（C）$B\mathbf{x} = \mathbf{0}$ 的解均为 $A\mathbf{x} = \mathbf{0}$ 的解（错）**：在 $A = BC$ 两边右乘 $\mathbf{x}$ 得 $A\mathbf{x} = B(C\mathbf{x})$，即使 $B\mathbf{x} = \mathbf{0}$，向量 $C\mathbf{x}$ 也不一定落入 $B$ 的零空间中。反例：取
  $$B = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix}, \qquad C = \begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix}, \qquad A = BC = \begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix}.$$
  取 $\mathbf{x} = (0, 1, 0)^{\mathrm{T}}$，满足 $B\mathbf{x} = \mathbf{0}$，但 $A\mathbf{x} = (1, 0, 0)^{\mathrm{T}} \neq \mathbf{0}$，故（C）不成立。

#### 条件变式

若将题干改为“$A$ 的**行向量组**可由 $B$ 的**行向量组**线性表出”，选项不变，应选哪一项？

**应选（C）。** 因为此时存在 $3$ 阶矩阵 $C$ 使得 $A = CB$（左乘），于是对任意满足 $B\mathbf{x} = \mathbf{0}$ 的向量 $\mathbf{x}$，立即有 $A\mathbf{x} = C(B\mathbf{x}) = \mathbf{0}$，即 $B\mathbf{x} = \mathbf{0}$ 的解均为 $A\mathbf{x} = \mathbf{0}$ 的解。

---

### 例 4：[2024 年第 16 题](../../chapters/linear-algebra/03-vectors-rank.md#q2024-16)（填空题）

**原题**（[在章节题单中查看](../../chapters/linear-algebra/03-vectors-rank.md#q2024-16)）：

<img src="../../chapters/bank/2024/q16.png" alt="04 (2024)" width="736" style="display: block; width: 46.00em; max-width: 100%; height: auto; margin: 14px 0;">

#### 条件翻译

设 $A = (\boldsymbol{\alpha}_1, \boldsymbol{\alpha}_2, \boldsymbol{\alpha}_3)$ 是由这三个 $4$ 维列向量拼成的 $4 \times 3$ 矩阵。题干“$\boldsymbol{\alpha}_1, \boldsymbol{\alpha}_2, \boldsymbol{\alpha}_3$ 线性相关，且其中任意两个向量均线性无关”同时包含两条相互独立的约束：

1. **全体线性相关**：$r(\boldsymbol{\alpha}_1, \boldsymbol{\alpha}_2, \boldsymbol{\alpha}_3) \le 2$；
2. **任意两个线性无关**：任意两列均不成比例（从而 $r(\boldsymbol{\alpha}_1, \boldsymbol{\alpha}_2, \boldsymbol{\alpha}_3) = 2$，且任意两列都构成极大线性无关组）。

在动笔消元之前，先观察三个向量的结构：$\boldsymbol{\alpha}_1 = (a, 1, -1, 1)^{\mathrm{T}}$ 与 $\boldsymbol{\alpha}_3 = (1, a, -1, 1)^{\mathrm{T}}$ 的第 $3$、$4$ 分量完全相同。如果 $a = 1$，那么 $\boldsymbol{\alpha}_1 = \boldsymbol{\alpha}_3 = (1, 1, -1, 1)^{\mathrm{T}}$，直接违背“任意两个向量线性无关”。由此先锁定一个硬约束：**$a \neq 1$**。

#### 严谨推导

因为 $\boldsymbol{\alpha}_1, \boldsymbol{\alpha}_3$ 线性无关，而全体三个向量线性相关，所以 $\boldsymbol{\alpha}_2$ 必可由 $\boldsymbol{\alpha}_1, \boldsymbol{\alpha}_3$ 唯一线性表出，即存在常数 $c_1, c_3$ 使得

$$\boldsymbol{\alpha}_2 = c_1\boldsymbol{\alpha}_1 + c_3\boldsymbol{\alpha}_3.$$

按四个分量展开，得到关于 $c_1, c_3$ 与参数 $a, b$ 的方程组：

$$\begin{cases} c_1 a + c_3 = 1, & (1) \\ c_1 + c_3 a = 1, & (2) \\ -c_1 - c_3 = b, & (3) \\ c_1 + c_3 = a. & (4) \end{cases}$$

利用方程组的对称性消去未知数 $c_1, c_3$：

1. 将 $(3)$ 式与 $(4)$ 式相加，立刻消去 $c_1 + c_3$，得
   $$b + a = 0 \implies b = -a.$$
2. 将 $(1)$ 式与 $(2)$ 式相加，得
   $$(a + 1)(c_1 + c_3) = 2.$$
   把 $(4)$ 式中的 $c_1 + c_3 = a$ 代入上式，得
   $$a(a + 1) = 2 \implies a^2 + a - 2 = 0 \implies (a + 2)(a - 1) = 0.$$
3. 结合前面由“任意两个线性无关”推出的 $a \neq 1$，舍去增根 $a = 1$，唯一剩下
   $$a = -2, \qquad b = -a = 2.$$
4. **回代检验**：当 $a = -2, b = 2$ 时，三个向量分别为
   $$\boldsymbol{\alpha}_1 = (-2, 1, -1, 1)^{\mathrm{T}}, \qquad \boldsymbol{\alpha}_2 = (1, 1, 2, -2)^{\mathrm{T}}, \qquad \boldsymbol{\alpha}_3 = (1, -2, -1, 1)^{\mathrm{T}}.$$
   直接验证可得 $\boldsymbol{\alpha}_2 = -\boldsymbol{\alpha}_1 - \boldsymbol{\alpha}_3$（线性相关），且任意两个向量均不成比例（任意两个线性无关），全部条件均满足。

故最终结果为

$$ab = (-2) \times 2 = -4.$$

> [!NOTE]
> 本题也可以对 $4 \times 3$ 矩阵 $A$ 直接计算各 $3$ 阶子式令其为零来求解 $a, b$，但同样必须用“任意两个向量线性无关”把使 $\boldsymbol{\alpha}_1 = \boldsymbol{\alpha}_3$ 的增根 $a = 1$ 筛去。用 $\boldsymbol{\alpha}_2 = c_1\boldsymbol{\alpha}_1 + c_3\boldsymbol{\alpha}_3$ 配合对称相加，能省去多阶行列式的展开计算，且每一步的代数含义清晰。

#### 条件变式

如果把题干中的“且其中任意两个向量均线性无关”删去，仅保留“$\boldsymbol{\alpha}_1, \boldsymbol{\alpha}_2, \boldsymbol{\alpha}_3$ 线性相关”，$ab$ 是否仍然唯一确定？

**不再唯一。** 当 $a = 1$ 时，$\boldsymbol{\alpha}_1 = \boldsymbol{\alpha}_3 = (1, 1, -1, 1)^{\mathrm{T}}$，此时无论 $b$ 取何实数，三个向量均线性相关，从而 $ab = b$ 可以取遍全体实数。这说明“任意两个线性无关”正是把解唯一锁定为 $a = -2, b = 2$ 的关键条件。

---

## 四、巩固回练与掌握标准

### 1. 真题回练一：[2023 年第 10 题](../../chapters/linear-algebra/03-vectors-rank.md#q2023-10)（选择题）

<img src="../../chapters/bank/2023/q10.png" alt="05 (2023)" width="722" style="display: block; width: 45.14em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>点击核对思路与答案</summary>

- **方法一（子空间交集与线性方程组通法）**：
  $\boldsymbol{\gamma}$ 既可由 $\boldsymbol{\alpha}_1, \boldsymbol{\alpha}_2$ 线性表出，又可由 $\boldsymbol{\beta}_1, \boldsymbol{\beta}_2$ 线性表出，即 $\boldsymbol{\gamma} \in \operatorname{span}\{\boldsymbol{\alpha}_1, \boldsymbol{\alpha}_2\} \cap \operatorname{span}\{\boldsymbol{\beta}_1, \boldsymbol{\beta}_2\}$。设
  $$\boldsymbol{\gamma} = x_1\boldsymbol{\alpha}_1 + x_2\boldsymbol{\alpha}_2 = y_1\boldsymbol{\beta}_1 + y_2\boldsymbol{\beta}_2,$$
  移项得齐次线性方程组 $(\boldsymbol{\alpha}_1, \boldsymbol{\alpha}_2, -\boldsymbol{\beta}_1, -\boldsymbol{\beta}_2)\mathbf{z} = \mathbf{0}$，其中 $\mathbf{z} = (x_1, x_2, y_1, y_2)^{\mathrm{T}}$。对系数矩阵做初等行变换求解，得基础解系对应 $x_1 = 3k,\ x_2 = -k,\ y_1 = k,\ y_2 = -k$（$k \in \mathbb{R}$）。代回得
  $$\boldsymbol{\gamma} = 3k(1, 2, 3)^{\mathrm{T}} - k(2, 1, 1)^{\mathrm{T}} = k(1, 5, 8)^{\mathrm{T}}$$
  （同样可由 $k(2, 5, 9)^{\mathrm{T}} - k(1, 0, 1)^{\mathrm{T}} = k(1, 5, 8)^{\mathrm{T}}$ 验算）。
- **方法二（三维空间几何视角）**：
  $\operatorname{span}\{\boldsymbol{\alpha}_1, \boldsymbol{\alpha}_2\}$ 与 $\operatorname{span}\{\boldsymbol{\beta}_1, \boldsymbol{\beta}_2\}$ 是 $\mathbb{R}^3$ 中两个过原点的平面，$\boldsymbol{\gamma}$ 沿两平面的交线方向。两平面的法向量分别为
  $$\mathbf{n}_1 = \boldsymbol{\alpha}_1 \times \boldsymbol{\alpha}_2 = (1, 2, 3)^{\mathrm{T}} \times (2, 1, 1)^{\mathrm{T}} = (-1, 5, -3)^{\mathrm{T}},$$
  $$\mathbf{n}_2 = \boldsymbol{\beta}_1 \times \boldsymbol{\beta}_2 = (2, 5, 9)^{\mathrm{T}} \times (1, 0, 1)^{\mathrm{T}} = (5, 7, -5)^{\mathrm{T}}.$$
  交线方向向量同时垂直于 $\mathbf{n}_1$ 与 $\mathbf{n}_2$，取叉积得
  $$\mathbf{n}_1 \times \mathbf{n}_2 = (-4, -20, -32)^{\mathrm{T}} = -4(1, 5, 8)^{\mathrm{T}}.$$
- **答案**：**（D）**。

</details>

### 2. 真题回练二：[2019 年第 22 题](../../chapters/linear-algebra/03-vectors-rank.md#q2019-22)（解答题，满分 11 分）

<img src="../../chapters/bank/2019/q22.png" alt="09 (2019)" width="738" style="display: block; width: 46.11em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>点击核对思路与答案</summary>

- **第一步：计算行列式 $|A|$ 与 $|B|$，确定满秩与非满秩的分界点**：
  记 $A = (\boldsymbol{\alpha}_1, \boldsymbol{\alpha}_2, \boldsymbol{\alpha}_3)$，$B = (\boldsymbol{\beta}_1, \boldsymbol{\beta}_2, \boldsymbol{\beta}_3)$，则
  $$|A| = \begin{vmatrix} 1 & 1 & 1 \\ 1 & 0 & 2 \\ 4 & 4 & a^2 + 3 \end{vmatrix} = 1 - a^2, \qquad |B| = \begin{vmatrix} 1 & 0 & 1 \\ 1 & 2 & 3 \\ a + 3 & 1 - a & a^2 + 3 \end{vmatrix} = 2(a^2 - 1).$$
  两者的零点均为 $a = \pm 1$。
- **第二步：利用 $r(A) = r(B) = r(A, B)$ 分类讨论等价性**：
  1. 当 $a \neq \pm 1$ 时：$|A| \neq 0$ 且 $|B| \neq 0$，故 $r(A) = r(B) = 3$。两个向量组都张成整个 $\mathbb{R}^3$，因此**等价**。
  2. 当 $a = 1$ 时：$A = \begin{pmatrix} 1 & 1 & 1 \\ 1 & 0 & 2 \\ 4 & 4 & 4 \end{pmatrix}$，$B = \begin{pmatrix} 1 & 0 & 1 \\ 1 & 2 & 3 \\ 4 & 0 & 4 \end{pmatrix}$。两个矩阵都满足第 $3$ 行等于第 $1$ 行的 $4$ 倍，且前两行线性无关，对增广矩阵 $(A \mid B)$ 做初等行变换可得 $r(A) = r(B) = r(A, B) = 2$，因此**等价**。
  3. 当 $a = -1$ 时：$A = \begin{pmatrix} 1 & 1 & 1 \\ 1 & 0 & 2 \\ 4 & 4 & 4 \end{pmatrix}$ 仍满足第 $3$ 行等于第 $1$ 行的 $4$ 倍，但 $B$ 的第 $1$ 列 $\boldsymbol{\beta}_1 = (1, 1, 2)^{\mathrm{T}}$ 不满足这一线性关系，从而 $r(A, B) = 3 > r(A) = 2$，因此**不等价**。

  综上，当且仅当 **$a \neq -1$** 时，两个向量组等价。
- **第三步：用 $\boldsymbol{\alpha}_1, \boldsymbol{\alpha}_2, \boldsymbol{\alpha}_3$ 线性表出 $\boldsymbol{\beta}_3$（注意区分表示是否唯一）**：
  对比各分量，注意到 $\boldsymbol{\beta}_3 - \boldsymbol{\alpha}_3 = (0, 1, 0)^{\mathrm{T}} = \boldsymbol{\alpha}_1 - \boldsymbol{\alpha}_2$，因此对一切 $a$ 都有一个特解：
  $$\boldsymbol{\beta}_3 = \boldsymbol{\alpha}_1 - \boldsymbol{\alpha}_2 + \boldsymbol{\alpha}_3.$$
  - 当 $a \neq \pm 1$ 时，$|A| \neq 0$，$\boldsymbol{\alpha}_1, \boldsymbol{\alpha}_2, \boldsymbol{\alpha}_3$ 线性无关，线性表出**唯一**：
    $$\boldsymbol{\beta}_3 = \boldsymbol{\alpha}_1 - \boldsymbol{\alpha}_2 + \boldsymbol{\alpha}_3.$$
  - 当 $a = 1$ 时，$r(A) = 2$，齐次方程 $A\mathbf{x} = \mathbf{0}$ 的通解由基础解系 $(2, -1, -1)^{\mathrm{T}}$ 生成（即 $2\boldsymbol{\alpha}_1 - \boldsymbol{\alpha}_2 - \boldsymbol{\alpha}_3 = \mathbf{0}$）。此时线性表出**不唯一**，全部表示式为
    $$\boldsymbol{\beta}_3 = (1 + 2k)\boldsymbol{\alpha}_1 - (1 + k)\boldsymbol{\alpha}_2 + (1 - k)\boldsymbol{\alpha}_3, \qquad k \in \mathbb{R}.$$

</details>

### 掌握标准

合上讲义后，如果能够独立做到以下五点，说明本章的核心脉络已经真正掌握：

1. **双向翻译**：看到“向量组 $\text{I}$ 可由 $\text{II}$ 线性表出”，能自然写出 $A = BC$ 与 $\operatorname{Col}(A) \subseteq \operatorname{Col}(B)$，并由 $A^{\mathrm{T}} = C^{\mathrm{T}}B^{\mathrm{T}}$ 严格推出 $r(A) \le r(B)$ 以及 $B^{\mathrm{T}}\mathbf{x} = \mathbf{0}$ 与 $A^{\mathrm{T}}\mathbf{x} = \mathbf{0}$ 的解空间包含方向；同时能区分列线性表出（$A = BC$）与行线性表出（$A = CB$）。
2. **理解秩的不变性与不等式来源**：能从列空间、行空间与齐次方程同解的角度解释 $r(AB) \le \min(r(A), r(B))$、$r(A^{\mathrm{T}}A) = r(A)$ 以及初等行变换为何不改变列向量之间的线性关系。
3. **分块求秩与反例证伪**：遇到抽象分块矩阵的秩命题，能用可逆分块初等矩阵消零块证明成立的等式，并用 $2$ 阶 $0$-$1$ 矩阵构造反例排除不成立的选项。
4. **含参向量组筛选增根**：处理“全体线性相关且任意两个线性无关”等含参条件时，能把“任意两个线性无关”转化为排除增根的约束，并对最终参数做回代验证。
5. **向量组等价与非唯一表出**：判断向量组等价时，能先用行列式分出满秩与非满秩两支，逐点检验 $r(A) = r(B) = r(A, B)$；在非满秩情形下求线性表出时，不遗漏齐次方程通解所带来的自由参数 $k$。
