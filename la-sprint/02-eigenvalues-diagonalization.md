[« 上一篇：空间变换与维度塌缩](01-lay-ch1-to-ch4-recall.md)　　[返回总览](README.md)　　[下一篇：刚体旋转与实对称 »](03-orthogonality-symmetric.md)

# 02 · Lay Ch.5：特征轴、换基对角化与相似判定

> 在 3Blue1Brown 与 David C. Lay 第 5 章的视野里，特征值与相似对角化并不是一堆孤立的公式：绝大多数向量在变换 $A$ 下都会偏离原来的直线，唯有**特征轴**上的向量方向不变、仅按比例 $\lambda$ 伸缩；如果能凑齐 $n$ 根线性无关的特征轴当新坐标基，整个线性变换就会退化成沿各轴独立伸缩的对角矩阵 $\Lambda$。

拿到一道特征值与相似题，先用下表把**几何直觉**直接翻译成**代数入口**：

| 几何画面（Lay Ch.5 / 3b1b） | 代数等价表述 | 数二常见题型信号 | 常见失分点 |
| :--- | :--- | :--- | :--- |
| **某条直线在变换 $A$ 下只伸缩不偏转** | $A\mathbf{x}=\lambda\mathbf{x}\ (\mathbf{x}\neq\mathbf{0})$ | 已知具体特征向量求参数 | 不直接代定义，反而硬算 $|\lambda E-A|=0$ |
| **$\lambda E-A$ 把特征轴压扁到原点** | $|\lambda E-A|=0$，解空间 $\operatorname{Nul}(\lambda E-A)$ | 求全部特征值与特征向量 | 展开 3 阶行列式漏负号；算完不用迹和行列式复核 |
| **换到特征轴坐标系再执行变换** | $P^{-1}AP=\Lambda \iff AP=P\Lambda$ | 给定特征向量选可逆矩阵 $P$ | 混用不同特征值的线性组合；$P$ 列顺序与 $\Lambda$ 错位 |
| **$k$ 重根对应的不变子空间维数不够** | $\dim E_{\lambda_0}=n-r(\lambda_0 E-A)<k$ | 含参矩阵“仅有 $k$ 个不同特征值且可对角化” | 漏讨论重根的另一种取值；误把 $r=n-k$ 算成 $r=k$ |
| **同一变换在两套基下的不同写法** | $P^{-1}AP=B \iff AP=PB$ | 非对角化矩阵相似判定；由向量关系构造 $P$ | 只比特征值、迹、行列式，忘比 $r(\lambda E-A)$ |

---

## 一、特征轴 $A\mathbf{x}=\lambda\mathbf{x}$ 与四个自然推论

### 1. 为什么特征方程是 $|\lambda E - A| = 0$？

$$A\mathbf{x} = \lambda\mathbf{x}\ (\mathbf{x}\neq\mathbf{0}) \iff (\lambda E - A)\mathbf{x} = \mathbf{0}\ (\mathbf{x}\neq\mathbf{0}).$$

几何意义非常直接：我们要找的伸缩倍数 $\lambda$，恰好使得新变换 $\lambda E - A$ 把某些非零向量（特征轴）**压扁到了原点**。只要有非零向量落到原点，空间体积必定塌缩为 $0$，于是行列式必为 $0$，即 $|\lambda E - A| = 0$；而该 $\lambda$ 对应的全部特征向量（加上 $\mathbf{0}$）就是零空间 $\operatorname{Nul}(\lambda E - A)$。

### 2. 四个从几何图像直接读出的推论

