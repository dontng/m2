[« 上一篇：刚体旋转与实对称](03-orthogonality-symmetric.md)　　[返回总览](README.md)　　[下一篇：真题高频抽象表达的结构翻译 »](05-exam-deduction-reflexes.md)

# 04 · Lay Ch.7.2–7.3：二次曲面、主轴旋转与惯性定理（验收 2021-8）

> 这一篇以 **David C. Lay 第 7.2–7.3 节（二次型与约束优化）+ 3Blue1Brown 几何直觉**为主线，把二次曲面、主轴旋转、合同变形、Sylvester 惯性定理与正定/半正定判别完整打通到数二真题，并以 **2021 年第 8 题**作为核心验收。

---

## 一、几何—代数总图谱：二次曲面、主轴旋转与合同变形

把二次型 $f(\mathbf{x}) = \mathbf{x}^{\mathrm{T}}A\mathbf{x}$（约定 $A^{\mathrm{T}}=A$）想象成定义在 $\mathbb{R}^n$ 上的**二次能量地形**或等值面 $f(\mathbf{x})=c$（如椭球面、双曲面、马鞍面），整章所有代数概念都能在 3 秒内看穿：

| 几何直觉（3B1B / Lay 7.2–7.3） | 代数表达 | 考研直接落点 | 高频坑点 |
| :--- | :--- | :--- | :--- |
| **能量地形与对称矩阵** | $f(\mathbf{x})=\mathbf{x}^{\mathrm{T}}A\mathbf{x}$，$a_{ii}$ 为平方项系数，$a_{ij}=a_{ji}$ 为交叉项系数的一半 | 写二次型矩阵 $A$ | 交叉项 $2a_{ij}x_ix_j$ 写进矩阵时**忘除以 $2$** |
| **交叉项 = 坐标轴歪了** | 存在 $a_{ij}\neq 0\ (i\neq j)$，曲面主轴未对齐标准坐标轴 | 化标准形（消去所有交叉项） | 以为标准形唯一（标准形不唯一，正交标准形系数才由特征值唯一决定） |
| **主轴定理 = 刚体旋转对齐主轴** | 正交变换 $\mathbf{x}=Q\mathbf{y}$，得 $Q^{\mathrm{T}}AQ=\Lambda$，$f=\sum \lambda_i y_i^2$ | 求正交阵 $Q$、瑞利商最值 $\lambda_{\min}\le\frac{\mathbf{x}^{\mathrm{T}}A\mathbf{x}}{\mathbf{x}^{\mathrm{T}}\mathbf{x}}\le\lambda_{\max}$ | 重特征值特征向量忘正交化；或用非正交变换套瑞利商 |
| **合同变形 = 可逆拉伸/斜切** | 可逆变换 $\mathbf{x}=C\mathbf{y}$（$|C|\neq 0$），得 $C^{\mathrm{T}}AC=B$ | 两二次型互化、合同判别 | 变换矩阵不可逆（空间被压扁）却照搬惯性定理 |
| **惯性定理 = 弯翘方向数守恒** | 规范形 $z_1^2+\dots+z_p^2-z_{p+1}^2-\dots-z_{p+q}^2$ | 求 $(p,q)$、判合同 | 看到平方和就盲数正负号，**不查线性形式是否线性无关** |
| **正定 = 四周严格上翘的碗** | $\forall\mathbf{x}\neq\mathbf{0},\ f(\mathbf{x})>0\iff p=n, q=0$ | 正定/半正定判别与参数范围 | 误把 $|A|>0$ 当成正定（忽略 $q=2$ 时 $|A|$ 也大于 $0$） |

### 1. 二次型矩阵构造、主轴定理（Lay 7.2）与约束最值（Lay 7.3）

写二次型矩阵 $A$ 的铁律：**平方项 $a_{ii}x_i^2$ 的系数直接放主对角元 $a_{ii}$，交叉项 $2a_{ij}x_ix_j$ 的系数必须平分到对称位置 $a_{ij}=a_{ji}$**（唯一对应一个实对称矩阵）。只要存在非零交叉项，就说明二次曲面的对称主轴没有对齐标准坐标轴。

