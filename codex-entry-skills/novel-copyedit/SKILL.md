---
name: novel-copyedit
description: 对中文小说章节执行两遍式校对润色并降低机械化表达。用户提出“校稿”、去AI味、修订发布稿、补校稿产物，或输入“/校稿”时使用。
---

# 校稿

1. 完整读取相邻目录 `../novel-claude-ai/SKILL.md`、`../novel-claude-ai/references/humanizer-guide.md` 与目标章节。
2. 先生成检测报告和两遍式修订提示：

   ```bash
   python3 <SKILL_ROOT>/scripts/text_humanizer.py report --chapter-file <CHAPTER_FILE>
   python3 <SKILL_ROOT>/scripts/text_humanizer.py prompt --chapter-file <CHAPTER_FILE>
   ```

3. 第一遍处理机械连接、过度总结、翻译腔、对话同质化等模式；第二遍以普通读者视角复读并修正仍显突兀之处。锁定人物、事件、时间、伏笔和剧情因果。
4. 再次运行检测，把修订后的纯正文回写 `CHAPTER_FILE`；将前后差异、保留事实和残余风险写入 `04_editing/gate_artifacts/<chapter_id>/copyedit_report.md`，并在同目录 `publish_ready.md` 保存最终发布稿与真实发布结论。
5. `text_humanizer.py` 只检测和生成提示，不会实际修改正文；必须完成修订和复检。只有确实达到发布标准时，`publish_ready.md` 才能写“PASS/通过/可发布”，否则明确写失败。

`/校稿` 是原仓库中的工作流标签。在 Codex 中使用显示名“校稿”或显式输入 `$novel-copyedit`。
