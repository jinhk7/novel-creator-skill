---
name: novel-foreshadow-status
description: 汇总中文小说伏笔的埋设、推进、回收和超期状态。用户提出“伏笔状态”、查看未回收线索、检查伏笔截止章节，或输入“/伏笔状态”时使用。
---

# 伏笔状态

1. 完整读取相邻目录 `../novel-claude-ai/SKILL.md`，确认 `PROJECT_ROOT` 和当前章节号。
2. 读取 `00_memory/foreshadowing_tracker.md` 与 `story_graph.json`；可执行以下命令生成未解决伏笔上下文：

   ```bash
   python3 <SKILL_ROOT>/scripts/story_graph_builder.py generate-context \
     --project-root <PROJECT_ROOT> --chapter <N> --max-foreshadows 50
   ```

3. 按“已埋设、推进中、已回收、超期、状态不明”汇总，列出伏笔名称、首次章节、最近推进、计划回收点和证据位置。
4. 跟踪器与图谱冲突时明确标记并建议执行 `$novel-update-memory`；不得把缺失信息推断成已回收。

`/伏笔状态` 是原仓库中的工作流标签。在 Codex 中使用显示名“伏笔状态”或显式输入 `$novel-foreshadow-status`。
