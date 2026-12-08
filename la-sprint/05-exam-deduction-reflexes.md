[« 上一关：二次型与正负惯性指数](04-quadratic-forms-inertia.md)　　[返回线代小灶总览](README.md)

# 第 5 关：真题高频「条件 → 结论」推导条件反射手册

> **为什么专门写这一篇？**  
> 考场上**根本没有时间现推**！考研数二线代选填题（尤其是 Q8、Q9、Q10）最爱考的不是算数字，而是给你一句抽象条件（比如 $AB=O$、$r(A)=1$、$B$ 可由 $A$ 线性表出、$A^2+A=2E$、$r(A^*)$），看你能不能 **3 秒内把背后隐藏的 3–4 条结论全部抖出来**。  
> **用法**：每条先看懂 **3 行极简推导**（消除陌生感、不再死记硬背），然后把**【考场直接用】**练成条件反射，最后刷文末的**15 条闪电自测表**，刷 3 遍彻底习惯！

---

## 总索引：历年真题最爱考的 8 大条件反射

| 编号 | 题干看到什么（触发器） | 第一反应立刻抖出什么结论 | 历年高频真题 |
| :---: | :--- | :--- | :--- |
| **反射 1** | **相乘得零**：$AB=O$、$A^2=O$、$A(A-E)=O$ | $B$ 的列全是 $Ax=0$ 的解；**$r(A)+r(B)\le n$**；$A^2=O\Rightarrow r(A)\le\frac{n}{2}$ 且特征值全 $0$ | `2024-9` `2026-10` `2020-7` |
| **反射 2** | **秩为 1**（$r(A)=1$）与 **秩为 0**（$r(A)=0$） | $r(A)=1\iff A=\boldsymbol{\alpha}\boldsymbol{\beta}^T$，特征值 $\operatorname{tr}(A),0,\dots,0$，$A^k=[\operatorname{tr}(A)]^{k-1}A$；$r(A)=0\iff A=O$ | `2024-22` `2026-16` `2014-23` |
| **反射 3** | **可线性表出** / 向量组等价 | 立刻写 **$B=AC$** $\Rightarrow r(B)\le r(A)$；转置 $B^T=C^TA^T \Rightarrow A^Tx=0$ 的解全是 $B^Tx=0$ 的解 | `2021-9` `2022-10` `2023-10` |
| **反射 4** | **伴随矩阵 $A^*$** | 核心等式 **$AA^*=A^*A=|A|E$** + **秩阶梯 $n \to 1 \to 0$** | `2019-7` `2020-7` `2023-8` `2024-9` |
| **反射 5** | **$A^TA$ / $AA^T$** | **$r(A^TA)=r(AA^T)=r(A)$**；$A^TA=O\iff A=O$；$A^TAx=0\iff Ax=0$；天然半正定 | `2018-8` `2026-16` |
| **反射 6** | **方程组同解 / 公共解** | 同解 $\iff r(A)=r(B)=r\!\begin{pmatrix}A\\B\end{pmatrix}$；$Ax=0$ 与 $BAx=0$ 同解 $\iff r(A)=r(BA)$ | `2021-9` `2024-22` `2025-16` |
| **反射 7** | **矩阵多项式 $f(A)=O$** | 特征值必满足 **$f(\lambda)=0$**；拆成 $(A-aE)(A-bE)=O$ 既能求逆又能锁特征值 | `2019-8` `2026-10` |
| **反射 8** | **初等变换 / 乘积降秩 $r(AB)$** | **左行右列**；行变换保列线性关系；$r(AB)\le\min(r(A),r(B))$；构造 2/3 阶 $E_{ij}$ 特例秒排 | `2025-9` `2025-10` `2026-9` |

---

## 反射 1：矩阵相乘得零（$AB = O$、$A^2 = O$、$A(A-E)=O$）

