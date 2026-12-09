[« 上一篇：特征轴与换基对角化](02-eigenvalues-diagonalization.md)　　[返回总览](README.md)　　[下一篇：二次曲面与惯性定理 »](04-quadratic-forms-inertia.md)

# 03 · Lay Ch.6 + 7.1：正交性、刚体变换与实对称矩阵谱定理

> 一般矩阵可能包含旋转、错切，特征值可能是复数，特征轴可能是斜的甚至凑不够 $n$ 根；但**实对称矩阵（$A^{\mathrm{T}}=A$）在几何上极其纯净：它就是“选好一组互相垂直的轴，只沿这组轴做纯拉伸或压缩”**。本章把 David C. Lay Ch.6（正交性、正交补、正交投影与最小二乘）与 Ch.7.1、7.3（谱定理与瑞利商）打通，直接对接数二正交对角化与正规方程大题。

### 几何直觉与数二考法对照表

| 核心概念（Lay 章节） | 3Blue1Brown 几何画面 | 代数等价刻画 | 数二高频落点与坑点 |
| :--- | :--- | :--- | :--- |
| **内积与正交补**（6.1） | 齐次方程 $A\mathbf{x}=\mathbf{0}$ 的解空间是所有行向量的垂直补空间 | $\operatorname{Row}A \perp \operatorname{Nul}A$；$\operatorname{Col}A \perp \operatorname{Nul}A^{\mathrm{T}}$ | 判定解空间包含关系（`2024-22`）；在二重根特征平面内找垂直方向 |
| **正交矩阵 $Q$**（6.2） | 刚体旋转或镜像翻转，保持一切长度与夹角不变 | $Q^{\mathrm{T}}Q=E \iff Q^{-1}=Q^{\mathrm{T}}$，$|Q|=\pm 1$ | 相似 $Q^{-1}AQ$ 与合同 $Q^{\mathrm{T}}AQ$ 合二为一；置换矩阵也是正交阵（`2026-8`） |
| **实对称谱定理**（7.1） | 沿 $n$ 根互相垂直的主轴做纯伸缩，无旋转、无错切 | 特征值全实；异根必正交；必存在正交阵 $Q$ 使 $Q^{\mathrm{T}}AQ=\Lambda$ | 已知 $r(A)<n$ 与部分特征向量，用“异根必正交”锁死 $\lambda=0$ 的特征轴（`2011-23`） |
| **二重根正交化**（6.4/7.1） | 3 阶阵二重根的特征空间是一张过原点的二维平面 | 平面方程 $a x_1+b x_2+c x_3=0$ 内任取两根垂直向量再单位化 | 优先平面内直接配垂直，避开施密特分数运算；**绝不能把不同特征值的向量拿来正交化** |
| **最小二乘正规方程**（6.5） | $A\mathbf{x}=\mathbf{b}$ 无解时，把 $\mathbf{b}$ 垂直投影到列空间 $\operatorname{Col}A$ | 残差 $\mathbf{b}-A\hat{\mathbf{x}}\perp \operatorname{Col}A \iff A^{\mathrm{T}}A\hat{\mathbf{x}}=A^{\mathrm{T}}\mathbf{b}$ | $A^{\mathrm{T}}A\mathbf{x}=A^{\mathrm{T}}\mathbf{b}$ 必有解；通解含 $\operatorname{Nul}(A^{\mathrm{T}}A)=\operatorname{Nul}A$（`2016-22`） |
| **瑞利商最值**（7.3） | 二次型在单位球面 $\|\mathbf{x}\|=1$ 上的取值范围 | $Q$ 保长度，$\dfrac{\mathbf{x}^{\mathrm{T}}A\mathbf{x}}{\mathbf{x}^{\mathrm{T}}\mathbf{x}}=\dfrac{\sum\lambda_i y_i^2}{\sum y_i^2}\in[\lambda_{\min},\lambda_{\max}]$ | 证明分式二次型最值并指出取等方向（`2022-22` 第 (II) 问） |

---

## 一、正交性、正交补与刚体变换 $Q$

### 1. 内积与正交补：$\operatorname{Row}A \perp \operatorname{Nul}A$ 的几何画面

向量 $\mathbf{u}, \mathbf{v} \in \mathbb{R}^n$ 满足 $\mathbf{u}^{\mathrm{T}}\mathbf{v} = 0$ 即二者垂直。把矩阵乘法 $A\mathbf{x}=\mathbf{0}$ 按行拆开，就是 $\mathbf{r}_i^{\mathrm{T}}\mathbf{x}=0\ (i=1,\dots,m)$（$\mathbf{r}_i^{\mathrm{T}}$ 为 $A$ 的第 $i$ 行）。这意味着：**齐次方程组 $A\mathbf{x}=\mathbf{0}$ 的每个解都垂直于 $A$ 的每一行（从而垂直于整个行空间 $\operatorname{Row}A$）**。在 $\mathbb{R}^n$ 中：
$$\operatorname{Nul}A = (\operatorname{Row}A)^{\perp}, \qquad \dim(\operatorname{Row}A) + \dim(\operatorname{Nul}A) = r(A) + (n - r(A)) = n.$$
同理，把 $A$ 换成 $A^{\mathrm{T}}$ 即得 $\operatorname{Nul}A^{\mathrm{T}} = (\operatorname{Col}A)^{\perp}$。这一画面在数二中有两个高频直接推论：
- **解空间包含 $\iff$ 行空间反向包含**：$A\mathbf{x}=\mathbf{0}$ 的解全是 $B^{\mathrm{T}}\mathbf{x}=\mathbf{0}$ 的解 $\iff \operatorname{Nul}A \subseteq \operatorname{Nul}B^{\mathrm{T}} \iff \operatorname{Row}B^{\mathrm{T}} \subseteq \operatorname{Row}A$，即 $B$ 的列向量可由 $A$ 的行向量线性表出（`2024-22`）。
- **特征平面直观可见**：对 3 阶阵的二重特征值 $\lambda_0$，$\lambda_0 E - A$ 秩为 $1$，其唯一独立行向量 $\mathbf{n}^{\mathrm{T}}$ 就是特征平面的**法向量**，特征空间就是过原点、以 $\mathbf{n}$ 为法向量的整张二维平面 $\mathbf{n}^{\mathrm{T}}\mathbf{x}=0$。

