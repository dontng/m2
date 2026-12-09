[« 返回总览](README.md)　　[下一篇：特征轴与换基对角化 »](02-eigenvalues-diagonalization.md)

# 01 · Lay Ch.1–4：空间变换、行列式、矩阵、向量组与方程组

> 跨章主题：用 David C. Lay《线性代数及其应用》Ch.1–4 与 3Blue1Brown 的**几何变换直觉**，一线贯通数二[行列式](../chapters/linear-algebra/01-determinants.md)、[矩阵](../chapters/linear-algebra/02-matrices.md)、[向量组与秩](../chapters/linear-algebra/03-vectors-rank.md)、[线性方程组](../chapters/linear-algebra/04-linear-systems.md)前四章核心考法。

前四章在考研里最容易“学散”：行列式背一堆展开技巧、矩阵背一堆初等变换口诀、向量组背一堆秩不等式、方程组背一堆有解判据。其实在 Lay 与 3b1b 的视角下，这四章讲的都是同一件事——**线性变换 $T(\mathbf{x}) = A\mathbf{x}$ 如何扭转、拉伸或压扁空间**。

拿到前四章的真题，第一笔先按**几何画面 → 代数入口**完成翻译：

| 题型信号 | 几何画面（Lay / 3b1b） | 优先代数入口（第一笔） | 高频坑点 |
| :--- | :--- | :--- | :--- |
| **线性表出 / $AB=C$ 关系题** | $A\mathbf{x}$ 是列组合，$AB$ 是两次变换复合 | 列视角写 $A=BC$（列表出）并取转置；行视角看 $A$ 的行关系原样传给 $C=AB$ | 把“被表出”与“表出”左右写反；漏转置导致零空间包含方向颠倒 |
| **行列式与可逆性（IMT）** | $\det(A)$ 是单位体积缩放倍数；$=0$ 即空间塌缩 | 抽象式先拆 $|AB|=|A||B|$、$|A^*|=|A|^{n-1}$、$|kA|=k^n|A|$；具体式先归分块 | 漏看阶数 $n$；交换行列忘乘 $(-1)$；把不可逆矩阵当可逆去求逆 |
| **初等变换 / 分块 / $AP=B$** | 左乘扭转输出空间（保列关系），右乘换输入基（保列空间） | **左行右列**翻译为乘积等式；$A$ 不可逆时对 $(A\mid B)$ 做行变换按列求解 | 把 $AP=B$ 错写成 $P=A^{-1}B$；求可逆阵 $P$ 时漏加 $|P|\neq 0$ 约束 |
| **方程组解的结构 / 公共解与同解** | 像空间维数 + 被压死维数 $= n$；非齐次解是零空间的平移 | 先判 $\det(A)=0$ 找塌缩点，再验 $\mathbf{b}\in\operatorname{Col}A$；同解看行空间重合 | 把“存在两个不同解”只算 $|A|=0$ 忘了验有解；把公共解与同解混为一谈 |

下面按**矩阵乘法与线性表出 $\to$ 体积塌缩、IMT 与初等变换 $AP=B$ $\to$ 秩-零度定理、解的平移与公共/同解**三条脉络，用四道代表性真题完整落地。

---

## 一、矩阵乘法 $A\mathbf{x}$ 与 $AB$：列视角、行视角与线性表出矩阵化

### 核心判断链

1. **列视角（变换与像空间）**：$A=(\boldsymbol{\alpha}_1,\dots,\boldsymbol{\alpha}_n)$ 的第 $j$ 列就是基向量 $\mathbf{e}_j$ 变换后的落点，于是
   $$A\mathbf{x} = x_1\boldsymbol{\alpha}_1 + x_2\boldsymbol{\alpha}_2 + \dots + x_n\boldsymbol{\alpha}_n.$$
   输入空间经 $A$ 映射后的全部落点构成**列空间 $\operatorname{Col} A$**，其维数就是**秩 $r(A)$**。
   - **矩阵乘积 $AB=C$**：先把空间经 $B$ 变换再经 $A$ 变换；按列读，就是 **$C$ 的每一列都由 $A$ 的列线性表出**（组合系数写在 $B$ 的对应列里）。由此立得
     $$\operatorname{Col}(AB) \subseteq \operatorname{Col}(A) \implies r(AB) \le \min\{r(A),\, r(B)\}.$$
     几何上极其自然：像空间再做一次线性映射，维数只能保持或被压扁，不可能凭空长高。
