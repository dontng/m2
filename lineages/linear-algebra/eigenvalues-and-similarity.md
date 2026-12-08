# 特征值、特征向量与相似对角化

> 章节定位：[特征值、特征向量与相似矩阵](../../chapters/linear-algebra/05-eigenvalues-similarity.md)

矩阵乘以向量，本质上是对空间施加一次线性变换。面对一个一般的 $n$ 阶矩阵 $A$，当它连续作用 $k$ 次（即计算 $A^k\boldsymbol{x}$）时，向量的各个分量会彼此耦合、越来越复杂。本章要解决的核心问题是：**能否在空间中找到一组特别合适的坐标轴，使得在这组坐标轴下，矩阵 $A$ 的作用仅仅是沿着各个轴各自做独立伸缩？** 顺着这一思路，就会自然引出特征值、特征向量、相似对角化以及相似不变量四个紧密相连的概念。

---

## 一、从平面伸缩出发：特征值与特征向量的本质

### 1.1 不变方向：$A\boldsymbol{x}=\lambda\boldsymbol{x}$ 与特征方程

先在二维平面上观察一个具体矩阵的作用。取

$$A = \begin{pmatrix} 3 & 1 \\ 0 & 2 \end{pmatrix}.$$

如果把 $A$ 作用在一般向量 $\boldsymbol{u} = (1, 1)^T$ 上，得到

$$A\boldsymbol{u} = \begin{pmatrix} 3 & 1 \\ 0 & 2 \end{pmatrix}\begin{pmatrix} 1 \\ 1 \end{pmatrix} = \begin{pmatrix} 4 \\ 2 \end{pmatrix},$$

输出向量 $(4, 2)^T$ 既改变了长度，也偏离了原来 $(1, 1)^T$ 所在的方向。但是，如果我们挑出下面两个特殊的非零向量：

$$\boldsymbol{v}_1 = \begin{pmatrix} 1 \\ 0 \end{pmatrix}, \qquad \boldsymbol{v}_2 = \begin{pmatrix} 1 \\ -1 \end{pmatrix},$$

再来计算 $A$ 对它们的作用，就会发现结果异常简单：

$$A\boldsymbol{v}_1 = \begin{pmatrix} 3 \\ 0 \end{pmatrix} = 3\boldsymbol{v}_1, \qquad A\boldsymbol{v}_2 = \begin{pmatrix} 2 \\ -2 \end{pmatrix} = 2\boldsymbol{v}_2.$$

在 $A$ 的作用下，$\boldsymbol{v}_1$ 仍留在原直线上，只是被拉长了 $3$ 倍；$\boldsymbol{v}_2$ 也留在原直线上，只是被拉长了 $2$ 倍。这种**在矩阵作用下方向保持不变（或仅反向）、只发生数乘伸缩的非零向量**，就是矩阵的特征向量。

将这一观察推广到 $n$ 阶方阵 $A$：若存在数 $\lambda$ 和**非零向量** $\boldsymbol{x}$ 使得

$$A\boldsymbol{x} = \lambda\boldsymbol{x},$$

则称 $\lambda$ 为 $A$ 的**特征值**，$\boldsymbol{x}$ 为 $A$ 对应于特征值 $\lambda$ 的**特征向量**。之所以明确要求 $\boldsymbol{x} \neq \boldsymbol{0}$，是因为零向量对任意数 $\lambda$ 都平凡地满足 $A\boldsymbol{0} = \lambda\boldsymbol{0}$，不携带任何方向信息。

如何系统地找出一个矩阵的全部特征值和特征向量？把定义式移项整理为齐次线性方程组：

$$(\lambda E - A)\boldsymbol{x} = \boldsymbol{0}.$$

我们要找的是这个齐次方程组的**非零解**。由线性方程组的基本理论，齐次方程组存在非零解的充分必要条件是系数矩阵的行列式为零：

$$|\lambda E - A| = 0.$$

这就是 $A$ 的**特征方程**，左端关于 $\lambda$ 的 $n$ 次多项式 $f(\lambda) = |\lambda E - A|$ 称为**特征多项式**。求特征值与特征向量的标准路线由此确立：先解 $|\lambda E - A| = 0$ 求出全部特征值 $\lambda_i$，再把每个 $\lambda_i$ 代回齐次方程组 $(\lambda_i E - A)\boldsymbol{x} = \boldsymbol{0}$ 求基础解系，基础解系的非零线性组合就是属于 $\lambda_i$ 的全部特征向量。

> [!IMPORTANT]
> **逆向读题原则**：特征方程 $|\lambda E - A|=0$ 是“未知特征向量、求特征值”时的工具。如果题目**已经给出了一个具体的特征向量 $\boldsymbol{\alpha}$**，就不必去展开行列式 $|\lambda E - A|=0$，而应直接代入定义式 $A\boldsymbol{\alpha} = \lambda\boldsymbol{\alpha}$——这往往只需一次矩阵乘法，从不含参数的分量就能直接读出 $\lambda$，再解出其余未知参数。

---

### 1.2 迹与行列式的特征值含义

设 $n$ 阶矩阵 $A$ 在复数域上的 $n$ 个特征值（按重数计）为 $\lambda_1, \lambda_2, \dots, \lambda_n$，则特征多项式可以分解为一次因式的乘积：

$$|\lambda E - A| = (\lambda - \lambda_1)(\lambda - \lambda_2)\cdots(\lambda - \lambda_n).$$

把右端展开，比较两端的 $\lambda^{n-1}$ 项系数和常数项（或在等式两端直接令 $\lambda = 0$），立刻得到两条贯穿全章的恒等式：

$$\sum_{i=1}^n \lambda_i = a_{11} + a_{22} + \cdots + a_{nn} = \operatorname{tr}(A), \qquad \prod_{i=1}^n \lambda_i = |A|.$$

也就是说，**全部特征值之和等于矩阵的迹，全部特征值之积等于矩阵的行列式**。这两条性质有两层重要价值：
- 在概念上，它们把“矩阵的迹与行列式”和“线性变换的伸缩因子”联系了起来。例如，$|A| = 0$ 等价于 $A$ 至少有一个特征值为 $0$（存在非零向量被压缩为零，因而矩阵不可逆）。
- 在解题与计算上，每当通过展开 $|\lambda E - A| = 0$ 算出特征值后，用 $\sum \lambda_i = \operatorname{tr}(A)$ 与 $\prod \lambda_i = |A|$ 做一次口算核对，几乎可以立即发现行列式展开中的符号错误。

---

### 1.3 三类无需硬算特征多项式的常见结构

在真题中，很多矩阵并不需要把 $|\lambda E - A|$ 强行展开成高次多项式，识别下面三种结构可以直接写出特征值。

#### 1. 秩 $1$ 矩阵 $A = \boldsymbol{\alpha}\boldsymbol{\beta}^T$

