[« 上一篇：二次曲面与惯性定理](04-quadratic-forms-inertia.md)　　[返回总览](README.md)　　[下一篇：中文题干 → 数学表达式全链路翻译字典 »](06-chinese-to-math-translation.md)

# 05 · 真题高频抽象表达的几何与结构推演

> 考研数二线代选填题常不给具体数字，只给一句抽象矩阵关系（$AB=O$、$r(A)=1$、线性表出、$A^*$、$A^{\mathrm{T}}A$、$f(A)=O$、$AB=BA$）。纯靠代数拼凑容易陷入死胡同；**从 Lay / 3b1b 的空间变换视角出发，先看清“像空间落在哪里、零空间有多大、特征轴怎么被伸缩”，严谨推论与反例边界都会自然浮现**。

---

## 1. 相乘得零：$AB = O$、$A^2 = O$、$A(A-aE) = O$

- **几何图像**：复合变换 $AB = O$ 意味着——向量先经 $B$ 映到像空间 $\operatorname{Col} B$，再经 $A$ 作用时全部被压回原点 $\mathbf{0}$，即 **$\operatorname{Col} B \subseteq \operatorname{Nul} A$**。
- **3 行严谨推导**：
  1. $AB = O \iff A\boldsymbol{\beta}_j = \mathbf{0}\ (\forall j) \implies B$ 的每一列都是 $A\mathbf{x}=\mathbf{0}$ 的解；
  2. 子空间维数满足 $\dim(\operatorname{Col} B) \le \dim(\operatorname{Nul} A) \implies r(B) \le n - r(A) \iff \mathbf{r(A) + r(B) \le n}$；
  3. 令 $B = A$ 得**幂零阵** $A^2 = O$：$r(A) \le \lfloor n/2 \rfloor$，且 $A\mathbf{x}=\lambda\mathbf{x} \Rightarrow \mathbf{0}=A^2\mathbf{x}=\lambda^2\mathbf{x} \Rightarrow \lambda=0$；令 $B = A - aE\ (a\neq 0)$ 得**（缩放）投影阵** $A(A-aE)=O$：由 $aE = A + (aE-A)$ 知 $n = r(aE) \le r(A)+r(A-aE) \le n$，故 **$r(A) + r(A-aE) = n$**。
- **几何区分与边界反例**：
  - **幂零（$A^2=O, A\neq O$）vs 投影（$A^2=aA, a\neq 0$）**：幂零阵把非零像空间塞进自己的零空间，发生“错切坍塌”，特征值全为 $0$，**必不可对角化**（若 $A=P\Lambda P^{-1}$ 则 $\Lambda=O \Rightarrow A=O$ 矛盾）；投影阵则把空间直和分解为 $\operatorname{Nul}A \oplus \operatorname{Nul}(A-aE)$（$0$ 与 $a$ 的特征子空间维数之和恰好为 $n$），**必可对角化**。
  - **反例警示**：$AB=O$ 绝不能推出 $A=O$ 或 $B=O$，也不能推出 $BA=O$（取 $A=E_{11}, B=E_{21}$，则 $AB=O$ 但 $BA=E_{21}\neq O$）。

### 真题推演：2026 年第 10 题

<img src="../chapters/bank/2026/q10.png?v=a1a0d466d74c" alt="2026 第 10 题" width="794" style="display: block; width: 49.66em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>完整推演与选项拆解</summary>

**答案**：**D**（选错误的）

- **结构翻译**：移项配成 $(A-B)^2 = A^2 - AB - BA + B^2 = O$。记 $C = A - B \neq O$（3 阶），则 $C$ 为非零 3 阶幂零阵。
- **逐项检验**：
  - **A 正确**：$C^3 = C\cdot C^2 = O$；
  - **B 正确**：$C^2 = O \implies$ 所有特征值满足 $\lambda^2=0$，只有零特征值；
  - **C 正确**：若 $A,B$ 均为对角阵，则 $C=A-B$ 亦为对角阵，从而可对角化；但非零幂零阵不可对角化，矛盾；
  - **D 错误**：$r(C) \le \lfloor 3/2 \rfloor = 1$ 且 $C \neq O \implies r(C) = 1$。零特征值对应的特征子空间 $\operatorname{Nul}C$ 维数为 $3 - r(C) = \mathbf{2}$，即 $C$ 有 **2 个**线性无关特征向量，而非 1 个。