1. **迹与行列式**：总体积缩放倍数 $|A|$ 等于各主轴缩放倍数的乘积 $\prod_{i=1}^n \lambda_i$；主对角线之和 $\operatorname{tr}(A)$ 等于 $\sum_{i=1}^n \lambda_i$。算完特征值顺手核对这两项，几乎可以杜绝展开错误。
2. **秩 1 矩阵 $A = \boldsymbol{\alpha}\boldsymbol{\beta}^{\mathrm{T}}$（压扁到一条直线）**：对任意 $\mathbf{x}$，有 $A\mathbf{x} = \boldsymbol{\alpha}(\boldsymbol{\beta}^{\mathrm{T}}\mathbf{x})$，即整个 $n$ 维空间被压扁到了 $\boldsymbol{\alpha}$ 这一条直线上。
   - 压扁了 $n-1$ 个维度 $\implies$ 零空间是 $n-1$ 维，因此必有 **$n-1$ 个特征值为 $0$**（且几何重数恰为 $n-1$）；
   - 唯一活下来的方向就是 $\boldsymbol{\alpha}$ 本身，它被拉伸的倍数是 $A\boldsymbol{\alpha} = (\boldsymbol{\beta}^{\mathrm{T}}\boldsymbol{\alpha})\boldsymbol{\alpha}$，即 **$\lambda_1 = \boldsymbol{\beta}^{\mathrm{T}}\boldsymbol{\alpha} = \operatorname{tr}(A)$**。
   - 注意：当 $\operatorname{tr}(A)\neq 0$ 时，$0$ 的 $n-1$ 个特征向量加上 $\boldsymbol{\alpha}$ 共 $n$ 个线性无关向量，$A$ 必可相似对角化；当 $\operatorname{tr}(A)=0$ 时，特征值全为 $0$ 而 $A\neq O$，不可对角化。
3. **分块三角阵（不变子空间解耦）**：若 $A = \begin{pmatrix}A_{11}&O\\A_{21}&A_{22}\end{pmatrix}$ 或 $\begin{pmatrix}A_{11}&A_{12}\\O&A_{22}\end{pmatrix}$，则特征多项式直接拆成对角块的乘积：
   $$|\lambda E - A| = |\lambda E - A_{11}|\cdot|\lambda E - A_{22}|.$$
   特别地，分块对角阵 $\operatorname{diag}(A_{11}, A_{22})$ 在两个子空间上完全解耦，特征值与特征向量分别由各块独立决定。
4. **矩阵多项式 $f(A)$**：沿着同一根特征轴 $\mathbf{x}$，作用一次 $A$ 拉伸 $\lambda$ 倍，作用 $k$ 次就拉伸 $\lambda^k$ 倍，因此对任意多项式 $f(x)$ 都有 $f(A)\mathbf{x} = f(\lambda)\mathbf{x}$，即 $f(A)$ 的特征值为 $f(\lambda)$，且**特征轴保持不变**。

### 判断链

- **题干直接给了具体特征向量 $\boldsymbol{\alpha}$**：不要去算 $|\lambda E-A|=0$。直接代入 $A\boldsymbol{\alpha}=\lambda\boldsymbol{\alpha}$，先从不含参数且分量非零的行定出 $\lambda$，再代回含参数的行解出参数，并用剩余行做一致性复核。

---

### 例 1：2017 年第 14 题（填空题，4 分）

<img src="../chapters/bank/2017/q14.png?v=cf07059b2f32" alt="2017 第 14 题" width="794" style="display: block; width: 49.66em; max-width: 100%; height: auto; margin: 14px 0;">

#### 完整推演

1. **直接代入特征向量定义** $A\boldsymbol{\alpha}=\lambda\boldsymbol{\alpha}$，其中 $\boldsymbol{\alpha}=(1,1,2)^{\mathrm{T}}$：
   $$\begin{pmatrix}4&1&-2\\1&2&a\\3&1&-1\end{pmatrix}\begin{pmatrix}1\\1\\2\end{pmatrix} = \begin{pmatrix}4+1-4\\1+2+2a\\3+1-2\end{pmatrix} = \begin{pmatrix}1\\3+2a\\2\end{pmatrix} = \lambda\begin{pmatrix}1\\1\\2\end{pmatrix}.$$
2. **由第 1 分量定 $\lambda$ 并用第 3 分量复核**：由 $1=\lambda\cdot 1$ 得 $\lambda=1$；代入第 3 分量检验 $2 = 1\cdot 2$，完全吻合。
3. **由第 2 分量解 $a$**：$3+2a = 1\cdot 1 \implies 2a=-2 \implies a=-1$。

#### 条件变式检验

- **变式**：若把题干的特征向量改为 $(0,1,2)^{\mathrm{T}}$，还能用第 1 分量求 $\lambda$ 吗？
  不能。此时第 1 分量给出 $0=\lambda\cdot 0$ 恒成立，无法确定 $\lambda$，必须改用**不含参数且对应分量非零**的第 3 行先定 $\lambda$。

---

## 二、换基对角化 $P^{-1}AP=\Lambda$ 与按列配对三条铁律

### 1. $P^{-1}AP=\Lambda$ 的三步几何意义

