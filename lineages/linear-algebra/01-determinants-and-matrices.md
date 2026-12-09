# 行列式与矩阵运算

> 返回：[知识脉络总览](../README.md) · 章节题单：[行列式](../../chapters/linear-algebra/01-determinants.md) · [矩阵](../../chapters/linear-algebra/02-matrices.md)

矩阵与行列式是线性代数的运算底座：矩阵乘法的列组合与行组合视角决定了一切初等变换与分块计算的方向，可逆矩阵刻画了不丢失信息的双射变换，而行列式与伴随矩阵则在不必展开具体元素的前提下，把乘法、逆矩阵与奇异性串联成一条闭合的代数链。

---

## 一、矩阵乘法的列视角与行视角

不要把矩阵乘法只看成机械的“行乘列求和”。先看矩阵乘列向量 $A\mathbf{x}$：若把 $A$ 按列写成 $A = (\mathbf{a}_1, \mathbf{a}_2, \dots, \mathbf{a}_n)$，$\mathbf{x} = (x_1, \dots, x_n)^T$，则
$$A\mathbf{x} = x_1 \mathbf{a}_1 + x_2 \mathbf{a}_2 + \cdots + x_n \mathbf{a}_n.$$
也就是说，**$A\mathbf{x}$ 是 $A$ 的各列向量的线性组合，组合系数正是 $\mathbf{x}$ 的各分量**。推广到两个矩阵相乘 $AB$，立刻得到两种最核心的结构视角：

- **列组合视角**：把 $B$ 按列分块为 $(\mathbf{b}_1, \dots, \mathbf{b}_k)$，则 $AB = (A\mathbf{b}_1, \dots, A\mathbf{b}_k)$。**$AB$ 的第 $j$ 列是 $A$ 的各列按 $\mathbf{b}_j$ 为系数的线性组合**。
- **行组合视角**：把 $A$ 按行分块，则 **$AB$ 的第 $i$ 行是 $B$ 的各行按 $A$ 的第 $i$ 行为系数的线性组合**。

用一个简单的 $2\times 2$ 乘积直观对照这两种视角：
$$\begin{pmatrix} 1 & 2 \\ 0 & 3 \end{pmatrix} \begin{pmatrix} 4 & -1 \\ 5 & 2 \end{pmatrix} = \begin{pmatrix} 14 & 3 \\ 15 & 6 \end{pmatrix}.$$
从列看，第 $1$ 列 $\begin{pmatrix}14\\15\end{pmatrix} = 4\begin{pmatrix}1\\0\end{pmatrix} + 5\begin{pmatrix}2\\3\end{pmatrix}$；从行看，第 $1$ 行 $(14, 3) = 1\cdot(4,-1) + 2\cdot(5,2)$。

只要左矩阵的列划分与右矩阵的行划分匹配，**分块矩阵的乘法规则与普通矩阵完全一致**。因此，矩阵方程 $AP = B$ 可以按 $P = (\mathbf{p}_1, \dots, \mathbf{p}_n)$ 与 $B = (\mathbf{b}_1, \dots, \mathbf{b}_n)$ 拆成一组同系数矩阵的线性方程 $A\mathbf{p}_j = \mathbf{b}_j$。

---

## 二、初等变换与初等矩阵（左行右列）

三种初等变换（互换两行/列、某行/列乘非零常数 $k$、把某行/列的 $k$ 倍加到另一行/列）对应三类可逆的初等矩阵 $E_{ij}$、$E_i(k)$、$E_{ij}(k)$，由“行组合/列组合”视角直接得出：**左乘做行变换，右乘做列变换**。