设 $\boldsymbol{\alpha}, \boldsymbol{\beta}$ 为非零 $n$ 维列向量，则 $A = \boldsymbol{\alpha}\boldsymbol{\beta}^T$ 的秩为 $1$。因为齐次方程组 $A\boldsymbol{x} = \boldsymbol{0}$ 的解空间维数为 $n - r(A) = n - 1$，所以 $0$ 至少是 $A$ 的 $n - 1$ 重特征值。剩下的最后一个特征值由迹立刻确定：

$$\lambda_1 = \operatorname{tr}(A) = \boldsymbol{\beta}^T\boldsymbol{\alpha}, \qquad \lambda_2 = \lambda_3 = \cdots = \lambda_n = 0.$$

事实上，直接验证乘法也能看到 $A\boldsymbol{\alpha} = \boldsymbol{\alpha}(\boldsymbol{\beta}^T\boldsymbol{\alpha}) = (\boldsymbol{\beta}^T\boldsymbol{\alpha})\boldsymbol{\alpha}$，可见当 $\boldsymbol{\beta}^T\boldsymbol{\alpha} \neq 0$ 时，$\boldsymbol{\alpha}$ 本身就是对应于非零特征值 $\boldsymbol{\beta}^T\boldsymbol{\alpha}$ 的特征向量。

#### 2. 分块三角矩阵

若矩阵具有分块下三角或分块上三角形式

$$A = \begin{pmatrix} A_{11} & O \\ A_{21} & A_{22} \end{pmatrix} \quad \text{或} \quad A = \begin{pmatrix} A_{11} & A_{12} \\ O & A_{22} \end{pmatrix},$$

其中 $A_{11}, A_{22}$ 为方阵，则由分块矩阵的行列式公式有

$$|\lambda E - A| = |\lambda E - A_{11}|\cdot|\lambda E - A_{22}|.$$

因此，**分块三角矩阵的全部特征值，恰好是主对角线上各个子块特征值的合并**。特别地，普通上（下）三角矩阵和对角矩阵的特征值就是其主对角线上的全部元素。

#### 3. 矩阵多项式 $f(A)$

若 $A\boldsymbol{x} = \lambda\boldsymbol{x}$（$\boldsymbol{x} \neq \boldsymbol{0}$），在等式两边反复左乘 $A$，可得

$$A^2\boldsymbol{x} = A(\lambda\boldsymbol{x}) = \lambda^2\boldsymbol{x}, \quad \dots, \quad A^k\boldsymbol{x} = \lambda^k\boldsymbol{x}.$$

于是对任意多项式 $f(t) = c_m t^m + \cdots + c_1 t + c_0$，都有

$$f(A)\boldsymbol{x} = f(\lambda)\boldsymbol{x}.$$

这说明：**矩阵多项式 $f(A)$ 的特征值为 $f(\lambda)$，且对应的特征向量 $\boldsymbol{x}$ 保持不变**。类似地，当 $A$ 可逆时（此时 $\lambda \neq 0$），在 $A\boldsymbol{x} = \lambda\boldsymbol{x}$ 两边左乘 $A^{-1}$ 得到 $A^{-1}\boldsymbol{x} = \lambda^{-1}\boldsymbol{x}$，再结合 $A^* = |A|A^{-1}$ 可得 $A^*\boldsymbol{x} = \dfrac{|A|}{\lambda}\boldsymbol{x}$，特征向量同样保持不变。

---

### 例 1：[2017 年第 14 题](../../chapters/linear-algebra/05-eigenvalues-similarity.md#q2017-14)（填空题）