</details>

---

## 2. 秩为 1（$r(A)=1$）与秩为 0（$r(A)=0$）

- **几何图像**：
  - **$r(A)=1$**：$A$ 把整个 $n$ 维空间压扁到**同一条直线** $\operatorname{span}\{\boldsymbol{\alpha}\}$ 上，所有列向量都是 $\boldsymbol{\alpha}$ 的倍数，必可分解为列乘行 **$A = \boldsymbol{\alpha}\boldsymbol{\beta}^{\mathrm{T}}$**（$\boldsymbol{\alpha},\boldsymbol{\beta}$ 为非零列向量）。
  - **$r(A)=0$**：整个空间被压到原点 $\iff \mathbf{A = O}$。
- **3 行严谨推导（$A = \boldsymbol{\alpha}\boldsymbol{\beta}^{\mathrm{T}}$）**：
  1. $n-1$ 个维度掉进零空间 $\implies \lambda = 0$ 至少为 $n-1$ 重特征值，剩余一个特征值由迹给出：$\lambda_1 = \operatorname{tr}(A) = \boldsymbol{\beta}^{\mathrm{T}}\boldsymbol{\alpha}$；
  2. 沿像直线 $\boldsymbol{\alpha}$ 检验：$A\boldsymbol{\alpha} = \boldsymbol{\alpha}(\boldsymbol{\beta}^{\mathrm{T}}\boldsymbol{\alpha}) = \operatorname{tr}(A)\boldsymbol{\alpha}$，故特征值为 **$\operatorname{tr}(A), 0, \dots, 0$**；
  3. 连续作用两次：$A^2 = \boldsymbol{\alpha}(\boldsymbol{\beta}^{\mathrm{T}}\boldsymbol{\alpha})\boldsymbol{\beta}^{\mathrm{T}} = \operatorname{tr}(A)A$，递推得 **$A^k = [\operatorname{tr}(A)]^{k-1}A$**（$k\ge 1$）。
- **边界与反例**：
  - **$r(A)=1$ 可对角化 $\iff \operatorname{tr}(A) \neq 0$**。当 $\boldsymbol{\beta}^{\mathrm{T}}\boldsymbol{\alpha} = 0$ 时（几何上 $\boldsymbol{\alpha}$ 恰好落在超平面 $\boldsymbol{\beta}^{\mathrm{T}}\mathbf{x}=0$ 即 $\operatorname{Nul}A$ 内），$A^2=O$ 退化为幂零阵，例如 $A = \begin{pmatrix}1\\0\end{pmatrix}(0,1) = \begin{pmatrix}0&1\\0&0\end{pmatrix}$，虽 $r(A)=1$ 但不可对角化。

---

## 3. 线性表出与向量组等价：$B = AC$ 的列空间包含

- **几何图像**：向量组 $B$ 的每一列都能由向量组 $A$ 的列线性表出 $\iff B$ 的列空间完全落在 $A$ 的列空间内（$\operatorname{Col} B \subseteq \operatorname{Col} A$）$\iff$ 存在系数矩阵 $C$ 使 **$B = AC$**。
- **3 行严谨推导**：
  1. $B = AC \implies r(B) \le r(A)$；且把 $B$ 拼在 $A$ 右侧不扩充列空间，分块初等列变换 $(A, AC)\begin{pmatrix}E&-C\\O&E\end{pmatrix}=(A,O)$ 立刻得 **$r(A, B) = r(A)$**；
  2. 两边取转置得 $B^{\mathrm{T}} = C^{\mathrm{T}}A^{\mathrm{T}} \implies$ 凡满足 $A^{\mathrm{T}}\mathbf{x}=\mathbf{0}$ 者必有 $B^{\mathrm{T}}\mathbf{x}=C^{\mathrm{T}}(A^{\mathrm{T}}\mathbf{x})=\mathbf{0}$，即 **$\operatorname{Nul}(A^{\mathrm{T}}) \subseteq \operatorname{Nul}(B^{\mathrm{T}})$**；
  3. 向量组 $A, B$ 等价 $\iff \operatorname{Col} A = \operatorname{Col} B \iff \mathbf{r(A) = r(B) = r(A, B)}$。