2. **行视角（行关系的传递）**：同样看 $AB=C$，按行读就是 **$C$ 的每一行都由 $B$ 的行线性表出**，组合系数写在 $A$ 的对应行里。因此：
   - **$A$ 的各行满足什么线性关系，$C=AB$ 的各行必然原封不动地满足**（例如 $A$ 中 $r_3 - r_4 = 2r_2$，则 $C$ 中必有 $r_3 - r_4 = 2r_2$）。
3. **线性表出矩阵化（高频转化器）**：只要题干说“列向量组 $A=(\boldsymbol{\alpha}_1,\dots,\boldsymbol{\alpha}_r)$ 可由 $B=(\boldsymbol{\beta}_1,\dots,\boldsymbol{\beta}_s)$ 线性表出”，第一笔立刻写成：
   $$A = BC \quad\xrightarrow{\text{取转置}}\quad A^{\mathrm{T}} = C^{\mathrm{T}} B^{\mathrm{T}}.$$
   这一步同时给出两条硬结论：① $r(A) \le r(B)$；② 任何满足 $B^{\mathrm{T}}\mathbf{x}=\mathbf{0}$ 的向量 $\mathbf{x}$（几何上与 $\operatorname{Col} B$ 正交），必然也满足 $A^{\mathrm{T}}\mathbf{x}=C^{\mathrm{T}}B^{\mathrm{T}}\mathbf{x}=\mathbf{0}$（与 $\operatorname{Col} A$ 正交）。

---

### 例 1：2021 年第 9 题（选择题）

> **建议先自己把“线性表出”写成矩阵乘积，再判断转置与包含方向**。

<img src="../chapters/bank/2021/q09.png?v=e639b9824dbc" alt="2021 第 9 题" width="794" style="display: block; width: 49.66em; max-width: 100%; height: auto; margin: 14px 0;">

#### 第一步怎么落笔

- **触发条件**：列向量组 $\boldsymbol{\alpha}_1,\boldsymbol{\alpha}_2,\boldsymbol{\alpha}_3$ 可由 $\boldsymbol{\beta}_1,\boldsymbol{\beta}_2,\boldsymbol{\beta}_3$ 线性表出，选项全在比 $A,B,A^{\mathrm{T}},B^{\mathrm{T}}$ 齐次方程组的解空间包含关系。
- **第一笔**：按列视角立刻矩阵化为 $A = BC$，并随手写出转置 $A^{\mathrm{T}} = C^{\mathrm{T}} B^{\mathrm{T}}$。

#### 完整推演

1. **列线性表出 $\implies A = BC$**：因为 $A$ 的每一列都是 $B$ 的列的线性组合，存在 3 阶矩阵 $C$ 使 $A = BC$（几何含义：$\operatorname{Col} A \subseteq \operatorname{Col} B$）。
2. **转置反转乘法顺序**：$(BC)^{\mathrm{T}} = C^{\mathrm{T}} B^{\mathrm{T}}$，故 $A^{\mathrm{T}} = C^{\mathrm{T}} B^{\mathrm{T}}$。
3. **读出零空间包含方向**：任取 $\mathbf{x}$ 使 $B^{\mathrm{T}}\mathbf{x} = \mathbf{0}$，左乘 $C^{\mathrm{T}}$ 得
   $$A^{\mathrm{T}}\mathbf{x} = C^{\mathrm{T}}(B^{\mathrm{T}}\mathbf{x}) = C^{\mathrm{T}}\mathbf{0} = \mathbf{0}.$$
   几何直觉一目了然：$B^{\mathrm{T}}\mathbf{x}=\mathbf{0}$ 说明 $\mathbf{x}$ 垂直于 $\operatorname{Col} B$；既然 $\operatorname{Col} A \subseteq \operatorname{Col} B$，$\mathbf{x}$ 必然也垂直于 $\operatorname{Col} A$，即 $A^{\mathrm{T}}\mathbf{x}=\mathbf{0}$。故选 **（D）**。

#### 选择题关键干扰项拆解

