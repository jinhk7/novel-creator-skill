---
name: novel-plan-full
description: 把模糊创意扩展为中文长篇小说的完整路线图、卷章大纲和执行状态。用户提出“写全篇”、百万字规划、大纲重建，或输入“/写全篇”时使用。
---

# 写全篇

1. 完整读取相邻目录 `../novel-claude-ai/SKILL.md`，并按需读取 `../novel-claude-ai/references/million-word-roadmap.md` 与 `../novel-claude-ai/references/genre-style-matrix.md`。
2. 确认小说 `PROJECT_ROOT`、书名、题材和剧情种子；严格补齐目标读者、写作风格、核心禁区、自动化等级、目标规模五项确认。
3. 把相邻的 `../novel-claude-ai` 解析为绝对 `SKILL_ROOT`，执行：

   ```bash
   python3 <SKILL_ROOT>/scripts/novel_flow_executor.py one-click \
     --project-root <PROJECT_ROOT> --title "<书名>" --genre "<题材>" \
     --idea "<剧情种子>" --target-audience "<目标读者>" \
     --writing-style "<写作风格>" --core-taboo "<核心禁区>" \
     --automation-level "<手动|半自动|全自动>" --target-words <目标总字数>
   ```

4. 检查 `00_memory/idea_seed.md`、`million_word_blueprint.md`、`novel_plan.md`、`novel_state.md` 和锚点产物。根据确认内容补全模板占位，但不得擅自改动用户已确认的主线。
5. 说明该入口生成的是全篇路线图和项目骨架，不是一次性生成全部正文；只有实际存在且通过门禁的章节才能算成稿。

`/写全篇` 是原仓库中的工作流标签。在 Codex 中使用显示名“写全篇”或显式输入 `$novel-plan-full`。
