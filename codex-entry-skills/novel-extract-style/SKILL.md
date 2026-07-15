---
name: novel-extract-style
description: 从中文样章提取可复用的量化风格指纹并同步到风格库。用户提出“风格提取”、分析样章文风、沉淀风格档案，或输入“/风格提取”时使用。
---

# 风格提取

1. 完整读取相邻目录 `../novel-claude-ai/SKILL.md`，确认风格名称、一个或多个样章文件，以及可选 `PROJECT_ROOT`。
2. 样章应是真实正文且数量足以代表目标文风；分析或元信息文件不得混入。
3. 执行当前脚本真实参数：

   ```bash
   python3 <SKILL_ROOT>/scripts/style_fingerprint.py \
     <样章1> <样章2> --profile-name "<风格名>" \
     --project-root <PROJECT_ROOT>
   ```

4. 检查项目风格档案、`style_anchor.md` 和全局风格库索引是否实际更新；报告句长、段落、对话、视角、标点、高频短语和风格标签。
5. 不使用旧文档中的 `--style-name` 或 `--sample-files` 参数；命令失败时先查看 `--help`，不得伪造提取结果。

`/风格提取` 是原仓库中的工作流标签。在 Codex 中使用显示名“风格提取”或显式输入 `$novel-extract-style`。