若 $A$ 有 $n$ 个线性无关的特征向量 $\mathbf{p}_1,\dots,\mathbf{p}_n$，将它们按列排成可逆矩阵 $P=(\mathbf{p}_1,\dots,\mathbf{p}_n)$，就构成了一组以特征轴为坐标轴的新基。式子 $P^{-1}AP=\Lambda$ 从右到左读正好是三步动作：
1. **$P$**：把向量在“特征轴坐标系”下的坐标翻译回标准坐标；
2. **$A$**：在标准坐标系里执行线性变换；
3. **$P^{-1}$**：把结果再翻译回“特征轴坐标系”。

因为每根特征轴在 $A$ 下都只做纯伸缩、不互相串扰，所以在特征轴坐标系里，这个变换就写成对角矩阵 $\Lambda=\operatorname{diag}(\lambda_1,\dots,\lambda_n)$。

### 2. $AP=P\Lambda$ 按列配对三条铁律

把 $P^{-1}AP=\Lambda$ 两边左乘 $P$，改写成按列对照的形式：
$$A(\mathbf{p}_1,\dots,\mathbf{p}_n) = (\lambda_1\mathbf{p}_1,\dots,\lambda_n\mathbf{p}_n).$$
检查或构造可逆矩阵 $P$ 时，必须逐列核对三条铁律：
- **铁律 1（归属合法）**：同一特征值的特征向量的非零线性组合仍在同一特征空间内，仍是该特征值的特征向量；**不同特征值的特征向量相加一定不是特征向量**（因为两根轴的拉伸倍数不同，合成向量一定会偏转）。
- **铁律 2（位置对齐）**：$P$ 的第 $j$ 列必须对应 $\Lambda$ 的第 $j$ 个对角元 $\lambda_j$。
- **铁律 3（列线性无关）**：$P$ 必须可逆（$|P|\neq 0$），否则无法作为新基。

### 判断链

1. **给定特征向量拼 $P$**：立刻改写为 $AP=P\Lambda$，按铁律 1 $\to$ 铁律 2 $\to$ 铁律 3 逐项排除。
2. **具体矩阵求对角化 4 步闭环**：① 算 $|\lambda E-A|=0$ 并用 $\operatorname{tr}(A)=\sum\lambda_i$、$|A|=\prod\lambda_i$ 验算；② 对每个 $\lambda_i$ 解 $(\lambda_i E-A)\mathbf{x}=\mathbf{0}$，将所得特征向量代回 $A\mathbf{p}_j=\lambda_j\mathbf{p}_j$ 口算复核；③ 确认凑齐 $n$ 个线性无关特征向量；④ 按对应顺序写出 $P$ 与 $\Lambda$。

---

### 例 2：2020 年第 8 题（选择题，4 分）

<img src="../chapters/bank/2020/q08.png?v=13a61927c9b5" alt="2020 第 8 题" width="794" style="display: block; width: 49.66em; max-width: 100%; height: auto; margin: 14px 0;">

#### 完整推演

1. **改写为按列配对**：$P^{-1}AP=\operatorname{diag}(1,-1,1) \iff A(\mathbf{p}_1,\mathbf{p}_2,\mathbf{p}_3)=(\mathbf{p}_1,\ -\mathbf{p}_2,\ \mathbf{p}_3)$。因此：
   - 第 1 列、第 3 列必须都是属于 $\lambda=1$ 的特征向量，且两者线性无关；
   - 第 2 列必须是属于 $\lambda=-1$ 的特征向量（即 $c\boldsymbol{\alpha}_3,\ c\neq 0$）。
2. **验证（D）** $P=(\boldsymbol{\alpha}_1+\boldsymbol{\alpha}_2,\ -\boldsymbol{\alpha}_3,\ \boldsymbol{\alpha}_2)$：
   - 归属与位置：$A(\boldsymbol{\alpha}_1+\boldsymbol{\alpha}_2)=\boldsymbol{\alpha}_1+\boldsymbol{\alpha}_2$（对应 $1$），$A(-\boldsymbol{\alpha}_3)=-(-\boldsymbol{\alpha}_3)=(-1)(-\boldsymbol{\alpha}_3)$（对应 $-1$），$A\boldsymbol{\alpha}_2=\boldsymbol{\alpha}_2$（对应 $1$）；
   - 列线性无关：
     $$(\boldsymbol{\alpha}_1+\boldsymbol{\alpha}_2,\ -\boldsymbol{\alpha}_3,\ \boldsymbol{\alpha}_2) = (\boldsymbol{\alpha}_1,\ \boldsymbol{\alpha}_2,\ \boldsymbol{\alpha}_3)\begin{pmatrix}1&0&0\\1&0&1\\0&-1&0\end{pmatrix}.$$
     属于不同特征值的线性无关特征向量合并后 $\boldsymbol{\alpha}_1,\boldsymbol{\alpha}_2,\boldsymbol{\alpha}_3$ 线性无关，且右端过渡矩阵行列式为 $1\neq 0$，故 $P$ 可逆。选 **（D）**。

