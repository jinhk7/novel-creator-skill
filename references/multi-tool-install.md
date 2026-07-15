# 跨工具安装教程

本技能支持以下工具的一键安装：
- Codex
- Claude Code
- OpenCode
- Gemini CLI
- Antigravity

统一安装脚本：`scripts/install-portable-skill.sh`

## 1. Codex
```bash
bash scripts/install-portable-skill.sh --tool codex --force
```
默认安装到：`~/.codex/skills/novel-claude-ai`

安装脚本还会安装“完整命令参考”对应的 30 个同级 Codex 原生入口。新手入口包括：
- `~/.codex/skills/novel-start`（界面显示“一键开书”）
- `~/.codex/skills/novel-continue`（界面显示“继续写”）
- `~/.codex/skills/novel-repair`（界面显示“修复本章”）
- `~/.codex/skills/novel-beginner-mode`（界面显示“新手模式”）

全部映射见 `codex-command-map.md`，实际安装清单见主 Skill 目录的 `TOOL_COMPAT.json`。`/一键开书` 等名称是工作流标签，不是 Codex 内建斜杠命令。

不要把源码仓库本身克隆到 `~/.codex/skills/`，否则源码根 Skill 与安装产物会被重复扫描。源码应放在普通开发目录中。

## 2. Claude Code
```bash
bash scripts/install-portable-skill.sh --tool claude-code --force
```
默认安装到：`~/.claude/skills/novel-claude-ai`

## 3. OpenCode
```bash
bash scripts/install-portable-skill.sh --tool opencode --force
```
默认安装到：`~/.opencode/skills/novel-claude-ai`

## 4. Gemini CLI
```bash
bash scripts/install-portable-skill.sh --tool gemini-cli --force
```
默认安装到：`~/.gemini/skills/novel-claude-ai`

## 5. Antigravity
```bash
bash scripts/install-portable-skill.sh --tool antigravity --force
```
默认安装到：`~/.antigravity/skills/novel-claude-ai`

## 自定义目录
```bash
bash scripts/install-portable-skill.sh --tool <tool> --dest <目标目录> --force
```

## 安装后检查
确认以下文件存在：
- `SKILL.md`
- `novel-creator.md`
- `novel-creator.json`
- `agents/openai.yaml`（Codex UI 元数据）
- 对应工具入口文件（如 `CLAUDE.md` / `GEMINI.md` / `OPENCODE.md` / `ANTIGRAVITY.md`）
- `TOOL_COMPAT.json`

推荐写作链路（跨工具一致）：
1. `/新手模式 开启`
2. `/一键开书`
3. `/继续写`
4. `/修复本章`（仅门禁失败时）

高级链路（可选）：
1. `/剧情检索`
2. `/写作`
3. `/更新记忆`
4. `/检查一致性`
5. `/风格校准`
6. `/校稿`
7. `/门禁检查`
8. `/更新剧情索引`

在 Codex 中，上述标签分别使用 `codex-command-map.md` 中的 `$novel-*` 入口。

真实执行器（可直接在项目目录运行）：
- `python3 scripts/novel_flow_executor.py one-click --project-root <项目目录> --title <书名> --genre <题材> --idea <剧情种子>`
- `python3 scripts/novel_flow_executor.py continue-write --project-root <项目目录> --query "<新剧情>"`
