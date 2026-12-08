[« 上一关：特征值与对角化](02-eigenvalues-diagonalization.md)　　[返回总览](README.md)　　[下一关：二次型与正负惯性指数 »](04-quadratic-forms-inertia.md)

# 第 3 关：Lay 第 6 章 + 7.1 · 正交与实对称矩阵（大题提分核心）

> **为什么这一关最值钱？** 考研数二近 10 年的线代压轴大题（第 22 题），**超过 70% 的底座都是实对称矩阵的正交对角化**。它比一般矩阵简单得多——因为实对称矩阵天生自带“几何外挂”。

---

## 一、正交矩阵 $Q$ 的几何直觉（Lay Ch.6）

把一组**两两垂直且长度为 $1$**（标准正交）的列向量拼成方阵 $Q = (\mathbf{q}_1, \dots, \mathbf{q}_n)$：
$$Q^T Q = E \iff Q^{-1} = Q^T$$

- **几何画面**：正交矩阵 $Q$ 作用在向量上，就是**刚体旋转或镜像翻转**——**不拉长、不压扁、不改夹角**（$\|Q\mathbf{x}\| = \|\mathbf{x}\|$）。
- **考场红利**：以后算逆矩阵不用费劲求 $Q^{-1}$，直接转置 $Q^T$ 就行！所以正交对角化写成：
  $$Q^{-1}AQ = Q^T A Q = \Lambda$$
  **注意这一行奇迹**：对正交矩阵而言，**相似变换（$Q^{-1}AQ$）和合同变换（$Q^TAQ$）是同一个式子！**（这就是第 4 关二次型主轴定理的钥匙。）

---

## 二、实对称矩阵（$A^T = A$）的三条神仙定理（Lay 7.1）

只要看到矩阵沿主对角线对称（$A^T = A$），立刻自动解锁以下三条免费外挂：

1. **特征值全为实数**（绝不会出复根）。
2. **不同特征值对应的特征向量天然互相正交**（$\lambda_1 \neq \lambda_2 \implies \boldsymbol{\xi}_1^T\boldsymbol{\xi}_2 = 0$）：
   - **考场秒杀用法**：3 阶实对称阵如果已经算出两个不同特征值的特征向量 $\boldsymbol{\xi}_1, \boldsymbol{\xi}_2$，第三个特征向量如果嫌解方程慢，直接做**叉乘** $\boldsymbol{\xi}_1 \times \boldsymbol{\xi}_2$（或者写方程 $\boldsymbol{\xi}_1^T\mathbf{x}=0,\ \boldsymbol{\xi}_2^T\mathbf{x}=0$）10 秒白捡！
3. **必可正交对角化**（存在正交阵 $Q$ 使 $Q^T A Q = \Lambda$）：
   - 也就是说，实对称阵**永远不会**出现“重根特征向量不够用”的悲剧！$k$ 重特征值必定自带 $k$ 维特征空间。

---

## 三、考场最短流：二重根「免施密特正交化」绝招

遇到 3 阶实对称阵有**二重特征值 $\lambda_1 = \lambda_2$** 时，传统教科书教先随便写两个基础解系 $\boldsymbol{\alpha}_1, \boldsymbol{\alpha}_2$，再套复杂的施密特正交化公式 $\boldsymbol{\beta}_2 = \boldsymbol{\alpha}_2 - \frac{\langle\boldsymbol{\alpha}_2,\boldsymbol{\beta}_1\rangle}{\langle\boldsymbol{\beta}_1,\boldsymbol{\beta}_1\rangle}\boldsymbol{\beta}_1$——**太慢、极易算错！**

**考场最短流（直接配正交特解）**：
1. 化简 $(\lambda_1 E - A)\mathbf{x} = \mathbf{0}$，因为秩必为 $1$，它只剩**一条**平面方程，比如 $x_1 + x_2 + 2x_3 = 0$。
2. 先挑一个最简单、含 $0$ 的特解：$\boldsymbol{\beta}_1 = (1, -1, 0)^T$。
3. 求第二个特解 $\boldsymbol{\beta}_2$ 时，**同时满足原方程和 $\boldsymbol{\beta}_1^T \boldsymbol{\beta}_2 = 0$**：
   $$\begin{cases} x_1 + x_2 + 2x_3 = 0 \\ x_1 - x_2 = 0 \end{cases} \implies x_1 = x_2 \implies 2x_1 + 2x_3 = 0 \implies \boldsymbol{\beta}_2 = (1, 1, -1)^T$$