- **两步动作的次序**：对 $A$ 先左乘 $P_1$ 再左乘 $P_2$（即 $P_2 P_1 A$），表示先做 $P_1$ 对应的行变换、再做 $P_2$ 对应的行变换；对 $A$ 先右乘 $Q_1$ 再右乘 $Q_2$（即 $A Q_1 Q_2$），列变换顺序从左到右叠加。反过来，若已知 $PAQ = E$，只需把单位阵 $E$ 同步跟着做相同的行变换与列变换，就能分别读出 $P$ 与 $Q$（对 $(A \mid E)$ 只做行变换得 $(E \mid A^{-1})$ 正是 $Q=E$ 的特例）。
- **初等矩阵的逆（直接反做一次变换）**：
  - 对换：$E_{ij}^{-1} = E_{ij}$，$E_{ij}^T = E_{ij}$；
  - 倍乘：$E_i(k)^{-1} = E_i(1/k)$，$E_i(k)^T = E_i(k)$；
  - 倍加：$E_{ij}(k)^{-1} = E_{ij}(-k)$（只把非对角线上的 $k$ 变号）。

> [!WARNING]
> **倍加矩阵的转置与乘法顺序最易出错**：把第 $j$ 行的 $k$ 倍加到第 $i$ 行，对应初等矩阵 $E_{ij}(k)$ 的第 $(i, j)$ 位置为 $k$；一旦转置，$E_{ij}(k)^T = E_{ji}(k)$，非对角元 $k$ 会跑到对称的 $(j, i)$ 位置（相当于对列或另一方向做倍加）。此外，连续变换的逆必须倒序：$(P_2 P_1)^{-1} = P_1^{-1} P_2^{-1}$。

若矩阵 $A$ 仅由单位矩阵 $E$ 经过若干次互换两行（或两列）得到，则 $A$ 是置换矩阵，它是有限个对换矩阵的乘积，故必满足 $A^{-1} = A^T$（正交矩阵），且 $|A| = \pm 1$。

---

## 三、可逆矩阵与矩阵方程求解

对 $n$ 阶方阵 $A$，以下条件彼此等价，构成判断“变换是否丢失信息”的闭环：
$$A \text{ 可逆} \iff |A| \neq 0 \iff r(A) = n \iff A\mathbf{x} = \mathbf{0} \text{ 只有零解} \iff A \text{ 可表为初等矩阵之积}.$$

- **单侧逆即双侧逆**：对同阶**方阵** $A, B$，只要 $AB = E$，就自动有 $BA = E$ 且 $B = A^{-1}$，考试时无需再验证另一侧。
- **多项式与幂零矩阵求逆**：遇到 $A^k = O$ 或 $A^2 + pA + qE = O$（$q \neq 0$）时，不要去设未知元素硬求逆，直接做因式分解凑出“乘积等于 $E$”即可。例如若 $A^3 = O$，由 $(E - A)(E + A + A^2) = E - A^3 = E$ 立得 $(E - A)^{-1} = E + A + A^2$。

> [!IMPORTANT]
> **求解矩阵方程 $AX = B$ 或 $AP = B$ 前，务必先判 $|A|$ 是否为零**：若 $|A| \neq 0$，可构造增广矩阵 $(A \mid B) \xrightarrow{\text{行变换}} (E \mid A^{-1}B)$，或对右乘型 $XA = B$ 先取转置化为 $A^T X^T = B^T$；若 $|A| = 0$，绝不能写 $A^{-1}$，必须化简 $(A \mid B)$ 为行最简形，先核对 $r(A) = r(A, B)$ 以保证有解，再按列求出通解（若还要求 $P$ 可逆，需额外附加 $|P| \neq 0$）。

处理分块矩阵的逆时，不必死背公式，直接用“左乘乘回去等于 $E$”配凑即可。例如对分块上三角矩阵（$A, B$ 可逆）：

$$
\begin{pmatrix} A & C \\ O & B \end{pmatrix}^{-1} = \begin{pmatrix} A^{-1} & -A^{-1}CB^{-1} \\ O & B^{-1} \end{pmatrix}.
$$

只需按分块乘回去验证右上角：$A(-A^{-1}CB^{-1}) + CB^{-1} = O$，一次写准不会正负搞反。

---

## 四、行列式的性质与分块计算

行列式的几何意义是列向量张成的有向体积，它由三条基本性质唯一确定：对每一行（列）线性、互换两行（列）变号、$|E| = 1$。由此直接推得以下运算准则：

