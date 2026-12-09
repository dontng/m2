[« 上一篇：抽象表达的结构翻译](05-exam-deduction-reflexes.md)　　[返回总览](README.md)

# 06 · 数二线代中文题干 → 数学表达式全链路翻译字典（2010–2026）

> 数二线代大题卡壳，80% 不是算错，而是**第一步没把中文题干翻译成完整的数学方程与秩约束**。下面按 6 大板块穷举 2010–2026 年全部 28 道线代大题及高频选填题中的中文触发词；考场读题时，先花 30 秒逐句直译出所有隐含条件，再动手计算。

### 大题读题 3 步翻译法

1. **圈中文触发词**：不要一口气往下算，先圈出“不能表示 / 无解 / 存在两个不同解 / 仅有两个不同特征值 / 相似 / 合同 / 正交 / 缺项”等关键词。
2. **写满隐含等式**：每个中文词至少对应 1 条代数约束（行列式为 $0$、秩等式、特征值关系、迹/行列式守恒或正交性），先全部列在草稿纸顶部。
3. **选最短起手式**：参数未知时优先用“行列式 $=0$ / 迹相等 / 秩约束”把参数先锁死，再进入标准的初等行变换或特征值求解流程。

---

## 一、矩阵定义、初等变换与矩阵方程

| 真题中文原话 | 第一笔直译数学表达式 | Lay / 3b1b 几何含义 | 真题出处 |
| :--- | :--- | :--- | :--- |
| 对任意 $x_1,x_2,x_3$，均有 $A\mathbf{x}=(\dots)^{\mathrm{T}}$ | 按 $x_1,x_2,x_3$ 的系数直接读出 $A$ 各行（或取 $\mathbf{e}_1,\mathbf{e}_2,\mathbf{e}_3$ 读各列） | 线性变换完全由标准基的像决定：$A=(T(\mathbf{e}_1),T(\mathbf{e}_2),T(\mathbf{e}_3))$ | `2023-22` |
| $A$ 经初等**行**变换化为 $B$ | 存在可逆阵 $P$ 使 $PA=B$（左乘）；$(A, E)\xrightarrow{\text{行}}(B, P)$ | 变换目标空间坐标系，不改变零空间 $\operatorname{Nul}A$ | `2011-7` `2022-16` `2025-9` |
| $A$ 经初等**列**变换化为 $B$ | 存在可逆阵 $P$ 使 $AP=B$（右乘）；$\binom{A}{E}\xrightarrow{\text{列}}\binom{B}{P}$ | 变换输入空间坐标系，不改变列空间 $\operatorname{Col}A$ | `2018-23` `2011-7` `2022-16` |
| 两同型矩阵 $A$ 与 $B$ **等价** | 存在可逆阵 $P,Q$ 使 $PAQ=B \iff r(A)=r(B)$ | 线性变换的像空间维数相同 | `2016-14` `2021-10` |
| 求满足 $AB=E$ 的**所有**矩阵 $B$（$A$ 为 $m\times n$ 非方阵） | 按列拆为 $A\mathbf{b}_j=\mathbf{e}_j$，每列 $=$ 特解 $+k_j\boldsymbol{\xi}$（$A\mathbf{x}=\mathbf{0}$ 基础解系） | 右逆不唯一，每一列都可在零空间方向自由平移 | `2014-22` |
| 当 $a,b$ 为何值时存在 $C$ 使 $AC-CA=B$，求所有 $C$ | 设未知元 $C=(c_{ij})$，展开为关于 $c_{ij}$ 的非齐次线性方程组，有解 $\iff r(M)=r(M,\mathbf{b})$ | 把矩阵方程拍平成向量空间中的 $M\mathbf{c}=\mathbf{b}$ | `2013-22` |
| $A^3=O$ 且 $X-XA-AX+AXA=E$ | $A^3=O\Rightarrow$ 特征值全 $0\Rightarrow \operatorname{tr}(A)=0$；因式分解 $(E-A)X(E-A)=E$，用 $(E-A)^{-1}=E+A+A^2$ | 幂零变换连续作用 3 次压扁全空间，故 $E-A$ 必可逆 | `2015-22` |
| $B=(\boldsymbol{\alpha}_1,\boldsymbol{\alpha}_2,\boldsymbol{\alpha}_3)$ 满足 $B^2=BA$，将 $B^{100}$ 的列 $\boldsymbol{\beta}_i$ 表为 $\boldsymbol{\alpha}_i$ 线性组合 | 左乘 $B$ 递推得 $B^{100}=BA^{99}$，即 $(\boldsymbol{\beta}_1,\boldsymbol{\beta}_2,\boldsymbol{\beta}_3)=(\boldsymbol{\alpha}_1,\boldsymbol{\alpha}_2,\boldsymbol{\alpha}_3)A^{99}$，系数为 $A^{99}$ 各列 | 矩阵右乘 $=$ 对左侧矩阵的列向量做线性组合 | `2016-23` |
| 存在矩阵 $B$ 满足 $AB=C$ | $C$ 的每一列都在 $\operatorname{Col}A$ 内 $\iff r(A)=r(A,C)$ | $\operatorname{Col}C \subseteq \operatorname{Col}A$，加列不增维 | `2026-9` |
| $\boldsymbol{\alpha}_1,\boldsymbol{\alpha}_2,\boldsymbol{\alpha}_3$ 线性无关，且 $A\boldsymbol{\alpha}_i=\sum c_{ji}\boldsymbol{\alpha}_j$ | 拼成 $AP=PC$（$P$ 可逆）$\implies A\sim C \implies \lvert A\rvert=\lvert C\rvert$ | $C$ 是变换 $A$ 在新基 $\{\boldsymbol{\alpha}_i\}$ 下的矩阵表示 | `2018-14` |
| 单位阵经若干次互换两行得置换阵 $A$ | $A$ 为正交阵：$A^{\mathrm{T}}A=E$，$\lvert A\rvert=\pm 1$，$A^*=\lvert A\rvert A^{\mathrm{T}}$ | 坐标轴重排，刚体保长变换 | `2026-8` |
| $a_{ij}+A_{ij}=0$（所有元素与代数余子式互为相反数） | 写成矩阵即 $A^{\mathrm{T}}=-A^* \implies AA^{\mathrm{T}}=-AA^*=-\lvert A\rvert E$，两边取行列式得 $\lvert A\rvert^2=(-\lvert A\rvert)^3$ | 逐元素关系立刻打包成伴随矩阵等式 | `2013-14` |
| 已知 $P^{\mathrm{T}}AP^2=C$（$P$ 为初等矩阵），反求 $A$ | 初等阵的逆就是反向初等变换：$A=(P^{\mathrm{T}})^{-1}C(P^{-1})^2$，按左行右列直接还原 | 反向撤销行、列初等操作即可复原原矩阵 | `2024-8` |
| $A(A-A^*)=O$ 且 $A\neq A^*$（$4$ 阶） | $A^2=AA^*=\lvert A\rvert E$；排除满秩与零阵得 $\lvert A\rvert=0 \implies A^2=O \implies 1\le r(A)\le 2$ | 幂零阵像空间落进零空间，秩至多一半 | `2024-9` `2026-10` |

