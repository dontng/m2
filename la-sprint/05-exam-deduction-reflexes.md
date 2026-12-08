[« 上一篇：二次曲面与惯性定理](04-quadratic-forms-inertia.md)　　[返回总览](README.md)

# 05 · 真题高频抽象表达的几何与结构翻译

> 考研数二线代选填题经常不给具体数字，而是给一句抽象关系（如 $AB=O$、$r(A)=1$、线性表出、$A^*$、$A^{\mathrm{T}}A$、$f(A)=O$）。**如果纯靠代数硬凑很容易卡壳，但只要先看一眼它在空间变换里长什么样，背后的推论就会自然流出来**。

---

## 1. 矩阵相乘得零：$AB = O$、$A^2 = O$、$A(A-aE)=O$

**几何图像**：复合变换 $AB = O$ 意味着——经过 $B$ 变换后的整个像空间（$\operatorname{Col} B$），全部落进了 $A$ 的零空间（$\operatorname{Nul} A$）里，被 $A$ 一锅端压成 $\mathbf{0}$。

**顺理成章推出的结论**：
1. **$B$ 的每一列都是 $A\mathbf{x}=\mathbf{0}$ 的解**；
2. 像空间维数不超过零空间维数：$r(B) \le n - r(A) \iff \mathbf{r(A) + r(B) \le n}$；
3. **特例 $A^2 = O$（幂零）**：把 $B$ 换成 $A$，立刻得 **$r(A) \le \lfloor n/2 \rfloor$**；且特征值必全为 $0$（$A\mathbf{x}=\lambda\mathbf{x} \Rightarrow 0=A^2\mathbf{x}=\lambda^2\mathbf{x}$）。若 $A\neq O$，则它必**不可对角化**（若可对角化则 $A=POP^{-1}=O$ 矛盾）；
4. **特例 $A^2 = A$（或 $A(A-aE)=O$）**：几何上是投影变换，$r(A)+r(A-aE)=n$，特征值只取 $0$ 或 $a$，且**必可对角化**。

### 真题对照：2026 年第 10 题

<img src="../chapters/bank/2026/q10.png" alt="2026 第 10 题" width="655" style="display: block; width: 40.94em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>解析</summary>

**答案**：**D**（选错误的）

- 移项恰好配成 $(A-B)^2 = A^2 - AB - BA + B^2 = O$。记 $C = A - B \neq O$（3 阶），则 $C^2 = O$。
- 由上面的几何结构：
  - $C^3 = C\cdot C^2 = O$（A 对）；
  - 特征值全为 $0$（B 对）；
  - $C\neq O$ 不可对角化，故 $A,B$ 不能同为对角阵（C 对）；
  - $r(C) \le \lfloor 3/2 \rfloor = 1$ 且 $C\neq O \implies r(C)=1$，零空间维数为 $3 - 1 = 2$，即 $C$ 有 **2 个**线性无关特征向量，不是 1 个，故 **D 错**。

</details>

---

## 2. 秩为 1（$r(A)=1$）与秩为 0（$r(A)=0$）

**几何图像**：
- **$r(A)=1$**：$A$ 把整个 $n$ 维空间压扁到**同一条直线** $\boldsymbol{\alpha}$ 上，因此每列都是 $\boldsymbol{\alpha}$ 的倍数，可写成 **$A = \boldsymbol{\alpha}\boldsymbol{\beta}^{\mathrm{T}}$**。
  - $n-1$ 个维度被压成 $0 \implies$ 有 $n-1$ 个 $0$ 特征值；
  - 直线 $\boldsymbol{\alpha}$ 自身被拉伸的倍数是 $A\boldsymbol{\alpha} = \boldsymbol{\alpha}(\boldsymbol{\beta}^{\mathrm{T}}\boldsymbol{\alpha}) = \operatorname{tr}(A)\boldsymbol{\alpha}$，因此特征值为 **$\operatorname{tr}(A), 0, \dots, 0$**；
  - 连续作用两次：$A^2 = \boldsymbol{\alpha}(\boldsymbol{\beta}^{\mathrm{T}}\boldsymbol{\alpha})\boldsymbol{\beta}^{\mathrm{T}} = \operatorname{tr}(A)A$，故 $A^k = [\operatorname{tr}(A)]^{k-1}A$；
  - 可对角化 $\iff \operatorname{tr}(A) \neq 0$（否则 $A^2=O$，变成不可对角化的幂零阵）。
- **$r(A)=0$**：整个空间都被压到原点 $\iff$ **$A = O$**。

---

## 3. 线性表出与向量组等价

**几何图像**：向量组 $B$ 可由向量组 $A$ 线性表出 $\iff$ $B$ 的所有列向量都落在 $A$ 的列空间里 $\iff$ 存在矩阵 $C$ 使 **$B = AC$**。