### 2. 正交矩阵 $Q$：刚体旋转与镜像

设 $Q = (\mathbf{q}_1,\dots,\mathbf{q}_n)$ 的列向量两两垂直且长度为 $1$（$\mathbf{q}_i^{\mathrm{T}}\mathbf{q}_j = \delta_{ij}$），则 $Q^{\mathrm{T}}Q = E \iff Q^{-1} = Q^{\mathrm{T}} \iff Q Q^{\mathrm{T}} = E$：
- **几何本质（保长保角）**：$\|Q\mathbf{x}\|^2 = \mathbf{x}^{\mathrm{T}}Q^{\mathrm{T}}Q\mathbf{x} = \|\mathbf{x}\|^2$，$(Q\mathbf{x})^{\mathrm{T}}(Q\mathbf{y}) = \mathbf{x}^{\mathrm{T}}\mathbf{y}$。空间只做了一次**刚体旋转（$|Q|=+1$）或镜像翻转（$|Q|=-1$）**，无拉伸与歪斜。
- **代数红利**：因 $Q^{-1}=Q^{\mathrm{T}}$，对正交矩阵 $Q$ 而言，**相似变换 $Q^{-1}AQ$ 与合同变换 $Q^{\mathrm{T}}AQ$ 合二为一**——这正是下一篇用正交变换既保特征值又能化简二次型的根本原因。
- **典型特例**：置换矩阵（交换单位阵的若干行）各列为标准基重排，天然满足 $Q^{\mathrm{T}}Q=E$，是特殊的正交矩阵。

### 3. 最小二乘正规方程 $A^{\mathrm{T}}A\mathbf{x} = A^{\mathrm{T}}\mathbf{b}$（Lay 6.5）

当非齐次方程 $A\mathbf{x}=\mathbf{b}$ **无解**时，几何上是目标向量 $\mathbf{b}$ 掉在了列空间 $\operatorname{Col}A$ 之外。此时最佳逼近 $\hat{\mathbf{x}}$ 使 $A\hat{\mathbf{x}}$ 成为 $\mathbf{b}$ 在 $\operatorname{Col}A$ 上的**正交投影**（残差 $\|\mathbf{b}-A\hat{\mathbf{x}}\|$ 最小）：
$$\mathbf{b} - A\hat{\mathbf{x}} \perp \operatorname{Col}A \iff A^{\mathrm{T}}(\mathbf{b} - A\hat{\mathbf{x}}) = \mathbf{0} \iff A^{\mathrm{T}}A\hat{\mathbf{x}} = A^{\mathrm{T}}\mathbf{b}.$$
两条落地性质：① **正规方程必有解**（正交投影总存在）；② **解的唯一性由 $\operatorname{Nul}A$ 决定**——因 $A^{\mathrm{T}}A\mathbf{x}=\mathbf{0} \iff \|A\mathbf{x}\|^2=0 \iff A\mathbf{x}=\mathbf{0}$，故 $\operatorname{Nul}(A^{\mathrm{T}}A)=\operatorname{Nul}A$，若 $A$ 列不满秩，通解为“一个特解 $+$ $A\mathbf{x}=\mathbf{0}$ 的基础解系”（见回练 `2016-22`）。

---

## 二、实对称矩阵谱定理、二重根正交化与瑞利商

### 1. 实对称矩阵（$A^{\mathrm{T}}=A$）的三条铁律（Lay 7.1）

1. **特征值全为实数**：没有旋转分量，不会出现复特征值；
2. **不同特征值的特征向量必正交**：若 $A\boldsymbol{\xi}_1=\lambda_1\boldsymbol{\xi}_1,\ A\boldsymbol{\xi}_2=\lambda_2\boldsymbol{\xi}_2$ 且 $\lambda_1\neq\lambda_2$，则
   $$\lambda_1\boldsymbol{\xi}_1^{\mathrm{T}}\boldsymbol{\xi}_2 = (A\boldsymbol{\xi}_1)^{\mathrm{T}}\boldsymbol{\xi}_2 = \boldsymbol{\xi}_1^{\mathrm{T}}A^{\mathrm{T}}\boldsymbol{\xi}_2 = \boldsymbol{\xi}_1^{\mathrm{T}}A\boldsymbol{\xi}_2 = \lambda_2\boldsymbol{\xi}_1^{\mathrm{T}}\boldsymbol{\xi}_2 \implies (\lambda_1-\lambda_2)\boldsymbol{\xi}_1^{\mathrm{T}}\boldsymbol{\xi}_2=0 \implies \boldsymbol{\xi}_1^{\mathrm{T}}\boldsymbol{\xi}_2=0.$$