- **数乘与转置**：$|A^T| = |A|$，而数乘 $kA$ 是把**全部 $n$ 行**都乘以 $k$，故 $|kA| = k^n |A|$（切忌漏掉阶数 $n$）。
- **可乘性与不可加性**：$|AB| = |A||B|$ 对任意同阶方阵成立；但一般地 $|A + B| \neq |A| + |B|$。
- **倍加不变**：将某一行（列）的 $k$ 倍加到另一行（列），行列式值不变。
- **分块公式（要求 $A, B$ 为方阵，阶数分别为 $m, n$）**：

$$
\begin{vmatrix} A & C \\ O & B \end{vmatrix} = \begin{vmatrix} A & O \\ C & B \end{vmatrix} = |A||B|, \qquad \begin{vmatrix} O & A \\ B & O \end{vmatrix} = (-1)^{mn}|A||B|.
$$

面对高阶稀疏行列式，不要盲目按第一行硬展开：先观察非零元分布，通过若干次行/列交换把非零元聚集成主对角块或副对角块，再严格记录交换总次数 $s$，即得 $(-1)^s |M_1||M_2|$（副对角块切记带符号 $(-1)^{mn}$）。

- **按行展开与异行展开**：$\sum_{j=1}^n a_{ij} A_{kj} = |A|\delta_{ik}$。反过来，要求某一行代数余子式的线性组合 $\sum_{j=1}^n c_j A_{ij}$，等价于把原矩阵第 $i$ 行替换成 $(c_1, \dots, c_n)$ 后求新行列式（因为替换前后第 $i$ 行各元的代数余子式完全不变）；特别地，当 $(c_1, \dots, c_n)$ 恰好等于原矩阵另一行时，组合结果直接为 $0$。

---

## 五、伴随矩阵与核心恒等式链

将 $A$ 的元素 $a_{ij}$ 替换为代数余子式 $A_{ij}$ 后**再转置**，即 $(A^*)_{ij} = A_{ji}$，称为 $A$ 的伴随矩阵 $A^*$（记住：第 $i$ 行的代数余子式排在 $A^*$ 的第 $i$ 列）。由展开定理立即得到对**所有** $n$ 阶方阵（无论是否可逆）均成立的核心恒等式：

$$
AA^* = A^*A = |A|E.
$$

当 $n \ge 2$ 且 $A$ 可逆（$|A| \neq 0$）时，两边同除 $|A|$ 可串起全部常用公式：
- $A^{-1} = \frac{1}{|A|}A^*$，$A^* = |A|A^{-1}$；
- $|A^*| = |A|^{n-1}$（由 $|A||A^*| = ||A|E| = |A|^n$ 消去 $|A|$ 得到；当 $|A| = 0$ 时 $|A^*| = 0$ 同样成立）；
- $(kA)^* = k^{n-1}A^*$，$(AB)^* = B^*A^*$，$(A^T)^* = (A^*)^T$，$(A^{-1})^* = (A^*)^{-1}$；
- $(A^*)^* = |A|^{n-2}A$（当 $|A| = 0$ 时：若 $n = 2$ 仍有 $(A^*)^* = A$；若 $n \ge 3$ 则因 $r(A^*) \le 1 < n-1$ 必有 $(A^*)^* = O$）。

> [!IMPORTANT]
> **伴随矩阵的秩三分律（不依赖可逆性）**：对 $n$ 阶矩阵 $A$（$n \ge 2$），
> - 若 $r(A) = n$，则 $|A| \neq 0$，$A^*$ 可逆，$r(A^*) = n$；
> - 若 $r(A) = n - 1$，则至少有一个 $n-1$ 阶余子式非零故 $A^* \neq O$，又因 $AA^* = O$ 有 $r(A) + r(A^*) \le n$，故 **$r(A^*) = 1$**；
> - 若 $r(A) < n - 1$，则所有 $n-1$ 阶余子式全为零，故 $A^* = O$，$r(A^*) = 0$。

分块对角与分块三角矩阵的伴随矩阵同样不要硬算代数余子式：先假设 $|A|\neq 0, |B|\neq 0$，直接套用 $M^* = |M|M^{-1}$ 求出表达式，再验证对一般矩阵（含不可逆情形）多项式恒等依然成立即可。例如

