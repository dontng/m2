[« 上一关：Lay 前4章唤醒](01-lay-ch1-to-ch4-recall.md)　　[返回总览](README.md)　　[下一关：正交与实对称 »](03-orthogonality-symmetric.md)

# 第 2 关：Lay 第 5 章 · 特征值、特征向量与相似对角化

> **核心痛点打通**：从这一关开始进入你去年没吃透、今年还没碰的**线代拿分大头**。其实用 Lay 的几何视角看，特征值只有一句话：**矩阵 $A$ 作用在空间上会扭曲几乎所有向量，但有几根特殊的“骨架轴”方向完全不变，只被拉长或缩短了 $\lambda$ 倍。**

---

## 一、几何直觉与代数定义（Lay 5.1）

$$A\mathbf{x} = \lambda\mathbf{x} \quad (\mathbf{x} \neq \mathbf{0})$$

- **为什么必须要求 $\mathbf{x}\neq\mathbf{0}$？** 因为零向量没方向。
- **怎么找这根骨架轴？** 移项变成熟悉的齐次方程：
  $$(\lambda E - A)\mathbf{x} = \mathbf{0}$$
  要它有**非零解**，由第 1 关的可逆矩阵定理（IMT），系数矩阵必须**体积塌缩为 0**：
  $$|\lambda E - A| = 0 \quad \text{（特征方程）}$$

---

## 二、考场 4 大秒杀武器（比硬算快 5 倍）

### 武器 1：两大免费验算器（迹 & 行列式）
设 $n$ 阶矩阵 $A$ 的特征值为 $\lambda_1, \lambda_2, \dots, \lambda_n$，永远成立：
$$\sum_{i=1}^n \lambda_i = \operatorname{tr}(A) = a_{11} + a_{22} + \dots + a_{nn}, \qquad \prod_{i=1}^n \lambda_i = |A|$$
- **考场用法**：
  1. 3 阶矩阵只要一眼看出 2 个特征值，第 3 个直接用**迹减一减**口算，绝不展开三阶行列式！
  2. 算完特征值必须立刻心算一遍“加起来 = 主对角线和？乘起来 = 行列式？”，防算错的终极保险。

### 武器 2：秩 1 矩阵 $\boldsymbol{\alpha}\boldsymbol{\beta}^T$ 秒出特征值（高频爆款！）
如果 $n$ 阶矩阵 $A = \boldsymbol{\alpha}\boldsymbol{\beta}^T$（每行/每列成比例，即 $r(A)=1$）：
- 零空间维数是 $n - 1 \implies$ 至少有 **$n-1$ 个特征值是 $0$**！
- 剩下的唯一非零特征值直接由“迹”读出：$\lambda_1 = \operatorname{tr}(A) = \boldsymbol{\beta}^T\boldsymbol{\alpha}$（内积）！
- **结论**：$r(A)=1 \implies$ 特征值直接是 **$\operatorname{tr}(A),\ 0,\ \dots,\ 0$**（2024 年第 22 题就是考这个，10 秒省 10 分钟！）。

### 武器 3：特征值搬家术（矩阵多项式）
若 $A\mathbf{x} = \lambda\mathbf{x}$，则对同一根特征向量 $\mathbf{x}$：
- $A^k \mathbf{x} = \lambda^k \mathbf{x}$
- $f(A)\mathbf{x} = f(\lambda)\mathbf{x}$（多项式，如 $A^2 + 2A + 3E$ 的特征值是 $\lambda^2 + 2\lambda + 3$）
- $A^{-1}\mathbf{x} = \lambda^{-1}\mathbf{x}$；$A^*\mathbf{x} = \dfrac{|A|}{\lambda}\mathbf{x}$（$A$ 可逆时）

### 武器 4：分块三角阵特征值（直接拆块！）
如果矩阵是分块上/下三角阵（或准对角阵）$\begin{pmatrix} B & O \\ C & D \end{pmatrix}$，特征多项式直接拆成 $|\lambda E - B|\cdot|\lambda E - D| = 0$，**大矩阵瞬间降成 2 阶 + 1 阶**！

---

## 三、相似对角化 $P^{-1}AP = \Lambda$ 的几何本质（Lay 5.3）