#### 干扰项拆解

- **（A）与（C）**：第 1 列均为 $\boldsymbol{\alpha}_1+\boldsymbol{\alpha}_3$。因 $\boldsymbol{\alpha}_1$（拉伸 $1$ 倍）与 $\boldsymbol{\alpha}_3$（反向拉伸 $-1$ 倍）属于不同特征值，$A(\boldsymbol{\alpha}_1+\boldsymbol{\alpha}_3)=\boldsymbol{\alpha}_1-\boldsymbol{\alpha}_3$，不再与原向量共线，违反铁律 1，直接排除。
- **（B）$(\boldsymbol{\alpha}_1+\boldsymbol{\alpha}_2,\ \boldsymbol{\alpha}_2,\ -\boldsymbol{\alpha}_3)$（高频错选）**：三列均合法且线性无关，但把 $\lambda=-1$ 放到了第 3 列，对应 $\operatorname{diag}(1,1,-1)$ 而非题设 $\operatorname{diag}(1,-1,1)$，违反铁律 2。

#### 条件变式检验

- **变式**：若把（D）改为 $(\boldsymbol{\alpha}_1+\boldsymbol{\alpha}_2,\ -\boldsymbol{\alpha}_3,\ 2\boldsymbol{\alpha}_1+2\boldsymbol{\alpha}_2)$，还成立吗？
  不成立。归属和位置都对，但第 3 列是第 1 列的 2 倍，$|P|=0$ 不可逆，违反铁律 3。

---

### 例 3：2023 年第 22 题（解答题，12 分）

<img src="../chapters/bank/2023/q22.png?v=2c7d26a71e50" alt="2023 第 22 题" width="794" style="display: block; width: 49.66em; max-width: 100%; height: auto; margin: 14px 0;">

#### 完整推演

1. **第 1 问（由变换表达式读出 $A$）**：把右端按 $x_1,x_2,x_3$ 的系数写成矩阵乘积（等价于依次代入标准基 $\mathbf{e}_1,\mathbf{e}_2,\mathbf{e}_3$ 读出各列）：
   $$A\begin{pmatrix}x_1\\x_2\\x_3\end{pmatrix} = \begin{pmatrix}1&1&1\\2&-1&1\\0&1&-1\end{pmatrix}\begin{pmatrix}x_1\\x_2\\x_3\end{pmatrix} \implies A = \begin{pmatrix}1&1&1\\2&-1&1\\0&1&-1\end{pmatrix}.$$
2. **第 2 问（求特征值并双重验算）**：
   $$|\lambda E-A| = \begin{vmatrix}\lambda-1&-1&-1\\-2&\lambda+1&-1\\0&-1&\lambda+1\end{vmatrix} \xrightarrow{c_2-c_3} (\lambda+2)\begin{vmatrix}\lambda-1&0&-1\\-2&1&-1\\0&-1&\lambda+1\end{vmatrix} \xrightarrow{r_3+r_2} (\lambda+2)\begin{vmatrix}\lambda-1&0&-1\\-2&1&-1\\-2&0&\lambda\end{vmatrix}$$
   $$= (\lambda+2)(\lambda^2-\lambda-2) = (\lambda+2)(\lambda-2)(\lambda+1) = 0.$$
   得三个互异特征值 $\lambda_1=2,\ \lambda_2=-1,\ \lambda_3=-2$。复核：$\sum\lambda_i = -1 = \operatorname{tr}(A)$，$\prod\lambda_i = 4 = |A|$，无误。