### 为什么？（3 行极简推导，看一遍就忘不了）
1. 把 $B$ 按列拆开 $B=(\boldsymbol{\beta}_1,\dots,\boldsymbol{\beta}_s)$，则 $AB = (A\boldsymbol{\beta}_1,\dots,A\boldsymbol{\beta}_s) = O \iff$ **$B$ 的每一列 $\boldsymbol{\beta}_i$ 都是齐次方程 $A\mathbf{x}=\mathbf{0}$ 的解**！
2. 既然 $B$ 的所有列都落在 $A\mathbf{x}=\mathbf{0}$ 的解空间里，那么 $B$ 的列空间维数 $r(B)$ 不可能超过解空间维数 $n - r(A)$：
   $$r(B) \le n - r(A) \iff \mathbf{r(A) + r(B) \le n}$$
3. **特例 $A^2 = O$（幂零阵）**：把 $B$ 换成 $A$，立刻得 **$2r(A) \le n \implies r(A) \le \dfrac{n}{2}$**！而且对任意特征值 $A\mathbf{x}=\lambda\mathbf{x}$，两边再乘 $A$ 得 $0 = A^2\mathbf{x} = \lambda^2\mathbf{x} \implies$ **$\lambda = 0$（只有零特征值）**！
4. **特例 $A^2 = A \iff A(E-A)=O$（幂等阵）**：一方面 $r(A)+r(E-A)\le n$，另一方面 $r(A)+r(E-A)\ge r(A+(E-A))=r(E)=n$，两头夹死得 **$r(A) + r(E-A) = n$**！（同理 $A(A-aE)=O$ 也有 $r(A)+r(A-aE)=n$，且**必可相似对角化**！）

### 【考场直接拿来用】
- 看到 **$AB = O$**（$A_{m\times n}, B_{n\times s}$）$\longrightarrow$ 立刻写：**$r(A)+r(B)\le n$**，且 **$B$ 的列全是 $A\mathbf{x}=\mathbf{0}$ 的解**。
- 看到 **$A^2 = O$**（且 $A\neq O$）$\longrightarrow$ 立刻写：**① $r(A)\le \lfloor n/2\rfloor$；② 特征值全为 $0$；③ 不可相似对角化**（若可对角化则 $A=P O P^{-1}=O$ 矛盾）；④ $A\mathbf{x}=\mathbf{0}$ 至少有 $n - r(A) \ge \lceil n/2\rceil$ 个线性无关解（也就是至少这么多线性无关特征向量）！
- 看到 **$A(A-aE)=O$**（$a\neq 0$）$\longrightarrow$ 立刻写：**① $r(A)+r(A-aE)=n$；② 特征值只能取 $0$ 或 $a$；③ 必可相似对角化！**

### 真题直击：2026 年第 10 题（一眼看出 $(A-B)^2=O$ 秒杀）

<img src="../chapters/bank/2026/q10.png" alt="2026 第 10 题" width="655" style="display: block; width: 40.94em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>点击核对反射链路（20 秒秒杀）</summary>

- **答案**：**D**（选错误的）
- **条件反射直接触发**：
  1. 移项配方：$A^2 - AB - BA + B^2 = O$？注意 $AB\neq BA$ 时不能直接写 $(A-B)^2$，但原式是 $AB+BA=A^2+B^2 \iff (A-B)^2 = A^2 - AB - BA + B^2 = O$！**刚好能配成 $(A-B)^2 = O$！**
  2. 令 $C = A - B \neq O$（3 阶矩阵），满足 **$C^2 = O$**！
  3. 立刻抖出反射 1 全部结论：
     - $C^3 = C\cdot C^2 = O$ $\implies$ **A 对**；
     - 特征值全为 $0$ $\implies$ **B 对**；
     - $C\neq O$ 不可对角化，若 $A,B$ 都是对角阵则 $C$ 也是对角阵必为 $O$ 矛盾 $\implies$ **C 对**；
     - $r(C) \le \lfloor 3/2 \rfloor = 1$ 且 $C\neq O \implies r(C) = 1 \implies$ $0$ 特征值对应的线性无关特征向量有 **$3 - r(C) = 2$ 个**，不是 1 个！**D 错，秒选 D！**