**自然推论**：
- $r(B) \le r(A)$，且添加 $B$ 不会撑大 $A$ 的列空间：$r(A) = r(A, B)$；
- 两边转置 $B^{\mathrm{T}} = C^{\mathrm{T}}A^{\mathrm{T}} \implies A^{\mathrm{T}}\mathbf{x}=\mathbf{0}$ 的解全是 $B^{\mathrm{T}}\mathbf{x}=\mathbf{0}$ 的解；
- 向量组 $A, B$ 等价 $\iff$ 张成同一个子空间 $\iff r(A)=r(B)=r(A,B)$。

---

## 4. 伴随矩阵 $A^*$：核心等式与秩阶梯

伴随矩阵的一切性质都来自一条等式：**$AA^* = A^*A = |A|E$**。
按 $r(A)$ 分类看 $A^*$ 的秩：
- $r(A) = n$：$|A|\neq 0$，$A^* = |A|A^{-1}$ 可逆 $\implies r(A^*) = n$；
- $r(A) = n-1$：$|A|=0 \Rightarrow AA^*=O \Rightarrow r(A^*)\le n-(n-1)=1$；又至少有一个 $n-1$ 阶子式非零（$A^*\neq O$），故 **$r(A^*) = 1$**；
- $r(A) \le n-2$：所有 $n-1$ 阶子式全为 $0 \implies A^*=O \implies$ **$r(A^*) = 0$**。

### 真题对照 1：2019 年第 7 题

<img src="../chapters/bank/2019/q07.png" alt="2019 第 7 题" width="707" style="display: block; width: 44.19em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>解析</summary>

**答案**：**A**

- 4 阶矩阵，$A\mathbf{x}=\mathbf{0}$ 零空间维数为 $2 \implies r(A) = 4 - 2 = 2 \le 4 - 2 \implies r(A^*) = 0$，选 **A**。

</details>

---

### 真题对照 2：2020 年第 7 题

<img src="../chapters/bank/2020/q07.png" alt="2020 第 7 题" width="708" style="display: block; width: 44.22em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>解析</summary>

**答案**：**C**

- $|A|=0$ 且 $A_{12}\neq 0 \implies r(A)=3 \implies r(A^*)=1$，故 $A^*\mathbf{x}=\mathbf{0}$ 的零空间是 $4-1=3$ 维的。
- 由 $A^*A = |A|E = O$，$A$ 的 4 个列向量 $\boldsymbol{\alpha}_1,\boldsymbol{\alpha}_2,\boldsymbol{\alpha}_3,\boldsymbol{\alpha}_4$ 全是 $A^*\mathbf{x}=\mathbf{0}$ 的解。
- $A_{12}\neq 0$ 是划去第 1 行、**第 2 列**后的 3 阶子式非零，说明剩下的 $\boldsymbol{\alpha}_1,\boldsymbol{\alpha}_3,\boldsymbol{\alpha}_4$ 线性无关，正好张成整个 3 维解空间，选 **C**。

</details>

---

### 真题对照 3：2024 年第 9 题

<img src="../chapters/bank/2024/q09.png" alt="2024 第 9 题" width="681" style="display: block; width: 42.56em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>解析</summary>

**答案**：**D**

- 展开得 $A^2 = AA^* = |A|E$。
- 若 $r(A)=4$（$A$ 可逆），左乘 $A^{-1}$ 得 $A=A^*$，与题设矛盾；若 $r(A)=0$，则 $A=A^*=O$，也矛盾。
- 其余情况均有 $|A|=0$，代入得 $A^2 = O$。对 4 阶幂零阵，$r(A) \le 4/2 = 2$，故 $r(A)$ 只能为 $1$ 或 $2$，选 **D**。

</details>

---

## 5. $A^{\mathrm{T}}A$ 与 $AA^{\mathrm{T}}$：几何上就是“长度平方”

如果 $A^{\mathrm{T}}A\mathbf{x}=\mathbf{0}$，两边左乘 $\mathbf{x}^{\mathrm{T}}$ 得 $\|A\mathbf{x}\|^2 = \mathbf{x}^{\mathrm{T}}A^{\mathrm{T}}A\mathbf{x} = 0 \implies A\mathbf{x}=\mathbf{0}$。

这一步就推出全部四条性质：
1. **$A^{\mathrm{T}}A\mathbf{x}=\mathbf{0}$ 与 $A\mathbf{x}=\mathbf{0}$ 同解**（零空间完全相同）；
2. 零空间维数相同 $\implies$ **$r(A^{\mathrm{T}}A) = r(AA^{\mathrm{T}}) = r(A)$**；
3. $A^{\mathrm{T}}A = O \iff A = O$（每列长度平方都为 $0$）；
4. $\mathbf{x}^{\mathrm{T}}(A^{\mathrm{T}}A)\mathbf{x} = \|A\mathbf{x}\|^2 \ge 0$，天然半正定（满秩时正定）。

---

## 6. 同解、矩阵多项式与低阶特例验证