3. **逐个求特征向量并拼出 $P,\ \Lambda$**：
   - $\lambda_1=2$：$2E-A=\begin{pmatrix}1&-1&-1\\-2&3&-1\\0&-1&3\end{pmatrix}\to\begin{pmatrix}1&0&-4\\0&1&-3\\0&0&0\end{pmatrix}$，得 $\boldsymbol{\alpha}_1=(4,3,1)^{\mathrm{T}}$（验证 $A\boldsymbol{\alpha}_1=(8,6,2)^{\mathrm{T}}=2\boldsymbol{\alpha}_1$）。
   - $\lambda_2=-1$：$-E-A=\begin{pmatrix}-2&-1&-1\\-2&0&-1\\0&-1&0\end{pmatrix}\to\begin{pmatrix}2&0&1\\0&1&0\\0&0&0\end{pmatrix}$，得 $\boldsymbol{\alpha}_2=(-1,0,2)^{\mathrm{T}}$（验证 $A\boldsymbol{\alpha}_2=(1,0,-2)^{\mathrm{T}}=-\boldsymbol{\alpha}_2$）。
   - $\lambda_3=-2$：$-2E-A=\begin{pmatrix}-3&-1&-1\\-2&-1&-1\\0&-1&-1\end{pmatrix}\to\begin{pmatrix}1&0&0\\0&1&1\\0&0&0\end{pmatrix}$，得 $\boldsymbol{\alpha}_3=(0,-1,1)^{\mathrm{T}}$（验证 $A\boldsymbol{\alpha}_3=(0,2,-2)^{\mathrm{T}}=-2\boldsymbol{\alpha}_3$）。
   - 拼出 $P = \begin{pmatrix}4&-1&0\\3&0&-1\\1&2&1\end{pmatrix}$，$\Lambda = \operatorname{diag}(2,-1,-2)$，满足 $P^{-1}AP=\Lambda$。

#### 条件变式检验

- **变式**：本题能否把可逆矩阵 $P$ 换成正交矩阵 $Q$ 使 $Q^{-1}AQ=\Lambda$？
  不能。$A$ 不是实对称矩阵（$a_{12}=1\neq 2=a_{21}$），其不同特征值的特征向量 $\boldsymbol{\alpha}_1,\boldsymbol{\alpha}_3$ 内积为 $-2\neq 0$，两根特征轴并不垂直，故只能相似对角化，不能正交对角化。

---

## 三、重根缺轴与一般相似变换 $AP=PB$

### 1. 重根缺轴：几何重数 vs 代数重数

$n$ 个互异特征值一定对应 $n$ 根线性无关的特征轴，自动可对角化。对角化**只会在出现重根时失败**。
最经典的反例是平面上的剪切变换 $S = \begin{pmatrix}1&1\\0&1\end{pmatrix}$：它把水平线向右错切，特征方程 $(\lambda-1)^2=0$ 有二重根（**代数重数** $k=2$），但整个平面里方向不变的直线只有 $x$ 轴一条，即零空间 $\operatorname{Nul}(E-S)$ 只有 $1$ 维（**几何重数** $n-r(E-S)=2-1=1<2$），凑不齐 2 根基向量，因此不可对角化。

由此得到可相似对角化的充要条件：
$$A \text{ 可相似对角化} \iff \text{对每个 } k \text{ 重特征值 } \lambda_0,\ \text{几何重数 } n - r(\lambda_0 E - A) = k \iff r(\lambda_0 E - A) = n - k.$$

### 2. 一般矩阵相似判定与 $AP=PB$ 构造过渡矩阵

- **相似的几何本质**：$P^{-1}AP=B$ 说明 $A$ 与 $B$ 是**同一个线性变换在两套不同坐标系下的矩阵**。因此相似矩阵必有相同的特征多项式（从而特征值、迹、行列式全同）和相同的秩，且对**任意**常数 $\lambda$ 都有
  $$r(\lambda E - A) = r(\lambda E - B).$$
  当两个矩阵**不可对角化**（例如特征值全为 $1$ 的上三角阵）时，特征值、迹、行列式全部相同，此时必须比较 $r(\lambda E-A)$ 来区分它们各自“缺了几根轴”。
- **由 $AP=PB$ 直接换基**：即使没有现成的特征向量，只要找到一组线性无关的向量拼成可逆矩阵 $P$，把 $A$ 作用在 $P$ 每一列上的结果再用 $P$ 的列线性表出，就能直接写出 $AP=PB \implies P^{-1}AP=B$。因为 $A\sim B$，研究 $A$ 的特征值和能否对角化，就可以完全转到结构更简单的 $B$ 上进行。

### 判断链