3. **必可正交对角化**：一定存在正交矩阵 $Q$ 使 $Q^{\mathrm{T}}AQ=\Lambda$。实对称矩阵不含错切，任何 $k$ 重特征值 $\lambda_0$ 都自动满足 $n - r(\lambda_0 E - A) = k$；且有**谱分解**：
   $$A = Q\Lambda Q^{\mathrm{T}} = \lambda_1 \mathbf{q}_1\mathbf{q}_1^{\mathrm{T}} + \lambda_2 \mathbf{q}_2\mathbf{q}_2^{\mathrm{T}} + \dots + \lambda_n \mathbf{q}_n\mathbf{q}_n^{\mathrm{T}}$$
   （每一项 $\lambda_i \mathbf{q}_i\mathbf{q}_i^{\mathrm{T}}$ 即“先投影到第 $i$ 根单位主轴，再伸缩 $\lambda_i$ 倍”）。

### 2. 二重根正交化：特征平面直选垂直 vs 施密特对照

当 3 阶实对称阵出现二重根 $\lambda_1=\lambda_2$ 时，特征空间是过原点的二维平面 $a x_1+b x_2+c x_3=0$（以 $x_1+x_2+2x_3=0$ 为例）：

| 做法 | 具体步骤（以 $x_1+x_2+2x_3=0$ 为例） | 适用场景与效率 |
| :--- | :--- | :--- |
| **平面直选垂直（首选）** | ① 挑最简非零解 $\boldsymbol{\beta}_1=(1,-1,0)^{\mathrm{T}}$；<br>② 联立平面方程与 $\boldsymbol{\beta}_1^{\mathrm{T}}\mathbf{x}=0$（即 $x_1-x_2=0$），得 $\boldsymbol{\beta}_2=(1,1,-1)^{\mathrm{T}}$；<br>③ 各自除以模长 $\sqrt{2},\ \sqrt{3}$ 单位化。 | **3 阶阵二重根绝对首选**：全程整数口算，零分数、零减法错位。 |
| **施密特正交化（保底）** | ① 任写基础解系 $\boldsymbol{\alpha}_1=(-1,1,0)^{\mathrm{T}},\ \boldsymbol{\alpha}_2=(-2,0,1)^{\mathrm{T}}$；<br>② 令 $\boldsymbol{\beta}_1=\boldsymbol{\alpha}_1$，$\boldsymbol{\beta}_2=\boldsymbol{\alpha}_2-\dfrac{\boldsymbol{\alpha}_2^{\mathrm{T}}\boldsymbol{\beta}_1}{\boldsymbol{\beta}_1^{\mathrm{T}}\boldsymbol{\beta}_1}\boldsymbol{\beta}_1=(-1,-1,1)^{\mathrm{T}}$；<br>③ 各自单位化。 | 适用于 4 阶以上或三重根的一般情形；考场用于复核或兜底。 |

> **避坑铁律**：只需对**同一重特征值**的特征向量正交化；不同特征值的特征向量已天然正交，算完顺手检验内积 $=0$ 即可同时验算两步计算。

### 3. 瑞利商与单位球面最值（Lay 7.3）

对实对称矩阵 $A$，令正交变换 $\mathbf{x}=Q\mathbf{y}$ 将 $A$ 化为 $\Lambda=\operatorname{diag}(\lambda_1,\dots,\lambda_n)$（设 $\lambda_{\min} \le \lambda_i \le \lambda_{\max}$）。因 $Q$ 保长度（$\mathbf{x}^{\mathrm{T}}\mathbf{x} = \mathbf{y}^{\mathrm{T}}\mathbf{y}$），故对任意 $\mathbf{x}\neq\mathbf{0}$：
$$R(\mathbf{x}) = \frac{\mathbf{x}^{\mathrm{T}}A\mathbf{x}}{\mathbf{x}^{\mathrm{T}}\mathbf{x}} = \frac{\lambda_1 y_1^2 + \lambda_2 y_2^2 + \dots + \lambda_n y_n^2}{y_1^2 + y_2^2 + \dots + y_n^2} \in [\lambda_{\min},\ \lambda_{\max}].$$
几何上，这就是二次型 $f(\mathbf{x})=\mathbf{x}^{\mathrm{T}}A\mathbf{x}$ 在单位球面 $\|\mathbf{x}\|=1$ 上的取值范围：**最小值 $\lambda_{\min}$ 与最大值 $\lambda_{\max}$ 分别在对应特征轴上取到**。

### 核心判断链

1. **直接求正交矩阵 $Q$**：先观察是否分块对角或秩 1（口算特征值并用 $\operatorname{tr}(A)=\sum\lambda_i$ 验算）$\to$ 逐个求特征向量（二重根在特征平面内直选垂直）$\to$ 顺手检验异根内积为 $0$ $\to$ 单位化拼出 $Q$。
2. **已知 $A$ 的秩或部分特征向量反求 $A$**：由 $A\mathbf{v}=\lambda\mathbf{v}$ 读出已知特征值与特征轴 $\to$ 由 $r(A)<n$ 补足 $\lambda=0$ $\to$ 用**“实对称阵异根必正交”**锁死未知特征轴 $\to$ 单位化后用谱分解 $A=\sum \lambda_i\mathbf{q}_i\mathbf{q}_i^{\mathrm{T}}$ 算出 $A$。
3. **已知正交阵 $Q$ 的某一列 $\mathbf{q}_1$ 反求参数与 $Q$**：直接代 $A\mathbf{q}_1=\lambda_1\mathbf{q}_1$（绝不先展开 $|\lambda E-A|=0$！）秒出 $\lambda_1$ 与未知参数 $\to$ 用 $\operatorname{tr}(A)$ 与 $|A|$ 定其余特征值并求正交特征向量。

---

## 三、核心真题完整推演

### 例 1：2022 年第 22 题（解答题，12 分）

