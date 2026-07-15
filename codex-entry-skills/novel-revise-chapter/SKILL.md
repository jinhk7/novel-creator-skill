---
name: novel-revise-chapter
description: 修订已写中文小说章节并级联更新受影响的记忆和索引。用户提出“修改章节”、返工已发布前章节、指定修改要求，或输入“/修改章节”时使用。
---

# 修改章节

1. 完整读取相邻目录 `../novel-claude-ai/SKILL.md`，确认 `PROJECT_ROOT`、目标章节和修改范围。
2. 读取目标章节、该章门禁产物、当前状态以及受影响的后续事实。若修改会改变主线，先转入 `$novel-revise-outline` 并取得用户确认。
3. 修改前创建可恢复快照；只按用户要求编辑正文，不改变未授权的剧情事实。
4. 在 `04_editing/gate_artifacts/<chapter_id>/revision_impact.md` 记录正文变化、角色/伏笔/时间线影响和需要复核的后续章节。
5. 对修订稿执行 `$novel-update-memory`、`$novel-check-consistency`、`$novel-calibrate-style`、`$novel-copyedit`、`$novel-gate-check`，通过后再执行 `$novel-update-index`。
6. 仓库没有独立的“修改章节”脚本或自动影响报告生成器；必须实际完成上述文件修改与级联，不得只生成建议后宣称修订完成。

`/修改章节` 是原仓库中的工作流标签。在 Codex 中使用显示名“修改章节”或显式输入 `$novel-revise-chapter`。