**Lay 的核心画面**：把 $n$ 个线性无关的特征向量拼成矩阵 $P = (\mathbf{p}_1, \dots, \mathbf{p}_n)$，则：
$$AP = P\Lambda \iff P^{-1}AP = \Lambda = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$$
- **几何翻译**：$A$ 在标准坐标系下很复杂，但只要你用 $P$ **换到特征向量这组骨架坐标系下**，$A$ 就退化成了一个纯拉伸的对角矩阵 $\Lambda$！
- **相似（$P^{-1}AP = B$）的本质**：$A$ 和 $B$ 是**同一个线性变换在不同坐标系下的长相**，所以它们的**行列式、迹、秩、特征值、特征多项式全部一模一样**！

### 什么时候能相似对角化？（考研必考充要条件！）
1. **充分条件（够用 70% 情况）**：$n$ 个特征值**两两不同** $\implies$ 不同特征值的特征向量必线性无关 $\implies$ **一定可对角化**！
2. **充要条件（遇到重根必查！）**：对每一个 **$k$ 重**特征值 $\lambda_0$，它对应的特征空间维数必须撑满 $k$ 维：
   $$n - r(\lambda_0 E - A) = k \iff r(\lambda_0 E - A) = n - k$$
   **一句话记住**：**$k$ 重根必须配够 $k$ 个线性无关特征向量，少一个就对角化失败！**

---

## 四、本关验收关卡（1 选 + 1 大题）

### 验收 1：2025 年第 8 题（分块阵特征值符号 + 迹/行列式）

<img src="../chapters/bank/2025/q08.png" alt="2025 第 8 题" width="660" style="display: block; width: 41.28em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>点击核对答案与武氏快解</summary>

- **答案**：**B**（$a<4,\ b<0$）
- **15 秒快解**：
  1. 矩阵是分块对角阵 $\operatorname{diag}\!\left(\begin{pmatrix}1&2\\2&a\end{pmatrix},\, b\right)$，三个特征值直接拆成：左上 2 阶块的两个特征值 $\lambda_1,\lambda_2$，以及右下角 $\lambda_3 = b$。
  2. 看左上 2 阶实对称块 $M=\begin{pmatrix}1&2\\2&a\end{pmatrix}$：取 $\mathbf{e}_1=(1,0)^T$，有 $\mathbf{e}_1^T M \mathbf{e}_1 = 1 > 0$，说明 $M$ **绝不可能两个特征值全负**（至少有一个正特征值）！
  3. 题目说全矩阵**一共只有 1 个正特征值、2 个负特征值** $\implies$ 唯一的正特征值必在 $M$ 里，所以：
     - $b = \lambda_3$ 必须是负的：**$b < 0$**；
     - $M$ 必须是一正一负 $\iff |M| = \lambda_1\lambda_2 = a - 4 < 0 \iff$ **$a < 4$**！
  4. 15 秒秒选 **B**！

</details>

---

### 验收 2：2021 年第 22 题（分块三角阵 + 重根可对角化充要条件）

<img src="../chapters/bank/2021/q22.png" alt="2021 第 22 题" width="708" style="display: block; width: 44.25em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>点击核对核心思路（完整步骤见 sprint6/2021.md）</summary>

- **3 秒破题**：分块下三角阵！左上 $2\times 2$ 块 $\begin{pmatrix}2&1\\1&2\end{pmatrix}$ 的特征值一眼口算为 **$3$ 和 $1$**（和为 4、积为 3）；右下角直接给出第三个特征值 **$b$**。
- **“仅有两个不同特征值” $\implies$ 分类讨论**：
  - **情况一：$b = 3$**（重根 $\lambda=3$）：可对角化 $\iff r(3E - A) = 3 - 2 = 1$。写出 $3E - A = \begin{pmatrix}1&-1&0\\-1&1&0\\-1&-a&0\end{pmatrix}$，要秩为 $1$，第 3 行必须与第 1 行成比例 $\implies a = -1$！
  - **情况二：$b = 1$**（重根 $\lambda=1$）：可对角化 $\iff r(E - A) = 1$。写出 $E - A = \begin{pmatrix}-1&-1&0\\-1&-1&0\\-1&-a&0\end{pmatrix}$，要秩为 $1$ $\implies a = 1$！
- **结论**：两组解 $(a,b)=(-1,3)$ 或 $(1,1)$，随后常规求特征向量拼出 $P$ 即可拿满 12 分！详细规范步骤见 [sprint6/2021.md#第-22-题](../sprint6/2021.md)。

</details>

---

[« 上一关：Lay 前4章唤醒](01-lay-ch1-to-ch4-recall.md)　　[返回总览](README.md)　　[下一关：正交与实对称 »](03-orthogonality-symmetric.md)
