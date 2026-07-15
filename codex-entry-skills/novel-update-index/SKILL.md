---
name: novel-update-index
description: 扫描中文小说章节并更新剧情检索索引和实体映射。用户提出“更新剧情索引”、重建RAG索引、章节改动后同步检索，或输入“/更新剧情索引”时使用。
---

# 更新剧情索引

1. 完整读取相邻目录 `../novel-claude-ai/SKILL.md`，确认包含 `03_manuscript/` 的 `PROJECT_ROOT`。
2. 默认执行增量构建：

   ```bash
   python3 <SKILL_ROOT>/scripts/plot_rag_retriever.py build --project-root <PROJECT_ROOT>
   ```

3. 仅当索引损坏、改纲级联或用户明确要求时追加 `--full-rebuild`。
4. 检查退出状态以及 `00_memory/retrieval/story_index.json`、`entity_chapter_map.json` 和章节元数据；报告扫描、更新与跳过数量。索引文件未生成时不得声称成功。

`/更新剧情索引` 是原仓库中的工作流标签。在 Codex 中使用显示名“更新剧情索引”或显式输入 `$novel-update-index`。
