# 线代复原：从 David C. Lay / 3b1b 几何直觉到数二真题

> **起点与目标**：你看过 David C. Lay《线性代数及其应用》和 3Blue1Brown，脑子里已经有“矩阵是空间变换、行列式是体积缩放、秩是像空间维数”的直觉。本系列不走纯数字、不画图的传统应试路子，也不往高深抽象代数发散——**只做一件事：把 Lay / 3b1b 的几何理解，逐段翻译成考研数二真题的解题链路**。

---

## 全链路地图（5 篇）

| 序号 | 对应 Lay 脉络 | 核心几何图像 → 考题落点 | 验收真题 | 入口 |
| :---: | :--- | :--- | :--- | :--- |
| **01** | Ch.1–4：变换、列空间与塌缩 | $A\mathbf{x}$ 是列组合；$AB$ 是复合变换；IMT = 体积是否塌缩；秩-零度 = 存活维数 + 压扁维数 | `2021-9` `2026-9` | [01-lay-ch1-to-ch4-recall.md](01-lay-ch1-to-ch4-recall.md) |
| **02** | Ch.5：特征轴与换基对角化 | 变换中方向不变的“骨架轴”；秩 1 矩阵把空间压到一条线；换基 $P^{-1}AP=\Lambda$ 的几何含义 | `2025-8` `2021-22` | [02-eigenvalues-diagonalization.md](02-eigenvalues-diagonalization.md) |
| **03** | Ch.6 + 7.1：刚体旋转与实对称 | 正交阵 = 刚体旋转（$Q^{-1}=Q^T$）；实对称阵 = 沿互相垂直轴的纯伸缩（无剪切） | `2022-22` `2024-22` | [03-orthogonality-symmetric.md](03-orthogonality-symmetric.md) |
| **04** | Ch.7.2–7.3：二次曲面与惯性定理 | 交叉项 = 坐标轴歪了；旋转对齐主轴；可逆拉伸不改变主轴伸缩的正负号（$(p,q)$ 不变） | **`2021-8`** `2023-9` `2026-16` | [04-quadratic-forms-inertia.md](04-quadratic-forms-inertia.md) |
| **05** | 真题高频抽象表达的结构翻译 | $AB=O$、$A^2=O$、$r=1/0$、线性表出、$A^*$、$A^TA$、$f(A)=O$ 的几何本质与一眼推演 | `2019-7/8` `2020-7` `2024-9` `2025-10` `2026-10` | [05-exam-deduction-reflexes.md](05-exam-deduction-reflexes.md) |

---

## 配套入口

- 逐套刷近 6 年完整真题：[sprint6/README.md](../sprint6/README.md)
- 按章节补充旧卷题目：[chapters/README.md](../chapters/README.md)
