---
name: novel-check-consistency
description: 对照大纲和长期记忆检查中文小说章节的剧情、设定、人物与时间线冲突。用户提出“一致性检查”、查设定矛盾、补一致性报告，或输入“/检查一致性”时使用。
---

# 检查一致性

1. 完整读取相邻目录 `../novel-claude-ai/SKILL.md` 与 `../novel-claude-ai/references/gate-artifacts-spec.md`，确认 `PROJECT_ROOT`、章节号和正文。
2. 对照 `novel_plan.md`、`novel_state.md`、角色/伏笔/时间线/世界状态以及必要的 RAG 片段，进行语义级事实比对。
3. 运行结构化校验作为辅助：

   ```bash
   python3 <SKILL_ROOT>/scripts/story_graph_builder.py validate --project-root <PROJECT_ROOT>
   python3 <SKILL_ROOT>/scripts/outline_anchor_manager.py check --project-root <PROJECT_ROOT> --chapter <N>
   python3 <SKILL_ROOT>/scripts/anti_resolution_guard.py check \
     --project-root <PROJECT_ROOT> --chapter-file <CHAPTER_FILE>
   ```

4. 把已核对事实、冲突、严重度、证据位置和修正建议写入 `04_editing/gate_artifacts/<chapter_id>/consistency_report.md`。脚本通过不代表语义检查通过。
5. 存在会改变剧情事实的冲突时先修正文或请求决定，不得把报告结论伪写为通过。

`/检查一致性` 是原仓库中的工作流标签。在 Codex 中使用显示名“检查一致性”或显式输入 `$novel-check-consistency`。