</details>

---

## 反射 2：秩为 1（$r(A) = 1$）与 秩为 0（$r(A) = 0$）

### 为什么？（3 行极简推导）
1. **$r(A) = 1$**：所有列都成比例，意味着每一列都是某个非零列向量 $\boldsymbol{\alpha}$ 的倍数 $b_j\boldsymbol{\alpha}$，拼起来就是：
   $$A = \boldsymbol{\alpha}\boldsymbol{\beta}^T \quad (\boldsymbol{\alpha}, \boldsymbol{\beta} \text{ 为非零列向量})$$
2. 平方一下（利用乘法结合律，把中间的 $\boldsymbol{\beta}^T\boldsymbol{\alpha}$ 缩成一个**纯数字** $k = \operatorname{tr}(A)$！）：
   $$A^2 = (\boldsymbol{\alpha}\boldsymbol{\beta}^T)(\boldsymbol{\alpha}\boldsymbol{\beta}^T) = \boldsymbol{\alpha}(\boldsymbol{\beta}^T\boldsymbol{\alpha})\boldsymbol{\beta}^T = (\boldsymbol{\beta}^T\boldsymbol{\alpha})A = \operatorname{tr}(A)\cdot A$$
3. 零空间维数 $n-1 \implies$ 有 $n-1$ 个 $0$ 特征值，剩下最后一个靠迹读出为 $\operatorname{tr}(A)$！
4. **$r(A) = 0$**：只有零矩阵的秩才是 $0$！所以 **$r(A)=0 \iff A=O$**（考研用来把“秩为 0”直接翻译成“矩阵等于零”，或者反过来证两矩阵相等）。

### 【考场直接拿来用】
- 看到 **$r(A) = 1$**（$n$ 阶）$\longrightarrow$ 立刻写出 **4 连击**：
  1. **$A = \boldsymbol{\alpha}\boldsymbol{\beta}^T$**；
  2. **$A^2 = \operatorname{tr}(A)A$**，$A^k = [\operatorname{tr}(A)]^{k-1}A$（求高次幂直接秒！）；
  3. 特征值直接是 **$\operatorname{tr}(A),\ 0,\ \dots,\ 0$**；
  4. **$A$ 可相似对角化 $\iff \operatorname{tr}(A) \neq 0$**（若 $\operatorname{tr}(A)=0$ 则 $A^2=O$ 不可对角化！）。
- 看到 **$r(A) = 0$** $\longrightarrow$ 立刻翻译为 **$A = O$**！

---

## 反射 3：可线性表出 / 向量组等价

### 为什么？（3 行极简推导）
1. “向量组 $\boldsymbol{\beta}_1,\dots,\boldsymbol{\beta}_s$ 可由 $\boldsymbol{\alpha}_1,\dots,\boldsymbol{\alpha}_m$ 线性表出” $\iff$ 存在矩阵 $C$ 使得 **$B = AC$**。
2. 直接套秩不等式：**$r(B) = r(AC) \le r(A)$**（小弟的秩不能大于大哥！）。
3. 两边取转置得 **$B^T = C^T A^T$** $\implies$ 若 $A^T\mathbf{x}=\mathbf{0}$，两边左乘 $C^T$ 得 $B^T\mathbf{x}=\mathbf{0}$（即 **$A^T\mathbf{x}=\mathbf{0}$ 的解全是 $B^T\mathbf{x}=\mathbf{0}$ 的解**！）。
4. 特别地，“**唯一**线性表出” $\iff$ $AC=B$ 有唯一解 $\iff$ **$\boldsymbol{\alpha}_1,\dots,\boldsymbol{\alpha}_m$ 线性无关**（且 $r(A)=r(A,B)$）。