- **（B）$A^{\mathrm{T}}\mathbf{x}=\mathbf{0}$ 的解均为 $B^{\mathrm{T}}\mathbf{x}=\mathbf{0}$ 的解（最高频错选）**：包含方向搞反。极简验证：取 $A=O,\ B=E$（零向量组可由任何向量组表出），此时 $A^{\mathrm{T}}\mathbf{x}=\mathbf{0}$ 解是全空间 $\mathbb{R}^3$，而 $B^{\mathrm{T}}\mathbf{x}=\mathbf{0}$ 只有零解，瞬间排除（B）和（A）。
- **（C）$B\mathbf{x}=\mathbf{0}$ 的解均为 $A\mathbf{x}=\mathbf{0}$ 的解**：$A=BC$ 右乘 $\mathbf{x}$ 得 $A\mathbf{x}=B(C\mathbf{x})$，输入向量先经 $C$ 变换再进 $B$，$B\mathbf{x}=\mathbf{0}$ 推不出 $B(C\mathbf{x})=\mathbf{0}$。反例：取 $B=E_{11},\ C=E_{12}$，则 $A=E_{12}$，取 $\mathbf{x}=(0,1,0)^{\mathrm{T}}$ 满足 $B\mathbf{x}=\mathbf{0}$ 但 $A\mathbf{x}=(1,0,0)^{\mathrm{T}}\neq\mathbf{0}$。

#### 条件变式检验

- **变式**：若把题干改为“$A$ 的**行向量组**可由 $B$ 的**行向量组**线性表出”，答案选哪项？
  **选（C）**。行表出对应左乘 $A = CB$，无需转置：只要 $B\mathbf{x}=\mathbf{0}$，立刻有 $A\mathbf{x} = C(B\mathbf{x}) = \mathbf{0}$。

---

### 例 2：2026 年第 9 题（选择题）

> **建议别急着设 6 个未知数硬解 $AB=C$，先盯 $A$ 的四行之间有没有肉眼可见的线性关系**。

<img src="../chapters/bank/2026/q09.png?v=939af8c1670e" alt="2026 第 9 题" width="794" style="display: block; width: 49.66em; max-width: 100%; height: auto; margin: 14px 0;">

#### 第一步怎么落笔

- **触发条件**：已知 $4\times 3$ 矩阵 $A$ 与 $4\times 2$ 矩阵 $C$，存在 $B$ 使 $AB=C$，求 $C$ 末尾一行的参数 $a,b$。
- **第一笔**：**用 $AB=C$ 的行视角**——找出 $A$ 的四行满足的线性关系，直接搬到 $C$ 的四行上！

#### 完整推演

1. **观察 $A$ 的行关系**：
   $$r_1=(1,0,1),\quad r_2=(0,0,1),\quad r_3=(1,1,3),\quad r_4=(1,1,1).$$
   第 3 行与第 4 行前两列完全相同，一减就只剩第 3 列：
   $$r_3 - r_4 = (0,0,2) = 2r_2 \implies r_4 = r_3 - 2r_2.$$
2. **原样迁移到 $C=AB$ 的行**：记 $B$ 的行向量组为 $B$，则 $C$ 的第 $i$ 行是 $A$ 的第 $i$ 行与 $B$ 的乘积，因此 $C$ 必满足 $r_4(C) = r_3(C) - 2r_2(C)$：
   $$(a, b) = (1, 1) - 2(1, 1) = (-1, -1).$$
   故 $a=-1,\ b=-1$，选 **（A）**。
3. **列视角复核**：$A$ 前三行构成满秩阵（$r(A)=3$），$AB=C$ 有解等价于 $C$ 的两列都在 $\operatorname{Col} A$ 这个 3 维超平面内。该超平面的法方程正是 $(0,-2,1,-1)\mathbf{y}=0$（即 $y_3 - y_4 = 2y_2$），代入 $C$ 的两列同样得 $1-a=2\implies a=-1$，$1-b=2\implies b=-1$。

#### 选择题关键干扰项拆解

- **（B）$a=2, b=2$**：把 $r_3 - r_4 = 2r_2$ 错移项成 $r_4 = r_3 + 2r_2$，或者算 $1 - 2\times 1$ 时符号写反。
- **（C）（D）$a\neq b$**：忽略了 $C$ 的第 2 行 $(1,1)$ 与第 3 行 $(1,1)$ 两列完全对称，而 $r_4$ 只由 $r_2,r_3$ 线性表出，故必有 $a=b$，可直接秒杀排除（C）（D）。

#### 条件变式检验

- **变式**：若把题干中 $A$ 的第 4 行改为 $(1,1,2)$，则 $a,b$ 为多少？
  此时 $r_3 - r_4 = (0,0,1) = r_2$，故 $(a,b) = r_3(C) - r_2(C) = (1,1) - (1,1) = (0,0)$。

