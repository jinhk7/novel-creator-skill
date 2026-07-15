---
name: novel-search-plot
description: 从中文小说剧情索引检索与当前问题相关的可追溯章节片段。用户提出“剧情检索”、查找前文情节、为新剧情回读上下文，或输入“/剧情检索”时使用。
---

# 剧情检索

1. 完整读取相邻目录 `../novel-claude-ai/SKILL.md`，确认 `PROJECT_ROOT` 和具体剧情查询；查询不清楚时先把人物、冲突或事件目标收敛为一句话。
2. 执行显式检索：

   ```bash
   python3 <SKILL_ROOT>/scripts/plot_rag_retriever.py query \
     --project-root <PROJECT_ROOT> --query "<剧情问题>" \
     --top-k 4 --candidate-k 12 --auto-build --force
   ```

3. 读取 `00_memory/retrieval/next_plot_context.md`，返回命中的章节、相关片段和为何相关；不要只给无来源的记忆式答案。
4. 没有命中时说明索引覆盖范围，并按需先执行 `$novel-update-index` 后重试。

`/剧情检索` 是原仓库中的工作流标签。在 Codex 中使用显示名“剧情检索”或显式输入 `$novel-search-plot`。
