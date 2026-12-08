[« 上一篇：特征轴与换基对角化](02-eigenvalues-diagonalization.md)　　[返回总览](README.md)　　[下一篇：二次曲面与惯性定理 »](04-quadratic-forms-inertia.md)

# 03 · Lay Ch.6 + 7.1：刚体旋转与实对称矩阵的纯伸缩

> 一般矩阵可能包含旋转、剪切，特征值可能是复数，特征轴可能是斜的甚至凑不够 $n$ 根；但**实对称矩阵（$A^{\mathrm{T}}=A$）在几何上极其纯净：它就是“选好一组互相垂直的轴，只沿这组轴做纯拉伸/压缩”**。

---

## 一、正交矩阵 $Q$：刚体旋转与镜像

如果矩阵 $Q$ 的列向量两两垂直且长度为 $1$，则：

$$Q^{\mathrm{T}} Q = E \iff Q^{-1} = Q^{\mathrm{T}}$$

- **几何意义**：$Q$ 把标准正交基映到另一组标准正交基，整个空间只是做了一次**刚体旋转（或镜像翻转）**——所有向量的长度和夹角完全不变（$\|Q\mathbf{x}\| = \|\mathbf{x}\|$）。
- **代数红利**：由于 $Q^{-1} = Q^{\mathrm{T}}$，对正交矩阵而言，**相似变换 $Q^{-1}AQ$ 与合同变换 $Q^{\mathrm{T}}AQ$ 合二为一**。

---

## 二、实对称矩阵（$A^{\mathrm{T}}=A$）的三条核心性质（Lay 7.1 谱定理）

正因为实对称矩阵的几何本质是“沿正交轴的纯伸缩（不含旋转和错切）”，下面三条结论都是顺理成章的：

1. **特征值全为实数**（没有旋转分量，不会出复特征值）；
2. **不同特征值的特征向量必互相垂直**（$\lambda_1\neq\lambda_2 \implies \boldsymbol{\xi}_1^{\mathrm{T}}\boldsymbol{\xi}_2 = 0$）；
3. **必可正交对角化**：一定存在正交矩阵 $Q$，使 $Q^{\mathrm{T}}AQ = \Lambda$（没有剪切，重根绝不会缺特征向量）。

---

## 三、二重根的正交特征向量：直接在特征平面里选两根垂直向量

遇到 3 阶实对称阵有二重根 $\lambda_1=\lambda_2$ 时，方程 $(\lambda_1 E - A)\mathbf{x}=\mathbf{0}$ 的秩为 $1$，几何上就是**过原点的一张二维平面**（比如 $x_1+x_2+2x_3=0$）。

在这张平面里找两个互相垂直的向量，**不需要先随便找两个斜向量再套施密特公式**——直接在平面里：
1. 先挑一个最简单的向量 $\boldsymbol{\beta}_1 = (1, -1, 0)^{\mathrm{T}}$；
2. 再找平面里跟 $\boldsymbol{\beta}_1$ 垂直的向量（联立平面方程与 $x_1 - x_2 = 0$），一眼得 $\boldsymbol{\beta}_2 = (1, 1, -1)^{\mathrm{T}}$；
3. 各自除以长度单位化，干净利落。

---

## 验收：2 道真题大题对照

### 1. 2022 年第 22 题

<img src="../chapters/bank/2022/q22.png" alt="2022 第 22 题" width="554" style="display: block; width: 34.62em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>解析</summary>

- 写出实对称阵 $A = \begin{pmatrix}3&0&1\\0&4&0\\1&0&3\end{pmatrix}$。$y$ 轴独立伸缩 $4$ 倍，$xz$ 平面 $\begin{pmatrix}3&1\\1&3\end{pmatrix}$ 特征值为 $4, 2$，故特征值为 **$4, 4, 2$**。
- $\lambda=4$ 的特征平面是 $x_1 - x_3 = 0$，直接取两个垂直方向 $\boldsymbol{\beta}_1=(0,1,0)^{\mathrm{T}}$、$\boldsymbol{\beta}_2=(1,0,1)^{\mathrm{T}}$；$\lambda=2$ 自动与该平面垂直，取 $\boldsymbol{\beta}_3=(1,0,-1)^{\mathrm{T}}$。单位化即得正交阵 $Q$。
- **第 (2) 问（几何本质）**：正交变换 $\mathbf{x}=Q\mathbf{y}$ 是刚体旋转，不改变向量长度（$\|\mathbf{x}\|^2 = \|\mathbf{y}\|^2$），于是
  $$\frac{f(\mathbf{x})}{\mathbf{x}^{\mathrm{T}}\mathbf{x}} = \frac{4y_1^2 + 4y_2^2 + 2y_3^2}{y_1^2 + y_2^2 + y_3^2} \ge 2$$
  这正是 Lay 7.3 的瑞利商结论：单位球面上二次型的最小值就是最小特征值 **$2$**。

</details>

---

### 2. 2024 年第 22 题

<img src="../chapters/bank/2024/q22.png" alt="2024 第 22 题" width="708" style="display: block; width: 44.28em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>解析</summary>

- 第 (1) 问定出参数后，第 (2) 问的矩阵 $BA = (1,1,2)^{\mathrm{T}}(1,1,2)$ 是**秩 1 实对称阵**。
- 按第 02 篇的几何图像：它把三维空间压到 $\boldsymbol{\alpha}_1=(1,1,2)^{\mathrm{T}}$ 这条直线上，拉伸倍数为 $\operatorname{tr}(BA)=1+1+4=6$；与 $\boldsymbol{\alpha}_1$ 垂直的整张平面 $x_1+x_2+2x_3=0$ 全被压到 $0$（二重特征值 $0$）。
- 在该平面内直接取两根垂直向量 $(1,-1,0)^{\mathrm{T}}$、$(1,1,-1)^{\mathrm{T}}$，连同 $(1,1,2)^{\mathrm{T}}$ 各自单位化即得正交阵 $Q$。

</details>

---

[« 上一篇：特征轴与换基对角化](02-eigenvalues-diagonalization.md)　　[返回总览](README.md)　　[下一篇：二次曲面与惯性定理 »](04-quadratic-forms-inertia.md)
