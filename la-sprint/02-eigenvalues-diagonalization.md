[« 上一篇：空间变换与维度塌缩](01-lay-ch1-to-ch4-recall.md)　　[返回总览](README.md)　　[下一篇：刚体旋转与实对称 »](03-orthogonality-symmetric.md)

# 02 · Lay Ch.5：特征轴与换基对角化

> 3b1b 讲特征向量最经典的一幕：绝大多数向量在矩阵 $A$ 作用下都会被转歪，唯有几条特殊的直线——落在这条线上的向量**方向完全不变，只被拉长或缩短 $\lambda$ 倍**。这就是特征轴。

---

## 一、从“方向不变的轴”到 $|\lambda E - A| = 0$

$$A\mathbf{x} = \lambda\mathbf{x} \quad (\mathbf{x}\neq\mathbf{0}) \iff (\lambda E - A)\mathbf{x} = \mathbf{0}$$

为什么特征方程是 $|\lambda E - A| = 0$？
因为我们要找的 $\lambda$，恰好使得新变换 $(\lambda E - A)$ 把某些非零方向（特征向量）**压扁到了原点**——体积塌缩，行列式必为 $0$。

### 三个自然推论（理解了就不用背）
1. **迹与行列式**：总体积缩放倍数 $|A|$ 等于各主轴缩放倍数的乘积 $\prod \lambda_i$；主对角线之和 $\operatorname{tr}(A)$ 等于 $\sum \lambda_i$。算完特征值顺手核对这两项，几乎不会算错。
2. **秩 1 矩阵 $A = \boldsymbol{\alpha}\boldsymbol{\beta}^{\mathrm{T}}$**：它把整个 $n$ 维空间压扁到 $\boldsymbol{\alpha}$ 这一条直线上。
   - 既然压扁了 $n-1$ 个维度，就必然有 **$n-1$ 个特征值为 $0$**；
   - 唯一活下来的轴就是 $\boldsymbol{\alpha}$ 本身，它被拉伸的倍数是 $A\boldsymbol{\alpha} = \boldsymbol{\alpha}(\boldsymbol{\beta}^{\mathrm{T}}\boldsymbol{\alpha}) = (\boldsymbol{\beta}^{\mathrm{T}}\boldsymbol{\alpha})\boldsymbol{\alpha}$，即 **$\lambda_1 = \boldsymbol{\beta}^{\mathrm{T}}\boldsymbol{\alpha} = \operatorname{tr}(A)$**！
3. **多项式 $f(A)$**：沿着同一根特征轴 $\mathbf{x}$，作用一次拉伸 $\lambda$ 倍，作用 $k$ 次就拉伸 $\lambda^k$ 倍，因此 $f(A)\mathbf{x} = f(\lambda)\mathbf{x}$。

---

## 二、相似对角化 $P^{-1}AP = \Lambda$：换到特征轴坐标系

3b1b 里 $P^{-1}AP$ 的三步含义无比清晰：
1. **$P$**：把“特征轴坐标系”里的坐标翻译回标准坐标；
2. **$A$**：在标准坐标系里执行变换；
3. **$P^{-1}$**：翻译回“特征轴坐标系”。

如果 $A$ 有 $n$ 个**线性无关**的特征向量（足以张成整个 $n$ 维空间作为新坐标系的基），那么在这组新坐标轴下，$A$ 就没有任何旋转或错切，纯粹是沿各轴拉伸 $\lambda_i$ 倍——也就是对角矩阵 $\Lambda$：

$$P^{-1}AP = \Lambda = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$$

- **相似（$P^{-1}AP = B$）的几何本质**：$A$ 和 $B$ 是**同一个线性变换在不同坐标系下的描述**，所以行列式、迹、秩、特征值全部相同。
- **什么时候对角化会失败？** 当某个特征值 $\lambda_0$ 是 **$k$ 重根**，但它对应的特征空间（被 $\lambda_0 E - A$ 压到原点的子空间）维度 $n - r(\lambda_0 E - A)$ **凑不够 $k$ 维**（比如剪切变换 $\begin{pmatrix}1&1\\0&1\end{pmatrix}$，$\lambda=1$ 是二重根，但不变轴只有 $x$ 轴一条），就凑不齐 $n$ 根基向量。
  - 因此可对角化的充要条件是：对每个 $k$ 重特征值 $\lambda_0$，都有 **$n - r(\lambda_0 E - A) = k$**。

---

## 验收：2 道真题对照

### 1. 2025 年第 8 题

<img src="../chapters/bank/2025/q08.png" alt="2025 第 8 题" width="660" style="display: block; width: 41.28em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>解析</summary>

**答案**：**B**

- 矩阵是分块对角阵，变换在 $xy$ 平面（2 阶块 $M=\begin{pmatrix}1&2\\2&a\end{pmatrix}$）与 $z$ 轴（伸缩倍数 $b$）上完全解耦，三个特征值就是 $M$ 的两个特征值加上 $b$。
- 看 $M$ 的左上角元素 $a_{11} = \mathbf{e}_1^{\mathrm{T}} M \mathbf{e}_1 = 1 > 0$，说明 $M$ 在 $x$ 轴方向是正向拉伸的，**不可能两个特征值全负**（至少有 1 个正特征值）。
- 题设全矩阵一共只有 1 个正特征值、2 个负特征值 $\implies$ 唯一的正特征值必在 $M$ 中，因此：
  - $b < 0$；
  - $M$ 必为一正一负 $\iff |M| = a - 4 < 0 \iff a < 4$。选 **B**。

</details>

---

### 2. 2021 年第 22 题

<img src="../chapters/bank/2021/q22.png" alt="2021 第 22 题" width="708" style="display: block; width: 44.25em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>解析</summary>

- 分块下三角阵，特征值直接拆成左上块 $\begin{pmatrix}2&1\\1&2\end{pmatrix}$ 的 $3, 1$ 与右下角的 $b$。
- “仅有两个不同特征值”说明 $b=3$ 或 $b=1$：
  - **$b=3$**（二重根 $3$）：要凑够 2 根特征轴，需 $3 - r(3E-A) = 2 \iff r(3E-A) = 1$。写出 $3E-A=\begin{pmatrix}1&-1&0\\-1&1&0\\-1&-a&0\end{pmatrix}$，第 3 行与第 1 行成比例 $\implies a = -1$。
  - **$b=1$**（二重根 $1$）：同理 $r(E-A) = 1$，由 $E-A=\begin{pmatrix}-1&-1&0\\-1&-1&0\\-1&-a&0\end{pmatrix}$ 得 $a = 1$。
- 两组解分别求出对应特征向量拼成 $P$ 即可（完整计算见 [sprint6/2021.md](../sprint6/2021.md)）。

</details>

---

[« 上一篇：空间变换与维度塌缩](01-lay-ch1-to-ch4-recall.md)　　[返回总览](README.md)　　[下一篇：刚体旋转与实对称 »](03-orthogonality-symmetric.md)