> **本板块防坑**：初等变换务必分清**左行右列**；求满足 $AB=E$ 的“所有”矩阵时，非方阵绝不能只给一个特解，必须按列加上齐次通解。

---

## 二、向量组线性表出、等价与极大无关组

| 真题中文原话 | 第一笔直译数学表达式 | Lay / 3b1b 几何含义 | 真题出处 |
| :--- | :--- | :--- | :--- |
| 向量组 (I) 可由向量组 (II) 线性表示 | 存在矩阵 $X$ 使 $A=BX \iff r(B)=r(B,A)$，且 $r(A)\le r(B)$ | (I) 张成的子空间完全落在 (II) 张成的子空间内 | `2010-7` `2021-9` |
| 向量组 $\boldsymbol{\alpha}$ **不能**由 $\boldsymbol{\beta}$ 线性表示 | $BX=A$ 无解 $\iff r(B)<r(B,A)$；若 $B$ 为方阵，**必有 $\lvert B\rvert=0$** | $\operatorname{Col}B$ 没张满 $\mathbb{R}^n$，且至少有一条 $\boldsymbol{\alpha}_i$ 戳在 $\operatorname{Col}B$ 外 | `2011-22` |
| 向量组 (I) 与向量组 (II) **等价** | 互可线性表出 $\iff r(A)=r(B)=r(A,B)$ | 两组向量张成**完全同一个**子空间 | `2019-22` `2022-10` |
| 证明 $\boldsymbol{\alpha}_1,\boldsymbol{\alpha}_2$ 是极大无关组并求 $H$ 使 $A=GH$ | 证 $\boldsymbol{\alpha}_1,\boldsymbol{\alpha}_2$ 线性无关且 $r(A)=2$；对 $(G, A)$ 行变换得 $(E_2, H)$，且 $A^k=G(HG)^{k-1}H$ | 先把 4 维列空间压缩到 2 维基 $G$，高次幂转为小矩阵 $HG$ 的幂 | `2026-22` |
| $\boldsymbol{\gamma}$ 既可由 $\boldsymbol{\alpha}_1,\boldsymbol{\alpha}_2$ 表出，也可由 $\boldsymbol{\beta}_1,\boldsymbol{\beta}_2$ 表出 | $x_1\boldsymbol{\alpha}_1+x_2\boldsymbol{\alpha}_2=y_1\boldsymbol{\beta}_1+y_2\boldsymbol{\beta}_2 \iff (\boldsymbol{\alpha}_1,\boldsymbol{\alpha}_2,-\boldsymbol{\beta}_1,-\boldsymbol{\beta}_2)\mathbf{u}=\mathbf{0}$ 的非零解 | 两个子空间的交线 $\operatorname{Span}\{\boldsymbol{\alpha}\}\cap\operatorname{Span}\{\boldsymbol{\beta}\}$ | `2023-10` |
| $\boldsymbol{\alpha}_1,\boldsymbol{\alpha}_2,\boldsymbol{\alpha}_3$ 线性相关，且任意两个均线性无关 | $r(\boldsymbol{\alpha}_1,\boldsymbol{\alpha}_2,\boldsymbol{\alpha}_3)=2$，且任意两列不成比例 | 三个向量共面（降到 2 维平面），但任意两条不共线 | `2024-16` |
| $\boldsymbol{\alpha}_1,\boldsymbol{\alpha}_2,\boldsymbol{\alpha}_3$ 线性无关且 $\boldsymbol{\alpha}_1+\boldsymbol{\alpha}_2=\boldsymbol{\alpha}_3+\boldsymbol{\alpha}_4$ | $r(A)=3 \Rightarrow \dim\operatorname{Nul}A=1$，移项直接读出 $A\mathbf{x}=\mathbf{0}$ 基础解系 $(1,1,-1,-1)^{\mathrm{T}}$ | 唯一的多余向量给出唯一一条零空间方向 | `2025-16` |
| 对任意 $k,l$，$\boldsymbol{\alpha}_1+k\boldsymbol{\alpha}_3,\boldsymbol{\alpha}_2+l\boldsymbol{\alpha}_3$ 线性无关 | 任取 $k,l$ 均不共线 $\implies \boldsymbol{\alpha}_1,\boldsymbol{\alpha}_2$ 不共线，但 $\boldsymbol{\alpha}_3$ 仍可落在 $\operatorname{Span}\{\boldsymbol{\alpha}_1,\boldsymbol{\alpha}_2\}$ 内 | 沿 $\boldsymbol{\alpha}_3$ 平移不破坏面内无关性，无法保证 3 维无关 | `2014-8` |