因为实对称阵 $A$ 必可正交对角化（见上一篇），总存在正交矩阵 $Q$（$Q^{\mathrm{T}}Q=E$）使 $Q^{\mathrm{T}}AQ=\operatorname{diag}(\lambda_1,\dots,\lambda_n)$。作**刚体旋转** $\mathbf{x}=Q\mathbf{y}$ 后，坐标轴恰好对齐曲面的正交对称主轴，交叉项全部消失：
$$f(\mathbf{x}) = \mathbf{y}^{\mathrm{T}}(Q^{\mathrm{T}}AQ)\mathbf{y} = \lambda_1 y_1^2 + \lambda_2 y_2^2 + \dots + \lambda_n y_n^2.$$
- 几何读数：$\lambda_i>0$ 表示沿第 $i$ 条主轴向上翘（局部能量为正），$\lambda_i<0$ 表示向下弯（局部能量为负），$\lambda_i=0$ 表示沿该方向完全平坦（退化方向）。
- **Lay 7.3 瑞利商与约束最值**：刚体旋转保长度（$\|\mathbf{x}\|^2=\|\mathbf{y}\|^2$），故单位球面 $\|\mathbf{x}\|=1$ 上 $f(\mathbf{x})$ 的最大值与最小值就是 $\lambda_{\max}$ 与 $\lambda_{\min}$。解答题证明最值必须写全两步：**（1）放缩得界** $\lambda_{\min}\le \frac{\sum\lambda_i y_i^2}{\sum y_i^2}\le \lambda_{\max}$；**（2）指明取等向量**（取 $\mathbf{y}=\mathbf{e}_k$，即 $\mathbf{x}=Q\mathbf{e}_k$，对应特征值的单位特征向量）。

### 2. 可逆线性变换、合同与 Sylvester 惯性定理

如果放宽为任意**可逆**线性变换 $\mathbf{x}=C\mathbf{y}$（$|C|\neq 0$，允许沿各轴拉伸和斜切，但**绝不能把空间压扁降维**），矩阵按**合同关系** $B=C^{\mathrm{T}}AC$ 变化。把每个正系数 $\lambda_i>0$ 缩成 $+1$（令 $z_i=\sqrt{\lambda_i}y_i$）、负系数缩成 $-1$，即得唯一**规范形**：
$$f = z_1^2 + \dots + z_p^2 - z_{p+1}^2 - \dots - z_{p+q}^2.$$
**Sylvester 惯性定理**：无论施加什么可逆变形，向上翘的独立方向数 $p$（正惯性指数）与向下弯的独立方向数 $q$（负惯性指数）绝对守恒，且 $p=$ 正特征值个数，$q=$ 负特征值个数，$p+q=r(A)$。

### 3. 相似 vs 合同 vs 等价（实对称矩阵一眼分清）

| 关系 | 代数形式 | 几何动作 | 实对称矩阵充要条件 | 层级关系（实对称） |
| :--- | :--- | :--- | :--- | :--- |
| **等价** | $PAQ=B$（$P,Q$ 可逆） | 左右独立换基 | 秩 $r(A)=r(B)$（即 $p+q$ 相同） | 最松 |
| **合同** | $C^{\mathrm{T}}AC=B$（$C$ 可逆） | 可逆变形看同一二次曲面 | 正、负惯性指数 $(p,q)$ 相同 | 居中（合同 $\implies$ 等价） |
| **相似** | $P^{-1}AP=B$（$P$ 可逆） | 换基看同一线性变换 | 全部特征值完全相同 | 最严（相似 $\implies$ 合同 $\implies$ 等价） |
| **正交合同** | $Q^{\mathrm{T}}AQ=B$（$Q$ 正交） | 刚体旋转对齐主轴 | $Q^{\mathrm{T}}=Q^{-1}$，**相似与合同合二为一** | 实对称阵**相似 $\iff$ 正交合同** |

---

## 二、核心判断链：求 $(p,q)$ 的四条路径与正定/半正定闭环

