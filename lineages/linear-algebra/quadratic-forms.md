# 二次型标准形、规范形、合同与正定

> 章节定位：[二次型](../../chapters/linear-algebra/06-quadratic-forms.md)

在前面各章中，我们分别研究了矩阵运算、秩、线性方程组以及特征值与对角化。二次型这一章把这些内容真正汇合到了一起：它表面上研究的是多元二次齐次多项式，本质上却是利用坐标变换去简化一个实对称矩阵所刻画的几何形状与能量函数。只有把内积、正交矩阵、实对称矩阵的谱定理与合同变换之间的逻辑链条理顺，面对标准形、规范形、正定性以及最值证明时，每一步落笔才会有确凿的依据。

---

## 一、从内积、正交矩阵到实对称矩阵的谱定理

### 1. 内积与正交矩阵：刚体变换的代数刻画

在 $\mathbb{R}^n$ 中，任意两个列向量 $\mathbf{u}, \mathbf{v}$ 的标准内积定义为

$$\mathbf{u}^{\mathrm{T}}\mathbf{v} = u_1 v_1 + u_2 v_2 + \cdots + u_n v_n.$$

由此可以定义向量的长度（范数）$\|\mathbf{x}\| = \sqrt{\mathbf{x}^{\mathrm{T}}\mathbf{x}}$，以及两个非零向量之间的夹角 $\theta$（满足 $\cos\theta = \frac{\mathbf{u}^{\mathrm{T}}\mathbf{v}}{\|\mathbf{u}\|\|\mathbf{v}\|}$）。当 $\mathbf{u}^{\mathrm{T}}\mathbf{v} = 0$ 时，称 $\mathbf{u}$ 与 $\mathbf{v}$ 正交。

现在考虑一种特殊的线性变换 $\mathbf{x} = Q\mathbf{y}$，其中 $Q = (\mathbf{q}_1, \mathbf{q}_2, \dots, \mathbf{q}_n)$ 是 $n$ 阶实方阵。如果 $Q$ 的列向量组构成 $\mathbb{R}^n$ 的一组标准正交基，即满足 $\mathbf{q}_i^{\mathrm{T}}\mathbf{q}_j = \delta_{ij}$（当 $i=j$ 时为 $1$，当 $i\neq j$ 时为 $0$），按分块矩阵乘法展开恰好就是

$$Q^{\mathrm{T}}Q = E \iff Q^{-1} = Q^{\mathrm{T}}.$$

满足这一条件的实方阵称为**正交矩阵**。正交矩阵之所以在几何与分析中具有核心地位，是因为它严格保持内积不变：对任意 $\mathbf{y}_1, \mathbf{y}_2 \in \mathbb{R}^n$，

$$(Q\mathbf{y}_1)^{\mathrm{T}}(Q\mathbf{y}_2) = \mathbf{y}_1^{\mathrm{T}}(Q^{\mathrm{T}}Q)\mathbf{y}_2 = \mathbf{y}_1^{\mathrm{T}}\mathbf{y}_2.$$

内积不变直接意味着两件事：

- **保长度**：$\|Q\mathbf{y}\|^2 = (Q\mathbf{y})^{\mathrm{T}}(Q\mathbf{y}) = \mathbf{y}^{\mathrm{T}}\mathbf{y} = \|\mathbf{y}\|^2$，即正交变换不拉伸也不压缩任何向量；
- **保夹角**：两向量经 $Q$ 变换后的内积与长度均不变，因而夹角不变，正交的向量变换后依然正交。

从几何上看，正交变换就是高维欧氏空间中的刚体运动（旋转、镜面反射及其复合）。它只改变坐标系的朝向，不改变图形本身的度量性质。

### 2. 实对称矩阵的谱定理

一般方阵未必能对角化，即使能对角化，特征值也可能是复数，特征向量也未必正交。但只要矩阵满足对称条件 $A^{\mathrm{T}} = A$（$A$ 为 $n$ 阶实矩阵），它的结构就会变得异常规整。这集中体现为**实对称矩阵的谱定理**，它包含三个层层递进的结论：

1. **特征值全为实数**。设 $\lambda \in \mathbb{C}$ 是 $A$ 的特征值，$\mathbf{v} \neq \mathbf{0}$ 是对应的复特征向量，即 $A\mathbf{v} = \lambda\mathbf{v}$。两端取共轭并利用 $A$ 为实矩阵，得 $A\bar{\mathbf{v}} = \bar{\lambda}\bar{\mathbf{v}}$。分别计算 $\bar{\mathbf{v}}^{\mathrm{T}}A\mathbf{v}$：一方面 $\bar{\mathbf{v}}^{\mathrm{T}}(A\mathbf{v}) = \lambda(\bar{\mathbf{v}}^{\mathrm{T}}\mathbf{v})$；另一方面，因为 $A^{\mathrm{T}} = A$，有
   $$\bar{\mathbf{v}}^{\mathrm{T}}A\mathbf{v} = (A^{\mathrm{T}}\bar{\mathbf{v}})^{\mathrm{T}}\mathbf{v} = (A\bar{\mathbf{v}})^{\mathrm{T}}\mathbf{v} = \bar{\lambda}(\bar{\mathbf{v}}^{\mathrm{T}}\mathbf{v}).$$
   由于 $\mathbf{v} \neq \mathbf{0}$，$\bar{\mathbf{v}}^{\mathrm{T}}\mathbf{v} = \sum_{i=1}^n |v_i|^2 > 0$，故必有 $\lambda = \bar{\lambda}$，即 $\lambda$ 为实数。由此也立即可知，实对称矩阵的特征向量总可以在实数域 $\mathbb{R}^n$ 内选取。

2. **不同特征值对应的特征向量必然正交**。设 $A\mathbf{v}_1 = \lambda_1\mathbf{v}_1$，$A\mathbf{v}_2 = \lambda_2\mathbf{v}_2$，且 $\lambda_1 \neq \lambda_2$。利用 $A^{\mathrm{T}} = A$，有
   $$\lambda_1 (\mathbf{v}_1^{\mathrm{T}}\mathbf{v}_2) = (A\mathbf{v}_1)^{\mathrm{T}}\mathbf{v}_2 = \mathbf{v}_1^{\mathrm{T}}A^{\mathrm{T}}\mathbf{v}_2 = \mathbf{v}_1^{\mathrm{T}}(A\mathbf{v}_2) = \lambda_2 (\mathbf{v}_1^{\mathrm{T}}\mathbf{v}_2).$$
   移项得 $(\lambda_1 - \lambda_2)(\mathbf{v}_1^{\mathrm{T}}\mathbf{v}_2) = 0$。因为 $\lambda_1 \neq \lambda_2$，所以必有 $\mathbf{v}_1^{\mathrm{T}}\mathbf{v}_2 = 0$。