- **边界与反例**：
  - **左右顺序不可颠倒**：$AB$ 的列是 $A$ 的列的线性组合（$r(A,AB)=r(A)$），但 $BA$ 是对 $A$ 做**行**组合，列空间已被改变，故 $r(A,BA)$ 未必等于 $r(A)$，真正不变的是竖直拼接 $r\!\begin{pmatrix}A\\BA\end{pmatrix}=r(A)$。
  - **水平拼接转置陷阱**：$r(A)=r(A^{\mathrm{T}})$，但 $r(A,B)$ 衡量列空间之和，转置后 $(A,B)^{\mathrm{T}} = \begin{pmatrix}A^{\mathrm{T}}\\B^{\mathrm{T}}\end{pmatrix}$，并不等于水平拼接 $(A^{\mathrm{T}}, B^{\mathrm{T}})$。

### 真题推演：2018 年第 8 题

<img src="../chapters/bank/2018/q08.png?v=49f17cf513b6" alt="2018 第 8 题" width="794" style="display: block; width: 49.66em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>完整推演与选项拆解</summary>

**答案**：**A**

- **A 正确**：$AB$ 的列可由 $A$ 的列线性表出，右乘可逆分块阵 $\begin{pmatrix}E&-B\\O&E\end{pmatrix}$ 得 $(A,AB)\to(A,O)$，故 $r(A,AB)=r(A)$。
- **B 错误**：取 2 阶阵 $A=E_{11}, B=E_{21}$，则 $BA=E_{21}$，$r(A)=1$ 而 $r(A,BA)=r\!\begin{pmatrix}1&0&0&0\\0&0&1&0\end{pmatrix}=2$。
- **C 错误**：取正交投影 $A=E_{11}, B=E_{22}$，$\max\{r(A),r(B)\}=1$ 而 $r(A,B)=2$。
- **D 错误**：取 $A=E_{11}, B=E_{12}$，则 $r(A,B)=1$（非零元全在第 1 行），而 $A^{\mathrm{T}}=E_{11}, B^{\mathrm{T}}=E_{21}$ 导致 $r(A^{\mathrm{T}},B^{\mathrm{T}})=2$。

</details>

---

## 4. 伴随矩阵 $A^*$：核心等式与秩阶梯 $n \to 1 \to 0$

- **几何图像**：$n$ 阶矩阵 $A$ 把单位超立方体体积缩放 $|A|$ 倍，其伴随矩阵 $A^*$ 恰好是“保留 $|A|$ 倍缩放的逆变换”。一旦 $A$ 降维（$|A|=0$），$A^*$ 要么把所有方向压到一条线上（$r(A)=n-1$），要么彻底坍塌为零矩阵（$r(A)\le n-2$）。
- **3 行严谨推导（一切性质源于 $AA^* = A^*A = |A|E$）**：
  1. $r(A)=n \implies |A|\neq 0 \implies A^*=|A|A^{-1}$ 可逆 $\implies \mathbf{r(A^*)=n}$；
  2. $r(A)=n-1 \implies |A|=0$ 得 $AA^*=O \Rightarrow r(A^*)\le n-(n-1)=1$；又 $A$ 至少有一个 $n-1$ 阶非零子式即 $A^*\neq O \implies \mathbf{r(A^*)=1}$；
  3. $r(A)\le n-2 \implies$ 所有 $n-1$ 阶子式全为 $0 \implies A^*=O \implies \mathbf{r(A^*)=0}$。
- **边界与反例**：
  - **不要把 $r(A^*)=1$ 误当成 $A^*$ 可对角化**：当 $r(A)=n-1$ 时 $r(A^*)=1$，是否可对角化仍取决于 $\operatorname{tr}(A^*)$ 是否非零；且 $A^*A=O$ 表明 **$A$ 的全部列向量都在 $\operatorname{Nul}(A^*)$ 中**，哪几列线性无关要看哪一个代数余子式 $A_{ij}\neq 0$（划去第 $i$ 行第 $j$ 列后剩余 $n-1$ 列必线性无关）。