### 1. 求正负惯性指数 $(p, q)$ 的 4 条路径

1. **路径一：平方和/差形式 $\to$ 先查线性无关，相关就消元降维**  
   遇到 $f = c_1 L_1^2 + c_2 L_2^2 + c_3 L_3^2$，**第一笔永远检查 $L_1,L_2,L_3$ 是否线性无关**（系数矩阵行列式是否非零）：
   - 线性无关 $\implies$ 变换可逆，直接数 $c_1,c_2,c_3$ 的正负个数得 $(p,q)$；
   - 线性相关 $\implies$ 把多余项用其余项线性表出代入，降维成 2 元二次型 $au^2+2buv+cv^2$，若 $ac-b^2<0$ 立刻锁定 $(p,q)=(1,1)$。
2. **路径二：拉格朗日配方法（求规范形与可逆变换 $P$ 的主力）**  
   - 含平方项（如 $x_1^2$）：把所有含 $x_1$ 的项打包配成一个完全平方，剩下的是不含 $x_1$ 的 $n-1$ 元二次型，逐次降维；
   - 不含任何平方项（如 $2x_1x_2+\dots$）：先作可逆变换 $x_1=y_1+y_2,\ x_2=y_1-y_2$ 造出 $2y_1^2-2y_2^2$ 再继续配方。
3. **路径三：矩阵主子式与特征值符号（不必硬算特征方程）**  
   - 抽象矩阵给 $g(A)=O$：先解 $g(\lambda)=0$ 锁定特征值候选集，再结合 $|A|=\prod\lambda_i$、$\operatorname{tr}(A)=\sum\lambda_i$、$r(A)$ 唯一确定重数；
   - 具体 3 阶实对称阵 $A$：若 $|A|=0$，必有一个特征值为 $0$；剩下两特征值之积 $\lambda_1\lambda_2 = A_{11}+A_{22}+A_{33}$（三个 2 阶主子式之和），若它 $<0$ 则必一正一负（$p=1,q=1$）；若它 $>0$ 则两非零特征值同号，看 $\operatorname{tr}(A)$ 正负立判 $(2,0)$ 或 $(0,2)$。
4. **路径四：特例估值法（选择题秒排利器）**  
   若能找到 $\mathbf{x}_1$ 使 $f(\mathbf{x}_1)>0$，必有 $p\ge 1$；再找到 $\mathbf{x}_2$ 使 $f(\mathbf{x}_2)<0$，必有 $q\ge 1$；若还能找到非零 $\mathbf{x}_3$ 满足 $A\mathbf{x}_3=\mathbf{0}$（即 $r(A)\le 2$），则 $p+q\le 2$，立刻把 3 元二次型夹死在 $p=1, q=1$！

### 2. 正定与半正定判别完整闭环

对 $n$ 阶实对称矩阵 $A$，以下条件**两两等价**（正定闭环）：
$$A \text{ 正定} \iff \forall\mathbf{x}\neq\mathbf{0},\ \mathbf{x}^{\mathrm{T}}A\mathbf{x}>0 \iff \lambda_i>0\ (\forall i) \iff p=n,\ q=0$$
$$\iff \text{各阶顺序主子式 } D_1>0,\ D_2>0,\ \dots,\ D_n>0 \iff A \simeq E \iff \exists \text{ 可逆阵 } D \text{ 使 } A=D^{\mathrm{T}}D.$$
- **必要条件（速排非正定）**：主对角元必全正（$a_{ii}>0$）且 $|A|>0$（但二者合起来仍不充分，必须看全部顺序主子式！）。
- **半正定与 $A^{\mathrm{T}}A$ / $AA^{\mathrm{T}}$ 秒杀定理**：
  - 对任意实矩阵 $A$，$\mathbf{x}^{\mathrm{T}}(A^{\mathrm{T}}A)\mathbf{x}=\|A\mathbf{x}\|^2\ge 0$，$\mathbf{x}^{\mathrm{T}}(AA^{\mathrm{T}})\mathbf{x}=\|A^{\mathrm{T}}\mathbf{x}\|^2\ge 0$，因此 $A^{\mathrm{T}}A$ 与 $AA^{\mathrm{T}}$ **天然半正定**（特征值全 $\ge 0$，必有 **$q=0$**）；
  - 其正惯性指数直接等于秩：$p = r(A^{\mathrm{T}}A) = r(AA^{\mathrm{T}}) = r(A)$；
  - 特别地，$A^{\mathrm{T}}A$ 正定 $\iff A$ 列满秩；$AA^{\mathrm{T}}$ 正定 $\iff A$ 行满秩。