> **本板块防坑**：矩阵等价只需 $r(A)=r(B)$，而**向量组等价必须三秩相等** $r(A)=r(B)=r(A,B)$；“不能表示”求出 $\lvert B\rvert=0$ 后务必反代验证 $r(B)<r(B,A)$。

---

## 三、线性方程组解的个数、无解、同解与公共解

| 真题中文原话 | 第一笔直译数学表达式 | Lay / 3b1b 几何含义 | 真题出处 |
| :--- | :--- | :--- | :--- |
| $A\mathbf{x}=\mathbf{b}$ **存在两个不同的解** / **有无穷多解** | 两句完全等价！$\iff r(A)=r(A,\mathbf{b})<n$（方阵先算 $\lvert A\rvert=0$，再代入逐一验增广秩） | $\mathbf{b}\in\operatorname{Col}A$ 且零空间非零（解集是平移后的子空间，至少是条直线） | `2010-22` `2012-22` `2015-7` |
| $A\mathbf{x}=\mathbf{b}$ **无解** | $r(A)<r(A,\mathbf{b})$（方阵必有 $\lvert A\rvert=0$，且阶梯阵出现 $(0,\dots,0 \text{ 与 } c\neq 0)$） | $\mathbf{b}$ 落在列空间 $\operatorname{Col}A$ 之外，任何输入都打不到它 | `2016-22` `2022-9` |
| $A\mathbf{x}=\boldsymbol{\beta}$ 无解，求 $A^{\mathrm{T}}A\mathbf{x}=A^{\mathrm{T}}\boldsymbol{\beta}$ 通解 | 正规方程**必有解**；齐次解与 $A\mathbf{x}=\mathbf{0}$ 同解（$r(A^{\mathrm{T}}A)=r(A)$），直接算出 $A^{\mathrm{T}}A,A^{\mathrm{T}}\boldsymbol{\beta}$ 消元 | 最小二乘：求 $\boldsymbol{\beta}$ 在 $\operatorname{Col}A$ 上的正交投影 $\hat{\boldsymbol{\beta}}$，使误差 $\boldsymbol{\beta}-A\mathbf{x}\perp\operatorname{Col}A$ | `2016-22` |
| $A\mathbf{x}=\mathbf{0}$ 的解是 $B^{\mathrm{T}}\mathbf{x}=\mathbf{0}$ 的解，但两方程组**不同解** | $\operatorname{Nul}A \subsetneq \operatorname{Nul}B^{\mathrm{T}} \implies r(B^{\mathrm{T}})<r(A)$，且把 $A\mathbf{x}=\mathbf{0}$ 的基础解系代入 $B^{\mathrm{T}}\boldsymbol{\xi}=\mathbf{0}$ | $A$ 的零空间真包含于 $B^{\mathrm{T}}$ 的零空间，维数严格更小 | `2024-22` |
| 4 个方程 3 个未知数的方程组 $A\mathbf{x}=\mathbf{b}$ **有解** | $4\times 4$ 增广矩阵必不满秩 $\implies \lvert A,\mathbf{b}\rvert=0$（按最后一列展开得余子式等式） | $\mathbf{b}$ 必须落在 3 个 4 维列向量张成的 3 维超平面内 | `2023-16` |
| $A\mathbf{x}=\mathbf{0}$ 的基础解系有 $k$ 个向量（求 $A^*$ 的秩或通解） | 零空间维数 $n-r(A)=k \implies r(A)=n-k$，立刻套伴随秩阶梯与 $A^*A=\lvert A\rvert E$ | 零空间维数决定原变换的秩，进而锁死伴随变换的像空间维数 | `2011-8` `2019-7` `2020-7` |

> **本板块防坑**：看到“存在两个不同的解”千万别只当成普通有解——线性方程组只要有 2 个不同解就必有**无穷多解**（差向量给出非零齐次解）。

---

## 四、特征值、特征向量与相似对角化

