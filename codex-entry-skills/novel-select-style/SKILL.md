---
name: novel-select-style
description: 按题材、读者、平台和节奏偏好选择中文小说基线文风。用户提出“题材选风格”、开书定文风、比较题材风格方案，或输入“/题材选风格”时使用。
---

# 题材选风格

1. 完整读取相邻目录 `../novel-claude-ai/SKILL.md` 与 `../novel-claude-ai/references/genre-style-matrix.md`。
2. 确认题材、目标读者、发布平台、节奏偏好、叙述视角和用户禁区；信息不足时给出 2–3 个有明确差异的候选。
3. 为每个候选说明句长、段落、对话占比、节奏、情绪强度、视角和禁用模式，不以模糊形容词代替可执行约束。
4. 用户确认后，将选定基线和项目修正项写入 `<PROJECT_ROOT>/00_memory/style_anchor.md`；已有锚点时保留历史并记录变更原因。
5. 报告选定风格及其对后续 `$novel-calibrate-style` 的校验标准。

`/题材选风格` 是原仓库中的工作流标签。在 Codex 中使用显示名“题材选风格”或显式输入 `$novel-select-style`。