---

## 三、核心真题精讲（主验收 2021-8）

### 例 1（主验收）：2021 年第 8 题（选择题，5 分）

> **先检验三个括号里的线性形式是否线性无关**，千万不要一眼选（C）！

<img src="../chapters/bank/2021/q08.png?v=d6e80695f5a5" alt="2021 第 8 题" width="794" style="display: block; width: 49.66em; max-width: 100%; height: auto; margin: 14px 0;">

#### 第一步怎么落笔
- **触发条件**：题干给出三个线性形式的平方和差 $f=(x_1+x_2)^2+(x_2+x_3)^2-(x_3-x_1)^2$。
- **第一笔**：查线性相关性——一眼看出 $(x_2+x_3)-(x_1+x_2)=x_3-x_1$。三个线性形式共面（线性相关），把三维空间压成了二维平面，**绝不能直接数成 $p=2, q=1$**！

#### 完整推演
1. **合法可逆变换降维（路径一）**：  
   令 $y_1=x_1+x_2,\ y_2=x_2+x_3,\ y_3=x_3$（系数矩阵为上三角且对角元全为 $1$，行列式为 $1\neq 0$，可逆！），则 $x_3-x_1=y_2-y_1$。代入原式：
   $$f = y_1^2 + y_2^2 - (y_2-y_1)^2 = 2y_1 y_2.$$
2. **配方读惯性指数**：  
   再作可逆变换 $y_1=z_1+z_2,\ y_2=z_1-z_2,\ y_3=z_3$，得 $f=2z_1^2-2z_2^2$，故正惯性指数 $p=1$，负惯性指数 $q=1$，选 **（B）**。

> **双保险验算（路径三：矩阵主子式）**：展开得 $A=\begin{pmatrix}0&1&1\\1&2&1\\1&1&0\end{pmatrix}$。第 1 行 + 第 3 行 = 第 2 行 $\implies |A|=0\ (\lambda_3=0)$；三个 2 阶主子式之和 $(-1)+(-1)+(-1)=-3<0 \implies \lambda_1\lambda_2<0$，必一正一负，立得 $p=1, q=1$。

#### 干扰项拆解与条件变式检验
- **（C）$2,1$（头号陷阱）**：忽略可逆性，直接按题干“两正一负”数项数。
- **（A）$2,0$ /（D）$1,2$**：展开或消元时算错符号。
- **条件变式**：若把最后一项改为 $-(x_3+x_1)^2$，结果如何？此时系数矩阵行列式 $\begin{vmatrix}1&1&0\\0&1&1\\1&0&1\end{vmatrix}=2\neq 0$，三线性形式**线性无关**，可直接令 $y_1=x_1+x_2,\ y_2=x_2+x_3,\ y_3=x_3+x_1$ 得 $f=y_1^2+y_2^2-y_3^2$，答案变为 **$p=2, q=1$（选 C）**。

---

### 例 2：2019 年第 8 题（选择题，4 分）

> **路径三典范**：先用矩阵方程锁特征值候选集，再用行列式锁重数。

<img src="../chapters/bank/2019/q08.png?v=5185da8e636c" alt="2019 第 8 题" width="794" style="display: block; width: 49.66em; max-width: 100%; height: auto; margin: 14px 0;">