| 真题中文原话 | 第一笔直译数学表达式 | Lay / 3b1b 几何含义 | 真题出处 |
| :--- | :--- | :--- | :--- |
| 3 阶阵有 3 个不同特征值，且 $\boldsymbol{\alpha}_3=\boldsymbol{\alpha}_1+2\boldsymbol{\alpha}_2$ | 列相关 $\Rightarrow \lvert A\rvert=0 \Rightarrow \lambda_1=0$，另两特征值非零且互异 $\Rightarrow$ 可对角化 $\Rightarrow r(A)=2$；且 $\boldsymbol{\xi}=(1,2,-1)^{\mathrm{T}}$ 是 $A\mathbf{x}=\mathbf{0}$ 基础解系 | 3 个不同拉伸轴保证满秩对角化，其中恰好 1 条轴被压成 $0$ | `2017-22` |
| $\boldsymbol{\alpha}$ 非零且**不是** $A$ 的特征向量，$P=(\boldsymbol{\alpha},A\boldsymbol{\alpha})$ | $A\boldsymbol{\alpha}\neq\lambda\boldsymbol{\alpha}\iff \boldsymbol{\alpha},A\boldsymbol{\alpha}$ 线性无关 $\iff \lvert P\rvert\neq 0$；再由 $A^2\boldsymbol{\alpha}=c_1\boldsymbol{\alpha}+c_2A\boldsymbol{\alpha}$ 拼 $AP=PC$ | 向量被 $A$ 旋转偏离了原方向，于是原向量与像向量张成整个平面 | `2020-23` |
| 仅有两个不同特征值，且**相似于对角阵** | 必有二重特征值 $\lambda_0$，且几何重数 $=$ 代数重数 $\iff r(\lambda_0E-A)=n-2$ | 二重特征值必须撑起完整的 2 维特征平面，不能塌缩成 1 维直线 | `2021-22` |
| $A$ 与 $B$ **相似**，求参数及 $P$ 使 $P^{-1}AP=B$ | 先用 $\operatorname{tr}(A)=\operatorname{tr}(B),\lvert A\rvert=\lvert B\rvert,\lvert\lambda E-A\rvert=\lvert\lambda E-B\rvert$ 定参数；求 $P$ 可通过同一对角阵桥接 $P=P_1P_2^{-1}$，若不可对角化则直接按 $AP=PB$ 拆列 | 同一个线性变换在两组不同基下的矩阵表示 | `2015-23` `2019-23` `2018-7` |
| 证明两矩阵 $A,B$ **相似** | 证 $A\sim\Lambda$ 且 $B\sim\Lambda$（如 $r=1$ 且迹相等非零 $\implies$ 特征值均为 $\operatorname{tr},0,\dots,0$，均可对角化） | 找一个公共对角阵 $\Lambda$ 当桥梁 | `2014-23` `2017-8` |
| $AB=BA$ 且 $A$ 有两个不相等的特征值 | 对 $A$ 的任一特征向量 $\boldsymbol{\xi}$：$A(B\boldsymbol{\xi})=\lambda(B\boldsymbol{\xi})$，1 维特征子空间 $\Rightarrow B\boldsymbol{\xi}=k\boldsymbol{\xi}$，即 $A$ 的特征向量全是 $B$ 的特征向量 | 两变换可交换时，$B$ 保持 $A$ 的每条特征轴不变，故必共轴可对角化 | `2024-10` |
| $\boldsymbol{\alpha}$ 是 $A$ 的特征向量 / $P^{-1}AP=\Lambda$ | $A\boldsymbol{\alpha}=\lambda\boldsymbol{\alpha}$（各分量成比例）；$AP=P\Lambda$（$P$ 的第 $i$ 列是第 $i$ 个对角元的特征向量） | 特征向量只被拉伸不转向，对角阵就是拉伸倍数清单 | `2012-8` `2017-7` `2017-14` `2020-8` |
| 已知 $A$ 的特征值 $\lambda_i$，求 $\lvert f(A)\rvert$ 或 $A\sim B$ 的传递性质 | $f(A)$ 的特征值为 $f(\lambda_i)$，$\lvert f(A)\rvert=\prod f(\lambda_i)$；$A\sim B \Rightarrow A^{\mathrm{T}}\sim B^{\mathrm{T}}, A^{-1}\sim B^{-1}, A^*\sim B^*$ | 变换的多项式、逆、伴随沿同一组特征轴做标量运算 | `2015-14` `2016-7` |
| 实对称分块阵有 1 个正特征值和 2 个负特征值 | 分块对角阵特征值分别来自各子块：先读单个对角元符号，再用 2 阶子块行列式与迹判号 | 各正交不变子空间互不干扰，逐块数特征值符号 | `2025-8` |

> **本板块防坑**：$A\sim B$ 求 $P$ 使 $P^{-1}AP=B$ 时，先看 $B$ 能不能对角化；若 $B$ 可对角化，分别对角化再拼 $P=P_1P_2^{-1}$ 最稳，若不可对角化则直接解 $AP=PB$。

---

## 五、实对称与正交矩阵

| 真题中文原话 | 第一笔直译数学表达式 | Lay / 3b1b 几何含义 | 真题出处 |
| :--- | :--- | :--- | :--- |
| 正交阵 $Q$ 使 $Q^{\mathrm{T}}AQ$ 为对角阵，且 $Q$ 第 1 列为 $\mathbf{q}_1$ | $\mathbf{q}_1$ 是 $A$ 的单位特征向量：$A\mathbf{q}_1=\lambda_1\mathbf{q}_1$（按分量列方程直接同时解出未知参数与 $\lambda_1$） | 正交对角化的列就是实对称变换的互相垂直主轴 | `2010-23` |
| 3 阶实对称阵 $r(A)=2$ 且 $A(\boldsymbol{\alpha}_1,\boldsymbol{\alpha}_2)=(\boldsymbol{\beta}_1,\boldsymbol{\beta}_2)$ | 按列直读 2 个特征对；实对称必可对角化 $+r(A)=2\implies \lambda_3=0$；用正交性 $\boldsymbol{\xi}_3\perp\boldsymbol{\xi}_1,\boldsymbol{\xi}_2$ 直接求第 3 轴 | 已知两条垂直主轴和一条零压扁轴，3D 刚体拉伸完全锁死 | `2011-23` |
| 存在**正交矩阵** $Q$ 使 $Q^{\mathrm{T}}AQ=B$ | $Q^{\mathrm{T}}=Q^{-1}\implies$ **既合同又相似**：特征值数值完全相同（$\operatorname{tr}(A)=\operatorname{tr}(B),\lvert\lambda E-A\rvert=\lvert\lambda E-B\rvert$） | 纯旋转/反射不改变主轴拉伸长度，所以特征值一个都不能变 | `2025-22` `2015-8` |
| 实对称阵满足 $A^2+A=O$ 且 $r(A)=3$ | 实对称必可对角化；特征值 $\in\{0,-1\}$；秩 $=$ 非零特征值个数 $=3\implies \Lambda=\operatorname{diag}(-1,-1,-1,0)$ | 沿 3 条正交轴反向翻转、沿第 4 条轴压扁到 0 | `2010-8` `2013-8` `2019-8` |

