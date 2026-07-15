# Codex 完整命令映射

Codex 不会把 `SKILL.md` 中的 `/命令` 文本注册为自定义内建斜杠命令。下表左栏是原仓库的跨工具工作流标签；在 Codex 中请选择同名显示项，或显式输入右栏的 `$skill-name`。

## 新手命令

| 工作流标签 | Codex 原生入口 |
|---|---|
| `/一键开书` | `$novel-start` |
| `/继续写` | `$novel-continue` |
| `/修复本章` | `$novel-repair` |
| `/新手模式` | `$novel-beginner-mode` |

## 创作命令

| 工作流标签 | Codex 原生入口 |
|---|---|
| `/写全篇` | `$novel-plan-full` |
| `/写作` | `$novel-write-chapter` |
| `/续写` | `$novel-resume` |
| `/批量写作` | `$novel-write-batch` |
| `/修改章节` | `$novel-revise-chapter` |
| `/一键写书` | `$novel-auto-write` |
| `/改纲续写` | `$novel-revise-outline` |

## 质量命令

| 工作流标签 | Codex 原生入口 |
|---|---|
| `/更新记忆` | `$novel-update-memory` |
| `/检查一致性` | `$novel-check-consistency` |
| `/风格校准` | `$novel-calibrate-style` |
| `/校稿` | `$novel-copyedit` |
| `/门禁检查` | `$novel-gate-check` |

## 检索与记忆命令

| 工作流标签 | Codex 原生入口 |
|---|---|
| `/更新剧情索引` | `$novel-update-index` |
| `/剧情检索` | `$novel-search-plot` |
| `/检索记忆` | `$novel-search-memory` |
| `/伏笔状态` | `$novel-foreshadow-status` |
| `/角色状态` | `$novel-character-status` |
| `/时间线` | `$novel-timeline` |
| `/联网调研` | `$novel-research` |

## 风格命令

| 工作流标签 | Codex 原生入口 |
|---|---|
| `/题材选风格` | `$novel-select-style` |
| `/风格提取` | `$novel-extract-style` |
| `/风格迁移` | `$novel-transfer-style` |
| `/风格库检索` | `$novel-search-style` |

## 分析命令

| 工作流标签 | Codex 原生入口 |
|---|---|
| `/拆书` | `$novel-analyze-book` |
| `/仿写` | `$novel-imitate` |
| `/双审` | `$novel-dual-review` |

安装脚本会把以上 30 个入口作为 `novel-claude-ai` 的同级 Skill 安装，并将实际清单写入 `TOOL_COMPAT.json`。安装后若选择器未刷新，请新建 Codex 任务或重启 Codex。