### 真题推演 1：2019 年第 7 题

<img src="../chapters/bank/2019/q07.png?v=84a17529853f" alt="2019 第 7 题" width="794" style="display: block; width: 49.66em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>完整推演</summary>

**答案**：**A**

- 4 阶矩阵 $A$ 的零空间维数 $n - r(A) = 2 \implies r(A) = 4 - 2 = 2 \le 4 - 2$。
- 由秩阶梯 $n \to 1 \to 0$，所有 3 阶子式全为 $0$，故 $A^* = O \implies r(A^*) = 0$，选 **A**。

</details>

### 真题推演 2：2020 年第 7 题

<img src="../chapters/bank/2020/q07.png?v=65d0f9dfd2f2" alt="2020 第 7 题" width="794" style="display: block; width: 49.66em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>完整推演</summary>

**答案**：**C**

- $|A|=0$ 且 $A_{12}\neq 0 \implies r(A)=3 \implies r(A^*)=1$，故 $A^*\mathbf{x}=\mathbf{0}$ 的零空间维数为 $4 - 1 = 3$。
- 由 $A^*A = |A|E = O$，$A$ 的四个列向量 $\boldsymbol{\alpha}_1,\boldsymbol{\alpha}_2,\boldsymbol{\alpha}_3,\boldsymbol{\alpha}_4$ 均为 $A^*\mathbf{x}=\mathbf{0}$ 的解。
- $A_{12}\neq 0$ 意味着划去第 1 行与**第 2 列**后的 3 阶子式非零，说明 $\boldsymbol{\alpha}_1,\boldsymbol{\alpha}_3,\boldsymbol{\alpha}_4$ 线性无关，恰好构成 3 维解空间的一组基，选 **C**。

</details>

### 真题推演 3：2024 年第 9 题

<img src="../chapters/bank/2024/q09.png?v=5bcf66b030b9" alt="2024 第 9 题" width="794" style="display: block; width: 49.66em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>完整推演与构造验证</summary>

**答案**：**D**

- 展开得 $A^2 = AA^* = |A|E$。
- 若 $r(A)=4$（$A$ 可逆），左乘 $A^{-1}$ 得 $A=A^*$，与题设矛盾；若 $r(A)=0$，则 $A=A^*=O$，亦矛盾。
- 其余情形均有 $|A|=0$，代入得 $A^2=O$。对 4 阶幂零阵，$r(A)\le 4/2 = 2$，故 $r(A) \in \{1, 2\}$。
- **存在性检验**：取 4 阶阵 $A = E_{12}$ 有 $r(A)=1, A^2=O, A^*=O\neq A$；取 $A = E_{13}+E_{24}$ 有 $r(A)=2, A^2=O, A^*=O\neq A$，两者皆可取到，选 **D**。

</details>

---

## 5. $A^{\mathrm{T}}A$ 与 $AA^{\mathrm{T}}$：实空间里的“长度平方”

- **几何图像**：对任意实向量 $\mathbf{x}$，二次型 $\mathbf{x}^{\mathrm{T}}(A^{\mathrm{T}}A)\mathbf{x} = (A\mathbf{x})^{\mathrm{T}}(A\mathbf{x}) = \|A\mathbf{x}\|^2$ 就是像向量 $A\mathbf{x}$ 的**欧氏长度平方**。长度平方为 $0$ 当且仅当向量本身为 $\mathbf{0}$——这正是 $A^{\mathrm{T}}A$ 与 $A^2$ 的本质区别。
- **3 行严谨推导（设 $A$ 为 $m\times n$ 实矩阵）**：
  1. $A^{\mathrm{T}}A\mathbf{x}=\mathbf{0} \implies \mathbf{x}^{\mathrm{T}}A^{\mathrm{T}}A\mathbf{x} = \|A\mathbf{x}\|^2 = 0 \implies A\mathbf{x}=\mathbf{0}$，反推显然，故 **$\operatorname{Nul}(A^{\mathrm{T}}A) = \operatorname{Nul}(A)$**；
  2. 零空间同维 $\implies \mathbf{r(A^{\mathrm{T}}A) = r(A)}$，把 $A$ 换为 $A^{\mathrm{T}}$ 立刻得 **$r(AA^{\mathrm{T}}) = r(A^{\mathrm{T}}) = r(A)$**；
  3. $\mathbf{x}^{\mathrm{T}}(A^{\mathrm{T}}A)\mathbf{x} = \|A\mathbf{x}\|^2 \ge 0 \implies A^{\mathrm{T}}A$ 天然**半正定**（列满秩即 $r(A)=n$ 时正定），且 $A^{\mathrm{T}}A = O \iff A = O$。