3. **实对称矩阵必可正交对角化**。对 $n$ 阶实对称矩阵 $A$，每个 $k$ 重特征值 $\lambda_0$ 对应的特征子空间维数恰好等于 $k$（即 $n - r(\lambda_0 E - A) = k$）。在每个特征子空间内，任取一组基并通过标准正交化与单位化得到该子空间的一组标准正交基；再把不同特征子空间的标准正交基合并，由上一条结论可知它们彼此正交，从而拼成 $\mathbb{R}^n$ 的一组标准正交基 $\mathbf{q}_1, \dots, \mathbf{q}_n$。令 $Q = (\mathbf{q}_1, \dots, \mathbf{q}_n)$，则 $Q$ 为正交矩阵，且

$$Q^{\mathrm{T}}AQ = Q^{-1}AQ = \Lambda = \operatorname{diag}(\lambda_1, \lambda_2, \dots, \lambda_n).$$

> [!IMPORTANT]
> 在具体求正交矩阵 $Q$ 时，不同特征值的特征向量已经自动正交，但**同一个重特征值**下求出的基础解系未必正交。因此必须先检验重特征值对应的基础解系是否两两正交；若不正交，须先做正交化，最后再把全部特征向量单位化，才能拼成正交矩阵 $Q$。

---

## 二、二次型、主轴定理与合同变换

### 1. 二次型的矩阵表示与交叉项的几何意义

含有 $n$ 个变量 $x_1, x_2, \dots, x_n$ 的二次齐次多项式

$$f(x_1, x_2, \dots, x_n) = \sum_{i=1}^n a_{ii} x_i^2 + 2\sum_{1 \le i < j \le n} a_{ij} x_i x_j$$

称为 $n$ 元**二次型**。如果把交叉项 $2a_{ij}x_ix_j$ 的系数平均分配到矩阵的 $(i, j)$ 与 $(j, i)$ 两个位置（即令 $a_{ji} = a_{ij}$），就可以唯一地写出一个 $n$ 阶实对称矩阵 $A = (a_{ij})$，使二次型写成简洁的矩阵乘积形式：

$$f(\mathbf{x}) = \mathbf{x}^{\mathrm{T}}A\mathbf{x}.$$

注意这种对应是一一对应的：给定对称矩阵 $A$ 就唯一确定一个二次型；反之，给定二次型也就唯一确定了它的对称矩阵 $A$。书写矩阵 $A$ 时，平方项 $x_i^2$ 的系数直接放在主对角线 $a_{ii}$ 上，而交叉项 $c_{ij} x_i x_j$（$i \neq j$）的系数必须**除以 $2$** 后对称地填入 $a_{ij}$ 与 $a_{ji}$。

为什么我们总想消除交叉项？以二元二次型 $f(x_1, x_2) = c$ 为例，如果表达式里没有 $x_1 x_2$ 项（如 $3x_1^2 + x_2^2 = 1$），它的等值线就是标准摆放的椭圆，长轴与短轴恰好沿着坐标轴方向；一旦出现交叉项（如 $2x_1^2 + 2x_1x_2 + 2x_2^2 = 1$），椭圆的主轴就相对原坐标轴发生了旋转，几何形状和极值方向都变得不够直观。

### 2. 主轴定理：为什么正交变换能消除交叉项

既然交叉项源于坐标轴与二次曲面的主轴没有对齐，那么只需把坐标系旋转到主轴方向，交叉项理应彻底消失。实对称矩阵的谱定理从代数上严格保证了这一点，这就是**主轴定理**：

对任意 $n$ 元实二次型 $f(\mathbf{x}) = \mathbf{x}^{\mathrm{T}}A\mathbf{x}$（$A^{\mathrm{T}} = A$），存在正交矩阵 $Q$，使得在正交坐标变换 $\mathbf{x} = Q\mathbf{y}$ 下，二次型化为不含任何交叉项的**标准形**：

$$f(\mathbf{x}) = (Q\mathbf{y})^{\mathrm{T}}A(Q\mathbf{y}) = \mathbf{y}^{\mathrm{T}}(Q^{\mathrm{T}}AQ)\mathbf{y} = \lambda_1 y_1^2 + \lambda_2 y_2^2 + \cdots + \lambda_n y_n^2,$$

其中 $\lambda_1, \lambda_2, \dots, \lambda_n$ 正是 $A$ 的全部特征值，$Q$ 的各列（单位特征向量）给出了该二次型的各个**主轴方向**。

交叉项之所以消失，根源在于 $Q^{\mathrm{T}}AQ$ 是一个对角矩阵，所有非对角元均为 $0$。而且由于变换矩阵 $Q$ 是正交的，坐标系只做了刚体旋转或反射，因此不仅标准形的系数精确等于 $A$ 的特征值，连原空间中的距离与球面方程 $\mathbf{x}^{\mathrm{T}}\mathbf{x} = 1$ 也被完整地保持为 $\mathbf{y}^{\mathrm{T}}\mathbf{y} = 1$。

### 3. 一般可逆线性变换、合同与惯性定理

如果我们的目的不是研究距离或最值，而只是想把二次型化为平方和以判断其符号特征，就不必局限于正交变换，可以使用任意**可逆线性变换** $\mathbf{x} = C\mathbf{y}$（$|C| \neq 0$）。代入二次型得

$$f(\mathbf{x}) = (C\mathbf{y})^{\mathrm{T}}A(C\mathbf{y}) = \mathbf{y}^{\mathrm{T}}(C^{\mathrm{T}}AC)\mathbf{y}.$$

新坐标下二次型的对称矩阵变为 $B = C^{\mathrm{T}}AC$。在线性代数中，如果存在可逆矩阵 $C$ 使得 $C^{\mathrm{T}}AC = B$，就称矩阵 $A$ 与 $B$ **合同**。换言之，两个实对称矩阵合同，当且仅当它们对应的二次型可以通过一个可逆线性变换相互转化。

当我们通过配方法或其他可逆变换把 $f(\mathbf{x})$ 化为标准形 $d_1 y_1^2 + d_2 y_2^2 + \cdots + d_n y_n^2$ 后，还可以对非零系数做坐标伸缩：对 $d_i > 0$ 令 $z_i = \sqrt{d_i}\, y_i$，对 $d_j < 0$ 令 $z_j = \sqrt{-d_j}\, y_j$，对 $d_k = 0$ 令 $z_k = y_k$，并调整变量顺序，最终化为只含系数 $+1, -1, 0$ 的**规范形**：

$$f = z_1^2 + \cdots + z_p^2 - z_{p+1}^2 - \cdots - z_{p+q}^2.$$

同一个二次型用不同的可逆变换（例如不同的配方顺序、或正交变换）化出的标准形，其平方项系数 $d_i$ 可以各不相同；然而，**惯性定理**指出：无论采用哪一种可逆线性变换将实二次型化为平方和，其中正平方项的个数 $p$（称为**正惯性指数**）与负平方项的个数 $q$（称为**负惯性指数**）都是唯一确定的不变量，它们分别等于矩阵 $A$ 的正特征值个数与负特征值个数，且满足 $p + q = r(A)$。

由此直接得到**实对称矩阵合同的充要条件**：两个同阶实对称矩阵 $A$ 与 $B$ 合同，当且仅当它们具有相同的正、负惯性指数 $(p, q)$（即具有相同的规范形）。

### 4. 等价、合同、相似与正交合同的辨析

