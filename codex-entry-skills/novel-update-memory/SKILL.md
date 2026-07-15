---
name: novel-update-memory
description: 把指定章节的新事实同步到中文小说的长期记忆和结构化状态。用户提出“更新记忆”、同步角色伏笔时间线、补门禁产物，或输入“/更新记忆”时使用。
---

# 更新记忆

1. 完整读取相邻目录 `../novel-claude-ai/SKILL.md` 与 `../novel-claude-ai/references/gate-artifacts-spec.md`，确认 `PROJECT_ROOT`、章节号和 `CHAPTER_FILE`。
2. 从正文提取本章新增或变化的角色状态、关系、地点、时间、事件、世界规则和伏笔；逐项与现有记忆核对，不覆盖仍然有效的历史事实。
3. 更新 `00_memory/novel_state.md`、角色/伏笔/时间线/世界状态追踪器和近期摘要，并在 `04_editing/gate_artifacts/<chapter_id>/memory_update.md` 记录有依据的变更。
4. 对知识图谱先提取建议，再审核并应用：

   ```bash
   python3 <SKILL_ROOT>/scripts/story_graph_updater.py extract \
     --project-root <PROJECT_ROOT> --chapter <N> --chapter-file <CHAPTER_FILE>
   python3 <SKILL_ROOT>/scripts/story_graph_updater.py apply \
     --project-root <PROJECT_ROOT> --chapter <N>
   ```

5. 低置信度更新不得用 `--force-low-confidence` 自动吞入；应列出给用户或人工复核。核验变更确已写入文件后再报告完成。

`/更新记忆` 是原仓库中的工作流标签。在 Codex 中使用显示名“更新记忆”或显式输入 `$novel-update-memory`。