> **目标**：分块口算特征值 + 二重根平面直选垂直向量 + 瑞利商最值证明。

<img src="../chapters/bank/2022/q22.png?v=2575c4ee18e4" alt="2022 第 22 题" width="794" style="display: block; width: 49.66em; max-width: 100%; height: auto; margin: 14px 0;">

#### 第一步怎么落笔
- **触发条件**：含交叉项 $2x_1x_3$ 的二次型正交化 + 证明 $\min_{\mathbf{x}\neq\mathbf{0}} \frac{f(\mathbf{x})}{\mathbf{x}^{\mathrm{T}}\mathbf{x}} = 2$。
- **第一笔**：写出实对称矩阵 $A = \begin{pmatrix}3&0&1\\0&4&0\\1&0&3\end{pmatrix}$。一眼看出 $y$ 轴（第 2 行第 2 列）与 $xz$ 平面完全解耦。

#### 完整推演
1. **第 (I) 问：求特征值与正交矩阵 $Q$**
   - **特征值**：$y$ 轴独立贡献特征值 $\lambda_1 = 4$；$xz$ 平面子块 $\begin{pmatrix}3&1\\1&3\end{pmatrix}$ 迹为 $6$、行列式为 $8$，特征值为 $4, 2$。故 $A$ 的特征值为 $\lambda_1=\lambda_2=4,\ \lambda_3=2$（验算：$\operatorname{tr}(A)=3+4+3=10=4+4+2$）。
   - **二重根 $\lambda_1=\lambda_2=4$**：
     $$4E - A = \begin{pmatrix}1&0&-1\\0&0&0\\-1&0&1\end{pmatrix} \to \begin{pmatrix}1&0&-1\\0&0&0\\0&0&0\end{pmatrix},$$
     特征平面为 $x_1 - x_3 = 0$。直接在平面内取两根互相垂直的向量：$\boldsymbol{\beta}_1=(0,1,0)^{\mathrm{T}}$、$\boldsymbol{\beta}_2=(1,0,1)^{\mathrm{T}}$（验证 $\boldsymbol{\beta}_1^{\mathrm{T}}\boldsymbol{\beta}_2=0$）。
   - **单根 $\lambda_3=2$**：特征向量必垂直于上述平面（即沿法向量方向），直接得 $\boldsymbol{\beta}_3=(1,0,-1)^{\mathrm{T}}$（代回验算 $A\boldsymbol{\beta}_3=(2,0,-2)^{\mathrm{T}}=2\boldsymbol{\beta}_3$）。
   - **单位化拼出 $Q$**：
     $$Q = \begin{pmatrix}0 & \frac{1}{\sqrt{2}} & \frac{1}{\sqrt{2}} \\ 1 & 0 & 0 \\ 0 & \frac{1}{\sqrt{2}} & -\frac{1}{\sqrt{2}}\end{pmatrix},$$
     在正交变换 $\mathbf{x}=Q\mathbf{y}$ 下，二次型化为标准形 $f = 4y_1^2 + 4y_2^2 + 2y_3^2$。
2. **第 (II) 问：证明 $\min_{\mathbf{x}\neq\mathbf{0}} \frac{f(\mathbf{x})}{\mathbf{x}^{\mathrm{T}}\mathbf{x}} = 2$**
   - 令 $\mathbf{x}=Q\mathbf{y}$。因 $Q$ 为正交矩阵，$\mathbf{x}\neq\mathbf{0} \iff \mathbf{y}\neq\mathbf{0}$ 且 $\mathbf{x}^{\mathrm{T}}\mathbf{x} = \mathbf{y}^{\mathrm{T}}Q^{\mathrm{T}}Q\mathbf{y} = \mathbf{y}^{\mathrm{T}}\mathbf{y} = y_1^2+y_2^2+y_3^2$。
   - 因此对任意 $\mathbf{x}\neq\mathbf{0}$：
     $$\frac{f(\mathbf{x})}{\mathbf{x}^{\mathrm{T}}\mathbf{x}} = \frac{4y_1^2 + 4y_2^2 + 2y_3^2}{y_1^2 + y_2^2 + y_3^2} \ge \frac{2(y_1^2 + y_2^2 + y_3^2)}{y_1^2 + y_2^2 + y_3^2} = 2.$$
   - **必须写明取等条件**：当 $\mathbf{y}=(0,0,1)^{\mathrm{T}}$，即 $\mathbf{x}=Q\mathbf{y}=\frac{1}{\sqrt{2}}(1,0,-1)^{\mathrm{T}}$（沿 $\lambda=2$ 的特征轴）时，等号成立。故 $\min_{\mathbf{x}\neq\mathbf{0}} \frac{f(\mathbf{x})}{\mathbf{x}^{\mathrm{T}}\mathbf{x}} = 2$。

#### 条件变式检验
- **变式**：如果第 (II) 问只证明了 $\frac{f(\mathbf{x})}{\mathbf{x}^{\mathrm{T}}\mathbf{x}} \ge 2$，没写“当 $\mathbf{y}=(0,0,1)^{\mathrm{T}}$ 时取等”，会扣分吗？
  **会扣分！** 证明“最小值等于 $2$”包含两层含义：① 下界是 $2$（$\ge 2$）；② 下界**可达**（给出一个具体的 $\mathbf{x}_0\neq\mathbf{0}$ 使比值等于 $2$）。

---

### 例 2：2024 年第 22 题（解答题，12 分）

> **目标**：用正交补视角解“包含解但不同解”定参数 + 秩 1 实对称阵 $BA$ 的几何正交对角化。