**原题**（[在章节题单中查看](../../chapters/linear-algebra/05-eigenvalues-similarity.md#q2017-14)）：

<img src="../../chapters/bank/2017/q14.png" alt="13 (2017)" width="582" style="display: block; width: 36.38em; max-width: 100%; height: auto; margin: 14px 0;">

#### 切入思路

题目明确给出了矩阵 $A$ 的一个具体特征向量 $\boldsymbol{\alpha} = (1, 1, 2)^T$，要求确定矩阵中的未知元素 $a$。此时不要先去算三阶行列式 $|\lambda E - A| = 0$，因为特征向量已经已知，直接把 $\boldsymbol{\alpha}$ 代入定义式 $A\boldsymbol{\alpha} = \lambda\boldsymbol{\alpha}$，就可以利用不含参数的行迅速定出 $\lambda$，再回代含参数的行求出 $a$。

#### 完整推演

由特征向量的定义，存在实数 $\lambda$ 使得 $A\boldsymbol{\alpha} = \lambda\boldsymbol{\alpha}$。展开矩阵乘法：

$$\begin{pmatrix} 4 & 1 & -2 \\ 1 & 2 & a \\ 3 & 1 & -1 \end{pmatrix}\begin{pmatrix} 1 \\ 1 \\ 2 \end{pmatrix} = \begin{pmatrix} 4 + 1 - 4 \\ 1 + 2 + 2a \\ 3 + 1 - 2 \end{pmatrix} = \begin{pmatrix} 1 \\ 3 + 2a \\ 2 \end{pmatrix} = \lambda\begin{pmatrix} 1 \\ 1 \\ 2 \end{pmatrix}.$$

比较等式两端向量的各个分量：
1. 由第 $1$ 分量得 $1 = \lambda \cdot 1$，立即解得 $\lambda = 1$；
2. 用不含参数的第 $3$ 分量做一致性核对：$2 = 1 \cdot 2$，完全吻合；
3. 将 $\lambda = 1$ 代入第 $2$ 分量，得

$$3 + 2a = 1 \cdot 1 \implies 2a = -2 \implies a = -1.$$

#### 常见失误与条件变式

- **常见失误**：先展开 $|\lambda E - A| = 0$，得到含参三次方程后再尝试把 $\boldsymbol{\alpha}$ 代入，不仅计算量成倍增加，还容易算错行列式符号；另有一类失误是算完 $\lambda$ 后不检查其余不含参数的分量，万一前一步算错便无从察觉。
- **条件变式**：如果把已知的特征向量改为 $\boldsymbol{\alpha} = (0, 1, 2)^T$（第 $1$ 分量为 $0$），还能由第 $1$ 分量直接确定 $\lambda$ 吗？**不能。** 此时第 $1$ 分量给出 $0 = \lambda \cdot 0$，对任意 $\lambda$ 恒成立，无法确定 $\lambda$；必须选取**既不含未知参数、又对应特征向量非零分量**的那一行（如第 $3$ 行）先确定 $\lambda$，再代回含参数的行求解。

---

## 二、换基对角化：$P^{-1}AP=\Lambda$ 的几何与代数意义

### 2.1 把 $P^{-1}AP=\Lambda$ 读成 $AP=P\Lambda$

对角矩阵 $\Lambda = \operatorname{diag}(\lambda_1, \lambda_2, \dots, \lambda_n)$ 是最简单的一类矩阵：求它的 $k$ 次幂只需把对角元分别取 $k$ 次幂，即 $\Lambda^k = \operatorname{diag}(\lambda_1^k, \lambda_2^k, \dots, \lambda_n^k)$。如果存在可逆矩阵 $P$，使得

$$P^{-1}AP = \Lambda,$$

就称 $A$ **可相似对角化**。这一关系一旦成立，就有 $A = P\Lambda P^{-1}$，从而 $A^k = P\Lambda^k P^{-1}$，许多与矩阵高次幂、线性递推或二次型化简相关的问题都会迎刃而解。

要真正看清可逆矩阵 $P$ 应该怎样构造，最关键的一步是在 $P^{-1}AP = \Lambda$ 两端左乘 $P$，改写为等价形式：

$$AP = P\Lambda.$$

把矩阵 $P$ 按列分块记为 $P = (\boldsymbol{p}_1, \boldsymbol{p}_2, \dots, \boldsymbol{p}_n)$，则等式两端按列展开分别为

$$AP = (A\boldsymbol{p}_1,\ A\boldsymbol{p}_2,\ \dots,\ A\boldsymbol{p}_n), \qquad P\Lambda = (\lambda_1\boldsymbol{p}_1,\ \lambda_2\boldsymbol{p}_2,\ \dots,\ \lambda_n\boldsymbol{p}_n).$$

逐列比较，立刻得到 $n$ 个极其清晰的等式：

$$A\boldsymbol{p}_1 = \lambda_1\boldsymbol{p}_1, \qquad A\boldsymbol{p}_2 = \lambda_2\boldsymbol{p}_2, \qquad \dots, \qquad A\boldsymbol{p}_n = \lambda_n\boldsymbol{p}_n.$$

再加上“$P$ 可逆 $\iff \boldsymbol{p}_1, \boldsymbol{p}_2, \dots, \boldsymbol{p}_n$ 线性无关”，对角化的全部本质就彻底敞亮了：

> [!IMPORTANT]
> **$n$ 阶矩阵 $A$ 可相似对角化的充分必要条件，是 $A$ 拥有 $n$ 个线性无关的特征向量**（换言之，空间 $\mathbb{R}^n$ 或 $\mathbb{C}^n$ 存在一组完全由 $A$ 的特征向量构成的基）。在这组基下，线性变换 $A$ 对第 $j$ 个基向量 $\boldsymbol{p}_j$ 的作用仅仅是乘以 $\lambda_j$，因此其矩阵表示正是对角矩阵 $\Lambda$。

由 $AP = P\Lambda$ 的逐列对应关系，在构造或检验使 $P^{-1}AP = \Lambda$ 的可逆矩阵 $P$ 时，必须同时核对三个基本条件：
1. **归属正确**：$P$ 的每一列都必须是 $A$ 的特征向量。需要特别注意：**属于同一特征值的特征向量的非零线性组合，仍是该特征值的特征向量**（因为 $A(c_1\boldsymbol{\alpha}_1 + c_2\boldsymbol{\alpha}_2) = \lambda(c_1\boldsymbol{\alpha}_1 + c_2\boldsymbol{\alpha}_2)$）；但**属于不同特征值的特征向量相加，绝不是特征向量**。例如若 $A\boldsymbol{\alpha}_1 = \lambda_1\boldsymbol{\alpha}_1$、$A\boldsymbol{\alpha}_2 = \lambda_2\boldsymbol{\alpha}_2$ 且 $\lambda_1 \neq \lambda_2$，则
   $$A(\boldsymbol{\alpha}_1 + \boldsymbol{\alpha}_2) = \lambda_1\boldsymbol{\alpha}_1 + \lambda_2\boldsymbol{\alpha}_2,$$
   由于 $\boldsymbol{\alpha}_1, \boldsymbol{\alpha}_2$ 线性无关且 $\lambda_1 \neq \lambda_2$，上式不可能写成某个数 $\mu$ 与 $(\boldsymbol{\alpha}_1 + \boldsymbol{\alpha}_2)$ 的乘积。
2. **次序对齐**：$P$ 的第 $j$ 列 $\boldsymbol{p}_j$ 必须严格对应 $\Lambda$ 的第 $j$ 个对角元 $\lambda_j$。如果把 $P$ 中两列交换位置，对应的 $\Lambda$ 中那两个对角元也必须同步交换。
3. **列向量线性无关**：$P$ 必须可逆（$|P| \neq 0$）。对于属于不同特征值的特征向量，有一个基本定理保底：**属于不同特征值的特征向量必线性无关**；更一般地，把各个不同特征值对应的线性无关特征向量组并在一起，整体仍然线性无关。因此当 $A$ 有 $n$ 个互不相同的特征值时，$A$ 必然有 $n$ 个线性无关的特征向量，**自动可相似对角化**。但在同一特征值的特征子空间内任意做线性组合拼列时，仍需确认所选出的向量彼此线性无关，不出现成比例或冗余的情况。

---

### 例 2：[2020 年第 8 题](../../chapters/linear-algebra/05-eigenvalues-similarity.md#q2020-8)（选择题）

**原题**（[在章节题单中查看](../../chapters/linear-algebra/05-eigenvalues-similarity.md#q2020-8)）：

<img src="../../chapters/bank/2020/q08.png" alt="07 (2020)" width="773" style="display: block; width: 48.31em; max-width: 100%; height: auto; margin: 14px 0;">

#### 切入思路

已知 $\boldsymbol{\alpha}_1, \boldsymbol{\alpha}_2$ 是 $A$ 属于特征值 $1$ 的线性无关特征向量，$\boldsymbol{\alpha}_3$ 是属于特征值 $-1$ 的特征向量，要求选出可逆矩阵 $P$ 使 $P^{-1}AP = \operatorname{diag}(1, -1, 1)$。先将目标改写为

$$A(\boldsymbol{p}_1,\ \boldsymbol{p}_2,\ \boldsymbol{p}_3) = (\boldsymbol{p}_1,\ -\boldsymbol{p}_2,\ \boldsymbol{p}_3).$$

于是对 $P$ 的三列立即形成明确约束：$\boldsymbol{p}_1, \boldsymbol{p}_3$ 必须是属于 $\lambda = 1$ 的线性无关特征向量（即 $\boldsymbol{\alpha}_1, \boldsymbol{\alpha}_2$ 的线性无关组合），而第 $2$ 列 $\boldsymbol{p}_2$ 必须是属于 $\lambda = -1$ 的特征向量（即 $c\boldsymbol{\alpha}_3$，$c \neq 0$）。

#### 完整推演

检验选项 **（D）** $P = (\boldsymbol{\alpha}_1 + \boldsymbol{\alpha}_2,\ -\boldsymbol{\alpha}_3,\ \boldsymbol{\alpha}_2)$：

1. **逐列核对归属与次序**：
   - 第 $1$ 列：$A(\boldsymbol{\alpha}_1 + \boldsymbol{\alpha}_2) = A\boldsymbol{\alpha}_1 + A\boldsymbol{\alpha}_2 = \boldsymbol{\alpha}_1 + \boldsymbol{\alpha}_2 = 1 \cdot (\boldsymbol{\alpha}_1 + \boldsymbol{\alpha}_2)$，对应 $\lambda_1 = 1$；
   - 第 $2$ 列：$A(-\boldsymbol{\alpha}_3) = -A\boldsymbol{\alpha}_3 = -(-\boldsymbol{\alpha}_3) = (-1)(-\boldsymbol{\alpha}_3)$，对应 $\lambda_2 = -1$；
   - 第 $3$ 列：$A\boldsymbol{\alpha}_2 = 1 \cdot \boldsymbol{\alpha}_2$，对应 $\lambda_3 = 1$。
   三列满足 $AP = P\operatorname{diag}(1, -1, 1)$。

2. **核对可逆性（列线性无关）**：把 $P$ 用基向量组 $(\boldsymbol{\alpha}_1, \boldsymbol{\alpha}_2, \boldsymbol{\alpha}_3)$ 表示：

   $$(\boldsymbol{\alpha}_1 + \boldsymbol{\alpha}_2,\ -\boldsymbol{\alpha}_3,\ \boldsymbol{\alpha}_2) = (\boldsymbol{\alpha}_1,\ \boldsymbol{\alpha}_2,\ \boldsymbol{\alpha}_3)\begin{pmatrix} 1 & 0 & 0 \\ 1 & 0 & 1 \\ 0 & -1 & 0 \end{pmatrix}.$$

   因为 $\boldsymbol{\alpha}_1, \boldsymbol{\alpha}_2$ 是 $\lambda = 1$ 的线性无关特征向量，$\boldsymbol{\alpha}_3$ 是 $\lambda = -1$ 的特征向量，所以 $\boldsymbol{\alpha}_1, \boldsymbol{\alpha}_2, \boldsymbol{\alpha}_3$ 线性无关；又右侧过渡矩阵的行列式为

   $$\begin{vmatrix} 1 & 0 & 0 \\ 1 & 0 & 1 \\ 0 & -1 & 0 \end{vmatrix} = 1 \cdot \big(0 - (-1)\big) = 1 \neq 0,$$

   故 $P$ 的三列线性无关，即 $P$ 可逆。因此应选 **（D）**。

#### 干扰项拆解与条件变式

- **（A）与（C）**：两者的第 $1$ 列都出现了 $\boldsymbol{\alpha}_1 + \boldsymbol{\alpha}_3$。由于 $\boldsymbol{\alpha}_1$ 与 $\boldsymbol{\alpha}_3$ 分属不同特征值 $1$ 和 $-1$，计算得 $A(\boldsymbol{\alpha}_1 + \boldsymbol{\alpha}_3) = \boldsymbol{\alpha}_1 - \boldsymbol{\alpha}_3$，不是 $\boldsymbol{\alpha}_1 + \boldsymbol{\alpha}_3$ 的倍数，故不是特征向量，直接排除。
- **（B）$P = (\boldsymbol{\alpha}_1 + \boldsymbol{\alpha}_2,\ \boldsymbol{\alpha}_2,\ -\boldsymbol{\alpha}_3)$**：这是本题最容易误选的干扰项。它的三列确实都是合法特征向量且彼此线性无关，但**列次序与目标对角阵不匹配**：它给出的是 $P^{-1}AP = \operatorname{diag}(1, 1, -1)$，而非题目指定的 $\operatorname{diag}(1, -1, 1)$。
- **条件变式**：如果把（D）改为 $P = (\boldsymbol{\alpha}_1 + \boldsymbol{\alpha}_2,\ -\boldsymbol{\alpha}_3,\ 2\boldsymbol{\alpha}_1 + 2\boldsymbol{\alpha}_2)$，还正确吗？**不正确。** 尽管三列都满足对应位置的特征方程 $AP = P\Lambda$，但第 $3$ 列是第 $1$ 列的 $2$ 倍，矩阵 $P$ 奇异不可逆，$P^{-1}$ 不存在。

---

### 例 3：[2023 年第 22 题](../../chapters/linear-algebra/05-eigenvalues-similarity.md#q2023-22)（解答题，满分 12 分）

**原题**（[在章节题单中查看](../../chapters/linear-algebra/05-eigenvalues-similarity.md#q2023-22)）：

<img src="../../chapters/bank/2023/q22.png" alt="04 (2023)" width="781" style="display: block; width: 48.79em; max-width: 100%; height: auto; margin: 14px 0;">

#### 切入思路

这是一道标准而完整的对角化解答题，分为两步：先从线性表达式 $A\boldsymbol{x}$ 的坐标形式中读出矩阵 $A$，再按“求特征值 $\to$ 用迹与行列式验算 $\to$ 逐个解齐次方程组求特征向量 $\to$ 代回 $A\boldsymbol{p}_j = \lambda_j\boldsymbol{p}_j$ 验算 $\to$ 按顺序拼出 $P$ 与 $\Lambda$”的完整流程求解。求三阶特征多项式时，优先观察行、列变换能否提公因式，尽量避免直接展开成三次多项式后再因式分解。

#### 完整推演

**第 1 问：写出矩阵 $A$。**

把等式右端按 $x_1, x_2, x_3$ 的系数写成矩阵与列向量相乘的形式：

$$A\begin{pmatrix} x_1 \\ x_2 \\ x_3 \end{pmatrix} = \begin{pmatrix} 1\cdot x_1 + 1\cdot x_2 + 1\cdot x_3 \\ 2\cdot x_1 - 1\cdot x_2 + 1\cdot x_3 \\ 0\cdot x_1 + 1\cdot x_2 - 1\cdot x_3 \end{pmatrix} = \begin{pmatrix} 1 & 1 & 1 \\ 2 & -1 & 1 \\ 0 & 1 & -1 \end{pmatrix}\begin{pmatrix} x_1 \\ x_2 \\ x_3 \end{pmatrix}.$$

由于该式对任意 $\boldsymbol{x} = (x_1, x_2, x_3)^T \in \mathbb{R}^3$ 恒成立（依次取 $\boldsymbol{x} = \boldsymbol{e}_1, \boldsymbol{e}_2, \boldsymbol{e}_3$ 即得 $A$ 的三列），故

$$A = \begin{pmatrix} 1 & 1 & 1 \\ 2 & -1 & 1 \\ 0 & 1 & -1 \end{pmatrix}.$$

**第 2 问：求可逆矩阵 $P$ 与对角矩阵 $\Lambda$ 使 $P^{-1}AP = \Lambda$。**

1. **求全部特征值**：

   $$|\lambda E - A| = \begin{vmatrix} \lambda - 1 & -1 & -1 \\ -2 & \lambda + 1 & -1 \\ 0 & -1 & \lambda + 1 \end{vmatrix}.$$

   注意到第 $2$ 列与第 $3$ 列的 $(1,2)$ 和 $(1,3)$ 元素相同，作列变换 $c_2 - c_3$ 可在第 $2$ 列制造一个零元并出现公因式 $(\lambda + 2)$：

   $$|\lambda E - A| = \begin{vmatrix} \lambda - 1 & 0 & -1 \\ -2 & \lambda + 2 & -1 \\ 0 & -(\lambda + 2) & \lambda + 1 \end{vmatrix} = (\lambda + 2)\begin{vmatrix} \lambda - 1 & 0 & -1 \\ -2 & 1 & -1 \\ 0 & -1 & \lambda + 1 \end{vmatrix}.$$

   再作行变换 $r_3 + r_2$，按第 $2$ 列展开：

   $$|\lambda E - A| = (\lambda + 2)\begin{vmatrix} \lambda - 1 & 0 & -1 \\ -2 & 1 & -1 \\ -2 & 0 & \lambda \end{vmatrix} = (\lambda + 2)\big(\lambda(\lambda - 1) - 2\big) = (\lambda + 2)(\lambda - 2)(\lambda + 1).$$

   令 $|\lambda E - A| = 0$，得三个互异特征值：$\lambda_1 = 2,\ \lambda_2 = -1,\ \lambda_3 = -2$。

   **迹与行列式复核**：
   - $\lambda_1 + \lambda_2 + \lambda_3 = 2 - 1 - 2 = -1$，而 $\operatorname{tr}(A) = 1 - 1 - 1 = -1$，一致；
   - $\lambda_1\lambda_2\lambda_3 = 2\times(-1)\times(-2) = 4$，而 $|A| = 1\cdot(1 - 1) - 1\cdot(-2 - 0) + 1\cdot(2 - 0) = 4$，一致。

2. **逐个求解齐次方程组 $(\lambda_i E - A)\boldsymbol{x} = \boldsymbol{0}$**：

   - 当 $\lambda_1 = 2$ 时：

     $$2E - A = \begin{pmatrix} 1 & -1 & -1 \\ -2 & 3 & -1 \\ 0 & -1 & 3 \end{pmatrix} \to \begin{pmatrix} 1 & -1 & -1 \\ 0 & 1 & -3 \\ 0 & -1 & 3 \end{pmatrix} \to \begin{pmatrix} 1 & 0 & -4 \\ 0 & 1 & -3 \\ 0 & 0 & 0 \end{pmatrix},$$

     取自由未知量 $x_3 = 1$，得特征向量 $\boldsymbol{\alpha}_1 = (4, 3, 1)^T$（验算：$A\boldsymbol{\alpha}_1 = (8, 6, 2)^T = 2\boldsymbol{\alpha}_1$）。

   - 当 $\lambda_2 = -1$ 时：

     $$-E - A = \begin{pmatrix} -2 & -1 & -1 \\ -2 & 0 & -1 \\ 0 & -1 & 0 \end{pmatrix} \to \begin{pmatrix} 2 & 0 & 1 \\ 0 & 1 & 0 \\ 0 & 0 & 0 \end{pmatrix},$$

     取自由未知量 $x_3 = 2$，得特征向量 $\boldsymbol{\alpha}_2 = (-1, 0, 2)^T$（验算：$A\boldsymbol{\alpha}_2 = (1, 0, -2)^T = -\boldsymbol{\alpha}_2$）。

   - 当 $\lambda_3 = -2$ 时：

     $$-2E - A = \begin{pmatrix} -3 & -1 & -1 \\ -2 & -1 & -1 \\ 0 & -1 & -1 \end{pmatrix} \to \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 1 \\ 0 & 0 & 0 \end{pmatrix},$$

     取自由未知量 $x_3 = 1$，得特征向量 $\boldsymbol{\alpha}_3 = (0, -1, 1)^T$（验算：$A\boldsymbol{\alpha}_3 = (0, 2, -2)^T = -2\boldsymbol{\alpha}_3$）。

3. **拼出可逆矩阵 $P$ 与对角矩阵 $\Lambda$**：由于 $\lambda_1, \lambda_2, \lambda_3$ 互不相同，$\boldsymbol{\alpha}_1, \boldsymbol{\alpha}_2, \boldsymbol{\alpha}_3$ 必线性无关。令

   $$P = (\boldsymbol{\alpha}_1,\ \boldsymbol{\alpha}_2,\ \boldsymbol{\alpha}_3) = \begin{pmatrix} 4 & -1 & 0 \\ 3 & 0 & -1 \\ 1 & 2 & 1 \end{pmatrix}, \qquad \Lambda = \begin{pmatrix} 2 & 0 & 0 \\ 0 & -1 & 0 \\ 0 & 0 & -2 \end{pmatrix},$$

   则 $P$ 可逆，且满足 $P^{-1}AP = \Lambda$。

#### 常见失误与条件变式

- **常见失误**：在求特征向量时直接把 $(\lambda_i E - A)$ 的某两行符号写反，或求出自由变量后代入回解时算错负号。只要养成把每个特征向量代回 $A\boldsymbol{\alpha}_i = \lambda_i\boldsymbol{\alpha}_i$ 验算的习惯，这类计算错误就能完全杜绝。
- **条件变式**：本题中能否把可逆矩阵 $P$ 换成**正交矩阵** $Q$，使得 $Q^{-1}AQ = Q^TAQ = \Lambda$？**不能。** 若存在正交矩阵 $Q$ 使 $Q^TAQ = \Lambda$，则 $A = Q\Lambda Q^T$ 必为实对称矩阵（$A^T = A$）；而本题中 $a_{12} = 1 \neq 2 = a_{21}$，$A$ 不是实对称矩阵，直接计算也可见 $\boldsymbol{\alpha}_1^T\boldsymbol{\alpha}_3 = 4\cdot 0 + 3\cdot(-1) + 1\cdot 1 = -2 \neq 0$，不同特征值的特征向量并不正交。因此本题中的 $A$ 可相似对角化，但不可正交相似对角化。

---

## 三、重特征值何时“凑不够”特征向量：代数重数与几何重数

### 3.1 一个直观反例：平面剪切矩阵

既然 $n$ 个互不相同的特征值就能保证 $n$ 阶矩阵可相似对角化，那么当特征方程出现**重根**时，矩阵还能不能对角化？答案是“不一定”，下面这个最简单的 $2\times 2$ 上三角剪切矩阵就把原因讲得很清楚：

$$S = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}.$$

先看它的几何作用：

$$S\begin{pmatrix} x \\ y \end{pmatrix} = \begin{pmatrix} x + y \\ y \end{pmatrix}.$$

这个变换保持 $y$ 坐标不变，而把每个点沿水平方向平移 $y$ 个单位。落在 $x$ 轴上的点（$y = 0$）纹丝不动，方向保持不变；而任何不在 $x$ 轴上的向量（$y \neq 0$）都会被向右或向左推斜，方向必然发生偏转。换言之，整个二维平面上**只有 $x$ 轴这一条不变直线**，根本找不到两条不共线的不变直线来充当新的坐标轴。

再从代数上验证这一点。$S$ 的特征多项式为

$$|\lambda E - S| = \begin{vmatrix} \lambda - 1 & -1 \\ 0 & \lambda - 1 \end{vmatrix} = (\lambda - 1)^2 = 0,$$

特征值 $\lambda = 1$ 作为特征方程的根出现了 $2$ 次（称它的**代数重数**为 $2$）。但解齐次方程组 $(E - S)\boldsymbol{x} = \boldsymbol{0}$：

$$E - S = \begin{pmatrix} 0 & -1 \\ 0 & 0 \end{pmatrix} \implies y = 0,\quad x \text{ 任意},$$

解空间（特征子空间）是一维的，由单个向量 $(1, 0)^T$ 张成（称它的**几何重数**为 $1$）。因为只能找到 $1$ 个线性无关的特征向量，拼不出 $2$ 阶可逆矩阵 $P$，所以 $S$ **不可相似对角化**。

对比之下，单位矩阵 $E = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$ 的特征值同样是二重根 $\lambda = 1$，但 $E - E = O$，秩为 $0$，方程 $(E - E)\boldsymbol{x} = \boldsymbol{0}$ 的解空间维数是 $2 - 0 = 2$，本身就已经是对角矩阵了。可见，**同样是重特征值，能否对角化取决于该特征值对应的特征子空间是否“足够大”**。

---

### 3.2 可相似对角化的充要判据

对一般 $n$ 阶矩阵 $A$，设 $\lambda_0$ 是它的一个特征值。称 $\lambda_0$ 作为特征方程 $|\lambda E - A| = 0$ 的根的重数 $k$ 为 $\lambda_0$ 的**代数重数**；称齐次方程组 $(\lambda_0 E - A)\boldsymbol{x} = \boldsymbol{0}$ 的基础解系所含向量个数（即特征子空间的维数）

$$d = n - r(\lambda_0 E - A)$$

为 $\lambda_0$ 的**几何重数**。可以证明，对任意特征值 $\lambda_0$，恒有不等式

$$1 \le n - r(\lambda_0 E - A) \le k.$$

这说明，一个 $k$ 重特征值最多提供 $k$ 个线性无关的特征向量，绝不会超过 $k$ 个。把所有互异特征值的线性无关特征向量合并起来，总数不超过各代数重数之和 $n$；要想总数恰好凑足 $n$ 个，就必须要求**每一个特征值都不“缺额”**。由此得到判定矩阵能否相似对角化的核心定理：

> [!IMPORTANT]
> **$n$ 阶矩阵 $A$ 可相似对角化 $\iff$ 对 $A$ 的每一个 $k$ 重特征值 $\lambda_0$，其几何重数等于代数重数，即**
>
> $$n - r(\lambda_0 E - A) = k \iff r(\lambda_0 E - A) = n - k.$$

特别地，对于单特征值（$k = 1$），由 $1 \le n - r(\lambda_0 E - A) \le 1$ 可知该等式**自动成立**，无需检验；真正需要检验和用来求解参数的，**永远只有重特征值（$k \ge 2$）**。

> [!WARNING]
> **含参重根题的易漏点**：若题干给出“矩阵 $A$ 仅有 $2$ 个不同特征值且可相似对角化”，而我们已经从特征多项式中读出三个特征值为 $\lambda_1, \lambda_2, b$（其中 $\lambda_1 \neq \lambda_2$），那么“仅有 $2$ 个不同特征值”意味着 **$b = \lambda_1$ 或 $b = \lambda_2$ 两种情况都必须分别讨论**，绝不能只算其中一种而漏掉另一支。

---

### 例 4：[2021 年第 22 题](../../chapters/linear-algebra/05-eigenvalues-similarity.md#q2021-22)（解答题，满分 12 分）

**原题**（[在章节题单中查看](../../chapters/linear-algebra/05-eigenvalues-similarity.md#q2021-22)）：

<img src="../../chapters/bank/2021/q22.png" alt="06 (2021)" width="765" style="display: block; width: 47.83em; max-width: 100%; height: auto; margin: 14px 0;">

#### 切入思路

观察矩阵 $A = \begin{pmatrix} 2 & 1 & 0 \\ 1 & 2 & 0 \\ 1 & a & b \end{pmatrix}$ 的右上角为零列，它是一个**分块下三角矩阵**。利用分块三角矩阵的性质，可以立刻写出全部特征值；再紧扣“仅有 $2$ 个不同的特征值”，把参数 $b$ 的所有可能取值完整列出，对每一种情形利用二重特征值满足 $r(\lambda_0 E - A) = 3 - 2 = 1$ 确定参数 $a$，最后分别求出对应的可逆矩阵 $P$。

#### 完整推演

先按第 $3$ 列展开 $A$ 的特征多项式：

$$|\lambda E - A| = \begin{vmatrix} \lambda - 2 & -1 & 0 \\ -1 & \lambda - 2 & 0 \\ -1 & -a & \lambda - b \end{vmatrix} = (\lambda - b)\begin{vmatrix} \lambda - 2 & -1 \\ -1 & \lambda - 2 \end{vmatrix} = (\lambda - b)(\lambda - 1)(\lambda - 3).$$

因此 $A$ 的三个特征值为 $1,\ 3,\ b$。由于题设 $A$ **仅有 $2$ 个不同的特征值**，故参数 $b$ 必有两种可能：$b = 1$ 或 $b = 3$。下面分两种情况完整讨论。

##### 情况一：$b = 1$

此时 $A$ 的特征值为 $\lambda_1 = \lambda_2 = 1,\ \lambda_3 = 3$。因为 $A$ 可相似对角化，二重特征值 $\lambda = 1$ 必须有 $2$ 个线性无关的特征向量，即满足 $r(E - A) = 3 - 2 = 1$。写出矩阵 $E - A$：

$$E - A = \begin{pmatrix} -1 & -1 & 0 \\ -1 & -1 & 0 \\ -1 & -a & 0 \end{pmatrix}.$$

显然 $r(E - A) = 1$ 当且仅当第 $3$ 行与第 $1$ 行成比例，即 $-a = -1$，解得 $a = 1$。

下面求可逆矩阵 $P_1$：
- 当 $\lambda = 1$ 时，$E - A \to \begin{pmatrix} 1 & 1 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix}$，得两个线性无关的特征向量
  $$\boldsymbol{\alpha}_1 = (-1, 1, 0)^T, \qquad \boldsymbol{\alpha}_2 = (0, 0, 1)^T$$
  （验算：$A\boldsymbol{\alpha}_1 = (-1, 1, 0)^T = \boldsymbol{\alpha}_1$，$A\boldsymbol{\alpha}_2 = (0, 0, 1)^T = \boldsymbol{\alpha}_2$）。
- 当 $\lambda = 3$ 时，
  $$3E - A = \begin{pmatrix} 1 & -1 & 0 \\ -1 & 1 & 0 \\ -1 & -1 & 2 \end{pmatrix} \to \begin{pmatrix} 1 & -1 & 0 \\ 0 & 0 & 0 \\ 0 & -2 & 2 \end{pmatrix} \to \begin{pmatrix} 1 & 0 & -1 \\ 0 & 1 & -1 \\ 0 & 0 & 0 \end{pmatrix},$$
  得特征向量 $\boldsymbol{\alpha}_3 = (1, 1, 1)^T$（验算：$A\boldsymbol{\alpha}_3 = (3, 3, 3)^T = 3\boldsymbol{\alpha}_3$）。

取

$$P_1 = \begin{pmatrix} -1 & 0 & 1 \\ 1 & 0 & 1 \\ 0 & 1 & 1 \end{pmatrix},$$

则 $P_1$ 可逆，且 $P_1^{-1}AP_1 = \operatorname{diag}(1, 1, 3)$。

##### 情况二：$b = 3$

此时 $A$ 的特征值为 $\lambda_1 = \lambda_2 = 3,\ \lambda_3 = 1$。因为 $A$ 可相似对角化，二重特征值 $\lambda = 3$ 必须满足 $r(3E - A) = 3 - 2 = 1$。写出矩阵 $3E - A$：

$$3E - A = \begin{pmatrix} 1 & -1 & 0 \\ -1 & 1 & 0 \\ -1 & -a & 0 \end{pmatrix}.$$

第 $1$ 行为 $(1, -1, 0)$，第 $3$ 行为 $(-1, -a, 0)$，两行成比例当且仅当 $-a = 1$，解得 $a = -1$。

下面求可逆矩阵 $P_2$：
- 当 $\lambda = 3$ 时，$3E - A \to \begin{pmatrix} 1 & -1 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix}$，得两个线性无关的特征向量
  $$\boldsymbol{\beta}_1 = (1, 1, 0)^T, \qquad \boldsymbol{\beta}_2 = (0, 0, 1)^T$$
  （验算：$A\boldsymbol{\beta}_1 = (3, 3, 0)^T = 3\boldsymbol{\beta}_1$，$A\boldsymbol{\beta}_2 = (0, 0, 3)^T = 3\boldsymbol{\beta}_2$）。
- 当 $\lambda = 1$ 时，
  $$E - A = \begin{pmatrix} -1 & -1 & 0 \\ -1 & -1 & 0 \\ -1 & 1 & -2 \end{pmatrix} \to \begin{pmatrix} 1 & 1 & 0 \\ 0 & 2 & -2 \\ 0 & 0 & 0 \end{pmatrix} \to \begin{pmatrix} 1 & 0 & 1 \\ 0 & 1 & -1 \\ 0 & 0 & 0 \end{pmatrix},$$
  得特征向量 $\boldsymbol{\beta}_3 = (1, -1, -1)^T$（验算：$A\boldsymbol{\beta}_3 = (1, -1, -1)^T = \boldsymbol{\beta}_3$）。

取

$$P_2 = \begin{pmatrix} 1 & 0 & 1 \\ 1 & 0 & -1 \\ 0 & 1 & -1 \end{pmatrix},$$

则 $P_2$ 可逆，且 $P_2^{-1}AP_2 = \operatorname{diag}(3, 3, 1)$。

综上，共有两组解：$(a, b) = (1, 1)$（对应 $P_1$）或 $(a, b) = (-1, 3)$（对应 $P_2$）。

#### 常见失误与条件变式

- **常见失误**：只讨论 $b = 1$ 或只讨论 $b = 3$ 其中一支，直接丢掉一半分数；或在情况二中把 $3E - A$ 的第 $3$ 行符号抄错，把 $-a = 1$ 错算成 $a = 1$。
- **条件变式**：如果把题干中的“仅有 $2$ 个不同的特征值”改为“有 $3$ 个不同的特征值”（即 $b \neq 1$ 且 $b \neq 3$），参数 $a$ 还会受到约束吗？**不会。** 当 $b \neq 1, 3$ 时，$A$ 拥有 $3$ 个互不相同的特征值 $1, 3, b$，无论 $a$ 取何实数，$A$ 都自动可相似对角化。只有在出现重特征值时，非对角块里的参数 $a$ 才会被 $r(\lambda_0 E - A) = n - k$ 所约束。

---

## 四、相似不变量与不可对角化矩阵的相似判定

### 4.1 相似的本质与常用不变量

设 $A, B$ 为 $n$ 阶矩阵，若存在可逆矩阵 $P$ 使得 $P^{-1}AP = B$，则称 $A$ 与 $B$ **相似**，记作 $A \sim B$。从线性变换的角度看，相似矩阵并不是两个陌生的矩阵，而是**同一个线性变换在两组不同基下的矩阵表示**。

既然描述的是同一个线性变换，那么所有不依赖于基的选择的内在量都必须保持不变。具体而言，若 $A \sim B$，则以下结论必然成立：

1. **特征多项式相同**：
   $$|\lambda E - B| = |\lambda E - P^{-1}AP| = |P^{-1}(\lambda E - A)P| = |P^{-1}|\cdot|\lambda E - A|\cdot|P| = |\lambda E - A|.$$
   由此立刻推出 $A$ 与 $B$ 具有**完全相同的特征值（含重数）**、**相同的迹** $\operatorname{tr}(A) = \operatorname{tr}(B)$ 以及**相同的行列式** $|A| = |B|$。
2. **秩相同，且任意多项式变换后依然相似**：对任意多项式 $f(t)$，都有 $f(B) = P^{-1}f(A)P$，从而 $r(f(B)) = r(f(A))$。特别地，取一次多项式 $\lambda - t$，对**任意数 $\lambda$** 都有

   $$r(\lambda E - B) = r(\lambda E - A),$$

   进一步地，对任意正整数 $m$ 还有 $r\big((\lambda E - B)^m\big) = r\big((\lambda E - A)^m\big)$。

### 4.2 可对角化与不可对角化情形的判定差异

上述性质全都是相似的**必要条件**，在判断两个矩阵是否相似时，必须区分“可对角化”与“不可对角化”两种情形：

- **情形一：两矩阵均可相似对角化**（例如两矩阵都是实对称矩阵，或各有 $n$ 个互异特征值）。此时只要它们有相同的特征值（含重数），就都相似于同一个对角矩阵 $\Lambda$，由相似的传递性必有 $A \sim B$。此时“特征值相同”既是必要条件，也是充分条件。
- **情形二：矩阵不可相似对角化**（例如带有重特征值的非对角上三角矩阵）。此时特征值、迹、行列式甚至矩阵本身的秩全部相同，也**绝不能**断定两个矩阵相似。最直接有效的区分判据，是比较重特征值 $\lambda_0$ 对应的秩

  $$r(\lambda_0 E - A) \quad \text{与} \quad r(\lambda_0 E - B).$$

  因为 $n - r(\lambda_0 E - A)$ 刻画了特征子空间的维数，如果两者的秩不等，它们的几何重数就不等，必然不相似。对于 $3$ 阶且仅有单个三重特征值 $\lambda_0$ 的矩阵，只要 $r(\lambda_0 E - A) = r(\lambda_0 E - B)$，其实就已经唯一确定了它们的结构（例如秩为 $0$ 是数量阵 $\lambda_0 E$，秩为 $1$ 有两个线性无关特征向量，秩为 $2$ 只有一个线性无关特征向量），此时即可直接判定相似。

---

## 五、真题回练与掌握标准

### 1. 真题回练一：[2025 年第 8 题](../../chapters/linear-algebra/05-eigenvalues-similarity.md#q2025-8)（选择题）

<img src="../../chapters/bank/2025/q08.png" alt="02 (2025)" width="728" style="display: block; width: 45.52em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>点击核对思路与答案</summary>

1. **利用分块对角结构拆分特征值**：$A = \operatorname{diag}(B,\ b)$，其中 $B = \begin{pmatrix} 1 & 2 \\ 2 & a \end{pmatrix}$ 为二阶实对称矩阵，故 $A$ 的三个特征值由 $B$ 的两个实特征值 $\lambda_1, \lambda_2$ 与 $b$ 共同组成。
2. **判断 $B$ 能否有两个负特征值**：假设 $\lambda_1 < 0$ 且 $\lambda_2 < 0$，则由迹与行列式的特征值含义必同时有
   $$\lambda_1 + \lambda_2 = \operatorname{tr}(B) = 1 + a < 0 \implies a < -1,$$
   $$\lambda_1\lambda_2 = |B| = a - 4 > 0 \implies a > 4,$$
   两者矛盾（也可从二次型角度直接看出：$\boldsymbol{e}_1^T B\boldsymbol{e}_1 = 1 > 0$，故 $B$ 不可能负定）。因此 $B$ **至少有一个正特征值**。
3. **结合“$1$ 正 $2$ 负”确定 $a$ 与 $b$ 的范围**：既然 $A$ 总计只有 $1$ 个正特征值和 $2$ 个负特征值，而 $B$ 至少占了 $1$ 个正特征值，那么只能是：
   - $B$ 恰有 $1$ 个正特征值和 $1$ 个负特征值，故 $\lambda_1\lambda_2 = |B| = a - 4 < 0 \implies a < 4$；
   - 另一个特征值 $b$ 必为负特征值，故 $b < 0$。
4. **结论**：应选 **（D）**（$a < 4,\ b < 0$）。

</details>

### 2. 真题回练二：[2018 年第 7 题](../../chapters/linear-algebra/05-eigenvalues-similarity.md#q2018-7)（选择题）

<img src="../../chapters/bank/2018/q07.png" alt="10 (2018)" width="364" style="display: block; width: 22.72em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>点击核对思路与答案</summary>

1. **先检验基本相似不变量**：题干矩阵 $J = \begin{pmatrix} 1 & 1 & 0 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{pmatrix}$ 与四个选项都是主对角元全为 $1$ 的上三角矩阵，它们的特征值全为 $1, 1, 1$，迹、行列式和矩阵本身的秩都完全相同，因此仅凭这些条件无法区分，且它们都不是数量阵 $E$，均不可相似对角化。
2. **比较 $r(M - E)$**：先计算题干矩阵减去 $E$ 后的秩：
   $$J - E = \begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{pmatrix} \implies r(J - E) = 2.$$
   再逐一计算四个选项矩阵减去 $E$ 后的秩：
   - **（A）**：$\begin{pmatrix} 0 & 1 & -1 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{pmatrix}$，秩为 $2$；
   - **（B）**：$\begin{pmatrix} 0 & 0 & -1 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{pmatrix}$，秩为 $1 \neq 2$，排除；
   - **（C）**：$\begin{pmatrix} 0 & 1 & -1 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix}$，秩为 $1 \neq 2$，排除；
   - **（D）**：$\begin{pmatrix} 0 & 0 & -1 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix}$，秩为 $1 \neq 2$，排除。
   （对于选项（A），记为 $M$，它与 $J$ 均为特征值 $1,1,1$ 且 $r(M - E) = 2$ 的 $3$ 阶矩阵，由 $(M - E)^2 = \begin{pmatrix} 0 & 0 & 1 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix} \neq O$，取 $(M - E)^2\boldsymbol{v} \neq \boldsymbol{0}$ 可构造可逆阵 $P = \big((M-E)^2\boldsymbol{v},\ (M-E)\boldsymbol{v},\ \boldsymbol{v}\big)$ 使 $P^{-1}MP = J$，确与 $J$ 相似。）