- **边界与反例**：
  - **实矩阵前提**：若允许复矩阵，取 $A=(1,\mathrm{i})$，则 $AA^{\mathrm{T}} = 1 + \mathrm{i}^2 = 0$ 但 $A\neq O$。
  - **与 $A^2$ 对比**：$A^2$ 可以降秩（如 $A=E_{12}$ 有 $r(A)=1$ 而 $r(A^2)=0$），但实矩阵的 $A^{\mathrm{T}}A$ 永远保秩。
  - **非方阵时特征值关系**：$A^{\mathrm{T}}A$（$n$ 阶）与 $AA^{\mathrm{T}}$（$m$ 阶）的非零特征值完全相同，但零特征值的重数相差 $|m-n|$。

---

## 6. 同解与公共解：零空间的相等、包含与交集

- **几何图像**：齐次方程组 $A\mathbf{x}=\mathbf{0}$ 的解集就是线性变换 $A$ 的零空间 $\operatorname{Nul} A$。
  - **同解**：两个变换把**完全相同的子空间**压成 $\mathbf{0}$（$\operatorname{Nul}A = \operatorname{Nul}B$）；
  - **公共解**：同时被 $A$ 和 $B$ 压成 $\mathbf{0}$ 的向量，即零空间的交集 **$\operatorname{Nul}A \cap \operatorname{Nul}B = \operatorname{Nul}\!\begin{pmatrix}A\\B\end{pmatrix}$**。
- **3 行严谨推导**：
  1. $A\mathbf{x}=\mathbf{0}$ 与 $B\mathbf{x}=\mathbf{0}$ 同解 $\iff \operatorname{Nul}A = \operatorname{Nul}B = \operatorname{Nul}\!\begin{pmatrix}A\\B\end{pmatrix} \iff \mathbf{r(A) = r(B) = r\!\begin{pmatrix}A\\B\end{pmatrix}}$；
  2. **高频特例**：$A\mathbf{x}=\mathbf{0}$ 的解天然满足 $BA\mathbf{x}=\mathbf{0}$（$\operatorname{Nul}A \subseteq \operatorname{Nul}(BA)$），故二者同解 $\iff$ 零空间未变大 $\iff \mathbf{r(BA) = r(A)}$；
  3. 有**非零公共解** $\iff \dim\!\left(\operatorname{Nul}\!\begin{pmatrix}A\\B\end{pmatrix}\right) \ge 1 \iff \mathbf{r\!\begin{pmatrix}A\\B\end{pmatrix} < n}$（特别地，当 $r(A)+r(B) < n$ 时必成立）。
- **边界与反例**：
  - **$r(A)=r(B)$ 只是零空间同维，绝不代表同解**：取 2 阶阵 $A=E_{11}, B=E_{22}$，均有 $r(A)=r(B)=1$，但 $\operatorname{Nul}A$ 是 $y$ 轴、$\operatorname{Nul}B$ 是 $x$ 轴，交集只有原点，既不同解也无非零公共解。

---

## 7. 矩阵多项式 $f(A)=O$ 与可交换矩阵 $AB=BA$