#### 完整推演
1. **锁候选特征值**：$A$ 满足 $A^2+A-2E=O$，故 $A$ 的任一特征值 $\lambda$ 必满足 $\lambda^2+\lambda-2=(\lambda+2)(\lambda-1)=0 \implies \lambda\in\{1,-2\}$。
2. **用 $|A|=4$ 锁死重数**：$A$ 是 3 阶实对称阵，有 3 个实特征值 $\lambda_1,\lambda_2,\lambda_3\in\{1,-2\}$ 且 $\lambda_1\lambda_2\lambda_3=|A|=4$。逐一检验四种组合：
   - $(1,1,1)\to 1$；$(1,1,-2)\to -2$；**$(1,-2,-2)\to 4$（唯一满足）**；$(-2,-2,-2)\to -8$。
3. **直读规范形**：特征值为 $1,-2,-2$（$p=1, q=2$），规范形为 $y_1^2-y_2^2-y_3^2$，选 **（C）**。

#### 干扰项拆解与条件变式检验
- **（A）$y_1^2+y_2^2+y_3^2$**：见 $|A|=4>0$ 就误判正定（忘了 $q=2$ 时 $|A|$ 也为正）。
- **（B）与（D）**：负特征值个数为奇数，必有 $|A|<0$，与 $|A|=4$ 直接矛盾，可一眼排除。
- **条件变式**：若将 $|A|=4$ 改为 $|A|=-2$，特征值唯一锁定为 $1,1,-2$，规范形变为 $y_1^2+y_2^2-y_3^2$（选 B）。

---

### 例 3：2025 年第 22 题（解答题，12 分）

> **一题考透“合同定范围 vs 正交合同定值”**：第 1 问合同只锁特征值符号，第 2 问正交合同（即相似）锁死精确特征值！

<img src="../chapters/bank/2025/q22.png?v=3a600ea32180" alt="2025 第 22 题" width="794" style="display: block; width: 49.66em; max-width: 100%; height: auto; margin: 14px 0;">

#### 第一步怎么落笔
- **第（1）问信号**：$A$ 与 $B=\operatorname{diag}(k,6,0)$ **合同** $\implies$ 两者不仅同秩（必有 $|A|=0$ 定出 $a$），更同正负惯性指数 $(p,q)$（定出 $k$ 的符号范围）。
- **第（2）问信号**：出现**正交矩阵** $Q$ 满足 $Q^{\mathrm{T}}AQ=B$ $\implies$ 瞬间升级为**相似**，特征值必须完全相等（立刻把范围收窄为精确值 $k$）。

#### 第（1）问：合同定 $a$ 与 $k$ 的范围
1. **由秩定 $a$**：$A$ 与 $B=\operatorname{diag}(k,6,0)$ 合同，故 $r(A)=r(B)\le 2 \implies |A|=0$。展开行列式：
   $$|A| = \begin{vmatrix}4&1&-2\\1&1&1\\-2&1&a\end{vmatrix} = 4(a-1)-(a+2)-2(1+2) = 3a-12 = 0 \implies a=4.$$
2. **由惯性指数定 $k$ 的范围**：当 $a=4$ 时，$A=\begin{pmatrix}4&1&-2\\1&1&1\\-2&1&4\end{pmatrix}$。
   - $|A|=0$（有一特征值为 $0$），$\operatorname{tr}(A)=4+1+4=9$；
   - 三个 2 阶主子式之和为 $(4-1)+(16-4)+(4-1)=3+12+3=18$，故特征方程为 $\lambda(\lambda^2-9\lambda+18)=0$，解得 $A$ 的特征值为 **$\lambda_1=3,\ \lambda_2=6,\ \lambda_3=0$**。
   - 因此 $A$ 的惯性指数为 $(p,q)=(2,0)$。$B=\operatorname{diag}(k,6,0)$ 与 $A$ 合同 $\iff B$ 也有 $(p,q)=(2,0) \iff$ **$k > 0$**。