---

## 二、行列式（体积缩放）、IMT 与初等变换（左行右列、$AP=B$）

### 核心判断链

1. **可逆矩阵定理（IMT）一张网**：对 $n$ 阶方阵 $A$，$\det(A)$ 就是变换对 $n$ 维单位体积的**有向缩放倍数**。只要问“体积有没有被压扁成 $0$”，六条核心等价命题自动串在一起：
   $$\det(A)\neq 0 \iff r(A)=n \iff A\text{ 可逆} \iff A\mathbf{x}=\mathbf{0}\text{ 只有零解} \iff A\text{ 的列线性无关} \iff A\text{ 的行线性无关}.$$
   - **逆向威力**：只要发现行列式为 $0$，空间必然发生了**维度塌缩**——既不能直接取逆矩阵，也说明存在非零向量被压到原点；同时对抽象行列式牢记三条拆解律：$|AB|=|A||B|$、$|kA|=k^n|A|$、$|A^*|=|A|^{n-1}$。
2. **初等变换与分块矩阵（左行右列）**：
   - **初等行变换 = 左乘可逆阵 $P$**（$A \to PA$）：几何上是对**输出空间**做一次可逆扭转。原本被 $A$ 压到原点的向量 $\mathbf{x}$（$A\mathbf{x}=\mathbf{0}$），扭转后仍在原点（$PA\mathbf{x}=\mathbf{0}$），因此 **初等行变换不改变 $A$ 的列之间的线性关系，也不改变零空间 $\operatorname{Nul} A$**。
   - **初等列变换 = 右乘可逆阵 $P$**（$A \to AP$）：几何上是对**输入空间**换一组基，不改变像空间 $\operatorname{Col} A$（即 $A$ 与 $AP$ 列等价）。
   - **分块初等变换**：求分块行列式或分块矩阵的秩时，用可逆分块阵消出零块最稳，例如 $(A,\, AB)\begin{pmatrix}E & -B\\ O & E\end{pmatrix} = (A,\, O) \implies r(A, AB)=r(A)$。
3. **求解 $AP=B$（初等列变换化为 $B$）的铁律**：
   - 若 $A$ 可逆，直接 $P = A^{-1}B$；
   - **若 $A$ 不可逆**（考研压轴大题常态）：先用体积塌缩 $|A|=0 \implies |B|=|A||P|=0$ 锁定参数，再把 $P=(\mathbf{p}_1,\mathbf{p}_2,\mathbf{p}_3)$ 按列拆成方程组 $A\mathbf{p}_j=\mathbf{b}_j$，对增广矩阵 $(A\mid B)$ 一次行变换化成行最简形求全部解，**最后补上 $|P|\neq 0$**（因为 $P$ 是可逆的初等列变换乘积！）。

---

### 例 3：2018 年第 23 题（解答题，满分 11 分）

> **建议先自己算 $|A|$ 与 $|B|$ 锁定 $a$，并思考第（2）问为什么不能写 $P=A^{-1}B$**。

<img src="../chapters/bank/2018/q23.png?v=9a96f391e858" alt="2018 第 23 题" width="794" style="display: block; width: 49.66em; max-width: 100%; height: auto; margin: 14px 0;">

#### 第一步怎么落笔

- **触发条件**：“$A$ 可经初等列变换化为 $B$” $\iff$ 存在可逆矩阵 $P$ 使 $AP=B$ $\iff$ $A,B$ 列空间重合（$r(A)=r(B)=r(A,B)$）。
- **第一笔**：先算 $|A|$ 看 $A$ 是否可逆——如果 $|A|=0$，立刻用 $|B|=|A||P|=0$ 定出 $a$。

#### 完整推演

1. **第（1）问：由体积塌缩定出 $a$**
   计算 $|A|$：
   $$|A| = \begin{vmatrix}1&2&a\\1&3&0\\2&7&-a\end{vmatrix} \xrightarrow[r_3-2r_1]{r_2-r_1} \begin{vmatrix}1&2&a\\0&1&-a\\0&3&-3a\end{vmatrix} = 0.$$
   无论 $a$ 取何值，$A$ 都把 3 维空间压扁了（$|A|\equiv 0$）。因为 $AP=B$ 且 $|P|\neq 0$，必有 $|B|=|A||P|=0$：
   $$|B| = \begin{vmatrix}1&a&2\\0&1&1\\-1&1&1\end{vmatrix} \xrightarrow{r_3+r_1} \begin{vmatrix}1&a&2\\0&1&1\\0&a+1&3\end{vmatrix} = 3 - (a+1) = 2 - a.$$
   令 $|B|=0$，得 **$a = 2$**。（充分性：$a=2$ 时下面行最简形自动验证 $r(A)=r(B)=r(A,B)=2$，确实存在可逆阵 $P$。）

