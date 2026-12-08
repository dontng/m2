[« 返回总览](README.md)　　[下一篇：特征轴与换基对角化 »](02-eigenvalues-diagonalization.md)

# 01 · Lay Ch.1–4：空间变换、列空间与维度塌缩

> 这一篇不重复基础计算，只把你脑中已有的 3b1b / Lay 几何直觉，精准对齐到考研真题的代数表述上。

---

## 一、$A\mathbf{x}$ 是列组合，$AB$ 是两次变换的复合

在 Lay 和 3b1b 里，矩阵 $A$ 不是一堆数字，而是一个**线性变换**：$A$ 的第 $j$ 列，就是第 $j$ 个基向量 $\mathbf{e}_j$ 变换后的落点。因此：

$$A\mathbf{x} = x_1\boldsymbol{\alpha}_1 + x_2\boldsymbol{\alpha}_2 + \dots + x_n\boldsymbol{\alpha}_n$$

- **列空间 $\operatorname{Col} A$**：整个输入空间经 $A$ 变换后落成的**像空间**，它的维度就是**秩 $r(A)$**。
- **矩阵乘积 $AB = C$**：先把空间经 $B$ 变换，再经 $A$ 变换；从列看，就是 **$C$ 的每一列都由 $A$ 的列线性表出**（权重写在 $B$ 的列里）。
  - 于是立刻明白为什么 **$r(AB) \le \min(r(A), r(B))$**：像空间经二次映射，维度只会保持或被压扁，不可能凭空长高。
  - 从行看完全对称：$C$ 的每一行都是 $B$ 的行的线性组合，权重写在 $A$ 的行里；因此 **$A$ 的行满足什么线性关系，$C=AB$ 的行必然照样满足**。

---

## 二、可逆矩阵定理（IMT）：体积有没有被压扁成 $0$？

对方阵 $A$，3b1b 最核心的画面是：**行列式 $\det(A)$ 就是单位体积的缩放倍数**。由此一整串等价命题自然连成一张网，不需要背：

$$\det(A)\neq 0 \;\text{（体积没塌缩）} \iff r(A)=n \;\text{（像空间没降维）} \iff A \text{ 可逆（变换能倒回去）}$$
$$\iff A\mathbf{x}=\mathbf{0} \text{ 只有零解（没有非零向量被压到原点）} \iff A \text{ 的列线性无关}$$

**反过来更有用**：只要一组向量线性相关（比如 3 个向量共面），它们拼成的矩阵就把 3 维空间压扁了，体积缩放为 $0$，**不能拿来做可逆坐标变换**——这正是第 04 篇 `2021-8` 的核心破绽。

---

## 三、秩-零度定理：存活的维度 + 被压扁的维度 = $n$

对 $m\times n$ 矩阵 $A$，输入空间是 $n$ 维的。经过变换 $A$：
- 活下来的像空间维度是 $r(A)$；
- 被整个压死到原点 $\mathbf{0}$ 的子空间（零空间 $\operatorname{Nul} A$，即 $A\mathbf{x}=\mathbf{0}$ 的解空间）维度必然是：

$$\dim(\operatorname{Nul} A) = n - r(A)$$

这就是“齐次方程基础解系含 $n-r(A)$ 个向量”的几何由来。后面求特征向量，本质上就是在看 $(\lambda E - A)$ 把几维空间压到了原点。

---

## 四、转置与初等变换的几何直觉

1. **$(AB)^{\mathrm{T}} = B^{\mathrm{T}}A^{\mathrm{T}}$**：转置会反转乘法顺序。
2. **行变换不改列之间的线性关系**：对 $A$ 做初等行变换等价于左乘可逆矩阵 $P$（把输出空间做一次可逆扭转）。原本被压到原点的向量 $\mathbf{x}$（满足 $A\mathbf{x}=\mathbf{0}$），扭转后依然在原点（$PA\mathbf{x}=\mathbf{0}$），因此 **$A$ 的各列之间的线性关系完全不变**。

---

## 验收：2 道真题直接对照

### 1. 2021 年第 9 题

<img src="../chapters/bank/2021/q09.png" alt="2021 第 9 题" width="708" style="display: block; width: 44.28em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>解析</summary>

**答案**：**D**

- 向量组 $A$ 可由向量组 $B$ 线性表出，按列视角立刻写成矩阵方程 $A = BC$。
- 两边转置得 $A^{\mathrm{T}} = C^{\mathrm{T}} B^{\mathrm{T}}$。
- 于是任何被 $B^{\mathrm{T}}$ 压到原点的向量 $\mathbf{x}$（即 $B^{\mathrm{T}}\mathbf{x}=\mathbf{0}$），再经 $C^{\mathrm{T}}$ 映射必然仍在原点（$A^{\mathrm{T}}\mathbf{x}=C^{\mathrm{T}}B^{\mathrm{T}}\mathbf{x}=\mathbf{0}$），选 **D**。

</details>

---

### 2. 2026 年第 9 题

<img src="../chapters/bank/2026/q09.png" alt="2026 第 9 题" width="561" style="display: block; width: 35.06em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>解析</summary>

**答案**：**A**

- 由 $AB = C$ 的行视角：$C$ 的各行是用 $A$ 的对应行去组合 $B$ 的行，因此 $A$ 的行线性关系原封不动传给 $C$。
- 观察 $A$ 的四行，直接看出 $r_3 - r_4 = (0,0,2) = 2r_2$。
- 照搬到 $C$ 上：第 3 行减第 4 行等于 $2\times$ 第 2 行，立得 $a,b$，选 **A**。

</details>

---

[« 返回总览](README.md)　　[下一篇：特征轴与换基对角化 »](02-eigenvalues-diagonalization.md)