<img src="../chapters/bank/2024/q22.png?v=e78cbbc08af3" alt="2024 第 22 题" width="794" style="display: block; width: 49.66em; max-width: 100%; height: auto; margin: 14px 0;">

#### 第一步怎么落笔
- **触发条件**：$A\mathbf{x}=\mathbf{0}$ 的解是 $B^{\mathrm{T}}\mathbf{x}=\mathbf{0}$ 的解，但两方程组不同解；随后对 $f=\mathbf{x}^{\mathrm{T}}BA\mathbf{x}$ 做正交变换。
- **第一笔**：盯住维数关系——$A=\begin{pmatrix}0&1&a\\1&0&1\end{pmatrix}$ 显然有 $r(A)=2$，故 $\dim(\operatorname{Nul}A) = 3-2 = 1$。要使 $\operatorname{Nul}A \subsetneq \operatorname{Nul}B^{\mathrm{T}}$，必有 $\dim(\operatorname{Nul}B^{\mathrm{T}}) \ge 2 \iff r(B^{\mathrm{T}}) \le 1$！

#### 完整推演
1. **第 (1) 问：求 $a, b$**
   - $B = \begin{pmatrix}1&1\\1&1\\b&2\end{pmatrix}$ 非零且 $r(B)=r(B^{\mathrm{T}})\le 1 \implies r(B)=1 \implies$ 两列成比例 $\implies b = 2$。
   - 此时 $B^{\mathrm{T}} = \begin{pmatrix}1&1&2\\1&1&2\end{pmatrix}$，其零空间就是平面 $x_1+x_2+2x_3=0$。
   - 解 $A\mathbf{x}=\mathbf{0}$：由 $x_2+ax_3=0,\ x_1+x_3=0$ 得基础解系 $\boldsymbol{\eta} = (-1, -a, 1)^{\mathrm{T}}$。
   - 因 $\boldsymbol{\eta} \in \operatorname{Nul}B^{\mathrm{T}}$，代入 $x_1+x_2+2x_3=0$ 得 $(-1) + (-a) + 2 = 0 \implies a = 1$。
2. **第 (2) 问：正交变换化标准形**
   - 代入 $a=1,\ b=2$，直接写出秩 1 矩阵：
     $$BA = \begin{pmatrix}1&1\\1&1\\2&2\end{pmatrix}\begin{pmatrix}0&1&1\\1&0&1\end{pmatrix} = \begin{pmatrix}1&1&2\\1&1&2\\2&2&4\end{pmatrix} = \begin{pmatrix}1\\1\\2\end{pmatrix}\begin{pmatrix}1&1&2\end{pmatrix}.$$
   - **几何秒杀特征值与特征轴**：$BA$ 是秩 1 实对称阵，它把三维空间压到 $\boldsymbol{\alpha}_1=(1,1,2)^{\mathrm{T}}$ 这条直线上，拉伸倍数为 $\lambda_1 = \operatorname{tr}(BA) = 1+1+4 = 6$；与 $\boldsymbol{\alpha}_1$ 垂直的整张平面 $x_1+x_2+2x_3=0$ 全被压到原点（二重特征值 $\lambda_2=\lambda_3=0$）。
   - **在特征平面内直选两根垂直向量**：对 $x_1+x_2+2x_3=0$，取 $\boldsymbol{\beta}_2=(1,-1,0)^{\mathrm{T}}$，再联立 $x_1-x_2=0$ 得 $\boldsymbol{\beta}_3=(1,1,-1)^{\mathrm{T}}$。
   - **单位化拼出 $Q$**：
     $$Q = \begin{pmatrix}\frac{1}{\sqrt{6}} & \frac{1}{\sqrt{2}} & \frac{1}{\sqrt{3}} \\ \frac{1}{\sqrt{6}} & -\frac{1}{\sqrt{2}} & \frac{1}{\sqrt{3}} \\ \frac{2}{\sqrt{6}} & 0 & -\frac{1}{\sqrt{3}}\end{pmatrix},$$
     在正交变换 $\mathbf{x}=Q\mathbf{y}$ 下，$f(x_1,x_2,x_3) = 6y_1^2$。

#### 条件变式检验
- **变式**：如果第 (2) 问算出的 $BA$ 不是对称矩阵，还能直接把 $BA$ 当作二次型 $f=\mathbf{x}^{\mathrm{T}}BA\mathbf{x}$ 的矩阵去求正交阵 $Q$ 吗？
  **不能！** 二次型对应的矩阵必须是**实对称矩阵** $\frac{1}{2}(BA + (BA)^{\mathrm{T}})$。本题恰好算得 $BA$ 自身对称（这也是检验第 (1) 问 $a, b$ 算对的绝佳信号！）。

---

### 例 3：2011 年第 23 题（解答题，11 分）

> **目标**：由 $r(A)=2$ 与作用效果读出特征值，用“实对称阵异根必正交”锁死 $\lambda=0$ 的特征轴，再用 $A=Q\Lambda Q^{\mathrm{T}}$ 反求 $A$。

<img src="../chapters/bank/2011/q23.png?v=67e820b8e5ce" alt="2011 第 23 题" width="794" style="display: block; width: 49.66em; max-width: 100%; height: auto; margin: 14px 0;">

#### 第一步怎么落笔
- **触发条件**：3 阶实对称阵 $A$ 满足 $r(A)=2$，且给出 $A\begin{pmatrix}1&1\\0&0\\-1&1\end{pmatrix} = \begin{pmatrix}-1&1\\0&0\\1&1\end{pmatrix}$。
- **第一笔**：**按列拆开**矩阵等式！立刻看见两根现成的特征轴。