#### 第（2）问：正交合同定 $k$ 与 $Q$
1. **正交合同 $\implies$ 相似**：存在正交阵 $Q$ 使 $Q^{\mathrm{T}}AQ=B \iff Q^{-1}AQ=B$，故 $A$ 与 $B$ 特征值完全相同，由第（1）问立得 **$k = 3$**（也可用 $\operatorname{tr}(A)=\operatorname{tr}(B)\implies 9=k+6+0\implies k=3$）。
2. **按 $B=\operatorname{diag}(3,6,0)$ 的对角顺序排特征向量并单位化**：
   - $\lambda_1=3$：$(3E-A)\mathbf{x}=\mathbf{0}\implies \boldsymbol{\alpha}_1=(1,1,1)^{\mathrm{T}}$，单位化得 $\boldsymbol{q}_1=\frac{1}{\sqrt{3}}(1,1,1)^{\mathrm{T}}$；
   - $\lambda_2=6$：$(6E-A)\mathbf{x}=\mathbf{0}\implies \boldsymbol{\alpha}_2=(1,0,-1)^{\mathrm{T}}$，单位化得 $\boldsymbol{q}_2=\frac{1}{\sqrt{2}}(1,0,-1)^{\mathrm{T}}$；
   - $\lambda_3=0$：$A\mathbf{x}=\mathbf{0}\implies \boldsymbol{\alpha}_3=(1,-2,1)^{\mathrm{T}}$，单位化得 $\boldsymbol{q}_3=\frac{1}{\sqrt{6}}(1,-2,1)^{\mathrm{T}}$。
   （验算：$\boldsymbol{\alpha}_1,\boldsymbol{\alpha}_2,\boldsymbol{\alpha}_3$ 对应不同特征值，两两内积均为 $0$。）拼得正交矩阵：
   $$Q = (\boldsymbol{q}_1,\boldsymbol{q}_2,\boldsymbol{q}_3) = \begin{pmatrix}\frac{1}{\sqrt{3}}&\frac{1}{\sqrt{2}}&\frac{1}{\sqrt{6}}\\\frac{1}{\sqrt{3}}&0&-\frac{2}{\sqrt{6}}\\\frac{1}{\sqrt{3}}&-\frac{1}{\sqrt{2}}&\frac{1}{\sqrt{6}}\end{pmatrix}.$$

#### 条件变式检验
- **变式**：若第（2）问把 $B$ 改为 $\operatorname{diag}(6,k,0)$，正交矩阵 $Q$ 的列顺序该如何调整？必须把第 1 列与第 2 列互换，即 $Q=(\boldsymbol{q}_2,\boldsymbol{q}_1,\boldsymbol{q}_3)$，永远保证 **$Q$ 的第 $i$ 列对应 $B$ 的第 $i$ 个对角元**。

---

### 例 4：2020 年第 22 题（解答题，11 分）

> **可逆变换互化 $f \to g$**：先用合同（惯性指数相同）定参数 $a$，再用**规范形搭桥**（$f\to\text{规范形}\leftarrow g$）秒写可逆矩阵 $P$。

<img src="../chapters/bank/2020/q22.png?v=595513dcf0b1" alt="2020 第 22 题" width="794" style="display: block; width: 49.66em; max-width: 100%; height: auto; margin: 14px 0;">

#### 第一步怎么落笔
- **触发条件**：两个二次型 $f$ 与 $g$ 通过可逆线性变换 $\mathbf{x}=P\mathbf{y}$ 互化 $\iff P^{\mathrm{T}}AP=B$（$A,B$ 合同）。
- **通法口诀**：若分别找到可逆阵 $C_1, C_2$ 将 $f, g$ 化到**同一规范形** $\Lambda_0$（即 $C_1^{\mathrm{T}}AC_1=\Lambda_0=C_2^{\mathrm{T}}BC_2$），则令 $P=C_1C_2^{-1}$ 即满足 $P^{\mathrm{T}}AP=B$；实操中直接把两个配方后的平方底数联立相等，解出 $\mathbf{x}=P\mathbf{y}$ 最省算力！