> **本板块防坑**：看到“实对称”立刻想起 3 个自带红利：① 必可对角化（秩 $=$ 非零特征值个数）；② 不同特征值的特征向量必正交（可免算方程直接叉乘/正交求第 3 轴）；③ 重根只需在特征子空间内施密特正交化。

---

## 六、二次型、标准形、规范形与合同

| 真题中文原话 | 第一笔直译数学表达式 | Lay / 3b1b 几何含义 | 真题出处 |
| :--- | :--- | :--- | :--- |
| 二次型 $f(\mathbf{x})=\mathbf{x}^{\mathrm{T}}C\mathbf{x}$（如 $C=BA$） | 二次型对应对称阵为 $\frac{1}{2}(C+C^{\mathrm{T}})$；若题干明确说“二次型矩阵为 $C$”则暗含 $C^{\mathrm{T}}=C$ | 交叉项 $x_ix_j$ 系数必须平分到对称位置 | `2024-22` |
| $r(A^{\mathrm{T}}A)=2$，二次型 $f=\mathbf{x}^{\mathrm{T}}A^{\mathrm{T}}A\mathbf{x}$ | 先用 $r(A^{\mathrm{T}}A)=r(A)=2\iff \lvert A\rvert=0$ 定参数，**别先傻算 $A^{\mathrm{T}}A$** | $\|A\mathbf{x}\|^2$ 退化 $\iff A$ 本身不满秩 | `2012-23` |
| $f=2(\boldsymbol{\alpha}^{\mathrm{T}}\mathbf{x})^2+(\boldsymbol{\beta}^{\mathrm{T}}\mathbf{x})^2$ 且 $\boldsymbol{\alpha},\boldsymbol{\beta}$ 正交单位 | $f=\mathbf{x}^{\mathrm{T}}(2\boldsymbol{\alpha}\boldsymbol{\alpha}^{\mathrm{T}}+\boldsymbol{\beta}\boldsymbol{\beta}^{\mathrm{T}})\mathbf{x}$；补 $\boldsymbol{\gamma}$ 成正交基，直得 $A\boldsymbol{\alpha}=2\boldsymbol{\alpha},A\boldsymbol{\beta}=\boldsymbol{\beta},A\boldsymbol{\gamma}=\mathbf{0}$ | 沿正交单位轴 $\boldsymbol{\alpha},\boldsymbol{\beta}$ 的投影平方加权和，直接读出特征值 | `2013-23` |
| 正交变换下标准形为 $\lambda_1y_1^2+\lambda_2y_2^2$（缺 $y_3^2$ 项） | 缺 1 项 $\iff \lambda_3=0 \iff \lvert A\rvert=0$（立刻锁定待定参数！） | 等值面沿一条主轴退化成柱面，至少一个特征值为 $0$ | `2017-23` |
| 求实二次型平方和 $f(x_1,x_2,x_3)=0$ 的解 | 实平方和为 $0\iff$ 每个括号同时为 $0\iff C\mathbf{x}=\mathbf{0}$；且正惯性指数 $=r(C)$ | 等值面退化到零点集，即变换 $C$ 的零空间 | `2018-22` |
| 经可逆线性变换 $\mathbf{x}=P\mathbf{y}$ 化为二次型 $g$ | $P^{\mathrm{T}}AP=B$（**合同** $\implies$ 惯性指数 $(p,q)$ 相同）；求 $P$ 先各化到同一规范形，再拼 $P=C_1C_2^{-1}$ | 允许拉伸与剪切，但曲面弯曲方向（正/负/零维数）不变 | `2020-22` |
| 矩阵 $A$ 与 $B=\operatorname{diag}(k,6,0)$ **合同** | **只锁秩与正负惯性指数**（不锁特征值大小）：先由 $r(A)=r(B)$ 定 $\lvert A\rvert=0$，再由 $p,q$ 定 $k$ 的正负号 | 惯性定理：合同只管 $(p,q)$，不管具体拉伸数值 | `2025-22` `2014-14` `2016-8` |
| 证明 $\min_{\mathbf{x}\neq\mathbf{0}} \frac{f(\mathbf{x})}{\mathbf{x}^{\mathrm{T}}\mathbf{x}}=2$ | 瑞利商最小值 $=$ 最小特征值 $\lambda_{\min}$：正交变换后 $\frac{\sum\lambda_iy_i^2}{\sum y_i^2}\ge\lambda_{\min}$，并在 $\mathbf{x}=\mathbf{q}_{\min}$ 处取等 | 单位球面上二次型最小高度就是最短主轴的拉伸倍数 | `2022-22` |
| $\mathbf{x}^{\mathrm{T}}(AA^{\mathrm{T}})\mathbf{x}$ 的规范形为 $y_1^2$ | $AA^{\mathrm{T}}$ 半正定，规范形仅 1 个正项 $\iff r(AA^{\mathrm{T}})=r(A)=1$（两行成比例） | 变换 $A^{\mathrm{T}}$ 把空间压到 1 维直线 | `2026-16` |
| $f=(x_1+x_2)^2+(x_1+x_3)^2-4(x_2-x_3)^2$ 求规范形 | **警惕线性型线性相关**！先检系数矩阵是否满秩，相关时令 $y_1=x_1+x_2,y_2=x_1+x_3$ 代换消去第 3 项 | 不可逆变换会把 3 维压扁，不能直接数系数正负号 | `2021-8` `2023-9` |

