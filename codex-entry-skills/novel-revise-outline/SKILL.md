---
name: novel-revise-outline
description: 修改中文长篇小说后续大纲并安全级联到锚点、图谱和检索索引。用户提出“改纲续写”、调整主线后继续、重算下游状态，或输入“/改纲续写”时使用。
---

# 改纲续写

1. 完整读取相邻目录 `../novel-claude-ai/SKILL.md`，确认 `PROJECT_ROOT`、改纲内容和生效起始章节。
2. 修改 `00_memory/novel_plan.md` 前展示精确变更摘要并取得用户确认；不得由 Agent 擅自改动主线。
3. 保存大纲后执行：

   ```bash
   python3 <SKILL_ROOT>/scripts/novel_flow_executor.py revise-outline \
     --project-root <PROJECT_ROOT> --from-chapter <N> \
     --change-description "<改纲说明>"
   ```

4. 检查锚点备份、`outline_anchors.json`、图谱级联标记、RAG 重建结果和 `00_memory/revise_outline_report.md`。锚点重算或报告生成失败时停止。
5. 让用户确认影响报告；处理需要人工复核的 `cascade_pending` 节点后，才可用 `$novel-continue` 恢复写作。

`/改纲续写` 是原仓库中的工作流标签。在 Codex 中使用显示名“改纲续写”或显式输入 `$novel-revise-outline`。