#### 第（1）问：由合同（惯性指数相等）求 $a$
1. **读 $g$ 的惯性指数**：$g(y_1,y_2,y_3)=(y_1+y_2)^2+(2y_3)^2$。线性形式 $y_1+y_2$ 与 $2y_3$ 线性无关，故 $g$ 的惯性指数为 **$(p,q)=(2,0)$**（秩为 $2$）。
2. **读 $f$ 的特征值**：$f$ 的矩阵 $A=\begin{pmatrix}1&a&a\\a&1&a\\a&a&1\end{pmatrix}=(1-a)E+a\mathbf{1}\mathbf{1}^{\mathrm{T}}$，其三个特征值一眼读出为 $\lambda_1=1+2a,\ \lambda_2=\lambda_3=1-a$。
3. **匹配 $(p,q)=(2,0)$**：需要两个正特征值、一个零特征值：
   - 若 $1-a=0\ (a=1)$：特征值为 $3,0,0$，此时 $p=1\neq 2$，舍去；
   - 若 $1+2a=0\ (a=-\frac{1}{2})$：特征值为 $0,\frac{3}{2},\frac{3}{2}$，恰有 $p=2, q=0$！故 **$a=-\frac{1}{2}$**。

#### 第（2）问：规范形搭桥求可逆矩阵 $P$
将 $a=-\frac{1}{2}$ 代入 $f$ 并对 $x_1$ 配方：
$$f = x_1^2+x_2^2+x_3^2-x_1x_2-x_1x_3-x_2x_3 = \left(x_1-\frac{1}{2}x_2-\frac{1}{2}x_3\right)^2 + \frac{3}{4}(x_2-x_3)^2.$$
而 $g = (y_1+y_2)^2+(2y_3)^2$。令两者的两个平方底数分别相等，并补一个线性无关的第 3 式 $\frac{1}{2}(x_2+x_3)=y_2$ 凑满秩：
$$\begin{cases}x_1-\frac{1}{2}x_2-\frac{1}{2}x_3 = y_1+y_2,\\ \frac{\sqrt{3}}{2}(x_2-x_3) = 2y_3,\\ \frac{1}{2}(x_2+x_3) = y_2\end{cases} \implies \begin{cases}x_1 = y_1+2y_2,\\ x_2 = y_2+\frac{2}{\sqrt{3}}y_3,\\ x_3 = y_2-\frac{2}{\sqrt{3}}y_3.\end{cases}$$
即得可逆矩阵 $P=\begin{pmatrix}1&2&0\\0&1&\frac{2}{\sqrt{3}}\\0&1&-\frac{2}{\sqrt{3}}\end{pmatrix}$（验算：$|P|=-\frac{4}{\sqrt{3}}\neq 0$，且 $P^{\mathrm{T}}AP=B$；满足条件的 $P$ 不唯一）。

#### 条件变式检验
- **变式**：如果第（2）问要求“求**正交矩阵** $Q$ 将 $f$ 化为 $g$”，可能做到吗？**不可能！** 因为 $A$ 的特征值是 $\frac{3}{2},\frac{3}{2},0$，而 $B$ 的特征值是 $4,2,0$（不相似），两者只能通过**一般可逆变换（合同）**互化，不能通过正交变换（相似）互化！

---

## 四、真题回练与过关标准

### 1. 真题回练一：2023 年第 9 题（选择题，5 分）

<img src="../chapters/bank/2023/q09.png?v=7e1e45980b23" alt="2023 第 9 题" width="794" style="display: block; width: 49.66em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>点击核对思路与答案</summary>

- **答案**：**（B）**（$y_1^2-y_2^2$）
- **第一步避坑**：检查三个线性形式 $x_1+x_2,\ x_1+x_3,\ x_2-x_3$，立见 $(x_1+x_2)-(x_1+x_3)=x_2-x_3$，**线性相关**，直接排除（C）（D）。
- **降维定 $(p,q)$**：作可逆变换 $u=x_1+x_2,\ v=x_1+x_3,\ w=x_3$，则 $x_2-x_3=u-v$，代入得
  $$f = u^2+v^2-4(u-v)^2 = -3u^2+8uv-3v^2.$$
  对应 2 阶对称阵 $M=\begin{pmatrix}-3&4\\4&-3\end{pmatrix}$ 的行列式 $|M|=9-16=-7<0$，两特征值一正一负（$p=1, q=1$），规范形为 $y_1^2-y_2^2$。