#### 完整推演
1. **第 (I) 问：求特征值与特征向量**
   - 按列拆开条件：
     - 第 1 列：$A(1,0,-1)^{\mathrm{T}} = (-1,0,1)^{\mathrm{T}} = (-1)(1,0,-1)^{\mathrm{T}} \implies \lambda_1 = -1$，特征向量 $\boldsymbol{\xi}_1 = (1,0,-1)^{\mathrm{T}}$；
     - 第 2 列：$A(1,0,1)^{\mathrm{T}} = (1,0,1)^{\mathrm{T}} = 1\cdot(1,0,1)^{\mathrm{T}} \implies \lambda_2 = 1$，特征向量 $\boldsymbol{\xi}_2 = (1,0,1)^{\mathrm{T}}$。
     （顺手验算：$\boldsymbol{\xi}_1^{\mathrm{T}}\boldsymbol{\xi}_2 = 1+0-1=0$，符合实对称阵异根正交！）
   - **补齐第 3 个特征值与特征轴**：因 $A$ 为 3 阶阵且 $r(A)=2 < 3$，故 $|A|=0$，必有特征值 $\lambda_3 = 0$。
   - 因 $A$ 为实对称矩阵，$\lambda_3=0$ 的特征向量 $\boldsymbol{\xi}_3=(x_1,x_2,x_3)^{\mathrm{T}}$ 必与 $\boldsymbol{\xi}_1, \boldsymbol{\xi}_2$ 同时正交：
     $$\begin{cases}x_1 - x_3 = 0,\\ x_1 + x_3 = 0,\end{cases} \implies x_1 = x_3 = 0,\ x_2 \text{ 任意}.$$
     取 $\boldsymbol{\xi}_3 = (0,1,0)^{\mathrm{T}}$。
   - 综上，$A$ 的特征值为 $\lambda_1=-1,\ \lambda_2=1,\ \lambda_3=0$；对应的全部特征向量分别为 $k_1(1,0,-1)^{\mathrm{T}},\ k_2(1,0,1)^{\mathrm{T}},\ k_3(0,1,0)^{\mathrm{T}}$（其中 $k_1,k_2,k_3$ 为非零常数）。
2. **第 (II) 问：用谱分解反求矩阵 $A$**
   - 将 $\boldsymbol{\xi}_1,\boldsymbol{\xi}_2,\boldsymbol{\xi}_3$ 单位化得 $\mathbf{q}_1=\frac{1}{\sqrt{2}}(1,0,-1)^{\mathrm{T}},\ \mathbf{q}_2=\frac{1}{\sqrt{2}}(1,0,1)^{\mathrm{T}},\ \mathbf{q}_3=(0,1,0)^{\mathrm{T}}$。
   - 由 $A = Q\Lambda Q^{\mathrm{T}} = \lambda_1\mathbf{q}_1\mathbf{q}_1^{\mathrm{T}} + \lambda_2\mathbf{q}_2\mathbf{q}_2^{\mathrm{T}} + 0\cdot\mathbf{q}_3\mathbf{q}_3^{\mathrm{T}}$（用谱分解展开比三矩阵连乘更快更不易错！）：
     $$A = -\frac{1}{2}\begin{pmatrix}1&0&-1\\0&0&0\\-1&0&1\end{pmatrix} + \frac{1}{2}\begin{pmatrix}1&0&1\\0&0&0\\1&0&1\end{pmatrix} = \begin{pmatrix}0&0&1\\0&0&0\\1&0&0\end{pmatrix}.$$
   - **终极验算**：$A\begin{pmatrix}1&1\\0&0\\-1&1\end{pmatrix} = \begin{pmatrix}-1&1\\0&0\\1&1\end{pmatrix}$ 且 $A^{\mathrm{T}}=A,\ r(A)=2$，全部吻合。

#### 条件变式检验
- **变式**：如果题干去掉“实对称”三个字，还能用 $\boldsymbol{\xi}_3 \perp \boldsymbol{\xi}_1, \boldsymbol{\xi}_2$ 推出 $\boldsymbol{\xi}_3=(0,1,0)^{\mathrm{T}}$ 吗？
  **绝不能！** 一般矩阵的不同特征值对应的特征向量只保证线性无关，**不保证正交**；唯有实对称矩阵（$A^{\mathrm{T}}=A$）才有“异根必正交”的刚性约束。

---

### 例 4：2010 年第 23 题（解答题，11 分）

> **目标**：已知正交矩阵 $Q$ 的第 1 列，直代定义 $A\mathbf{q}_1=\lambda_1\mathbf{q}_1$ 秒定参数 $a$ 与 $\lambda_1$，再求其余正交轴拼出 $Q$。

<img src="../chapters/bank/2010/q23.png?v=7defb53b486a" alt="2010 第 23 题" width="794" style="display: block; width: 49.66em; max-width: 100%; height: auto; margin: 14px 0;">

#### 第一步怎么落笔
- **触发条件**：$Q^{\mathrm{T}}AQ=\Lambda$ 且已知 $Q$ 的第 1 列 $\mathbf{q}_1 = \frac{1}{\sqrt{6}}(1,2,1)^{\mathrm{T}}$。
- **第一笔**：$Q^{\mathrm{T}}AQ=\Lambda \iff AQ=Q\Lambda$，说明 $\mathbf{q}_1$（去掉常数系数，即 $\boldsymbol{\alpha}_1=(1,2,1)^{\mathrm{T}}$）就是 $A$ 的一个特征向量！**直接代 $A\boldsymbol{\alpha}_1=\lambda_1\boldsymbol{\alpha}_1$，绝不先算 $|\lambda E-A|=0$**。

