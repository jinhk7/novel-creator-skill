---
name: novel-calibrate-style
description: 对照既定风格档案检测并修正中文小说章节的文风偏移。用户提出“风格校准”、检查视角节奏或对话比例、补风格报告，或输入“/风格校准”时使用。
---

# 风格校准

1. 完整读取相邻目录 `../novel-claude-ai/SKILL.md`、项目 `00_memory/style_anchor.md` 和目标章节；没有风格锚点时先转入 `$novel-select-style` 或 `$novel-extract-style`。
2. 对照锚点检查叙述视角、平均句长、段落节奏、对话比例、情绪强度、常用词和禁用模式。可运行 `text_humanizer.py report --chapter-file <CHAPTER_FILE>` 辅助识别机械表达，但不得把 AI 痕迹报告冒充风格校准。
3. 在不改变剧情事实、角色动机和事件顺序的前提下修正明确偏移；不确定的审美选择保留给用户决定。
4. 将基线、测得偏移、实际修改和结论写入 `04_editing/gate_artifacts/<chapter_id>/style_calibration.md`。
5. 复读修订稿并确认风格指标已回到锚点范围；只写一份建议报告但不执行用户要求的校准，不算完成。

`/风格校准` 是原仓库中的工作流标签。在 Codex 中使用显示名“风格校准”或显式输入 `$novel-calibrate-style`。
