# `wu/` 语料处理与重构状态

> **板书归档版本**：Gemini 实战版本（2026-11-27 由 Hydrogen 全面重构，已取代早期 GPT 阶段仅完成 6/23 份的局部草稿）。

本页记录旧版 PDF 板书与逐课笔记的处理状态。新入库字幕与覆盖范围见 [武忠祥课程入口](../README.md)。

---

## 一、全库重构总览（23 份 PDF / 910 页）

| 模块 | 覆盖语料 | 实测规模 | 当前状态 |
| :--- | :--- | :---: | :--- |
| **顶层总纲 & 决策报告** | [WU_STYLE_PLAYBOOK.md](../WU_STYLE_PLAYBOOK.md)<br>[CHAPTER_UPGRADE_PROPOSAL.md](../CHAPTER_UPGRADE_PROPOSAL.md) | 23 份 PDF / 910 页全量提炼 | **已完成**：含 7 大模块第一眼路由表、`→ / ↛` 概念反例库、6 大 0 分红线与 `chapters/` 7 组 Before/After 实景对比 |
| **《17堂课》专题体系** | `wu/17/pdf/`（17 份 PDF）→ `wu/17/notes/`（17 篇） | 17 份 / 563 页 | **已全面重构为 Gemini 实战版**：清理 GPT 免责套话与空壳页表，补齐专题 2/3/10/11/12/13/14/15/16/18 全册 `fitz` 实证 |
| **《选填题速成》体系** | `wu/xt/pdf/`（6 份 PDF）→ `wu/xt/notes/`（6 篇） | 6 份 / 347 页（数二有效 5 份 289 页） | **已全面重构为 Gemini 实战版**：补齐选填 3/4/5 册高密度真题双轨拆解；第 6 册（58 页）明确做数一/三考纲隔离 |

---

## 二、选填分册（`wu/xt/notes/`）升级明细

- [01 · 函数性质与极限](https://github.com/dontng/m2/blob/2f4b14e5613865650b4935f50a11194fbd620531/wu/xt/notes/01-functions-limits.md)：47 页，23 处真题标注；提炼直接法 × 排除法双轨、奇偶周期原函数边界及海涅反例。
- [02 · 无穷小阶、间断点与可导性起步](https://github.com/dontng/m2/blob/2f4b14e5613865650b4935f50a11194fbd620531/wu/xt/notes/02-orders-continuity.md)：36 页，19 处真题标注；提炼泰勒展开对比、间断点分类及分母取零经典错误。
- [03 · 可导性、求导与函数性态](https://github.com/dontng/m2/blob/2f4b14e5613865650b4935f50a11194fbd620531/wu/xt/notes/03-derivatives-shape.md)：67 页，43 处真题标注；补全连续归约判可导、高阶导泰勒法、极值拐点排斥铁律与竖切线曲率圆。
- [04 · 积分性质、反常积分与几何物理应用](https://github.com/dontng/m2/blob/2f4b14e5613865650b4935f50a11194fbd620531/wu/xt/notes/04-integrals.md)：60 页，35 处真题标注；补全连续/可积/原函数关系、变限积分间断点、反常积分反例与构造 $F(x)$ 解函数方程。
- [05 · 微分方程、多元微分与二重积分](https://github.com/dontng/m2/blob/2f4b14e5613865650b4935f50a11194fbd620531/wu/xt/notes/05-ode-multivariable-double.md)：79 页，57 处真题标注；补全 ODE 全轴有界充要根、分段混偏定义、隐函数代点求偏导、换序求导与对称比较。
- [06 · 数一/三专属内容隔离](https://github.com/dontng/m2/blob/2f4b14e5613865650b4935f50a11194fbd620531/wu/xt/notes/06-series-higher-integrals.md)：58 页，36 处真题标注；明确标记无穷级数、三重积分、线面积分与场论为数一/三专属，数二直接跳过。

---

## 三、待用户拍板事项（`chapters/` 保持零改动）

`chapters/`（385 题）、`exams/`、`lineages/` 目前均未改动。下一步是否按 [升级评估报告](../CHAPTER_UPGRADE_PROPOSAL.md) 的 **方案 A（2 章试点）/ 方案 B（80–100 核心题）/ 方案 C（385 题全量）** 推进真题库升级与 [question-map.json](question-map.json) 全量打通，等待用户拍板。