> **本板块防坑**：写二次型矩阵时交叉项 $2a_{ij}x_ix_j$ 一定除以 $2$；凡题目没说“正交变换”只说“可逆线性变换”，只需配方成规范形，**不必硬算特征值**。

---

## 七、专项训练：只练第一步翻译（6 道最易卡壳真题大题）

> **练法**：先看原题图片，**不准动笔算数字**，用 30 秒在草稿纸上写出「全部中文条件的直译方程 + 起手式」，再展开折叠块核对。

### 专项 1：2016 年第 23 题（矩阵方程递推 + 列分块线性组合）

<img src="../chapters/bank/2016/q23.png?v=31b1c357f7f4" alt="2016 第 23 题" width="794" style="display: block; width: 49.66em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>第一步翻译清单与起手式（展开核对）</summary>

- **卡壳点**：第（2）问把 $B^2=BA$ 和“将 $\boldsymbol{\beta}_i$ 表为 $\boldsymbol{\alpha}_i$ 的线性组合”硬拆成两件事，不知道怎么连起来。
- **逐句直译**：
  1. $B^2=BA \implies$ **左乘 $B$** 递推：$B^3=B\cdot B^2=B(BA)=B^2A=BA^2 \implies \cdots \implies B^{100}=BA^{99}$；
  2. “$B=(\boldsymbol{\alpha}_1,\boldsymbol{\alpha}_2,\boldsymbol{\alpha}_3)$，$B^{100}=(\boldsymbol{\beta}_1,\boldsymbol{\beta}_2,\boldsymbol{\beta}_3)$” $\implies$ 写成列分块乘法：
     $$(\boldsymbol{\beta}_1,\boldsymbol{\beta}_2,\boldsymbol{\beta}_3) = (\boldsymbol{\alpha}_1,\boldsymbol{\alpha}_2,\boldsymbol{\alpha}_3) A^{99}$$
  3. “将 $\boldsymbol{\beta}_1,\boldsymbol{\beta}_2,\boldsymbol{\beta}_3$ 表为 $\boldsymbol{\alpha}_1,\boldsymbol{\alpha}_2,\boldsymbol{\alpha}_3$ 的线性组合” $\implies$ **直接把第（1）问算出的 $A^{99}$ 的第 1、2、3 列当作组合系数**！
- **隐含方程清单**：$B^{100}=BA^{99}$；$\boldsymbol{\beta}_j = (\boldsymbol{\alpha}_1,\boldsymbol{\alpha}_2,\boldsymbol{\alpha}_3)\cdot (A^{99}\text{ 的第 }j\text{ 列})$。
- **起手式**：第（1）问先对角化 $A$（特征值 $0,-1,-2$）求 $A^{99}$；第（2）问两行递推写完 $B^{100}=BA^{99}$，按列照抄系数即可收工。

</details>

---

### 专项 2：2011 年第 22 题（向量组“不能”线性表示）

<img src="../chapters/bank/2011/q22.png?v=d1b5c71a36fd" alt="2011 第 22 题" width="794" style="display: block; width: 49.66em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>第一步翻译清单与起手式（展开核对）</summary>

- **卡壳点**：看到“**不能**由向量组线性表示”不知道该列什么等式。
- **逐句直译**：
  1. “$\boldsymbol{\alpha}_1,\boldsymbol{\alpha}_2,\boldsymbol{\alpha}_3$ 不能由 $\boldsymbol{\beta}_1,\boldsymbol{\beta}_2,\boldsymbol{\beta}_3$ 线性表示” $\iff$ 矩阵方程 $BX=A$ 无解 $\iff r(B)<r(B,A)$；
  2. 隐含必要条件：$B$ 是 $3\times 3$ 方阵，若 $|B|\neq 0$ 则 $X=B^{-1}A$ 必有解，故**必有 $|B|=0$**（一步算出唯一候选 $a=5$）；
  3. 补验充分性：检验 $|A|\neq 0$（或 $a=5$ 时 $r(B)=2<3=r(B,A)$），确认确实不能表示；
  4. 第（II）问“将 $\boldsymbol{\beta}$ 由 $\boldsymbol{\alpha}$ 线性表示” $\iff$ 解 $AX=B$。
- **隐含方程清单**：$|B|=0$ 且 $r(B)<r(B,A)$；第（II）问解 $AX=B$。
- **起手式**：先算 $|B|=0$ 得 $a=5$ 并验证 $r(B)<r(B,A)$；再把 $(A\mid B)$ 行化简成 $(E\mid X)$，右半块各列就是表示系数。

</details>

---

### 专项 3：2016 年第 22 题（方程组无解 + 正规方程 $A^{\mathrm{T}}A\mathbf{x}=A^{\mathrm{T}}\boldsymbol{\beta}$）

<img src="../chapters/bank/2016/q22.png?v=a728061e346f" alt="2016 第 22 题" width="794" style="display: block; width: 49.66em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>第一步翻译清单与起手式（展开核对）</summary>