$$
\begin{pmatrix} A & O \\ O & B \end{pmatrix}^* = \begin{pmatrix} |B|A^* & O \\ O & |A|B^* \end{pmatrix}, \qquad \begin{pmatrix} A & C \\ O & B \end{pmatrix}^* = \begin{pmatrix} |B|A^* & -A^*CB^* \\ O & |A|B^* \end{pmatrix}.
$$

---

## 关联真题归拢

- **行列式计算与性质**：
  - [2010-14](../../chapters/linear-algebra/01-determinants.md#q2010-14)：可逆矩阵行列式与矩阵恒等变形求 $|A + B^{-1}|$
  - [2012-14](../../chapters/linear-algebra/01-determinants.md#q2012-14)：初等行变换矩阵与 $|BA^*| = |B||A^*|$
  - [2013-14](../../chapters/linear-algebra/01-determinants.md#q2013-14)：$a_{ij} = -A_{ij}$ 翻译为 $A^* = -A$ 与 $AA^* = |A|E$
  - [2014-7](../../chapters/linear-algebra/01-determinants.md#q2014-7)：稀疏 4 阶行列式交换聚块与分块计算
  - [2015-14](../../chapters/linear-algebra/01-determinants.md#q2015-14)：矩阵多项式特征值与行列式乘积
  - [2018-14](../../chapters/linear-algebra/01-determinants.md#q2018-14)：列拼装矩阵方程与 $|AP| = |A||P|$
  - [2019-14](../../chapters/linear-algebra/01-determinants.md#q2019-14)：代数余子式线性组合逆用按行展开定理
  - [2020-14](../../chapters/linear-algebra/01-determinants.md#q2020-14)：对称分块行列式化简计算
  - [2021-16](../../chapters/linear-algebra/01-determinants.md#q2021-16)（[sprint10](../../sprint10/2021.md)）：4 阶多项式行列式的首项系数分析
  - [2023-16](../../chapters/linear-algebra/01-determinants.md#q2023-16)（[sprint10](../../sprint10/2023.md)）：超定方程有解条件 $|A|\!=\!0$ 与按行展开倍比关系
- **矩阵运算、初等变换、伴随与矩阵方程**：
  - [2011-7](../../chapters/linear-algebra/02-matrices.md#q2011-7)：左行右列初等矩阵乘积求 $A$ 与 $A^{-1}$
  - [2013-22](../../chapters/linear-algebra/02-matrices.md#q2013-22)：不可逆情形下的矩阵方程 $AC = B$ 存在性与通解
  - [2015-22](../../chapters/linear-algebra/02-matrices.md#q2015-22)：幂零矩阵 $A^3=O$ 因式分解求逆解矩阵方程
  - [2018-23](../../chapters/linear-algebra/02-matrices.md#q2018-23)：初等列变换 $AP = B$ 与可逆约束 $|P| \neq 0$
  - [2021-10](../../chapters/linear-algebra/02-matrices.md#q2021-10)（[sprint10](../../sprint10/2021.md)）：三阶矩阵的初等矩阵左右乘分解 $PAQ$
  - [2022-16](../../chapters/linear-algebra/02-matrices.md#q2022-16)（[sprint10](../../sprint10/2022.md)）：初等变换链倒序求逆与迹
  - [2023-8](../../chapters/linear-algebra/02-matrices.md#q2023-8)（[sprint10](../../sprint10/2023.md)）：分块上三角矩阵的伴随矩阵公式
  - [2024-8](../../chapters/linear-algebra/02-matrices.md#q2024-8)（[sprint10](../../sprint10/2024.md)）：初等矩阵幂与转置下的矩阵方程 $P^T A P^2 = C$
  - [2025-9](../../chapters/linear-algebra/02-matrices.md#q2025-9)（[sprint10](../../sprint10/2025.md)）：初等变换与等价条件辨析（题面待核）
  - [2026-8](../../chapters/linear-algebra/02-matrices.md#q2026-8)（[sprint10](../../sprint10/2026.md)）：置换矩阵的逆、正交性与伴随判定
