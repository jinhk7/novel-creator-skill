---
name: novel-write-chapter
description: 按现有大纲创作一个中文小说章节并完成强制质量闭环。用户提出“写作”、手动推进单章、指定章节目标，或输入“/写作”时使用。
---

# 写作

1. 完整读取相邻目录 `../novel-claude-ai/SKILL.md`，确认 `PROJECT_ROOT`，并按主 Skill 的低上下文策略读取计划、状态和必要检索片段。
2. 明确本章节奏档位、A/B/C 配额、章节目标、主要冲突和章末悬念。存在门禁失败的上一章时停止，转入 `$novel-repair`。
3. 将纯正文写入 `03_manuscript/*.md`；不得把分析、TODO、角色标签或审核说明混入正文。
4. 把相邻目录解析为绝对 `SKILL_ROOT`，对已写章节执行完整闭环：

   ```bash
   python3 <SKILL_ROOT>/scripts/novel_flow_executor.py continue-write \
     --project-root <PROJECT_ROOT> --chapter-file <CHAPTER_FILE> \
     --query "<本章目标>" --no-auto-draft --force-run
   ```

5. 核验记忆、一致性、节奏、风格、校稿、门禁和索引产物。仅当新的 `gate_result.json` 显示 `passed: true` 才报告章节完成。

`/写作` 是原仓库中的工作流标签。在 Codex 中使用显示名“写作”或显式输入 `$novel-write-chapter`。