</details>

### 2. 真题回练二：2026 年第 16 题（填空题，5 分）

<img src="../chapters/bank/2026/q16.png?v=acba6d6de546" alt="2026 第 16 题" width="794" style="display: block; width: 49.66em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>点击核对思路与答案</summary>

- **答案**：$2$
- **半正定秩速杀**：$\mathbf{x}^{\mathrm{T}}(AA^{\mathrm{T}})\mathbf{x}=\|A^{\mathrm{T}}\mathbf{x}\|^2\ge 0$，故 $AA^{\mathrm{T}}$ 天然半正定（$q=0$），正惯性指数 $p=r(AA^{\mathrm{T}})=r(A)$。
- 规范形为 $y_1^2 \iff p=1 \iff r(A)=1 \iff A$ 的两行成比例：
  $$\frac{a+2}{1}=\frac{3}{b}=\frac{-3a}{-1}=3a \implies a=1,\ b=1 \implies a+b=2.$$

</details>

### 3. 真题回练三：2018 年第 22 题（解答题，11 分）

<img src="../chapters/bank/2018/q22.png?v=5cb66eaee6bf" alt="2018 第 22 题" width="794" style="display: block; width: 49.66em; max-width: 100%; height: auto; margin: 14px 0;">

<details>
<summary>点击核对思路与答案</summary>

- **（1）求 $f(x_1,x_2,x_3)=0$ 的解**：  
  $f$ 是三个实数平方之和，故 $f=0$ 等价于齐次方程组 $C\mathbf{x}=\mathbf{0}$，其中 $C=\begin{pmatrix}1&-1&1\\0&1&1\\1&0&a\end{pmatrix}$，算得 $|C|=a-2$：
  - 当 $a\neq 2$ 时，$|C|\neq 0$，方程组仅有零解 $\mathbf{x}=(0,0,0)^{\mathrm{T}}$；
  - 当 $a=2$ 时，$C\to\begin{pmatrix}1&0&2\\0&1&1\\0&0&0\end{pmatrix}$，通解为 $\mathbf{x}=k(-2,-1,1)^{\mathrm{T}}\ (k\in\mathbb{R})$。
- **（2）求 $f$ 的规范形**：  
  注意 $f(\mathbf{x})=\|C\mathbf{x}\|^2=\mathbf{x}^{\mathrm{T}}(C^{\mathrm{T}}C)\mathbf{x}$ 天然半正定（$q=0$），且 $p=r(C^{\mathrm{T}}C)=r(C)$：
  - 当 $a\neq 2$ 时，$r(C)=3 \implies p=3, q=0$，规范形为 **$y_1^2+y_2^2+y_3^2$**（正定）；
  - 当 $a=2$ 时，$r(C)=2 \implies p=2, q=0$，规范形为 **$y_1^2+y_2^2$**（半正定）。

</details>

### 过关标准

合上讲义，面对一道二次型新题能独立做到以下五点即算过关：
1. **先查可逆性**：看到平方和求 $(p,q)$，第一反应查线性形式是否线性无关，相关即消元降维（2021-8、2023-9）；
2. **分清合同与相似**：合同只锁特征值符号 $(p,q)$，正交合同 = 相似，锁死精确特征值（2025-22、2020-22）；
3. **会用规范形搭桥**：两二次型互化时，各自配成规范形再联立即可直接写出可逆矩阵 $P$（2020-22）；
4. **秒杀 $A^{\mathrm{T}}A$ / $AA^{\mathrm{T}}$**：看到平方和矩阵立刻想到半正定（$q=0$）与 $p=r(A)$，跳过矩阵乘法（2026-16、2018-22）；
5. **正定闭环不漏条件**：绝不把 $|A|>0$ 误当正定，必查全部顺序主子式或全部特征值符号（2019-8）。

---

[« 上一篇：刚体旋转与实对称](03-orthogonality-symmetric.md)　　[返回总览](README.md)　　[下一篇：真题高频抽象表达的结构翻译 »](05-exam-deduction-reflexes.md)