- **几何图像**：
  - **$f(A)=O$**：若向量 $\mathbf{x}$ 沿特征轴被 $A$ 伸缩 $\lambda$ 倍，则多项式 $f(A)$ 沿该轴伸缩 $f(\lambda)$ 倍；既然 $f(A)$ 把整个空间压成 $\mathbf{0}$，每条特征轴的伸缩倍数必满足 **$f(\lambda)=0$**。
  - **$AB=BA$**：先 $B$ 后 $A$ 等价于先 $A$ 后 $B$，意味着 **$B$ 把 $A$ 的每个特征子空间 $V_\lambda(A)$ 映回自身**（不变子空间）。当 $A$ 的每个特征子空间都只是 1 维直线时，$B$ 在每条直线上只能做伸缩——于是 $A$ 的特征轴自动成为 $B$ 的特征轴。
- **3 行严谨推导**：
  1. $f(A)=O$ 且 $A\mathbf{x}=\lambda\mathbf{x}\ (\mathbf{x}\neq\mathbf{0}) \implies \mathbf{0}=f(A)\mathbf{x}=f(\lambda)\mathbf{x} \implies \mathbf{f(\lambda)=0}$；若常数项 $c_0\neq 0$，移项提 $A$ 即直接读出 $A^{-1}$；
  2. $AB=BA$ 且 $A\boldsymbol{\xi}=\lambda\boldsymbol{\xi} \implies A(B\boldsymbol{\xi}) = B(A\boldsymbol{\xi}) = \lambda(B\boldsymbol{\xi}) \implies B\boldsymbol{\xi} \in V_\lambda(A)$；
  3. 若 $n$ 阶阵 $A$ 有 $n$ 个互异特征值，则 $\dim V_{\lambda_i}(A)=1$，故必有标量 $\mu_i$ 使 $B\boldsymbol{\xi}_i = \mu_i\boldsymbol{\xi}_i$，$n$ 个无关特征向量 $\boldsymbol{\xi}_1,\dots,\boldsymbol{\xi}_n$ 同时对角化 $A$ 与 $B$。
- **边界与反例**：
  - **$f(\lambda)=0$ 只是候选集**：$A=E$ 也满足 $A^2+A-2E=O$，但特征值只有 $1$ 没有 $-2$；若 $f(\lambda)$ 有重根（如 $(A-E)^2=O$），$A$ 未必可对角化。
  - **$AB=BA$ 逆命题与重根失效**：$B$ 可对角化推不出 $A$ 有互异特征值（反例 $A=E, B=E$）；若 $A$ 有重特征值，$V_\lambda(A)$ 至少 2 维，$B$ 在其上可为不可对角化的剪切阵（反例 $A=E, B=\begin{pmatrix}1&1\\0&1\end{pmatrix}$）。

### 真题推演 1：2019 年第 8 题

<img src="../chapters/bank/2019/q08.png?v=5185da8e636c" alt="2019 第 8 题" width="794" style="display: block; width: 49.66em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>完整推演</summary>

**答案**：**C**

- $A^2+A-2E=O \implies$ 特征值必满足 $\lambda^2+\lambda-2=(\lambda-1)(\lambda+2)=0 \implies \lambda \in \{1, -2\}$。
- 又 $|A|=\lambda_1\lambda_2\lambda_3 = 4$，在 $\{1, -2\}$ 中取 3 个数使乘积为 $4$，唯一组合为 $1, -2, -2$（一正两负）。
- $A$ 实对称，正负惯性指数为 $(p,q)=(1,2)$，故规范形为 $y_1^2 - y_2^2 - y_3^2$，选 **C**。

</details>

### 真题推演 2：2024 年第 10 题

<img src="../chapters/bank/2024/q10.png?v=afadcc2f9033" alt="2024 第 10 题" width="794" style="display: block; width: 49.66em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>完整推演与反例验证</summary>

**答案**：**B**（充分不必要条件）

- **充分性成立**：设 $A$ 有互异特征值 $\lambda_1\neq\lambda_2$ 及线性无关特征向量 $\boldsymbol{\xi}_1,\boldsymbol{\xi}_2$。由 $A(B\boldsymbol{\xi}_i)=B(A\boldsymbol{\xi}_i)=\lambda_i(B\boldsymbol{\xi}_i)$ 且每个特征子空间为 1 维直线，必存在 $\mu_i$ 使 $B\boldsymbol{\xi}_i=\mu_i\boldsymbol{\xi}_i$。故 $\boldsymbol{\xi}_1,\boldsymbol{\xi}_2$ 也是 $B$ 的 2 个线性无关特征向量，$B$ 必可对角化。
- **必要性不成立**：取 $A=E$，$B=\begin{pmatrix}1&0\\0&2\end{pmatrix}$，满足 $AB=BA$ 且 $B$ 可对角化，但 $A$ 的特征值为重根 $1,1$，不互异。