### 【考场直接拿来用】
- 看到 **“$B$ 可由 $A$ 线性表出”** $\longrightarrow$ ① 写 **$B = AC$**；② **$r(B) \le r(A)$**；③ **$r(A) = r(A, B)$**；④ **$A^T\mathbf{x}=\mathbf{0}$ 的解 $\subseteq B^T\mathbf{x}=\mathbf{0}$ 的解**（直接秒 `2021-9`！）。
- 看到 **“向量组 $A$ 与 $B$ 等价”** $\longrightarrow$ 互相可表出 $\iff$ **$r(A) = r(B) = r(A, B)$**！
- 看到 **“以少表多”**（比如 3 个向量线性表出 4 个向量）$\longrightarrow$ 多的那组**必线性相关**！

---

## 反射 4：伴随矩阵 $A^*$（核心等式 + 秩阶梯）

### 为什么？（3 行极简推导）
1. 伴随矩阵的唯一祖宗公式：**$AA^* = A^*A = |A|E$**。
2. 当 $|A|\neq 0$（即 $r(A)=n$）：$A^* = |A|A^{-1}$ 显然可逆，$r(A^*)=n$。
3. 当 $r(A) = n-1$：此时 $|A|=0 \implies AA^*=O \implies r(A^*)\le n - r(A) = 1$；但 $r(A)=n-1$ 说明至少有一个 $n-1$ 阶子式非零，即 $A^*$ 至少有一个元素非零（$A^*\neq O$），故 **$r(A^*)=1$**！
4. 当 $r(A) \le n-2$：所有 $n-1$ 阶子式全为 $0 \implies A^* = O \implies$ **$r(A^*)=0$**！

### 【考场直接拿来用】
- **伴随秩阶梯**（$n$ 阶矩阵 $A$，考场 1 秒反射）：
  $$r(A^*) = \begin{cases} n, & r(A) = n \\ 1, & r(A) = n-1 \\ 0, & r(A) \le n-2 \end{cases}$$
- **两道神级高频推论**：
  - 看到 **$A$ 不可逆且某个代数余子式 $A_{ij}\neq 0$** $\longrightarrow$ 立刻断定 **$r(A)=n-1$** 且 **$r(A^*)=1$**，进而 $A^*A=O$ 说明 **$A$ 的列全是 $A^*\mathbf{x}=\mathbf{0}$ 的解**（直接秒 `2020-7`！）。
  - 看到 **$A^*$ 参与相乘或化简** $\longrightarrow$ 第一反应两边乘 $A$ 用 **$AA^*=|A|E$** 把 $A^*$ 消灭掉！

### 真题直击 1：2019 年第 7 题（秩阶梯 5 秒秒杀）

<img src="../chapters/bank/2019/q07.png" alt="2019 第 7 题" width="707" style="display: block; width: 44.19em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>点击核对 5 秒秒杀</summary>

- **答案**：**A**（$0$）
- **条件反射**：$4$ 阶矩阵，$A\mathbf{x}=\mathbf{0}$ 基础解系有 $2$ 个向量 $\implies r(A) = 4 - 2 = 2 \le 4 - 2 \implies$ 直接落入伴随秩阶梯第三档 **$r(A^*)=0$**，选 **A**！

</details>

---

### 真题直击 2：2020 年第 7 题（伴随 + $A^*A=O$ 组合拳）

<img src="../chapters/bank/2020/q07.png" alt="2020 第 7 题" width="708" style="display: block; width: 44.22em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>点击核对 20 秒秒杀</summary>

- **答案**：**C**
- **条件反射连招**：
  1. $A$ 不可逆（$|A|=0$）且 $A_{12}\neq 0 \implies r(A)=3 \implies$ **$r(A^*)=1$** $\implies A^*\mathbf{x}=\mathbf{0}$ 的基础解系有 **$4 - 1 = 3$ 个线性无关向量**。
  2. 由 $A^*A = |A|E = O$（反射 1），**$A$ 的 4 个列向量 $\boldsymbol{\alpha}_1,\boldsymbol{\alpha}_2,\boldsymbol{\alpha}_3,\boldsymbol{\alpha}_4$ 全是 $A^*\mathbf{x}=\mathbf{0}$ 的解**！
  3. 挑哪 3 个线性无关？看题干给的 **$A_{12}\neq 0$**——它是划去第 1 行、**第 2 列**后剩下的 3 阶子式非零！说明剩下的第 1、3、4 列 **$\boldsymbol{\alpha}_1,\boldsymbol{\alpha}_3,\boldsymbol{\alpha}_4$ 必线性无关**！秒选 **C**！