到这一章为止，矩阵之间已经出现了四种重要的关系。它们对应的矩阵变换形式、保持的不变量以及强弱层级如下：

- **等价**（$PAQ = B$，其中 $P, Q$ 可逆）：对应矩阵的初等行变换与初等列变换，只要求两矩阵的**秩**相等。等价是最宽泛的关系。
- **合同**（$C^{\mathrm{T}}AC = B$，其中 $C$ 可逆）：对应二次型的一般可逆线性变换。对实对称矩阵而言，合同不仅保持秩，还保持**正、负惯性指数 $(p, q)$**（即特征值的符号分布），但一般不保持特征值的具体数值。
- **相似**（$P^{-1}AP = B$，其中 $P$ 可逆）：对应同一线性变换在不同基下的矩阵表示。相似保持**特征多项式、全部特征值（含重数）、行列式、迹以及秩**。对两个实对称矩阵而言，若它们相似，则特征值完全相同，正、负特征值个数自然也相同，因此**实对称矩阵相似必合同**；但反过来，合同只要求特征值符号相同而不要求数值相等，故**合同未必相似**。
- **正交合同 / 正交相似**（$Q^{\mathrm{T}}AQ = Q^{-1}AQ = B$，其中 $Q$ 为正交矩阵）：因为正交矩阵同时满足 $Q^{\mathrm{T}} = Q^{-1}$，所以 $Q^{\mathrm{T}}AQ$ 既是合同变换又是相似变换。这是最强的关系，它同时蕴含相似与合同，进而蕴含等价。对实对称矩阵来说，相似与正交相似实际上是等价的（只要特征值相同，就能各自正交对角化到同一个对角阵 $\Lambda$，再通过正交矩阵的乘积建立正交相似）。

---

## 三、正负惯性指数、正定性与瑞利商最值

### 1. 求正负惯性指数的两条主线与线性无关性检验

在计算一个二次型的正负惯性指数 $(p, q)$ 或规范形时，最常见的是两条路径：

- **具体表达式路径（配方法与线性无关性检验）**：当题干已经给出若干个线性形式的平方和，例如 $f(x_1, x_2, x_3) = c_1 L_1^2 + c_2 L_2^2 + c_3 L_3^2$ 时，切忌直接去数 $c_1, c_2, c_3$ 的正负个数。惯性定理成立的前提是坐标变换 $\mathbf{y} = M\mathbf{x}$ 必须**可逆**，也就是说线性形式 $L_1, L_2, L_3$ 必须**线性无关**。
  - 如果 $L_1, L_2, L_3$ 线性无关（系数矩阵行列式不为 $0$），那么令 $y_1 = L_1, y_2 = L_2, y_3 = L_3$ 就是一个合法的可逆线性变换，可以直接由 $c_1, c_2, c_3$ 的正负个数读出 $(p, q)$。
  - 如果 $L_1, L_2, L_3$ **线性相关**，那么 $\mathbf{y} = (L_1, L_2, L_3)^{\mathrm{T}}$ 对应的变换矩阵不可逆，不是合同变换，平方项之间会发生抵消或重组。此时应当挑选其中极大线性无关的线性形式，补足其余变量构成一个真正可逆的线性变换，把多余的线性形式用其余变量线性表出并代入。经过这种降维后，原三元二次型往往退化为二元二次型 $a y_1^2 + 2b y_1 y_2 + c y_2^2$：若其 $2$ 阶对称矩阵 $\begin{pmatrix}a & b \\ b & c\end{pmatrix}$ 的行列式 $ac - b^2 < 0$，则两个非零特征值必一正一负，直接得到 $(p, q) = (1, 1)$。

> [!WARNING]
> 看到“平方和”形式的二次型时，**第一步永远是检验各线性形式是否线性无关**。跳过这一步直接数系数正负号，是考研选择题中最常见的失分原因。

- **抽象矩阵路径（特征值符号分布）**：当题干给出抽象实对称矩阵 $A$ 满足某个多项式方程 $g(A) = O$ 时，利用“若 $\lambda$ 是 $A$ 的特征值，则 $g(\lambda) = 0$”可以先锁定特征值的全部候选集合；再结合 $|A| = \prod_{i=1}^n \lambda_i$、$\operatorname{tr}(A) = \sum_{i=1}^n \lambda_i$ 或 $r(A)$（非零特征值的个数），即可唯一确定每个特征值的重数，从而直接读出 $(p, q)$ 与规范形。

### 2. 正定、半正定与矩阵 $A^{\mathrm{T}}A$、$AA^{\mathrm{T}}$

设 $f(\mathbf{x}) = \mathbf{x}^{\mathrm{T}}A\mathbf{x}$ 为实二次型（$A^{\mathrm{T}} = A$）。如果对一切非零向量 $\mathbf{x} \neq \mathbf{0}$ 都有 $f(\mathbf{x}) > 0$，称 $f$ 为**正定二次型**，$A$ 为**正定矩阵**；如果对一切向量 $\mathbf{x} \in \mathbb{R}^n$ 都有 $f(\mathbf{x}) \ge 0$，称 $f$ 为**半正定二次型**，$A$ 为**半正定矩阵**。

借助谱定理与惯性定理，实对称矩阵 $A$ 正定的充要条件可以从不同角度等价地刻画：

- $A$ 的全部特征值均大于 $0$（半正定则等价于全部特征值均大于等于 $0$）；
- 正惯性指数 $p = n$，即规范形为 $y_1^2 + y_2^2 + \cdots + y_n^2$，也即 $A$ 与单位矩阵 $E$ 合同；
- 存在可逆矩阵 $D$，使得 $A = D^{\mathrm{T}}D$；
- $A$ 的各阶顺序主子式全部大于 $0$（注意：这一条是正定的充要条件，但不适用于半正定的判定，半正定要求的是全部**主子式**非负，而不仅是顺序主子式）。

在考研中，有一类极为重要的半正定矩阵——由任意 $m \times n$ 实矩阵 $A$ 构造出的 $A^{\mathrm{T}}A$（$n$ 阶对称阵）与 $AA^{\mathrm{T}}$（$m$ 阶对称阵）。对任意合适维数的列向量 $\mathbf{x}$，都有

$$\mathbf{x}^{\mathrm{T}}(A^{\mathrm{T}}A)\mathbf{x} = (A\mathbf{x})^{\mathrm{T}}(A\mathbf{x}) = \|A\mathbf{x}\|^2 \ge 0, \qquad \mathbf{x}^{\mathrm{T}}(AA^{\mathrm{T}})\mathbf{x} = (A^{\mathrm{T}}\mathbf{x})^{\mathrm{T}}(A^{\mathrm{T}}\mathbf{x}) = \|A^{\mathrm{T}}\mathbf{x}\|^2 \ge 0.$$

这个简单的长度平方恒等式直接带来三条关键性质：

