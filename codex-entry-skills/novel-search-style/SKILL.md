---
name: novel-search-style
description: 从项目与全局风格库检索适合中文小说需求的可复用风格档案。用户提出“风格库检索”、查已有风格、按题材或效果筛选，或输入“/风格库检索”时使用。
---

# 风格库检索

1. 完整读取相邻目录 `../novel-claude-ai/SKILL.md`，确认题材、目标读者、平台和期望效果。
2. 搜索项目内 `00_memory/style_anchor.md`、风格档案、`02_knowledge_base/12_style_skills.md`，以及 `<SKILL_ROOT>/assets/style_library/` 中的档案和索引。
3. 按题材适配、节奏、对话比例、视角、句长和禁用模式排序，返回候选档案路径、关键指标、匹配理由和差异。
4. 索引中的绝对路径可能来自另一台机器；必须核对当前文件实际存在，失效路径不可作为可用候选。
5. 没有匹配项时建议 `$novel-select-style` 新建基线或 `$novel-extract-style` 从样章提取，不得虚构库中档案。

`/风格库检索` 是原仓库中的工作流标签。在 Codex 中使用显示名“风格库检索”或显式输入 `$novel-search-style`。