2. **第（2）问：不可逆时按列解 $AP=B$，再卡 $|P|\neq 0$**
   当 $a=2$ 时 $r(A)=2<3$，**绝不能写 $P=A^{-1}B$**。设 $P=(\mathbf{p}_1,\mathbf{p}_2,\mathbf{p}_3)$，对 $(A\mid B)$ 做初等行变换（保列线性关系！）：
   $$(A\mid B) = \left(\begin{array}{ccc|ccc} 1&2&2 & 1&2&2 \\ 1&3&0 & 0&1&1 \\ 2&7&-2 & -1&1&1 \end{array}\right) \xrightarrow[r_3-2r_1]{r_2-r_1} \left(\begin{array}{ccc|ccc} 1&2&2 & 1&2&2 \\ 0&1&-2 & -1&-1&-1 \\ 0&3&-6 & -3&-3&-3 \end{array}\right)$$
   $$\xrightarrow[r_1-2r_2]{r_3-3r_2} \left(\begin{array}{ccc|ccc} 1&0&6 & 3&4&4 \\ 0&1&-2 & -1&-1&-1 \\ 0&0&0 & 0&0&0 \end{array}\right).$$
   立刻读出：$\operatorname{Nul} A$ 的基为 $\boldsymbol{\xi}=(-6,2,1)^{\mathrm{T}}$，三列方程 $A\mathbf{p}_j=\mathbf{b}_j$ 的特解分别为 $(3,-1,0)^{\mathrm{T}},(4,-1,0)^{\mathrm{T}},(4,-1,0)^{\mathrm{T}}$。于是满足 $AP=B$ 的全部矩阵为
   $$P = \begin{pmatrix} 3-6k_1 & 4-6k_2 & 4-6k_3 \\ -1+2k_1 & -1+2k_2 & -1+2k_3 \\ k_1 & k_2 & k_3 \end{pmatrix}, \qquad k_1,k_2,k_3\in\mathbb{R}.$$
   最后检验 **$P$ 可逆**（体积不塌缩，$|P|\neq 0$）：
   $$|P| \xrightarrow[r_2-2r_3]{r_1+6r_3} \begin{vmatrix} 3 & 4 & 4 \\ -1 & -1 & -1 \\ k_1 & k_2 & k_3 \end{vmatrix} \xrightarrow{c_3-c_2} \begin{vmatrix} 3 & 4 & 0 \\ -1 & -1 & 0 \\ k_1 & k_2 & k_3-k_2 \end{vmatrix} = k_3 - k_2.$$
   故所求可逆矩阵 $P$ 为上述矩阵，其中 $k_1,k_2,k_3$ 为任意实数且 **$k_2 \neq k_3$**（若只求一个，取 $k_1=k_2=0, k_3=1$ 得 $P=\begin{pmatrix}3&4&-2\\-1&-1&1\\0&0&1\end{pmatrix}$）。

#### 条件变式检验

- **变式**：若把题干“经初等**列**变换化为 $B$”改为“经初等**行**变换化为 $B$”（即 $PA=B$），$a=2$ 还成立吗？
  **不成立！** $PA=B$ 要求 $\operatorname{Nul} A = \operatorname{Nul} B$，而 $a=2$ 时 $\boldsymbol{\xi}=(-6,2,1)^{\mathrm{T}}\in\operatorname{Nul} A$，代入 $B$ 的第 2 行得 $0(-6)+1(2)+1(1)=3\neq 0$，两零空间不同。行等价保零空间，列等价保列空间，切勿混淆。

---

## 三、秩-零度定理、解的几何平移、公共解与同解

### 核心判断链

1. **秩-零度定理（维度守恒）**：对 $m\times n$ 矩阵 $A$，输入空间维数是 $n$，经变换 $A$ 后分为两截：
   $$\underbrace{r(A)}_{\text{活下来的像空间维数}} + \underbrace{\dim(\operatorname{Nul} A)}_{\text{被压死到原点的维数}} = n.$$
   这就是“齐次方程组 $A\mathbf{x}=\mathbf{0}$ 基础解系含 $n-r(A)$ 个线性无关向量”的几何本质。