1. **含参分块三角阵“仅有 2 个不同特征值且可对角化”**：先按分块读出全部特征值 $\to$ 分类讨论含参特征值与哪一个重合（绝不漏支） $\to$ 对每一支用 $r(\lambda_0 E-A)=n-k$ 定出其余参数。
2. **题干给出 $P=(\boldsymbol{\alpha}, A\boldsymbol{\alpha})$ 及多项式关系 $f(A)\boldsymbol{\alpha}=\mathbf{0}$**：先用反证法由“$\boldsymbol{\alpha}$ 非特征向量”证列线性无关（$P$ 可逆）；再用 $AP=(A\boldsymbol{\alpha}, A^2\boldsymbol{\alpha})=PB$ 读出 $B=P^{-1}AP$；最后转而在 $B$ 上算特征值并判可对角化。

---

### 例 4：2021 年第 22 题（解答题，12 分）

<img src="../chapters/bank/2021/q22.png?v=f7e88c9df166" alt="2021 第 22 题" width="794" style="display: block; width: 49.66em; max-width: 100%; height: auto; margin: 14px 0;">

#### 完整推演

1. **分块下三角阵直接读出特征值**：
   $$|\lambda E-A| = (\lambda-b)\begin{vmatrix}\lambda-2&-1\\-1&\lambda-2\end{vmatrix} = (\lambda-b)(\lambda-1)(\lambda-3) = 0,$$
   全部特征值为 $1,\ 3,\ b$。因“仅有 2 个不同特征值”，必须分 **$b=1$** 与 **$b=3$** 两种情况讨论：
2. **情况一：$b=1$（二重根 $\lambda=1$，单根 $\lambda=3$）**
   - 可对角化 $\iff r(E-A)=3-2=1$。写出 $E-A=\begin{pmatrix}-1&-1&0\\-1&-1&0\\-1&-a&0\end{pmatrix}$，第 3 行与第 1 行成比例 $\iff a=1$。
   - $\lambda=1$ 时，$E-A\to\begin{pmatrix}1&1&0\\0&0&0\\0&0&0\end{pmatrix}$，得 $\boldsymbol{\alpha}_1=(-1,1,0)^{\mathrm{T}},\ \boldsymbol{\alpha}_2=(0,0,1)^{\mathrm{T}}$；
   - $\lambda=3$ 时，$3E-A=\begin{pmatrix}1&-1&0\\-1&1&0\\-1&-1&2\end{pmatrix}\to\begin{pmatrix}1&0&-1\\0&1&-1\\0&0&0\end{pmatrix}$，得 $\boldsymbol{\alpha}_3=(1,1,1)^{\mathrm{T}}$。
   - 取 $P_1=\begin{pmatrix}-1&0&1\\1&0&1\\0&1&1\end{pmatrix}$，有 $P_1^{-1}AP_1=\operatorname{diag}(1,1,3)$。
3. **情况二：$b=3$（二重根 $\lambda=3$，单根 $\lambda=1$）**
   - 可对角化 $\iff r(3E-A)=3-2=1$。写出 $3E-A=\begin{pmatrix}1&-1&0\\-1&1&0\\-1&-a&0\end{pmatrix}$，第 3 行与第 1 行成比例 $\iff -a=1 \iff a=-1$。
   - $\lambda=3$ 时，$3E-A\to\begin{pmatrix}1&-1&0\\0&0&0\\0&0&0\end{pmatrix}$，得 $\boldsymbol{\beta}_1=(1,1,0)^{\mathrm{T}},\ \boldsymbol{\beta}_2=(0,0,1)^{\mathrm{T}}$；
   - $\lambda=1$ 时，$E-A=\begin{pmatrix}-1&-1&0\\-1&-1&0\\-1&1&-2\end{pmatrix}\to\begin{pmatrix}1&0&1\\0&1&-1\\0&0&0\end{pmatrix}$，得 $\boldsymbol{\beta}_3=(1,-1,-1)^{\mathrm{T}}$。
   - 取 $P_2=\begin{pmatrix}1&0&1\\1&0&-1\\0&1&-1\end{pmatrix}$，有 $P_2^{-1}AP_2=\operatorname{diag}(3,3,1)$。

综上，共有两组解：$(a,b)=(1,1)$（对应 $P_1$）或 $(a,b)=(-1,3)$（对应 $P_2$）。

#### 条件变式检验

- **变式**：若把“仅有 2 个不同特征值”改为“有 3 个不同特征值”（即 $b\neq 1$ 且 $b\neq 3$），参数 $a$ 还有约束吗？
  没有任何约束。此时 3 个特征值互异，无论 $a$ 取何实数，$A$ 都自动可相似对角化；只有重根出现时，才需要 $r(\lambda_0 E-A)=n-k$ 来约束非对角块中的参数 $a$。

