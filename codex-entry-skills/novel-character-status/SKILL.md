---
name: novel-character-status
description: 汇总中文小说角色当前状态、关系、位置、目标和近期事件。用户提出“角色状态”、群像写作前核对人物、查询指定角色现状，或输入“/角色状态”时使用。
---

# 角色状态

1. 完整读取相邻目录 `../novel-claude-ai/SKILL.md`，确认 `PROJECT_ROOT` 和角色名；未指定角色时汇总当前活跃主要角色。
2. 交叉读取 `00_memory/character_tracker.md`、`novel_state.md`、`story_graph.json` 和最近相关章节。
3. 按角色输出身份、当前位置、身体/情绪状态、当前目标、关键关系、持有信息、最近事件和最后更新章节，并附证据位置。
4. `story_graph_builder.py generate-context` 可辅助查看活跃角色，但它可能排除已死亡角色；查询完整历史时必须直接检查追踪器和图谱。
5. 发现状态冲突时标记而非自行选择一个版本，并建议执行 `$novel-check-consistency`。

`/角色状态` 是原仓库中的工作流标签。在 Codex 中使用显示名“角色状态”或显式输入 `$novel-character-status`。