2. **非齐次方程组 $A\mathbf{x}=\mathbf{b}$ 的几何平移结构**：
   - **有解判据**：$\mathbf{b}$ 必须落在像空间 $\operatorname{Col} A$ 里 $\iff r(A) = r(A,\mathbf{b})$。
   - **解集形态**：只要找到一个特解 $\boldsymbol{\eta}^*$（满足 $A\boldsymbol{\eta}^*=\mathbf{b}$），所有解就是把齐次零空间 $\operatorname{Nul} A$ 整体平移到 $\boldsymbol{\eta}^*$：
     $$\mathbf{x} = \boldsymbol{\eta}^* + \operatorname{Nul} A = \boldsymbol{\eta}^* + k_1\boldsymbol{\xi}_1 + \dots + k_{n-r}\boldsymbol{\xi}_{n-r}.$$
   - **高频考法翻译**：“$A\mathbf{x}=\mathbf{b}$ **存在两个不同的解** $\boldsymbol{\eta}_1,\boldsymbol{\eta}_2$” $\iff$ $\boldsymbol{\eta}_1-\boldsymbol{\eta}_2 \neq \mathbf{0}$ 是 $A\mathbf{x}=\mathbf{0}$ 的非零解 $\iff$ 必有**无穷多解** $\iff r(A)=r(A,\mathbf{b}) < n$（对方阵即 **$|A|=0$ 且有解**）。
3. **公共解与同解（两个零空间的交 vs 相等）**：
   - **公共解**：求 $\operatorname{Nul} A \cap \operatorname{Nul} B$。直接把方程竖直拼起来解 $\begin{pmatrix}A\\B\end{pmatrix}\mathbf{x}=\mathbf{0}$，或把其中一个的通解代入另一个方程定参数。
   - **同解**：$\operatorname{Nul} A = \operatorname{Nul} B \iff A,B$ 行空间相同 $\iff r(A)=r(B)=r\begin{pmatrix}A\\B\end{pmatrix}$。实操中若已知 $r(A)=r(B)$ 且 $A\mathbf{x}=\mathbf{0}$ 的解全是 $B\mathbf{x}=\mathbf{0}$ 的解，即可直接判同解。特别地，**$A^{\mathrm{T}}A\mathbf{x}=\mathbf{0}$ 永远与 $A\mathbf{x}=\mathbf{0}$ 同解**（因为 $A^{\mathrm{T}}A\mathbf{x}=\mathbf{0} \implies \mathbf{x}^{\mathrm{T}}A^{\mathrm{T}}A\mathbf{x}=\|A\mathbf{x}\|^2=0 \implies A\mathbf{x}=\mathbf{0}$）。

---

### 例 4：2010 年第 22 题（解答题，满分 11 分）

> **建议先自己把“存在两个不同的解”翻译成哪两个硬条件，再动笔算行列式**。

<img src="../chapters/bank/2010/q22.png?v=e4145ce8039c" alt="2010 第 22 题" width="794" style="display: block; width: 49.66em; max-width: 100%; height: auto; margin: 14px 0;">

#### 第一步怎么落笔

- **触发条件**：3 阶非齐次方程组 $A\mathbf{x}=\mathbf{b}$ **存在两个不同的解**。
- **第一笔**：立刻翻译为两条并行条件——① **空间必须塌缩**（$|A|=0$，否则只有唯一解）；② **$\mathbf{b}$ 必须落在塌缩后的像空间内**（$r(A)=r(A,\mathbf{b})<3$）。

#### 完整推演