</details>

---

## 8. 乘积秩 $r(AB)$ 与低阶几何特例矩阵检验

- **几何图像**：$AB$ 的像空间是把 $\operatorname{Col}B$ 送进 $A$ 后留下的像，因此秩一方面受限于两者的最小秩，另一方面只损失了“$\operatorname{Col}B$ 掉进 $\operatorname{Nul}A$ 的维数”。
- **3 行严谨推导（Sylvester 秩不等式）**：
  1. 像空间收缩：$\operatorname{Col}(AB) \subseteq \operatorname{Col}A$ 且 $\operatorname{Row}(AB)\subseteq \operatorname{Row}B \implies \mathbf{r(AB) \le \min\{r(A), r(B)\}}$；
  2. 限制线性映射 $A|_{\operatorname{Col}B}$ 的秩-零度定理：$r(AB) = r(B) - \dim(\operatorname{Col}B \cap \operatorname{Nul}A)$；
  3. 由 $\dim(\operatorname{Col}B \cap \operatorname{Nul}A) \le \dim(\operatorname{Nul}A) = n - r(A)$，立刻得 **$\mathbf{r(A) + r(B) - n \le r(AB)}$**（$AB=O$ 即其特例）。
- **低阶几何特例矩阵库（检验抽象命题的高效探针）**：
  - $E_{11}$（向 $x$ 轴投影，幂等）、$E_{22}$（向 $y$ 轴投影，与 $E_{11}$ 正交）、$E_{12}$（把 $y$ 轴映到 $x$ 轴、其余压零，幂零）、$E_{21}$（把 $x$ 轴映到 $y$ 轴，幂零）。
  - **关键非交换对**：$E_{11}E_{12} = E_{12}$（秩 $1$），而 $E_{12}E_{11} = O$（秩 $0$），一步即可制造 $r(AB) \neq r(BA)$。

### 真题推演：2025 年第 10 题

<img src="../chapters/bank/2025/q10.png?v=49a6cb71758b" alt="2025 第 10 题" width="794" style="display: block; width: 49.66em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>完整推演（几何特例排错 + 严谨 3 行证明）</summary>

**答案**：**D**

- **低阶几何特例排 A、B、C**：取 3 阶阵 $A = E_{11}, B = E_{12}$，则 $AB = E_{12}$（秩 $1$），$BA = O$（秩 $0$），恰好满足 $r(AB)=r(BA)+1$。此时 $r(A+B)=1<3$（A 错）；$A,B$ 均不满秩（B 错）；$\mathbf{e}_3=(0,0,1)^{\mathrm{T}}$ 同时被 $A,B$ 压成 $\mathbf{0}$（C 错）。
- **D 的严谨证明**：
  1. 若 $A$ 可逆，则 $BA = A^{-1}(AB)A$ 与 $AB$ 相似，必有 $r(BA)=r(AB)$ 矛盾（$B$ 可逆同理），故 $r(A)\le 2, r(B)\le 2$；
  2. 于是 $r(AB) \le \min\{r(A),r(B)\}\le 2 \implies r(BA) = r(AB) - 1 \le 1$；
  3. 进而 $r(ABA)\le r(BA)\le 1$ 且 $r(BAB)\le r(BA)\le 1$，合并方程组秩满足 $r\!\begin{pmatrix}ABA\\BAB\end{pmatrix} \le r(ABA)+r(BAB) \le 2 < 3$，故必有**公共非零解**，**D 恒成立**。

</details>

---

## 复盘速查表（14 条核心结构关系）