1. $A^{\mathrm{T}}A$ 与 $AA^{\mathrm{T}}$ 必然是实对称**半正定矩阵**，它们的特征值全是非负的，因此**负惯性指数恒为 $q = 0$**；
2. 考察齐次方程组 $A^{\mathrm{T}}A\mathbf{x} = \mathbf{0}$：左乘 $\mathbf{x}^{\mathrm{T}}$ 得 $\|A\mathbf{x}\|^2 = 0 \iff A\mathbf{x} = \mathbf{0}$，故 $A^{\mathrm{T}}A\mathbf{x} = \mathbf{0}$ 与 $A\mathbf{x} = \mathbf{0}$ 同解，从而 $r(A^{\mathrm{T}}A) = r(A)$。同理可得 $r(AA^{\mathrm{T}}) = r(A^{\mathrm{T}}) = r(A)$；
3. 因为 $q = 0$ 且 $p + q = r$，所以 $A^{\mathrm{T}}A$ 与 $AA^{\mathrm{T}}$ 的**正惯性指数都直接等于 $r(A)$**。特别地，$A^{\mathrm{T}}A$ 正定当且仅当 $A$ 列满秩，$AA^{\mathrm{T}}$ 正定当且仅当 $A$ 行满秩。

理解了这一点，遇到关于 $AA^{\mathrm{T}}$ 或 $A^{\mathrm{T}}A$ 规范形的题目时，完全不必把矩阵乘开去算特征值，直接把规范形条件翻译成矩阵 $A$ 的秩条件即可。

### 3. 瑞利商最值定理的完整证明

对 $n$ 阶实对称矩阵 $A$ 与任意非零向量 $\mathbf{x} \neq \mathbf{0}$，比值

$$R(\mathbf{x}) = \frac{\mathbf{x}^{\mathrm{T}}A\mathbf{x}}{\mathbf{x}^{\mathrm{T}}\mathbf{x}}$$

称为 $A$ 的**瑞利商**。因为 $R(c\mathbf{x}) = R(\mathbf{x})$（对任意 $c \neq 0$），求 $R(\mathbf{x})$ 在 $\mathbb{R}^n \setminus \{\mathbf{0}\}$ 上的最值，本质上等价于求二次型 $f(\mathbf{x}) = \mathbf{x}^{\mathrm{T}}A\mathbf{x}$ 在单位球面 $\|\mathbf{x}\| = 1$ 上的最值。

**定理**：设 $n$ 阶实对称矩阵 $A$ 的特征值为 $\lambda_1 \le \lambda_2 \le \cdots \le \lambda_n$，则

$$\min_{\mathbf{x} \neq \mathbf{0}} \frac{\mathbf{x}^{\mathrm{T}}A\mathbf{x}}{\mathbf{x}^{\mathrm{T}}\mathbf{x}} = \lambda_1, \qquad \max_{\mathbf{x} \neq \mathbf{0}} \frac{\mathbf{x}^{\mathrm{T}}A\mathbf{x}}{\mathbf{x}^{\mathrm{T}}\mathbf{x}} = \lambda_n.$$

**证明**（包含“界”与“等号可达性”两个缺一不可的步骤）：

1. **证明上下界**：由实对称矩阵的谱定理，存在正交矩阵 $Q = (\mathbf{q}_1, \dots, \mathbf{q}_n)$ 使得 $Q^{\mathrm{T}}AQ = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$。作正交变换 $\mathbf{x} = Q\mathbf{y}$，由于 $Q$ 可逆，故 $\mathbf{x} \neq \mathbf{0} \iff \mathbf{y} \neq \mathbf{0}$；又由于正交矩阵保内积（$Q^{\mathrm{T}}Q = E$），分母保持不变：
   $$\mathbf{x}^{\mathrm{T}}\mathbf{x} = (Q\mathbf{y})^{\mathrm{T}}(Q\mathbf{y}) = \mathbf{y}^{\mathrm{T}}(Q^{\mathrm{T}}Q)\mathbf{y} = \mathbf{y}^{\mathrm{T}}\mathbf{y} = y_1^2 + y_2^2 + \cdots + y_n^2 > 0.$$
   同时分子化为标准形 $\mathbf{x}^{\mathrm{T}}A\mathbf{x} = \lambda_1 y_1^2 + \lambda_2 y_2^2 + \cdots + \lambda_n y_n^2$。因为 $\lambda_1 \le \lambda_i \le \lambda_n$ 且 $y_i^2 \ge 0$，于是对一切 $\mathbf{x} \neq \mathbf{0}$ 有
   $$\lambda_1 = \frac{\lambda_1(y_1^2 + \cdots + y_n^2)}{y_1^2 + \cdots + y_n^2} \le \frac{\lambda_1 y_1^2 + \cdots + \lambda_n y_n^2}{y_1^2 + \cdots + y_n^2} \le \frac{\lambda_n(y_1^2 + \cdots + y_n^2)}{y_1^2 + \cdots + y_n^2} = \lambda_n.$$
2. **证明等号可以取到**：仅仅证明 $R(\mathbf{x}) \ge \lambda_1$ 只能说明 $\lambda_1$ 是一个下界，还必须指出它确实是最小值。取 $\mathbf{y}_0 = (1, 0, \dots, 0)^{\mathrm{T}}$，对应的原变量为 $\mathbf{x}_0 = Q\mathbf{y}_0 = \mathbf{q}_1 \neq \mathbf{0}$（即属于 $\lambda_1$ 的单位特征向量），代入得 $R(\mathbf{x}_0) = \frac{\lambda_1 \cdot 1^2}{1^2} = \lambda_1$。同理，取 $\mathbf{x}_1 = Q(0, \dots, 0, 1)^{\mathrm{T}} = \mathbf{q}_n \neq \mathbf{0}$ 时 $R(\mathbf{x}_1) = \lambda_n$。

由此证毕。

> [!IMPORTANT]
> 这一证明深刻地揭示了正交变换的不可替代性：如果改用一般的可逆线性变换 $\mathbf{x} = C\mathbf{y}$（$C$ 非正交），分子虽然也能化为平方和，但分母会变成 $\mathbf{y}^{\mathrm{T}}(C^{\mathrm{T}}C)\mathbf{y}$，不再等于 $y_1^2 + \cdots + y_n^2$，上述放缩便不再成立。

---

## 四、考研数二真题精讲

下面结合四道具有代表性的真题，把“平方和线性相关性检验”“抽象对称阵多项式定规范形”“正交变换与瑞利商最值证明”以及“$AA^{\mathrm{T}}$ 半正定性与秩”四条核心主线落到具体的解题推演中。

### 例 1：[2021 年第 8 题](../../chapters/linear-algebra/06-quadratic-forms.md#q2021-8)（选择题）