1. **第（I）问：先算 $|A|=0$ 找塌缩点，再验有解**
   按第 2 行展开（零最多）：
   $$|A| = (\lambda - 1)\begin{vmatrix}\lambda & 1 \\ 1 & \lambda\end{vmatrix} = (\lambda - 1)(\lambda^2 - 1) = (\lambda - 1)^2(\lambda + 1).$$
   令 $|A|=0$，得 $\lambda = 1$ 或 $\lambda = -1$。逐一检验 $\mathbf{b}\in\operatorname{Col} A$：
   - **当 $\lambda = 1$ 时**：增广矩阵第 2 行为 $(0,\, 0,\, 0 \mid 1)$，出现矛盾方程 $0=1$，$\mathbf{b}$ 掉在像空间之外，方程组**无解**，舍去！
   - **当 $\lambda = -1$ 时**：对增广矩阵 $(A\mid \mathbf{b})$ 做初等行变换：
     $$(A\mid \mathbf{b}) = \left(\begin{array}{ccc|c} -1&1&1 & a \\ 0&-2&0 & 1 \\ 1&1&-1 & 1 \end{array}\right) \xrightarrow{r_3+r_1} \left(\begin{array}{ccc|c} -1&1&1 & a \\ 0&-2&0 & 1 \\ 0&2&0 & a+1 \end{array}\right) \xrightarrow{r_3+r_2} \left(\begin{array}{ccc|c} -1&1&1 & a \\ 0&-2&0 & 1 \\ 0&0&0 & a+2 \end{array}\right).$$
     要使 $r(A)=r(A,\mathbf{b})=2<3$，必须 $a+2=0$，即 **$a = -2$**。
   综上，**$\lambda = -1,\ a = -2$**。

2. **第（II）问：化行最简形，写出“特解 + 平移零空间”**
   将 $a=-2$ 代入上式继续化简：
   $$\left(\begin{array}{ccc|c} -1&1&1 & -2 \\ 0&-2&0 & 1 \\ 0&0&0 & 0 \end{array}\right) \xrightarrow[-r_1]{-\frac{1}{2}r_2} \left(\begin{array}{ccc|c} 1&-1&-1 & 2 \\ 0&1&0 & -\frac{1}{2} \\ 0&0&0 & 0 \end{array}\right) \xrightarrow{r_1+r_2} \left(\begin{array}{ccc|c} 1&0&-1 & \frac{3}{2} \\ 0&1&0 & -\frac{1}{2} \\ 0&0&0 & 0 \end{array}\right).$$
   由秩-零度定理，$n-r(A)=3-2=1$，零空间是一条直线。取自由变量 $x_3 = k$，解集就是过特解 $(\frac{3}{2},-\frac{1}{2},0)^{\mathrm{T}}$、沿方向 $(1,0,1)^{\mathrm{T}}$ 的一条空间直线：
   $$\mathbf{x} = \begin{pmatrix}3/2 \\ -1/2 \\ 0\end{pmatrix} + k\begin{pmatrix}1 \\ 0 \\ 1\end{pmatrix}, \qquad k\in\mathbb{R}.$$

#### 条件变式检验

- **变式**：若题干改为“$A\mathbf{x}=\mathbf{b}$ **无解**”，$\lambda, a$ 应满足什么条件？
  **$\lambda = 1$（$a$ 任意），或 $\lambda = -1$ 且 $a \neq -2$**。注意 $\lambda=1$ 时第 2 行直接锁死 $0=1$，与 $a$ 无关；而当 $\lambda \neq \pm 1$ 时 $|A|\neq 0$，空间没塌缩，对任何 $a$ 均有唯一解。

---

## 四、回练与过关标准

### 1. 真题回练一：2022 年第 9 题（选择题）

<img src="../chapters/bank/2022/q09.png?v=e2b73f9c97d8" alt="2022 第 9 题" width="794" style="display: block; width: 49.66em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>点击核对思路与答案</summary>

- **第一笔识别结构**：$A$ 是 3 阶范德蒙德矩阵的转置，直接写出体积缩放因子：
  $$|A| = (a-1)(b-1)(b-a).$$
- **分两支讨论**：
  1. 当 $1,a,b$ 两两不同时，$|A|\neq 0$（空间未塌缩），$A\mathbf{x}=\mathbf{b}$ **有唯一解**；
  2. 当 $|A|=0$ 时，$a=1$、$b=1$ 或 $a=b$ 至少有一个成立，此时 $A$ 中必有两行完全相同，但右端 $\mathbf{b}=(1,2,4)^{\mathrm{T}}$ 对应的两个分量互不相等（$1\neq 2$、$1\neq 4$ 或 $2\neq 4$），导致增广矩阵出现矛盾方程，$\mathbf{b}\notin\operatorname{Col}A$，方程组**无解**（绝不可能有无穷多解！）。
- **答案**：**（D）**。

</details>

### 2. 真题回练二：2016 年第 22 题（解答题，满分 11 分）

<img src="../chapters/bank/2016/q22.png?v=a728061e346f" alt="2016 第 22 题" width="794" style="display: block; width: 49.66em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>点击核对思路与答案</summary>