</details>

---

### 真题直击 3：2024 年第 9 题（反射 1 + 反射 4 终极连招）

<img src="../chapters/bank/2024/q09.png" alt="2024 第 9 题" width="681" style="display: block; width: 42.56em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>点击核对 25 秒秒杀</summary>

- **答案**：**D**（$1$ 或 $2$）
- **条件反射连招**：
  1. 展开 $A(A-A^*)=O \implies$ **$A^2 = AA^* = |A|E$**！
  2. 查 $r(A)$ 的 5 种可能（$0, 1, 2, 3, 4$）：
     - 若 $r(A)=4$（$A$ 可逆）：原式左乘 $A^{-1}$ 得 $A - A^* = O \implies A=A^*$，与 $A\neq A^*$ 矛盾！**排掉 4**。
     - 若 $r(A)=0$：则 $A=O \implies A^*=O \implies A=A^*$，矛盾！**排掉 0**（直接杀掉 A）。
     - 剩下 $r(A) \in \{1, 2, 3\}$ 时均有 $|A| = 0$，代回 $A^2 = |A|E$ 得 **$A^2 = O$**！
  3. 触发反射 1（$4$ 阶幂零阵 $A^2=O$）：**$r(A) \le \dfrac{4}{2} = 2$**！立刻**排掉 3**（杀掉 B、C），只剩 **$1$ 或 $2$**，秒选 **D**！

</details>

---

## 反射 5：$A^TA$ 与 $AA^T$ 的四大外挂

### 为什么？（2 行极简推导）
如果 $A^TA\mathbf{x}=\mathbf{0}$，两边左乘 $\mathbf{x}^T$ 得 $\mathbf{x}^T A^T A\mathbf{x} = (A\mathbf{x})^T(A\mathbf{x}) = \|A\mathbf{x}\|^2 = 0 \implies A\mathbf{x}=\mathbf{0}$！反之显然。

### 【考场直接拿来用】
1. **$A^TA\mathbf{x}=\mathbf{0}$ 与 $A\mathbf{x}=\mathbf{0}$ 同解**；
2. **$r(A^TA) = r(AA^T) = r(A)$**（求 $A^TA$ 或 $AA^T$ 的秩，**绝不要把矩阵乘出来**，直接看 $A$ 的秩！直接秒 `2026-16`）；
3. **$A^TA = O \iff A = O$**（实矩阵专享，因为对角线就是各列长度平方和！）；
4. **$A^TA$ 和 $AA^T$ 天然实对称半正定**（特征值全 $\ge 0$，负惯性指数 $q=0$；满秩时直接正定！）。

---

## 反射 6：方程组同解 / 公共解

### 【考场直接拿来用】
- **$A\mathbf{x}=\mathbf{0}$ 的解全是 $B\mathbf{x}=\mathbf{0}$ 的解** $\iff B$ 的行可由 $A$ 的行线性表出 $\iff r\!\begin{pmatrix}A\\B\end{pmatrix} = r(A)$。
- **$A\mathbf{x}=\mathbf{0}$ 与 $B\mathbf{x}=\mathbf{0}$ 同解** $\iff r(A) = r(B) = r\!\begin{pmatrix}A\\B\end{pmatrix}$。
- **高频特例（2024-22 必杀）**：因为 $A\mathbf{x}=\mathbf{0}$ 的解天然全是 $BA\mathbf{x}=\mathbf{0}$ 的解，所以：
  $$A\mathbf{x}=\mathbf{0} \text{ 与 } BA\mathbf{x}=\mathbf{0} \text{ 同解} \iff \mathbf{r(BA) = r(A)}$$

---

## 反射 7：矩阵多项式 $f(A) = O$（锁特征值 + 求逆）