| 题干抽象结构 | 几何本质与直接推论 | 关键边界 / 易错点 |
| :--- | :--- | :--- |
| $AB = O$ | $\operatorname{Col}B \subseteq \operatorname{Nul}A \implies r(A)+r(B)\le n$，$B$ 列全为 $A\mathbf{x}=\mathbf{0}$ 的解 | 不推 $BA=O$，也不推 $A=O$ 或 $B=O$ |
| $A^2 = O\ (A\neq O)$ | 幂零坍塌：$r(A)\le\lfloor n/2\rfloor$；特征值全 $0$；必不可对角化 | 特征子空间 $\operatorname{Nul}A$ 维数是 $n-r(A)$，不是 $1$ |
| $A(A-aE)=O\ (a\neq 0)$ | 缩放投影：$r(A)+r(A-aE)=n$；特征值仅 $0,a$；必可对角化 | 要求 $a\neq 0$，$a=0$ 时退化为幂零 |
| $r(A)=1$ | 空间压到一条线 $A=\boldsymbol{\alpha}\boldsymbol{\beta}^{\mathrm{T}}$；特征值 $\operatorname{tr}(A),0,\dots,0$；$A^k=[\operatorname{tr}(A)]^{k-1}A$ | 可对角化 $\iff \operatorname{tr}(A)\neq 0$ |
| $r(A)=0$ | 整个空间压到原点 $\iff A=O$ | 唯一秩为 $0$ 的矩阵即零矩阵 |
| $B$ 可由 $A$ 列线性表出 | $B=AC \implies r(B)\le r(A)$，$r(A,B)=r(A)$，$\operatorname{Nul}(A^{\mathrm{T}})\subseteq\operatorname{Nul}(B^{\mathrm{T}})$ | 勿混淆 $r(A,AB)=r(A)$ 与 $r(A,BA)$ |
| 向量组 $A,B$ 等价 | 张成同一子空间 $\iff r(A)=r(B)=r(A,B)$ | 仅 $r(A)=r(B)$ 只是同维，未必等价 |
| $A^*$ 的秩阶梯 | $AA^*=|A|E$：$r(A)=n\to n$；$n-1\to 1$（且 $A^*A=O$）；$\le n-2\to 0$ | $A_{ij}\neq 0$ 锁定去掉第 $j$ 列后其余 $n-1$ 列无关 |
| $A^{\mathrm{T}}A$ 与 $AA^{\mathrm{T}}$ | 长度平方：与 $A$ 同零空间、同秩；$A^{\mathrm{T}}A=O\iff A=O$；半正定 | 依赖**实矩阵**；$A^2$ 可降秩而 $A^{\mathrm{T}}A$ 不降秩 |
| $A\mathbf{x}=\mathbf{0}$ 与 $B\mathbf{x}=\mathbf{0}$ 同解 | 零空间相等 $\iff r(A)=r(B)=r\!\begin{pmatrix}A\\B\end{pmatrix}$；特例 $BA\mathbf{x}=\mathbf{0}$ 同解 $\iff r(BA)=r(A)$ | 秩相等绝不推同解 |
| 两齐次方程组公共非零解 | 零空间交非零 $\iff r\!\begin{pmatrix}A\\B\end{pmatrix}<n$（$r(A)+r(B)<n$ 时必成立） | 联立矩阵是**竖直拼接**而非水平拼接 |
| $f(A)=O$ | 特征值必满足 $f(\lambda)=0$；常数项非零时移项提 $A$ 可求 $A^{-1}$ | 根只是候选集；有重根时未必可对角化 |
| $AB=BA$ | $B$ 保持 $A$ 的特征子空间不变；$A$ 有 $n$ 个互异特征值 $\implies B$ 可对角化 | 逆命题不成立；$A$ 有重根时 $B$ 可不可对角化 |
| 乘积秩 $r(AB)$ | $r(A)+r(B)-n \le r(AB) \le \min\{r(A),r(B)\}$ | 抽象秩选择题优先用 $E_{11},E_{12},E_{21},E_{22}$ 检验 |

---

[« 上一篇：二次曲面与惯性定理](04-quadratic-forms-inertia.md)　　[返回总览](README.md)　　[下一篇：中文题干 → 数学表达式全链路翻译字典 »](06-chinese-to-math-translation.md)