- **第（1）问（用塌缩点筛无解）**：
  先算 $|A|$：
  $$|A| = \begin{vmatrix}1&1&1-a\\1&0&a\\a+1&1&a+1\end{vmatrix} \xrightarrow[r_3-(a+1)r_1]{r_2-r_1} \begin{vmatrix}1&1&1-a\\0&-1&2a-1\\0&-a&a^2+a\end{vmatrix} = -a(a+1) + a(2a-1) = a(a-2).$$
  无解必有 $|A|=0 \implies a=0$ 或 $a=2$：
  - $a=2$ 时，对 $(A\mid \boldsymbol{\beta})$ 行变换得 $\left(\begin{array}{ccc|c}1&0&2&1\\0&1&-3&-1\\0&0&0&0\end{array}\right)$，有无穷多解（舍）；
  - $a=0$ 时，$A=\begin{pmatrix}1&1&1\\1&0&0\\1&1&1\end{pmatrix}$，$\boldsymbol{\beta}=\begin{pmatrix}0\\1\\-2\end{pmatrix}$。$A$ 的第 1、3 行相同，故 $\operatorname{Col}A$ 中每个向量第 1、3 分量必相等，而 $\boldsymbol{\beta}$ 的 $0\neq -2$，故无解！因此 **$a = 0$**。
- **第（2）问（正规方程 $A^{\mathrm{T}}A\mathbf{x}=A^{\mathrm{T}}\boldsymbol{\beta}$：为第 03 篇最小二乘埋伏笔）**：
  当 $a=0$ 时，
  $$A^{\mathrm{T}}A = \begin{pmatrix}3&2&2\\2&2&2\\2&2&2\end{pmatrix},\qquad A^{\mathrm{T}}\boldsymbol{\beta} = \begin{pmatrix}-1\\-2\\-2\end{pmatrix}.$$
  对 $(A^{\mathrm{T}}A \mid A^{\mathrm{T}}\boldsymbol{\beta})$ 做初等行变换：
  $$\left(\begin{array}{ccc|c}3&2&2&-1\\2&2&2&-2\\2&2&2&-2\end{array}\right) \xrightarrow[r_3-r_2]{r_1-r_2} \left(\begin{array}{ccc|c}1&0&0&1\\2&2&2&-2\\0&0&0&0\end{array}\right) \xrightarrow{\frac{1}{2}(r_2-2r_1)} \left(\begin{array}{ccc|c}1&0&0&1\\0&1&1&-2\\0&0&0&0\end{array}\right).$$
  故通解为：
  $$\mathbf{x} = \begin{pmatrix}1\\-2\\0\end{pmatrix} + k\begin{pmatrix}0\\-1\\1\end{pmatrix}, \qquad k\in\mathbb{R}.$$
  （几何预览：虽然 $\boldsymbol{\beta}\notin\operatorname{Col}A$ 使原方程无解，但把 $\boldsymbol{\beta}$ 正交投影到 $\operatorname{Col}A$ 得到的正规方程永远有解，且齐次部分仍是 $\operatorname{Nul}(A^{\mathrm{T}}A)=\operatorname{Nul}A$！）

</details>

### 过关标准

合上讲义，面对前四章任意一道数二新题时，能独立完成以下四步即算过关：
1. 看到“向量组线性表出”或 $AB=C$，能条件反射地切换**列视角**（$A=BC \to A^{\mathrm{T}}=C^{\mathrm{T}}B^{\mathrm{T}}$）与**行视角**（$A$ 的行关系原样传给 $C$），不搞反包含方向；
2. 看到方阵可逆性、行列式或齐次非零解，能用**体积是否塌缩（IMT）**一秒连通 6 条等价命题，拆分抽象行列式不漏阶数 $n$；
3. 遇到初等变换与 $AP=B$，能严格按**左行右列**写出等式；$A$ 不可逆时用 $(A\mid B)$ 行最简形按列求通解，并补上 $|P|\neq 0$；
4. 遇到非齐次方程组“存在两个不同解 / 无解 / 同解”，能先用 $|A|=0$ 找塌缩点、再用 $\mathbf{b}\in\operatorname{Col}A$ 筛参，并以“特解 + $\operatorname{Nul}A$”准确写出解的平移结构。

---

[« 返回总览](README.md)　　[下一篇：特征轴与换基对角化 »](02-eigenvalues-diagonalization.md)