4. **一步到位**：$\boldsymbol{\beta}_1, \boldsymbol{\beta}_2$ 天然互相正交，直接各自除以长度单位化，**全程零施密特公式**！

---

## 四、本关验收关卡（两道近年真题大题，看懂最短流）

### 验收 1：2022 年第 22 题（实对称阵正交对角化 + 瑞利商最值）

<img src="../chapters/bank/2022/q22.png" alt="2022 第 22 题" width="554" style="display: block; width: 34.62em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>点击核对武氏最短流（完整步骤见 sprint6/2022.md）</summary>

- **写出实对称矩阵**：$A = \begin{pmatrix}3&0&1\\0&4&0\\1&0&3\end{pmatrix}$。
- **3 秒口算特征值**：第 2 行/第 2 列孤立出来一个 $4$，剩下 $2\times 2$ 块 $\begin{pmatrix}3&1\\1&3\end{pmatrix}$ 的特征值一眼就是 $3+1=4$ 和 $3-1=2$！
  - 特征值直接出：**$4, 4, 2$**（迹 $3+4+3=10=4+4+2$，验算秒过！）。
- **免施密特直接写正交特征向量**：
  - $\lambda = 4$：$4E - A$ 只剩方程 $x_1 - x_3 = 0$，直接取两个天然正交的零分量特解：$\boldsymbol{\beta}_1=(0,1,0)^T,\ \boldsymbol{\beta}_2=(1,0,1)^T$！
  - $\lambda = 2$：与上面两根自动正交，$\boldsymbol{\beta}_3=(1,0,-1)^T$！
  - 各自单位化拼成 $Q$，**全程不碰施密特**！
- **第 (2) 问（Lay 7.3 瑞利商秒杀）**：由 $Q^TAQ=\operatorname{diag}(4,4,2)$，换元 $\mathbf{x}=Q\mathbf{y}$ 不改长度（$\mathbf{x}^T\mathbf{x}=\mathbf{y}^T\mathbf{y}$），故
  $$\frac{f(\mathbf{x})}{\mathbf{x}^T\mathbf{x}} = \frac{4y_1^2 + 4y_2^2 + 2y_3^2}{y_1^2 + y_2^2 + y_3^2} \ge 2$$
  最小值就是**最小特征值 $2$**！

</details>

---

### 验收 2：2024 年第 22 题（秩 1 实对称阵 + 免施密特秒杀）

<img src="../chapters/bank/2024/q22.png" alt="2024 第 22 题" width="708" style="display: block; width: 44.28em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>点击核对核心秒杀（完整步骤见 sprint6/2024.md）</summary>

- **联动第 2 关武器 2**：算完第 (1) 问定出 $a,b$ 后，第 (2) 问要求对 $BA$ 做正交对角化。
- **一眼看穿秩 1**：$BA = (1,1,2)^T(1,1,2)$ 是秩 $1$ 实对称阵！
  - 特征值根本不用算三阶行列式：直接是 **$\operatorname{tr}(BA)=1+1+4=6$ 和二重根 $0, 0$**！
  - $\lambda=6$ 的特征向量直接就是列向量 $\boldsymbol{\alpha}_1=(1,1,2)^T$；
  - $\lambda=0$ 的方程就是 $\boldsymbol{\alpha}_1^T\mathbf{x}=x_1+x_2+2x_3=0$，用上面学的**免施密特绝招**直接写出 $\boldsymbol{\alpha}_2=(1,-1,0)^T$ 和 $\boldsymbol{\alpha}_3=(1,1,-1)^T$，单位化秒杀全场！

</details>

---

[« 上一关：特征值与对角化](02-eigenvalues-diagonalization.md)　　[返回总览](README.md)　　[下一关：二次型与正负惯性指数 »](04-quadratic-forms-inertia.md)