#### 完整推演
1. **秒求 $\lambda_1$ 与参数 $a$**
   $$A\boldsymbol{\alpha}_1 = \begin{pmatrix}0&-1&4\\-1&3&a\\4&a&0\end{pmatrix}\begin{pmatrix}1\\2\\1\end{pmatrix} = \begin{pmatrix}2\\5+a\\4+2a\end{pmatrix} = \lambda_1\begin{pmatrix}1\\2\\1\end{pmatrix}.$$
   - 由第 1 分量一眼得 $\lambda_1 = 2$；代入第 2 分量得 $5+a = 4 \implies a = -1$；用第 3 分量验算：$4 + 2(-1) = 2 = 2\times 1$，完全吻合！
2. **求其余两个特征值与特征向量**
   - 此时 $A = \begin{pmatrix}0&-1&4\\-1&3&-1\\4&-1&0\end{pmatrix}$，$\operatorname{tr}(A)=3$，$|A|=-40$。
   - 已知 $\lambda_1=2$，由 $\lambda_2+\lambda_3 = \operatorname{tr}(A)-2 = 1$ 且 $\lambda_2\lambda_3 = |A|/2 = -20$，**不展开特征多项式即可秒出 $\lambda_2 = 5,\ \lambda_3 = -4$**！（也可由 $|\lambda E-A|=(\lambda-2)(\lambda-5)(\lambda+4)=0$ 验证。）
   - 分别解特征方程：
     - $\lambda_2=5$：$(5E-A)\mathbf{x}=\mathbf{0} \implies \begin{pmatrix}5&1&-4\\1&2&1\\-4&1&5\end{pmatrix}\to\begin{pmatrix}1&0&-1\\0&1&1\\0&0&0\end{pmatrix}$，得 $\boldsymbol{\alpha}_2=(1,-1,1)^{\mathrm{T}}$；
     - $\lambda_3=-4$：$(-4E-A)\mathbf{x}=\mathbf{0} \implies \begin{pmatrix}-4&1&-4\\1&-7&1\\-4&1&-4\end{pmatrix}\to\begin{pmatrix}1&0&1\\0&1&0\\0&0&0\end{pmatrix}$，得 $\boldsymbol{\alpha}_3=(1,0,-1)^{\mathrm{T}}$。
   - 验算正交性：$\boldsymbol{\alpha}_1^{\mathrm{T}}\boldsymbol{\alpha}_2 = 1-2+1=0$，$\boldsymbol{\alpha}_1^{\mathrm{T}}\boldsymbol{\alpha}_3 = 1+0-1=0$，$\boldsymbol{\alpha}_2^{\mathrm{T}}\boldsymbol{\alpha}_3 = 1+0-1=0$。
3. **单位化拼出正交矩阵 $Q$（保持第 1 列不变）**
   $$Q = \begin{pmatrix}\frac{1}{\sqrt{6}} & \frac{1}{\sqrt{3}} & \frac{1}{\sqrt{2}} \\ \frac{2}{\sqrt{6}} & -\frac{1}{\sqrt{3}} & 0 \\ \frac{1}{\sqrt{6}} & \frac{1}{\sqrt{3}} & -\frac{1}{\sqrt{2}}\end{pmatrix},$$
   此时 $Q^{\mathrm{T}}AQ = \operatorname{diag}(2, 5, -4)$。（注：第 2、3 列各自可乘 $\pm 1$，亦可互换两列顺序。）

#### 条件变式检验
- **变式**：算出 $\lambda_1=2$ 与 $a=-1$ 后，为什么本题可以用 $\operatorname{tr}(A)$ 和 $|A|$ 直接口算 $\lambda_2, \lambda_3$？
  因为 3 阶阵已知一个特征值 $\lambda_1$ 后，剩下两个特征值的和与积由 $\lambda_2+\lambda_3=\operatorname{tr}(A)-\lambda_1$ 与 $\lambda_2\lambda_3=|A|/\lambda_1$（当 $\lambda_1\neq 0$）唯一确定，直接化为二次方程 $t^2 - (\lambda_2+\lambda_3)t + \lambda_2\lambda_3 = 0$，比硬展 3 阶含 $\lambda$ 行列式快得多且更少符号错误。

---

## 四、折叠回练与过关标准

### 回练 1：2026 年第 8 题（选择题，5 分 · 置换矩阵的正交性）

<img src="../chapters/bank/2026/q08.png?v=bb85d4eb4543" alt="2026 第 8 题" width="794" style="display: block; width: 49.66em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>点击核对思路与答案</summary>

- **几何本质**：置换矩阵 $A$ 是单位矩阵经过若干次互换两行得到的初等矩阵之积，几何上是坐标轴的刚体重排（镜像复合），因此 $A$ 是**正交矩阵**，满足 $A^{-1} = A^{\mathrm{T}}$ 且 $|A| = (-1)^k = \pm 1$（$k$ 为行互换次数）。
- **直选（B）**：$A$ 的每行每列恰有一个 $1$、其余全为 $0$，其转置 $A^{\mathrm{T}}$ 仍具有该结构，故 $A^{-1}=A^{\mathrm{T}}$ 必为置换矩阵。
- **排除（A）（C）（D）**：由 $A^* = |A|A^{-1} = (-1)^k A^{-1}$：
  - 取 $A = \begin{pmatrix}0&1\\1&0\end{pmatrix}$（$k=1,\ |A|=-1$），得 $A^* = -A^{-1} = \begin{pmatrix}0&-1\\-1&0\end{pmatrix}$，非置换矩阵，排除（A）（C）；
  - 取 $A = E$（$k=0,\ |A|=1$），得 $A^* = A^{-1}$，排除（D）。