- **卡壳点**：第（1）问只算 $|A|=0$ 忘了排除“无穷多解”；第（2）问看到 $A^{\mathrm{T}}A\mathbf{x}=A^{\mathrm{T}}\boldsymbol{\beta}$ 发懵，以为还要用什么高级定理。
- **逐句直译**：
  1. “$A\mathbf{x}=\boldsymbol{\beta}$ 无解” $\iff r(A)<r(A,\boldsymbol{\beta})$（既有 $|A|=0$，又要求增广矩阵最后一行右端非零）；
  2. “求 $A^{\mathrm{T}}A\mathbf{x}=A^{\mathrm{T}}\boldsymbol{\beta}$ 的通解” $\implies$ 这是最小二乘正规方程，**必然有解**；且 $A^{\mathrm{T}}A\mathbf{x}=\mathbf{0}$ 与 $A\mathbf{x}=\mathbf{0}$ 同解（零空间维数 $=3-r(A)=1$）。
- **隐含方程清单**：$|A|=0$ 且 $r(A)<r(A,\boldsymbol{\beta})$；$r(A^{\mathrm{T}}A)=r(A)=2$ 且 $\operatorname{Nul}(A^{\mathrm{T}}A)=\operatorname{Nul}(A)$。
- **起手式**：对 $(A\mid\boldsymbol{\beta})$ 做初等行变换锁定唯一使 $r(A)<r(A,\boldsymbol{\beta})$ 的 $a$；代入算出具体的 $3\times 3$ 矩阵 $A^{\mathrm{T}}A$ 和向量 $A^{\mathrm{T}}\boldsymbol{\beta}$，直接行化简求通解（齐次部分可直接复用 $A\mathbf{x}=\mathbf{0}$ 的基础解系）。

</details>

---

### 专项 4：2020 年第 23 题（“非特征向量” + 矩阵多项式拼相似）

<img src="../chapters/bank/2020/q23.png?v=bfa5e7eb2cc6" alt="2020 第 23 题" width="794" style="display: block; width: 49.66em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>第一步翻译清单与起手式（展开核对）</summary>

- **卡壳点**：全题没给 $A$ 的任何数字，“$\boldsymbol{\alpha}$ 不是 $A$ 的特征向量”完全不知如何下笔。
- **逐句直译**：
  1. “$\boldsymbol{\alpha}\neq\mathbf{0}$ 且不是 $A$ 的特征向量” $\iff$ 对任意数 $\lambda$ 有 $A\boldsymbol{\alpha}\neq\lambda\boldsymbol{\alpha} \iff \boldsymbol{\alpha}$ 与 $A\boldsymbol{\alpha}$ 线性无关 $\iff P=(\boldsymbol{\alpha},A\boldsymbol{\alpha})$ 满秩可逆；
  2. “$A^2\boldsymbol{\alpha}+A\boldsymbol{\alpha}-6\boldsymbol{\alpha}=\mathbf{0}$” $\iff A(A\boldsymbol{\alpha})=6\boldsymbol{\alpha}-A\boldsymbol{\alpha}$；
  3. 拼列分块：$AP = A(\boldsymbol{\alpha},A\boldsymbol{\alpha}) = (A\boldsymbol{\alpha},A^2\boldsymbol{\alpha}) = (\boldsymbol{\alpha},A\boldsymbol{\alpha})\begin{pmatrix}0&6\\1&-1\end{pmatrix} = PC \implies P^{-1}AP=C$；
  4. “判断 $A$ 是否相似于对角阵” $\iff$ 判断与 $A$ 相似的 $2\times 2$ 矩阵 $C$ 是否有两个不同特征值。
- **隐含方程清单**：$k_1\boldsymbol{\alpha}+k_2A\boldsymbol{\alpha}=\mathbf{0}\Rightarrow k_1=k_2=0$；$AP=P\begin{pmatrix}0&6\\1&-1\end{pmatrix}$。
- **起手式**：第（1）问用反证法（设 $k_1\boldsymbol{\alpha}+k_2A\boldsymbol{\alpha}=\mathbf{0}$ 推出 $k_1=k_2=0$）；第（2）问写出 $AP=PC$ 直接得 $P^{-1}AP$，再算 $C$ 的特征值 $2,-3$ 互异即可下结论。

</details>

---

### 专项 5：2011 年第 23 题（实对称阵 + 秩 $2$ + 乘积藏特征对）

<img src="../chapters/bank/2011/q23.png?v=67e820b8e5ce" alt="2011 第 23 题" width="794" style="display: block; width: 49.66em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>第一步翻译清单与起手式（展开核对）</summary>

- **卡壳点**：没有给 $A$ 的元素，只给了一个 $3\times 2$ 的乘积等式和 $r(A)=2$，不知道怎么求全部特征值。
- **逐句直译**：
  1. 乘积等式**按列拆开**：
     - 第 1 列：$A(1,0,-1)^{\mathrm{T}}=(-1,0,1)^{\mathrm{T}}=-1\cdot(1,0,-1)^{\mathrm{T}} \implies \lambda_1=-1,\ \boldsymbol{\xi}_1=(1,0,-1)^{\mathrm{T}}$；
     - 第 2 列：$A(1,0,1)^{\mathrm{T}}=(1,0,1)^{\mathrm{T}}=1\cdot(1,0,1)^{\mathrm{T}} \implies \lambda_2=1,\ \boldsymbol{\xi}_2=(1,0,1)^{\mathrm{T}}$；
  2. “3 阶实对称阵 $+r(A)=2$” $\implies$ 必可对角化，非零特征值恰 2 个，故 $\lambda_3=0$；
  3. “实对称阵不同特征值的特征向量正交” $\implies \boldsymbol{\xi}_3\perp\boldsymbol{\xi}_1,\boldsymbol{\xi}_2$，解方程组 $\begin{cases}x_1-x_3=0\\x_1+x_3=0\end{cases}$ 得 $\boldsymbol{\xi}_3=(0,1,0)^{\mathrm{T}}$。