### 为什么？（2 行极简推导）
设 $A\mathbf{x}=\lambda\mathbf{x}\ (\mathbf{x}\neq\mathbf{0})$，把 $f(A)\mathbf{x}=f(\lambda)\mathbf{x}=\mathbf{0}$，因 $\mathbf{x}\neq\mathbf{0}$，必有 **$f(\lambda)=0$**！

### 【考场直接拿来用】
- 看到 **$A^2 + aA + bE = O$**：
  1. **锁特征值候选集**：$A$ 的每个特征值 $\lambda$ 必满足 $\lambda^2 + a\lambda + b = 0$；
  2. **求逆矩阵秒杀**（当 $b\neq 0$）：移项提 $A$ 得 $A\left(-\frac{1}{b}(A+aE)\right) = E \implies A^{-1} = -\frac{1}{b}(A+aE)$；
  3. **结合实对称阵 + $|A|$ 或 $\operatorname{tr}(A)$**：瞬间确定各特征值的重数与二次型规范形！

### 真题直击：2019 年第 8 题（15 秒锁定规范形）

<img src="../chapters/bank/2019/q08.png" alt="2019 第 8 题" width="708" style="display: block; width: 44.28em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>点击核对 15 秒秒杀</summary>

- **答案**：**C**（$y_1^2 - y_2^2 - y_3^2$）
- **条件反射**：
  1. $A^2 + A - 2E = O \implies \lambda^2 + \lambda - 2 = (\lambda-1)(\lambda+2) = 0 \implies$ 三个特征值只能从 **$1$ 和 $-2$** 里挑！
  2. 看行列式 $|A| = \lambda_1\lambda_2\lambda_3 = 4$：只能是 **$1 \times (-2) \times (-2) = 4$**！
  3. 一正两负 $\implies$ 规范形 **$y_1^2 - y_2^2 - y_3^2$**，秒选 **C**！

</details>

---

## 反射 8：乘积降秩 $r(AB)$ 与 3 阶特例矩阵秒排

### 【考场直接拿来用】
1. **$r(AB) \le \min(r(A), r(B))$**；左乘**列满秩**矩阵不改秩，右乘**行满秩**矩阵不改秩。
2. 遇到抽象的 $r(AB)$ 与 $r(BA)$ 不等式/等式选择题（如 `2025-10`），**绝不在考场上硬证 5 分钟**！立刻祭出**最简单位矩阵块 $E_{ij}$**（只有第 $i$ 行第 $j$ 列为 $1$，其余全 $0$，乘法口诀 $E_{ij}E_{jk}=E_{ik}$，错位为 $O$）：
   - 想要 $r(AB)=1,\ r(BA)=0$？直接取 **$A = E_{11},\ B = E_{12}$**（算一下：$AB = E_{12}$ 秩为 $1$，$BA = O$ 秩为 $0$）！

### 真题直击：2025 年第 10 题（$E_{11}, E_{12}$ 20 秒三杀）

<img src="../chapters/bank/2025/q10.png" alt="2025 第 10 题" width="436" style="display: block; width: 27.28em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>点击核对 20 秒秒杀</summary>

- **答案**：**D**
- **特例秒杀**：令 3 阶矩阵 $A = E_{11} = \operatorname{diag}(1,0,0)$，$B = E_{12}$（仅 $(1,2)$ 元为 $1$）。
  - 验条件：$AB = E_{12}$（秩 $1$），$BA = O$（秩 $0$），完美满足 $r(AB) = r(BA) + 1$！
  - 秒排三项：
    - $A+B$ 秩为 $1 < 3 \implies (A+B)\mathbf{x}=\mathbf{0}$ 有非零解（**杀 A**）；
    - $A, B$ 均不满秩（**杀 B**）；
    - $\mathbf{x}=(0,0,1)^T$ 同时满足 $A\mathbf{x}=\mathbf{0}$ 与 $B\mathbf{x}=\mathbf{0}$（**杀 C**）；
  - 直接秒选 **D**！

</details>