3. **结论**：应选 **（A）**。

</details>

### 掌握标准

合上讲义，面对一道新的特征值与相似对角化题目时，能够独立做到以下五点即达到掌握要求：
1. 看到已知具体特征向量求参数时，第一时间代入定义式 $A\boldsymbol{\alpha} = \lambda\boldsymbol{\alpha}$，而不是展开 $|\lambda E - A| = 0$；
2. 遇到秩 $1$ 矩阵、分块三角矩阵和矩阵多项式 $f(A)$ 时，能直接读出特征值，并在算出一般矩阵的特征值后自觉用 $\sum \lambda_i = \operatorname{tr}(A)$ 与 $\prod \lambda_i = |A|$ 复核；
3. 构造或检验使 $P^{-1}AP = \Lambda$ 的可逆矩阵 $P$ 时，能改写为 $AP = P\Lambda$，逐一核对“归属正确、次序对齐、列线性无关”三个条件，并将求出的特征向量代回 $A\boldsymbol{p}_j = \lambda_j\boldsymbol{p}_j$ 验算；
4. 遇到含参矩阵且涉及重特征值可相似对角化时，能不重不漏地分类讨论所有重根情形，并用 $r(\lambda_0 E - A) = n - k$ 准确求解参数；
5. 遇到不可对角化矩阵的相似判定时，知道特征值、迹与行列式相同尚不充分，能第一时间计算并比较 $r(\lambda_0 E - A)$。
