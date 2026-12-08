[« 返回线代小灶总览](README.md)　　[下一关：特征值与对角化 »](02-eigenvalues-diagonalization.md)

# 第 1 关：极速唤醒 Lay 第 1–4 章（15 分钟桥接考研）

> **本关原则**：你已经知道行列式是体积缩放、秩是空间维度、转置是行列互换。这里**零废话**，只把 Lay 前 4 章里**后面特征值与二次型必须用到、且考研选填最爱考的 4 条核心桥梁**一次性接通。

---

## 一、第一条桥：矩阵乘法 $A\mathbf{x}$ 与 $AB$ 的几何/列视角（Lay Ch.1–2）

Lay 全书最重要的一句话：**矩阵乘向量 $A\mathbf{x}$，就是把 $A$ 的各列按 $\mathbf{x}$ 的分量做线性组合**。

$$A\mathbf{x} = \begin{pmatrix} \boldsymbol{\alpha}_1 & \boldsymbol{\alpha}_2 & \boldsymbol{\alpha}_3 \end{pmatrix} \begin{pmatrix} x_1 \\ x_2 \\ x_3 \end{pmatrix} = x_1\boldsymbol{\alpha}_1 + x_2\boldsymbol{\alpha}_2 + x_3\boldsymbol{\alpha}_3$$

往右推一步，矩阵乘矩阵 $AB = C$ 就是把 $B$ 的**每一列**分别拿去组合 $A$ 的列：
- **考场秒杀翻译 1**：看到“向量组 $C$ 可由向量组 $A$ 线性表示” $\iff$ **立刻写成矩阵方程 $C = AB$**！
- **考场秒杀翻译 2**：因为 $C$ 的列全落在 $A$ 的列空间里，维度不可能变大，立得铁律：
  $$r(AB) \le \min\bigl(r(A),\, r(B)\bigr)$$
  **特别地（乘可逆阵不改秩）**：可逆矩阵只是空间的旋转/拉伸，不压扁维度，所以乘可逆矩阵 $P, Q$ 后 $r(PAQ) = r(A)$。

---

## 二、第二条桥：可逆矩阵定理 IMT 一张网（Lay Ch.2–3）

对 $n\times n$ 方阵 $A$，以下 6 件事**完全等价（全真或全假）**——这是你后面看穿 **2021 年第 8 题** 陷阱的底层地基：

$$\det(A) \neq 0 \;\text{（体积没压扁成 0）} \iff r(A) = n \;\text{（满秩，维度没掉）} \iff A \text{ 可逆}$$
$$\iff A\mathbf{x}=\mathbf{0} \text{ 只有零解} \iff A \text{ 的列向量线性无关} \iff 0 \text{ 不是 } A \text{ 的特征值}$$

> **记住它的反面（考场更高频！）**：
> 只要发现某组向量**线性相关**（比如 3 个向量里有一个能由另外两个加减凑出来），立刻反应过来：**拼成的矩阵 $C$ 不可逆（$\det(C)=0$，秩 $<3$），绝不能拿它当可逆坐标变换！**

---

## 三、第三条桥：转置与初等变换的“不动量”（Lay Ch.2）

1. **转置穿脱法则**：$(AB)^T = B^T A^T$（顺序必须颠倒！后面写二次型 $\mathbf{x}^T A \mathbf{x}$ 与合同变换 $C^T A C$ 时每秒都要用）。
2. **初等变换口诀**：**左行右列**——左边乘初等矩阵 $P$ 做行变换，右边乘初等矩阵 $Q$ 做列变换。
3. **行变换保列关系（神级秒杀规律）**：对矩阵 $A$ 做任意初等**行**变换（相当于左乘可逆阵 $P$），$A\mathbf{x}=\mathbf{0}$ 的解完全不变 $\implies$ **$A$ 的各列之间的线性关系一模一样**！

---

## 四、第四条桥：秩与解空间维数（Lay Ch.4 秩-零度定理）

对齐次方程 $A\mathbf{x}=\mathbf{0}$（$A$ 为 $m\times n$ 矩阵）：
$$\text{基础解系含向量个数（自由变量个数）} = n - r(A)$$
- **几何意义**：输入是 $n$ 维空间，经过 $A$ 压扁成 $r(A)$ 维的像空间，**被压死成 $\mathbf{0}$ 的那部分（零空间 $\operatorname{Nul} A$）维度就是 $n - r(A)$**。
- **直接伏笔**：第 2 关求特征向量时，解 $(\lambda E - A)\mathbf{x}=\mathbf{0}$ 能找到几个线性无关特征向量？答案就是 **$n - r(\lambda E - A)$**！

---

## 五、本关热身验收（2 道真题，每道限 30 秒）

### 验收 1：2021 年第 9 题（矩阵乘法 $A=BC$ + 转置）

<img src="../chapters/bank/2021/q09.png" alt="2021 第 9 题" width="708" style="display: block; width: 44.28em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>点击核对答案与秒杀思路</summary>

- **答案**：**D**
- **15 秒快解**：
  1. “$A$ 的列可由 $B$ 的列线性表示” $\iff$ 存在矩阵 $C$ 使 $A = BC$。
  2. 两边取转置（穿脱法则）：$A^T = C^T B^T$。
  3. 看齐次方程：只要 $B^T\mathbf{x}=\mathbf{0}$，两边左乘 $C^T$ 必有 $A^T\mathbf{x} = C^T(B^T\mathbf{x}) = \mathbf{0}$！
  4. 也就是 **$B^T\mathbf{x}=\mathbf{0}$ 的解全是 $A^T\mathbf{x}=\mathbf{0}$ 的解**，直接秒选 **D**！

</details>

---

### 验收 2：2026 年第 9 题（矩阵乘法行视角秒杀）

<img src="../chapters/bank/2026/q09.png" alt="2026 第 9 题" width="561" style="display: block; width: 35.06em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>点击核对答案与秒杀思路</summary>

- **答案**：**A**
- **10 秒快解**：
  1. 由 $AB = C$，$C$ 的每一行都是用 $A$ 的对应行去线性组合 $B$ 的行——所以 **$A$ 的行之间的线性关系，$C$ 的行必须完全照搬**！
  2. 扫一眼 $A$ 的 4 行：$r_1=(1,0,1),\ r_2=(0,0,1),\ r_3=(1,1,3),\ r_4=(1,1,1)$，一眼看出 **$r_3 - r_4 = (0,0,2) = 2r_2$**！
  3. 直接套到 $C$ 的行上：$C$ 的第 3 行减第 4 行必须等于 $2\times$ 第 2 行，瞬间口算定出 $a, b$，选 **A**（根本不用设 $B$ 的未知数硬乘！）。

</details>

---

[« 返回线代小灶总览](README.md)　　[下一关：特征值与对角化 »](02-eigenvalues-diagonalization.md)