---

## 考前 3 分钟闪电快反自测表（每天过一遍，练成肌肉记忆！）

> **训练方法**：盖住右侧折叠答案，看左边触发式，**3 秒内**在嘴里说出结论；卡壳超过 3 秒的标红，第二天只过标红项！

| # | 题干看到（触发式） | 3 秒内必须说出的结论（点击自查） |
| :---: | :--- | :--- |
| 1 | $A_{m\times n} B_{n\times s} = O$ | <details><summary>查</summary>$r(A)+r(B)\le n$，且 $B$ 的列全是 $A\mathbf{x}=\mathbf{0}$ 的解</details> |
| 2 | $n$ 阶 $A^2 = O\ (A\neq O)$ | <details><summary>查</summary>$r(A)\le \lfloor n/2\rfloor$；特征值全为 $0$；不可对角化</details> |
| 3 | $n$ 阶 $A^2 = A$（或 $A(A-aE)=O$） | <details><summary>查</summary>$r(A)+r(E-A)=n$；特征值只能是 $0,1$；必可对角化</details> |
| 4 | $n$ 阶 $r(A) = 1$ | <details><summary>查</summary>$A=\boldsymbol{\alpha}\boldsymbol{\beta}^T$；$A^2=\operatorname{tr}(A)A$；特征值 $\operatorname{tr}(A),0,\dots,0$；可对角化 $\iff \operatorname{tr}(A)\neq 0$</details> |
| 5 | $r(A) = 0$ | <details><summary>查</summary>$A = O$（零矩阵）</details> |
| 6 | $B$ 可由 $A$ 的列线性表出 | <details><summary>查</summary>$B=AC$；$r(B)\le r(A)$；$r(A)=r(A,B)$；$A^T\mathbf{x}=\mathbf{0}$ 的解 $\subseteq B^T\mathbf{x}=\mathbf{0}$ 的解</details> |
| 7 | 4 阶矩阵 $r(A) = 2$，求 $r(A^*)$ | <details><summary>查</summary>$r(A)\le n-2 \implies r(A^*)=0$</details> |
| 8 | 4 阶矩阵不可逆且 $A_{12}\neq 0$ | <details><summary>查</summary>$r(A)=3,\ r(A^*)=1$；$A$ 的列全是 $A^*\mathbf{x}=\mathbf{0}$ 的解；$\boldsymbol{\alpha}_1,\boldsymbol{\alpha}_3,\boldsymbol{\alpha}_4$ 线性无关</details> |
| 9 | 看到 $A^TA$ 或 $AA^T$ 求秩 | <details><summary>查</summary>$r(A^TA)=r(AA^T)=r(A)$，绝不硬乘</details> |
| 10 | 实矩阵满足 $A^TA = O$ | <details><summary>查</summary>$A = O$</details> |
| 11 | $A\mathbf{x}=\mathbf{0}$ 与 $BA\mathbf{x}=\mathbf{0}$ 同解 | <details><summary>查</summary>$r(BA) = r(A)$</details> |
| 12 | 实对称阵 $A^2 + A = 2E$ 且 $|A|=4$ | <details><summary>查</summary>$\lambda\in\{1,-2\}$，乘积 $=4 \implies 1,-2,-2 \implies p=1,q=2$</details> |
| 13 | $AB = C$（$A,C$ 已知） | <details><summary>查</summary>$A$ 的行线性关系，$C$ 的行必须完全照搬</details> |
| 14 | 二次型 $y_1^2+y_2^2-y_3^2$ 但 $y_1,y_2,y_3$ 线性相关 | <details><summary>查</summary>不是可逆变换！禁直接数 $(2,1)$，立刻把相关项代入消元降维</details> |
| 15 | 实对称阵合同 vs 相似 | <details><summary>查</summary>合同看 $(p,q)$ 正负惯性指数相同；相似看全部特征值完全相同</details> |

---

[« 上一关：二次型与正负惯性指数](04-quadratic-forms-inertia.md)　　[返回线代小灶总览](README.md)