---

### 例 5：2020 年第 23 题（解答题，11 分）

<img src="../chapters/bank/2020/q23.png?v=bfa5e7eb2cc6" alt="2020 第 23 题" width="794" style="display: block; width: 49.66em; max-width: 100%; height: auto; margin: 14px 0;">

#### 完整推演

1. **第 1 问（几何直觉 $\to$ 严格证明 $P$ 可逆）**：
   几何上，$\boldsymbol{\alpha}$ 不是特征向量，意味着 $A\boldsymbol{\alpha}$ 脱离了 $\boldsymbol{\alpha}$ 所在的直线，两向量不共线，正好张成整个二维平面。代数上用线性无关定义证明：
   设 $k_1\boldsymbol{\alpha} + k_2 A\boldsymbol{\alpha} = \mathbf{0}$。
   - 若 $k_2 \neq 0$，则 $A\boldsymbol{\alpha} = -\frac{k_1}{k_2}\boldsymbol{\alpha}$，又 $\boldsymbol{\alpha}\neq\mathbf{0}$，说明 $\boldsymbol{\alpha}$ 是 $A$ 的特征向量，与题设矛盾；
   - 因此必有 $k_2 = 0$，代回得 $k_1\boldsymbol{\alpha} = \mathbf{0}$，再由 $\boldsymbol{\alpha}\neq\mathbf{0}$ 得 $k_1 = 0$。
   故 $\boldsymbol{\alpha}$ 与 $A\boldsymbol{\alpha}$ 线性无关，2 阶方阵 $P=(\boldsymbol{\alpha}, A\boldsymbol{\alpha})$ 满秩，从而 $P$ 可逆。
2. **第 2 问（用 $AP=PB$ 求 $P^{-1}AP$ 并判对角化）**：
   - 由 $A^2\boldsymbol{\alpha} + A\boldsymbol{\alpha} - 6\boldsymbol{\alpha} = \mathbf{0}$，移项得 $A^2\boldsymbol{\alpha} = 6\boldsymbol{\alpha} - A\boldsymbol{\alpha}$。
   - 用 $A$ 左乘 $P$，并把结果的每一列写成 $P$ 的两列的线性组合：
     $$AP = (A\boldsymbol{\alpha},\ A^2\boldsymbol{\alpha}) = (A\boldsymbol{\alpha},\ 6\boldsymbol{\alpha}-A\boldsymbol{\alpha}) = (\boldsymbol{\alpha},\ A\boldsymbol{\alpha})\begin{pmatrix}0&6\\1&-1\end{pmatrix} = P\begin{pmatrix}0&6\\1&-1\end{pmatrix}.$$
   - 因为 $P$ 可逆，两边左乘 $P^{-1}$ 立得：
     $$P^{-1}AP = \begin{pmatrix}0&6\\1&-1\end{pmatrix} \triangleq B.$$
   - 因为 $A\sim B$，二者具有相同的特征值与可对角化性质。计算 $B$ 的特征多项式：
     $$|\lambda E-B| = \begin{vmatrix}\lambda&-6\\-1&\lambda+1\end{vmatrix} = \lambda^2+\lambda-6 = (\lambda+3)(\lambda-2) = 0,$$
     得两个互异特征值 $\lambda_1=2,\ \lambda_2=-3$（复核：$\operatorname{tr}(B)=-1=2-3$，$|B|=-6=2\times(-3)$）。
   - 2 阶矩阵 $B$ 有 2 个不同特征值，故 $B$ 相似于对角矩阵；由相似传递性，$A$ 也相似于对角矩阵 $\operatorname{diag}(2,-3)$。

#### 条件变式检验

- **变式**：若把题设关系式改为 $A^2\boldsymbol{\alpha} - 2A\boldsymbol{\alpha} + \boldsymbol{\alpha} = \mathbf{0}$，结论如何变化？
  此时 $A^2\boldsymbol{\alpha} = -\boldsymbol{\alpha} + 2A\boldsymbol{\alpha}$，得 $P^{-1}AP = B_1 = \begin{pmatrix}0&-1\\1&2\end{pmatrix}$。其特征多项式为 $(\lambda-1)^2=0$（二重根 $\lambda=1$），但 $r(E-B_1)=r\begin{pmatrix}1&1\\-1&-1\end{pmatrix}=1 \neq 2-2=0$，几何重数仅为 $1$，缺轴，故 $B_1$ 从而 $A$ **不可相似对角化**。