**原题**（[在章节题单中查看](../../chapters/linear-algebra/06-quadratic-forms.md#q2021-8)）：

<img src="../../chapters/bank/2021/q08.png" alt="06 (2021)" width="705" style="display: block; width: 44.07em; max-width: 100%; height: auto; margin: 14px 0;">

#### 思路切入

题干已经把三元二次型写成了三个线性形式平方的代数和：$(x_1 + x_2)^2 + (x_2 + x_3)^2 - (x_3 - x_1)^2$。根据前文关于惯性定理前提的讨论，第一步绝不能直接数“两正一负”，而应立刻检验这三个线性形式 $x_1 + x_2$、$x_2 + x_3$、$x_3 - x_1$ 是否线性无关。观察系数的加减关系不难发现：

$$(x_2 + x_3) - (x_1 + x_2) = x_3 - x_1.$$

它们是**线性相关**的。因此不能直接令这三个线性形式为新变量 $y_1, y_2, y_3$，必须先通过一个真正可逆的线性变换把多余的线性形式消去，降维后再化标准形。

#### 完整推演

1. **构造合法的可逆线性变换降维**：
   保留前两个线性无关的线性形式，并补上 $x_3$，令
   $$\begin{cases} y_1 = x_1 + x_2, \\ y_2 = x_2 + x_3, \\ y_3 = x_3. \end{cases}$$
   该变换的系数矩阵为 $\begin{pmatrix}1 & 1 & 0 \\ 0 & 1 & 1 \\ 0 & 0 & 1\end{pmatrix}$，它是主对角元全为 $1$ 的上三角矩阵，行列式为 $1 \neq 0$，因而是可逆线性变换。此时 $x_3 - x_1 = y_2 - y_1$，代入原二次型得
   $$f = y_1^2 + y_2^2 - (y_2 - y_1)^2 = y_1^2 + y_2^2 - (y_2^2 - 2y_1 y_2 + y_1^2) = 2y_1 y_2.$$

2. **对交叉项 $2y_1 y_2$ 配方化标准形**：
   再作可逆线性变换
   $$\begin{cases} y_1 = z_1 + z_2, \\ y_2 = z_1 - z_2, \\ y_3 = z_3 \end{cases}$$
   （其变换矩阵行列式为 $-2 \neq 0$），代入得
   $$f = 2(z_1 + z_2)(z_1 - z_2) = 2z_1^2 - 2z_2^2.$$
   由惯性定理，原二次型的正惯性指数 $p = 1$，负惯性指数 $q = 1$，故应选 **（B）**。

> [!TIP]
> **矩阵法验算**：将原式展开得 $f = 2x_2^2 + 2x_1x_2 + 2x_1x_3 + 2x_2x_3$，对应的对称矩阵为
> $$A = \begin{pmatrix}0 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 0\end{pmatrix}.$$
> 容易看出第 $1$ 行加第 $3$ 行等于第 $2$ 行，故 $|A| = 0$（至少有一个零特征值，从而 $p + q \le 2$）；又左上 $2$ 阶主子式 $\begin{vmatrix}0 & 1 \\ 1 & 2\end{vmatrix} = -1 \neq 0$，故 $r(A) = 2$。直接求特征多项式得 $|\lambda E - A| = \lambda(\lambda - 3)(\lambda + 1)$，特征值为 $3, 0, -1$，同样确证 $p = 1, q = 1$。

#### 干扰项拆解

- **（C）$2, 1$**：这是本题最主要的干扰项，专门针对未检验线性无关性、直接按题干中“两个正平方、一个负平方”作答的思路。
- **（A）$2, 0$** 与 **（D）$1, 2$**：多源于展开合并同类项或配方处理符号时出现计算失误。

#### 条件变式

如果把题干最后一项改为 $-(x_3 + x_1)^2$，正负惯性指数变为多少？此时三个线性形式 $x_1 + x_2$、$x_2 + x_3$、$x_3 + x_1$ 的系数矩阵行列式为

$$\begin{vmatrix}1 & 1 & 0 \\ 0 & 1 & 1 \\ 1 & 0 & 1\end{vmatrix} = 2 \neq 0,$$

它们线性无关。于是令 $y_1 = x_1 + x_2$、$y_2 = x_2 + x_3$、$y_3 = x_3 + x_1$ 就是合法的可逆线性变换，二次型直接化为 $f = y_1^2 + y_2^2 - y_3^2$，此时正负惯性指数变为 $2, 1$（选 C）。

---

### 例 2：[2019 年第 8 题](../../chapters/linear-algebra/06-quadratic-forms.md#q2019-8)（选择题）

**原题**（[在章节题单中查看](../../chapters/linear-algebra/06-quadratic-forms.md#q2019-8)）：

<img src="../../chapters/bank/2019/q08.png" alt="08 (2019)" width="742" style="display: block; width: 46.39em; max-width: 100%; height: auto; margin: 14px 0;">

#### 思路切入

本题给出的是抽象的 $3$ 阶实对称矩阵 $A$，没有具体元素，但给出了两条非常强的代数约束：矩阵多项式方程 $A^2 + A = 2E$ 以及行列式 $|A| = 4$。要确定二次型 $\mathbf{X}^{\mathrm{T}}A\mathbf{X}$ 的规范形，只需确定 $A$ 的三个实特征值的符号分布。因此自然从多项式方程入手求出特征值的候选值，再用行列式等于特征值之积来唯一确定重数。

#### 完整推演

1. **利用矩阵方程锁定特征值候选集**：
   设 $\lambda$ 是 $A$ 的任一特征值，$\mathbf{v} \neq \mathbf{0}$ 是对应的特征向量，即 $A\mathbf{v} = \lambda\mathbf{v}$。将方程 $A^2 + A - 2E = O$ 右乘 $\mathbf{v}$，得
   $$(\lambda^2 + \lambda - 2)\mathbf{v} = \mathbf{0}.$$
   因为 $\mathbf{v} \neq \mathbf{0}$，故 $\lambda^2 + \lambda - 2 = (\lambda + 2)(\lambda - 1) = 0$，从而 $A$ 的特征值只能取自集合 $\{1, -2\}$。

2. **结合行列式唯一确定三个特征值**：
   $A$ 是 $3$ 阶实对称矩阵，必有 $3$ 个实特征值 $\lambda_1, \lambda_2, \lambda_3 \in \{1, -2\}$（计重数），且满足 $\lambda_1 \lambda_2 \lambda_3 = |A| = 4$。逐一检验所有可能的重数组合：
   - 若为 $1, 1, 1$，乘积为 $1 \neq 4$；
   - 若为 $1, 1, -2$，乘积为 $-2 \neq 4$；
   - 若为 $1, -2, -2$，乘积为 $1 \times (-2) \times (-2) = 4$，唯一符合条件；
   - 若为 $-2, -2, -2$，乘积为 $-8 \neq 4$。

3. **写出规范形**：
   因此 $A$ 的三个特征值为 $1, -2, -2$，有 $1$ 个正特征值、$2$ 个负特征值（即 $p = 1, q = 2$）。由惯性定理，二次型 $\mathbf{X}^{\mathrm{T}}A\mathbf{X}$ 的规范形为
   $$y_1^2 - y_2^2 - y_3^2.$$
   故应选 **（C）**。

#### 干扰项拆解

- **（A）$y_1^2 + y_2^2 + y_3^2$**：容易受 $|A| = 4 > 0$ 的误导而误判 $A$ 正定。行列式大于 $0$ 只能保证负特征值有偶数个（$0$ 个或 $2$ 个），不能推出全部特征值均为正。
- **（B）$y_1^2 + y_2^2 - y_3^2$** 与 **（D）$-y_1^2 - y_2^2 - y_3^2$**：这两个选项的负特征值个数分别为 $1$ 和 $3$（均为奇数），意味着 $|A| = \lambda_1\lambda_2\lambda_3 < 0$，与已知 $|A| = 4 > 0$ 直接矛盾，可先行排除。

#### 条件变式

如果将其余条件保持不变，仅把 $|A| = 4$ 改为 $|A| = -2$，那么三个特征值唯一确定为 $1, 1, -2$（$p = 2, q = 1$），规范形变为 $y_1^2 + y_2^2 - y_3^2$（选 B）。

---

### 例 3：[2022 年第 22 题](../../chapters/linear-algebra/06-quadratic-forms.md#q2022-22)（解答题，满分 12 分）

**原题**（[在章节题单中查看](../../chapters/linear-algebra/06-quadratic-forms.md#q2022-22)）：

<img src="../../chapters/bank/2022/q22.png" alt="05 (2022)" width="596" style="display: block; width: 37.25em; max-width: 100%; height: auto; margin: 14px 0;">

#### 思路切入

这道解答题完整地考查了主轴定理与瑞利商最值定理。第（I）问按谱定理的标准流程构造正交矩阵 $Q$：写出对称矩阵 $A$，求特征值与特征向量，检查重特征值对应特征向量的正交性，全部单位化后拼成 $Q$。第（II）问直接衔接第（I）问的正交变换 $\mathbf{x} = Q\mathbf{y}$，利用正交变换同时对角化分子且保持分母 $\mathbf{x}^{\mathrm{T}}\mathbf{x} = \mathbf{y}^{\mathrm{T}}\mathbf{y}$ 的性质，先证下界 $\ge 2$，再给出具体向量证明等号可以取到。

#### 完整推演

**第（I）问：求正交变换 $\mathbf{x} = Q\mathbf{y}$ 将 $f$ 化为标准形**

1. **写出二次型矩阵**：
   注意交叉项 $2x_1 x_3$ 的系数 $2$ 需平分到 $(1, 3)$ 与 $(3, 1)$ 位置，得对称矩阵
   $$A = \begin{pmatrix}3 & 0 & 1 \\ 0 & 4 & 0 \\ 1 & 0 & 3\end{pmatrix}.$$

2. **求特征值**：
   按第 $2$ 行展开特征多项式：
   $$|\lambda E - A| = \begin{vmatrix}\lambda - 3 & 0 & -1 \\ 0 & \lambda - 4 & 0 \\ -1 & 0 & \lambda - 3\end{vmatrix} = (\lambda - 4)\big((\lambda - 3)^2 - 1\big) = (\lambda - 4)^2(\lambda - 2) = 0.$$
   解得特征值 $\lambda_1 = 2$，$\lambda_2 = \lambda_3 = 4$（验算迹：$\operatorname{tr}(A) = 3 + 4 + 3 = 10 = 2 + 4 + 4$）。

3. **求特征向量并正交化、单位化**：
   - 当 $\lambda_1 = 2$ 时，解 $(2E - A)\mathbf{x} = \mathbf{0}$：
     $$2E - A = \begin{pmatrix}-1 & 0 & -1 \\ 0 & -2 & 0 \\ -1 & 0 & -1\end{pmatrix} \to \begin{pmatrix}1 & 0 & 1 \\ 0 & 1 & 0 \\ 0 & 0 & 0\end{pmatrix},$$
     得基础解系 $\mathbf{\alpha}_1 = (1, 0, -1)^{\mathrm{T}}$。将其单位化，得
     $$\mathbf{q}_1 = \frac{1}{\sqrt{2}}(1, 0, -1)^{\mathrm{T}}.$$
   - 当 $\lambda_2 = \lambda_3 = 4$ 时，解 $(4E - A)\mathbf{x} = \mathbf{0}$：
     $$4E - A = \begin{pmatrix}1 & 0 & -1 \\ 0 & 0 & 0 \\ -1 & 0 & 1\end{pmatrix} \to \begin{pmatrix}1 & 0 & -1 \\ 0 & 0 & 0 \\ 0 & 0 & 0\end{pmatrix},$$
     得基础解系 $\mathbf{\alpha}_2 = (0, 1, 0)^{\mathrm{T}}$，$\mathbf{\alpha}_3 = (1, 0, 1)^{\mathrm{T}}$。
     检验两者的内积：$\mathbf{\alpha}_2^{\mathrm{T}}\mathbf{\alpha}_3 = 0 \cdot 1 + 1 \cdot 0 + 0 \cdot 1 = 0$，它们已经彼此正交，无需再做正交化。分别单位化，得
     $$\mathbf{q}_2 = (0, 1, 0)^{\mathrm{T}}, \qquad \mathbf{q}_3 = \frac{1}{\sqrt{2}}(1, 0, 1)^{\mathrm{T}}.$$

4. **拼出正交矩阵 $Q$ 并写出标准形**：
   令
   $$Q = (\mathbf{q}_1, \mathbf{q}_2, \mathbf{q}_3) = \begin{pmatrix}\frac{1}{\sqrt{2}} & 0 & \frac{1}{\sqrt{2}} \\ 0 & 1 & 0 \\ -\frac{1}{\sqrt{2}} & 0 & \frac{1}{\sqrt{2}}\end{pmatrix},$$
   则 $Q$ 为正交矩阵。在正交变换 $\mathbf{x} = Q\mathbf{y}$ 下，二次型化为标准形
   $$f = 2y_1^2 + 4y_2^2 + 4y_3^2.$$

**第（II）问：证明 $\min_{\mathbf{x} \neq \mathbf{0}} \frac{f(\mathbf{x})}{\mathbf{x}^{\mathrm{T}}\mathbf{x}} = 2$**

1. **利用正交变换保内积证明下界**：
   作第（I）问中的正交变换 $\mathbf{x} = Q\mathbf{y}$。因为 $Q$ 是正交矩阵，故 $Q$ 可逆（$\mathbf{x} \neq \mathbf{0} \iff \mathbf{y} \neq \mathbf{0}$），且 $Q^{\mathrm{T}}Q = E$，从而
   $$\mathbf{x}^{\mathrm{T}}\mathbf{x} = (Q\mathbf{y})^{\mathrm{T}}(Q\mathbf{y}) = \mathbf{y}^{\mathrm{T}}(Q^{\mathrm{T}}Q)\mathbf{y} = \mathbf{y}^{\mathrm{T}}\mathbf{y} = y_1^2 + y_2^2 + y_3^2 > 0.$$
   因此对一切 $\mathbf{x} \neq \mathbf{0}$，都有
   $$\frac{f(\mathbf{x})}{\mathbf{x}^{\mathrm{T}}\mathbf{x}} = \frac{2y_1^2 + 4y_2^2 + 4y_3^2}{y_1^2 + y_2^2 + y_3^2} \ge \frac{2(y_1^2 + y_2^2 + y_3^2)}{y_1^2 + y_2^2 + y_3^2} = 2.$$

2. **证明等号可以取到**：
   取 $\mathbf{y}_0 = (1, 0, 0)^{\mathrm{T}}$，对应的非零向量为 $\mathbf{x}_0 = Q\mathbf{y}_0 = \frac{1}{\sqrt{2}}(1, 0, -1)^{\mathrm{T}} \neq \mathbf{0}$，代入得
   $$\frac{f(\mathbf{x}_0)}{\mathbf{x}_0^{\mathrm{T}}\mathbf{x}_0} = \frac{2 \cdot 1^2 + 0 + 0}{1^2 + 0 + 0} = 2.$$
   综合上述两步，即证得 $\min_{\mathbf{x} \neq \mathbf{0}} \frac{f(\mathbf{x})}{\mathbf{x}^{\mathrm{T}}\mathbf{x}} = 2$。

#### 常见失分点拆解

- **矩阵元素漏除以 $2$**：把 $2x_1x_3$ 误写成 $a_{13} = a_{31} = 2$，会导致后续特征值与正交矩阵全盘出错。
- **重特征值特征向量未检查正交性**：本题恰好取到了一组本来就正交的基础解系；若换一组线性无关的解（例如 $(1, 1, 1)^{\mathrm{T}}$ 与 $(0, 1, 0)^{\mathrm{T}}$），忘记正交化就会导致拼出的 $Q$ 不是正交矩阵。
- **第（II）问漏证等号可达性**：只推导出 $\frac{f(\mathbf{x})}{\mathbf{x}^{\mathrm{T}}\mathbf{x}} \ge 2$ 仅说明 $2$ 是下界，必须明确写出取到等号的非零向量 $\mathbf{x}_0$（如 $\mathbf{q}_1$ 或任意非零倍数的特征向量 $(1, 0, -1)^{\mathrm{T}}$）。

#### 条件变式

如果第（I）问是通过配方法得到一般可逆变换 $\mathbf{x} = C\mathbf{y}$（$C$ 不是正交矩阵），同样把 $f$ 化成了 $2y_1^2 + 4y_2^2 + 4y_3^2$，第（II）问还能直接写出 $\frac{f(\mathbf{x})}{\mathbf{x}^{\mathrm{T}}\mathbf{x}} = \frac{2y_1^2 + 4y_2^2 + 4y_3^2}{y_1^2 + y_2^2 + y_3^2}$ 吗？**不可以**。因为一般可逆矩阵不满足 $C^{\mathrm{T}}C = E$，分母 $\mathbf{x}^{\mathrm{T}}\mathbf{x} = \mathbf{y}^{\mathrm{T}}(C^{\mathrm{T}}C)\mathbf{y}$ 不等于 $y_1^2 + y_2^2 + y_3^2$。这正是第（I）问要求求**正交变换**的深层原因。

---

### 例 4：[2026 年第 16 题](../../chapters/linear-algebra/06-quadratic-forms.md#q2026-16)（填空题）

**原题**（[在章节题单中查看](../../chapters/linear-algebra/06-quadratic-forms.md#q2026-16)）：

<img src="../../chapters/bank/2026/q16.png" alt="01 (2026)" width="733" style="display: block; width: 45.79em; max-width: 100%; height: auto; margin: 14px 0;">

#### 思路切入

本题给出一个 $2 \times 3$ 矩阵 $A$，要求由 $AA^{\mathrm{T}}$ 定义的二元二次型 $\mathbf{x}^{\mathrm{T}}(AA^{\mathrm{T}})\mathbf{x}$ 的规范形为 $y_1^2$。如果直接把 $AA^{\mathrm{T}}$ 乘出来去算特征值，虽然也能做，但式子中含两个参数 $a, b$，计算繁琐且极易出错。更清晰的做法是直接调用前文关于 $AA^{\mathrm{T}}$ 半正定性与秩的结论：$\mathbf{x}^{\mathrm{T}}(AA^{\mathrm{T}})\mathbf{x} = \|A^{\mathrm{T}}\mathbf{x}\|^2 \ge 0$，因此 $AA^{\mathrm{T}}$ 必然半正定（负惯性指数 $q = 0$），其正惯性指数 $p = r(AA^{\mathrm{T}}) = r(A)$。于是“规范形为 $y_1^2$”就等价于 $r(A) = 1$。

#### 完整推演

因为 $AA^{\mathrm{T}}$ 是实对称半正定矩阵，故其负惯性指数 $q = 0$，正惯性指数 $p = r(AA^{\mathrm{T}}) = r(A)$。题目要求规范形为 $y_1^2$，即 $p = 1, q = 0$，这当且仅当

$$r(A) = 1.$$

观察矩阵

$$A = \begin{pmatrix}1 & b & -1 \\ a + 2 & 3 & -3a\end{pmatrix},$$

它的第 $1$ 行显然非零。两行矩阵的秩为 $1$，当且仅当第 $2$ 行是第 $1$ 行的某个常数倍 $k$，即存在实数 $k$ 使得

$$\begin{cases} a + 2 = k \cdot 1, \\ 3 = k \cdot b, \\ -3a = k \cdot (-1). \end{cases}$$

由第三式得 $k = 3a$；代入第一式得 $a + 2 = 3a$，解得 $a = 1$，从而 $k = 3$；再代入第二式得 $3b = 3$，解得 $b = 1$。因此

$$a + b = 1 + 1 = 2.$$

#### 常见失分点拆解

- **硬乘 $AA^{\mathrm{T}}$ 算行列式漏条件**：若直接展开 $AA^{\mathrm{T}}$ 并令 $|AA^{\mathrm{T}}| = 0$，会得到关于 $a, b$ 的二次方程；由于未意识到实对称矩阵 $AA^{\mathrm{T}}$ 的半正定性，容易把 $|AA^{\mathrm{T}}| = 0$ 误解成需要分别讨论两特征值异号等不可能的情形，或者在整理高次多项式时算错。实际上，利用 $r(AA^{\mathrm{T}}) = r(A) = 1$ 一步即可将问题化为线性比例关系。
- **直接写分式比例时忽略分母非零说明**：写成 $\frac{a+2}{1} = \frac{3}{b} = \frac{-3a}{-1}$ 时需留意 $b \neq 0$（因为若 $b = 0$，则第 $2$ 行的 $3$ 不可能是 $0$ 的倍数，与 $r(A) = 1$ 矛盾）；用常数倍 $k$ 联立方程组更为严谨。

#### 条件变式

如果把题干中的二次型改为三元二次型 $\mathbf{x}^{\mathrm{T}}(A^{\mathrm{T}}A)\mathbf{x}$，依然要求其规范形为 $y_1^2$，那么 $a + b$ 的值会改变吗？**不会改变，仍为 $2$**。因为 $A^{\mathrm{T}}A$ 同样满足 $\mathbf{x}^{\mathrm{T}}(A^{\mathrm{T}}A)\mathbf{x} = \|A\mathbf{x}\|^2 \ge 0$（半正定，$q = 0$），且 $r(A^{\mathrm{T}}A) = r(A)$，所以规范形为 $y_1^2$ 依然完全等价于 $r(A) = 1$。

---

## 五、真题回练与掌握标准

### 1. 真题回练一：[2024 年第 22 题](../../chapters/linear-algebra/06-quadratic-forms.md#q2024-22)（解答题，满分 12 分）

<img src="../../chapters/bank/2024/q22.png" alt="03 (2024)" width="746" style="display: block; width: 46.64em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>点击核对思路与答案</summary>

- **第（I）问（由齐次方程组解空间包含关系定参数）**：
  - $A = \begin{pmatrix}0 & 1 & a \\ 1 & 0 & 1\end{pmatrix}$ 的前两列线性无关，故 $r(A) = 2$，$A\mathbf{x} = \mathbf{0}$ 的解空间维数为 $3 - 2 = 1$，基础解系为 $\mathbf{\xi} = (-1, -a, 1)^{\mathrm{T}}$。
  - 已知 $A\mathbf{x} = \mathbf{0}$ 的解都是 $B^{\mathrm{T}}\mathbf{x} = \mathbf{0}$ 的解，但两方程组不同解，说明 $B^{\mathrm{T}}\mathbf{x} = \mathbf{0}$ 的解空间维数严格大于 $1$，即 $3 - r(B^{\mathrm{T}}) > 1$，从而 $r(B^{\mathrm{T}}) < 2$。又 $B^{\mathrm{T}} = \begin{pmatrix}1 & 1 & b \\ 1 & 1 & 2\end{pmatrix}$ 非零，故必有 $r(B^{\mathrm{T}}) = 1$，由此得 **$b = 2$**。
  - 再将 $\mathbf{\xi} = (-1, -a, 1)^{\mathrm{T}}$ 代入 $B^{\mathrm{T}}\mathbf{\xi} = \mathbf{0}$（即 $x_1 + x_2 + 2x_3 = 0$），得 $-1 - a + 2 = 0$，解得 **$a = 1$**。

- **第（II）问（秩 $1$ 实对称矩阵的正交对角化）**：
  - 代入 $a = 1, b = 2$，计算得
    $$BA = \begin{pmatrix}1 & 1 \\ 1 & 1 \\ 2 & 2\end{pmatrix}\begin{pmatrix}0 & 1 & 1 \\ 1 & 0 & 1\end{pmatrix} = \begin{pmatrix}1 & 1 & 2 \\ 1 & 1 & 2 \\ 2 & 2 & 4\end{pmatrix} = \begin{pmatrix}1 \\ 1 \\ 2\end{pmatrix}\begin{pmatrix}1 & 1 & 2\end{pmatrix}.$$
  - 矩阵 $BA$ 为实对称矩阵，且秩为 $1$。因此其非零特征值恰有 $1$ 个，等于矩阵的迹：$\lambda_1 = \operatorname{tr}(BA) = 1 + 1 + 4 = 6$，其余两个特征值为 $\lambda_2 = \lambda_3 = 0$。
  - 对 $\lambda_1 = 6$，由 $BA = \mathbf{\alpha}\mathbf{\alpha}^{\mathrm{T}}$（其中 $\mathbf{\alpha} = (1, 1, 2)^{\mathrm{T}}$）直接看出特征向量为 $\mathbf{\alpha} = (1, 1, 2)^{\mathrm{T}}$，单位化得 $\mathbf{q}_1 = \frac{1}{\sqrt{6}}(1, 1, 2)^{\mathrm{T}}$。
  - 对 $\lambda_2 = \lambda_3 = 0$，解 $x_1 + x_2 + 2x_3 = 0$，可取一对彼此正交的基础解系 $(1, -1, 0)^{\mathrm{T}}$ 与 $(1, 1, -1)^{\mathrm{T}}$（检验内积：$1 \cdot 1 + (-1) \cdot 1 + 0 \cdot (-1) = 0$），单位化得 $\mathbf{q}_2 = \frac{1}{\sqrt{2}}(1, -1, 0)^{\mathrm{T}}$，$\mathbf{q}_3 = \frac{1}{\sqrt{3}}(1, 1, -1)^{\mathrm{T}}$。
  - 令正交矩阵
    $$Q = \begin{pmatrix}\frac{1}{\sqrt{6}} & \frac{1}{\sqrt{2}} & \frac{1}{\sqrt{3}} \\ \frac{1}{\sqrt{6}} & -\frac{1}{\sqrt{2}} & \frac{1}{\sqrt{3}} \\ \frac{2}{\sqrt{6}} & 0 & -\frac{1}{\sqrt{3}}\end{pmatrix},$$
    在正交变换 $\mathbf{x} = Q\mathbf{y}$ 下，二次型化为标准形 **$f = 6y_1^2$**。

</details>

### 2. 真题回练二：[2023 年第 9 题](../../chapters/linear-algebra/06-quadratic-forms.md#q2023-9)（选择题）

<img src="../../chapters/bank/2023/q09.png" alt="04 (2023)" width="587" style="display: block; width: 36.71em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>点击核对思路与答案</summary>

- **检验线性相关性**：三个线性形式 $x_1 + x_2$、$x_1 + x_3$、$x_2 - x_3$ 满足 $(x_1 + x_2) - (x_1 + x_3) = x_2 - x_3$，线性相关，故二次型的秩不超过 $2$，规范形中不可能出现 $3$ 个平方项，先排除（C）（D）。
- **可逆变换降维**：作可逆线性变换 $y_1 = x_1 + x_2$、$y_2 = x_1 + x_3$、$y_3 = x_3$（变换矩阵行列式为 $-1 \neq 0$），则 $x_2 - x_3 = y_1 - y_2$，代入得
  $$f = y_1^2 + y_2^2 - 4(y_1 - y_2)^2 = -3y_1^2 + 8y_1 y_2 - 3y_2^2.$$
  该二元二次型对应的 $2$ 阶对称矩阵为 $\begin{pmatrix}-3 & 4 \\ 4 & -3\end{pmatrix}$，其行列式为 $(-3)(-3) - 4^2 = -7 < 0$，说明两个非零特征值异号，即 $p = 1, q = 1$，规范形为 **$y_1^2 - y_2^2$**。
- **答案**：**（B）**。

</details>

### 掌握标准

合上讲义，面对一道新的二次型题目时，能够独立完成以下五项即算真正掌握本章：

1. 能清晰说明正交矩阵保内积的本质，以及为什么实对称矩阵总能通过正交变换 $\mathbf{x} = Q\mathbf{y}$ 消除交叉项，并准确区分等价、合同、相似与正交合同各自保持的不变量；
2. 看到线性形式平方和求正负惯性指数或规范形时，第一反应是检验各线性形式是否线性无关；线性相关时能构造合法的可逆变换降维求解；
3. 看到抽象实对称矩阵满足多项式方程 $g(A) = O$ 时，能用 $g(\lambda) = 0$ 结合行列式、迹或秩唯一确定特征值分布与规范形；
4. 用正交变换化标准形并证明瑞利商最值时，能完整落实“重特征值特征向量正交化、全体单位化、利用 $Q^{\mathrm{T}}Q = E$ 放缩得界、指明取到等号的非零向量”四个环节；
5. 看到 $AA^{\mathrm{T}}$ 或 $A^{\mathrm{T}}A$ 构成的二次型时，能由长度平方恒等式直接确认其半正定性（$q = 0$），并将规范形问题转化为求 $r(A)$ 的秩问题。