- **答案**：**（B）**。

</details>

---

### 回练 2：2016 年第 22 题（解答题，11 分 · 最小二乘正规方程 $A^{\mathrm{T}}A\mathbf{x}=A^{\mathrm{T}}\boldsymbol{\beta}$）

<img src="../chapters/bank/2016/q22.png?v=a728061e346f" alt="2016 第 22 题" width="794" style="display: block; width: 49.66em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>点击核对思路与答案</summary>

1. **第 (1) 问：由 $A\mathbf{x}=\boldsymbol{\beta}$ 无解求 $a$**
   - 方程组无解 $\implies |A| = 0$。计算行列式：
     $$|A| = \begin{vmatrix}1&1&1-a\\1&0&a\\a+1&1&a+1\end{vmatrix} = a(a - 2) = 0 \implies a = 0 \text{ 或 } a = 2.$$
   - **逐一代入检验增广矩阵秩**：
     - 当 $a = 2$ 时，$A=\begin{pmatrix}1&1&-1\\1&0&2\\3&1&3\end{pmatrix},\ \boldsymbol{\beta}=\begin{pmatrix}0\\1\\2\end{pmatrix}$，第 3 行 $=$ 第 1 行 $+ 2\times$ 第 2 行，且 $0+2\times 1=2$，故 $r(A)=r(A\mid\boldsymbol{\beta})=2$，方程组有无穷多解，舍去；
     - 当 $a = 0$ 时，$A=\begin{pmatrix}1&1&1\\1&0&0\\1&1&1\end{pmatrix},\ \boldsymbol{\beta}=\begin{pmatrix}0\\1\\-2\end{pmatrix}$，第 1、3 行相同但右侧 $0\neq -2$，故 $r(A)=2 < r(A\mid\boldsymbol{\beta})=3$，无解。因此 **$a = 0$**。

2. **第 (2) 问：求正规方程 $A^{\mathrm{T}}A\mathbf{x} = A^{\mathrm{T}}\boldsymbol{\beta}$ 的通解**
   - 代入 $a=0$，算出正规方程：
     $$A^{\mathrm{T}}A = \begin{pmatrix}3&2&2\\2&2&2\\2&2&2\end{pmatrix}, \qquad A^{\mathrm{T}}\boldsymbol{\beta} = \begin{pmatrix}-1\\-2\\-2\end{pmatrix}.$$
   - 对增广矩阵做初等行变换：
     $$\begin{pmatrix}3&2&2&-1\\2&2&2&-2\\2&2&2&-2\end{pmatrix} \to \begin{pmatrix}1&0&0&1\\0&1&1&-2\\0&0&0&0\end{pmatrix}.$$
   - 得同解方程组 $x_1 = 1,\ x_2 = -2 - x_3$，故通解为：
     $$\mathbf{x} = \begin{pmatrix}1\\-2\\0\end{pmatrix} + k\begin{pmatrix}0\\-1\\1\end{pmatrix} \quad (k \in \mathbb{R}).$$
   - **几何核对（Lay 6.5）**：取特解 $\mathbf{x}_0=(1,-2,0)^{\mathrm{T}}$，其像 $A\mathbf{x}_0=(-1,1,-1)^{\mathrm{T}}$ 正是 $\boldsymbol{\beta}=(0,1,-2)^{\mathrm{T}}$ 在 $\operatorname{Col}A$（平面 $y_1=y_3$）上的垂直投影，残差 $\boldsymbol{\beta}-A\mathbf{x}_0=(1,0,-1)^{\mathrm{T}}$ 满足 $A^{\mathrm{T}}(\boldsymbol{\beta}-A\mathbf{x}_0)=\mathbf{0}$；而齐次通解 $(0,-1,1)^{\mathrm{T}}$ 正是 $\operatorname{Nul}A$ 的基。

</details>

---

### 过关标准

合上讲义，面对正交性与实对称矩阵新题时，能独立做到以下 4 条即算过关：
1. **看见实对称阵条件（$A^{\mathrm{T}}=A$）**：第一时间激活“实特征值 + 异根必正交 + 必可正交对角化”，遇到秩亏或已知部分特征轴时，用正交性直接锁死未知特征轴并用谱分解 $A=\sum\lambda_i\mathbf{q}_i\mathbf{q}_i^{\mathrm{T}}$ 反求 $A$；
2. **遇到 3 阶阵二重根**：习惯在二维特征平面内**直接选两根垂直向量再单位化**，顺手用内积为 $0$ 与 $A\boldsymbol{\beta}=\lambda\boldsymbol{\beta}$ 双重验算；
3. **遇到分式二次型最值或含 $Q$ 的第一列**：用正交变换保长度直接导出瑞利商上下界（并写出取等方向）；已知 $Q$ 的一列时直接代 $A\mathbf{q}_1=\lambda_1\mathbf{q}_1$ 秒定参数；
4. **遇到 $A\mathbf{x}=\mathbf{b}$ 无解与 $A^{\mathrm{T}}A\mathbf{x}=A^{\mathrm{T}}\mathbf{b}$**：清晰知道正规方程是把 $\mathbf{b}$ 投影到 $\operatorname{Col}A$，必有解且齐次解空间等于 $\operatorname{Nul}A$。

---

[« 上一篇：特征轴与换基对角化](02-eigenvalues-diagonalization.md)　　[返回总览](README.md)　　[下一篇：二次曲面与惯性定理 »](04-quadratic-forms-inertia.md)