- **隐含方程清单**：$A\boldsymbol{\xi}_1=-\boldsymbol{\xi}_1,\ A\boldsymbol{\xi}_2=\boldsymbol{\xi}_2,\ \lambda_3=0,\ \boldsymbol{\xi}_3^{\mathrm{T}}\boldsymbol{\xi}_1=\boldsymbol{\xi}_3^{\mathrm{T}}\boldsymbol{\xi}_2=0,\ A=Q\Lambda Q^{\mathrm{T}}$。
- **起手式**：三组特征对已全齐且天然两两正交，只需单位化拼正交阵 $Q$，用 $A=Q\Lambda Q^{\mathrm{T}}$ 直接反算 $A$。

</details>

---

### 专项 6：2025 年第 22 题（“合同”与“正交相似”双拼对比）

<img src="../chapters/bank/2025/q22.png?v=3a600ea32180" alt="2025 第 22 题" width="794" style="display: block; width: 49.66em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>第一步翻译清单与起手式（展开核对）</summary>

- **卡壳点**：容易把第（1）问的“合同”误当成“相似”直接用迹算 $k$，导致漏掉取值范围。
- **逐句直译**：
  1. 第（1）问“$A$ 与 $B=\operatorname{diag}(k,6,0)$ **合同**” $\iff$ 二者**秩与正负惯性指数相同**（特征值数值不必相等！）：
     - $A$ 左上角 2 阶子阵 $\begin{pmatrix}4&1\\1&1\end{pmatrix}$ 正定 $\implies A$ 至少有 2 个正惯性指数（$p\ge 2, r(A)\ge 2$）；
     - $B$ 有一个 $0$ 对角元 $\implies r(B)\le 2$，要与 $A$ 合同必须 $r(A)=r(B)=2$ 且 $p=2,q=0$；
     - 立刻锁出两条：**$|A|=0$**（定 $a$）且 **$k>0$**（提供第 2 个正惯性指数）；
  2. 第（2）问“存在**正交矩阵** $Q$ 使 $Q^{\mathrm{T}}AQ=B$” $\iff Q^{-1}AQ=B$（**相似**！）：
     - 特征值数值必须完全一致，用 $\operatorname{tr}(A)=\operatorname{tr}(B)$ 一步锁死 $k=3$（再核对 $A$ 的特征值确为 $3,6,0$）。
- **隐含方程清单**：第（1）问 $|A|=0$ 且 $p(A)=p(B)=2 \Rightarrow k>0$；第（2）问 $\operatorname{tr}(A)=\operatorname{tr}(B)$ 且 $Q^{\mathrm{T}}AQ=B$。
- **起手式**：第（1）问算 $|A|=0\Rightarrow a=4$，由特征值 $6,3,0$ 确认 $p=2,q=0\Rightarrow k>0$；第（2）问由相似迹相等得 $k=3$，求 $3,6,0$ 对应单位特征向量**按 $B$ 对角元顺序**拼成 $Q$。

</details>

---

## 八、考场易混表达对照与 30 秒自检清单

| 极易混淆的一对中文说法 | 关键差异（一句话区分） |
| :--- | :--- |
| **矩阵等价** vs **向量组等价** | 矩阵等价只需 $r(A)=r(B)$；向量组等价必须 $r(A)=r(B)=r(A,B)$ |
| **合同** vs **正交相似** | 合同只锁秩与 $(p,q)$，不锁特征值；正交相似连特征值数值一起锁死 |
| **$A\mathbf{x}=\mathbf{0}$ 的解是 $B\mathbf{x}=\mathbf{0}$ 的解** vs **同解** | 单向包含只得 $r(B)\le r(A)$（不同解则严格 $<$）；同解要求 $r(A)=r(B)=r\binom{A}{B}$ |
| **可逆线性变换化标准形** vs **正交变换化标准形** | 前者只求合同（配方即可，标准形不唯一）；后者必求特征值与正交单位特征向量 |
| **仅有两个不同特征值（一般阵）** vs **（可对角化/实对称）** | 一般阵只需特征多项式有重根；可对角化必须额外满足重根 $r(\lambda_0E-A)=n-2$ |

**考场 30 秒读题自检 4 步**：
1. **扫秩与行列式**：见“无解 / 无穷多解 / 两个不同解 / 不能表示 / 缺项 / 不可逆”，先写 $|A|=0$ 或秩不等式。
2. **拆列与行分块**：见“线性组合 / $AP=PB$ / $AB=E$ / $A(\boldsymbol{\alpha}_1,\boldsymbol{\alpha}_2)=(\boldsymbol{\beta}_1,\boldsymbol{\beta}_2)$”，立刻按列拆单向量方程。
3. **辨等价/合同/相似**：先定清属于哪一层关系，决定能不能直接用 $\operatorname{tr}(A)=\operatorname{tr}(B)$ 或惯性指数。
4. **反查隐含红利**：实对称必正交对角化；$A^{\mathrm{T}}A$ 天然半正定且与 $A$ 同秩同零空间；实平方和为 $0$ 拆成齐次方程组。

---

[« 上一篇：抽象表达的结构翻译](05-exam-deduction-reflexes.md)　　[返回总览](README.md)