---

## 四、真题回练与过关标准

### 1. 真题回练一：2025 年第 8 题（选择题，5 分）

<img src="../chapters/bank/2025/q08.png?v=2b5fdd1c3b96" alt="2025 第 8 题" width="794" style="display: block; width: 49.66em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>点击核对思路与答案</summary>

- **分块解耦**：$A=\operatorname{diag}(M,\ b)$，其中 $M=\begin{pmatrix}1&2\\2&a\end{pmatrix}$ 为实对称矩阵，$A$ 的三个特征值就是 $M$ 的两个实特征值 $\lambda_1,\lambda_2$ 加上 $b$。
- **定位正特征值**：观察 $M$ 的 $(1,1)$ 元 $\mathbf{e}_1^{\mathrm{T}}M\mathbf{e}_1 = 1 > 0$，说明 $M$ 在 $x$ 轴方向是正向作用，绝不可能两个特征值全为负（即 $M$ 至少有 1 个正特征值）。
- **按“1 正 2 负”定符号**：全矩阵仅有 1 个正特征值、2 个负特征值，因此唯一的正特征值必在 $M$ 中：
  - $b < 0$；
  - $M$ 必为一正一负 $\iff |M|=\lambda_1\lambda_2 = a-4 < 0 \iff a < 4$。
- **答案**：**（D）**（$a<4,\ b<0$）。

</details>

### 2. 真题回练二：2018 年第 7 题（选择题，4 分）

<img src="../chapters/bank/2018/q07.png?v=d99379c463d0" alt="2018 第 7 题" width="794" style="display: block; width: 49.66em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>点击核对思路与答案</summary>

- **先查常规不变量**：题干矩阵 $J=\begin{pmatrix}1&1&0\\0&1&1\\0&0&1\end{pmatrix}$ 与四个选项都是主对角元全为 $1$ 的上三角阵，特征值全为 $1,1,1$，迹与行列式全相等，无法区分。
- **比较 $r(M-E)$（不可对角化情形的核心判据）**：
  $$J-E = \begin{pmatrix}0&1&0\\0&0&1\\0&0&0\end{pmatrix} \implies r(J-E) = 2.$$
  逐项减去 $E$ 求秩：
  - **（A）**：$\begin{pmatrix}0&1&-1\\0&0&1\\0&0&0\end{pmatrix}$，秩为 $2$；
  - **（B）**：$\begin{pmatrix}0&0&-1\\0&0&1\\0&0&0\end{pmatrix}$，秩为 $1\neq 2$，排除；
  - **（C）**：$\begin{pmatrix}0&1&-1\\0&0&0\\0&0&0\end{pmatrix}$，秩为 $1\neq 2$，排除；
  - **（D）**：$\begin{pmatrix}0&0&-1\\0&0&0\\0&0&0\end{pmatrix}$，秩为 $1\neq 2$，排除。
- **答案**：**（A）**。

</details>

### 过关标准

合上讲义后，面对一道特征值与相似新题能独立做到以下五点即算过关：
1. 已知具体特征向量求参数时，直接代入 $A\boldsymbol{\alpha}=\lambda\boldsymbol{\alpha}$，并注意避开零分量所在行；
2. 遇到 $P^{-1}AP=\Lambda$ 时，立刻改写为 $AP=P\Lambda$，严格核对“归属合法、位置对齐、列线性无关”三条铁律；
3. 算完特征值与特征向量后，顺手用 $\operatorname{tr}(A)=\sum\lambda_i$、$|A|=\prod\lambda_i$ 与 $A\mathbf{p}_j=\lambda_j\mathbf{p}_j$ 复核；
4. 遇到含参重根矩阵可相似对角化时，完整讨论每一种重根分支，用 $r(\lambda_0 E-A)=n-k$ 定参数；
5. 遇到不可对角化矩阵的相似判定时比较 $r(\lambda E-A)$，遇到非特征向量构造的 $P$ 时用 $AP=PB$ 直接换基求相似矩阵。

---

[« 上一篇：空间变换与维度塌缩](01-lay-ch1-to-ch4-recall.md)　　[返回总览](README.md)　　[下一篇：刚体旋转与实对称 »](03-orthogonality-symmetric.md)