1. **同解**：$A\mathbf{x}=\mathbf{0}$ 与 $B\mathbf{x}=\mathbf{0}$ 同解 $\iff$ 零空间相同 $\iff r(A)=r(B)=r\!\begin{pmatrix}A\\B\end{pmatrix}$；特例：$A\mathbf{x}=\mathbf{0}$ 与 $BA\mathbf{x}=\mathbf{0}$ 同解 $\iff r(BA)=r(A)$。
2. **矩阵多项式 $f(A)=O$**：沿任意特征轴 $A\mathbf{x}=\lambda\mathbf{x}$ 必有 $f(\lambda)=0$（锁定特征值候选集）；常数项非零时移项提 $A$ 还能直接读出 $A^{-1}$。
3. **抽象乘积秩（如 $r(AB)$ 与 $r(BA)$）**：遇到高度抽象的秩关系选择题，除了从像空间/零空间推演外，用最简的 2 阶或 3 阶秩 1 矩阵（如 $E_{11}, E_{12}$）做具体几何检验，往往最直观。

### 真题对照 1：2019 年第 8 题

<img src="../chapters/bank/2019/q08.png" alt="2019 第 8 题" width="708" style="display: block; width: 44.28em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>解析</summary>

**答案**：**C**

- $A^2+A-2E=O \implies$ 特征值满足 $\lambda^2+\lambda-2=0 \implies \lambda \in \{1, -2\}$。
- 又 $|A|=\lambda_1\lambda_2\lambda_3 = 4$，三个特征值只能是 $1, -2, -2$（一正两负），故规范形为 $y_1^2 - y_2^2 - y_3^2$，选 **C**。

</details>

---

### 真题对照 2：2025 年第 10 题

<img src="../chapters/bank/2025/q10.png" alt="2025 第 10 题" width="436" style="display: block; width: 27.28em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>解析</summary>

**答案**：**D**

- 令 3 阶矩阵 $A = E_{11}$（向 $x$ 轴投影），$B = E_{12}$（把 $y$ 轴映到 $x$ 轴，其余压成 $0$）。
- 验证：$AB = E_{12}$（秩 $1$），$BA = O$（秩 $0$），满足 $r(AB) = r(BA) + 1$。
- 立刻看出：$A+B$ 秩为 $1$（A 错）；$A,B$ 均不满秩（B 错）；$\mathbf{e}_3=(0,0,1)^{\mathrm{T}}$ 同时被 $A,B$ 压成 $\mathbf{0}$（C 错），故唯一正确项为 **D**。

</details>

---

## 复盘速查表（12 条核心结构关系）

| 题干结构 | 几何本质 / 直接推论 |
| :--- | :--- |
| $AB = O$ | $\operatorname{Col}B \subseteq \operatorname{Nul}A \implies r(A)+r(B)\le n$，$B$ 的列全是 $A\mathbf{x}=\mathbf{0}$ 的解 |
| $A^2 = O\ (A\neq O)$ | $r(A)\le\lfloor n/2\rfloor$；特征值全为 $0$；不可对角化 |
| $A^2 = A$（或 $A(A-aE)=O$） | 投影变换；$r(A)+r(A-aE)=n$；特征值仅 $0,a$；必可对角化 |
| $r(A) = 1$ | 空间压到一条线 $A=\boldsymbol{\alpha}\boldsymbol{\beta}^{\mathrm{T}}$；特征值 $\operatorname{tr}(A),0,\dots,0$；$A^k=[\operatorname{tr}(A)]^{k-1}A$ |
| $r(A) = 0$ | 整个空间压到原点 $\iff A=O$ |
| $B$ 可由 $A$ 的列线性表出 | $B=AC \implies r(B)\le r(A)$，$r(A)=r(A,B)$，$A^{\mathrm{T}}\mathbf{x}=\mathbf{0}$ 的解 $\subseteq B^{\mathrm{T}}\mathbf{x}=\mathbf{0}$ 的解 |
| $A^*$ 的秩 | $r(A)=n \to n$；$r(A)=n-1 \to 1$（且 $A^*A=O$）；$r(A)\le n-2 \to 0$ |
| $A^{\mathrm{T}}A$ / $AA^{\mathrm{T}}$ | 长度平方；$r(A^{\mathrm{T}}A)=r(AA^{\mathrm{T}})=r(A)$；$A^{\mathrm{T}}A=O\iff A=O$；天然半正定 |
| $A\mathbf{x}=\mathbf{0}$ 与 $BA\mathbf{x}=\mathbf{0}$ 同解 | 零空间未变大 $\iff r(BA)=r(A)$ |
| $f(A)=O$ | 特征值必满足 $f(\lambda)=0$ |
| $AB=C$（行关系） | $A$ 的行线性关系原封不动传给 $C$ |
| 二次型平方和但线性型相关 | 变换把空间压扁了（不可逆），禁直接数 $(p,q)$，先代入消元降维 |

---

[« 上一篇：二次曲面与惯性定理](04-quadratic-forms-inertia.md)　　[返回总览](README.md)
