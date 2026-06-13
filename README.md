# Consulter

中文 | [English](#english)

Consulter 是一个 Codex 个人上下文插件。它会在普通对话中读取本地 `profile.md`，把简短个人资料作为上下文注入给 Codex；只有当你的 prompt 包含 `/consulter` 时，才会读取 `diary.md`。

## 它解决什么问题

- 让 Codex 记住你的长期背景：教育、技能、项目、目标、偏好。
- 普通对话默认只读取 profile，不读取 diary。
- `/consulter` 模式才读取 diary，适合做深度咨询、复盘、规划。
- Codex 可以把对话中出现的长期事实整理进 `profile.md`。
- 日记始终只读，Codex 不应该修改它。

## 默认本地路径

Windows 默认路径：

```text
D:\resource_daily
```

其他系统默认路径：

```text
~/resource_daily
```

你也可以用环境变量覆盖：

```powershell
$env:CONSULTER_RESOURCE_DIR="E:\resource_daily"
```

## 初始化私人资料目录

```powershell
py -3 plugins\consulter\scripts\init_resource_daily.py
```

这会创建：

```text
D:\resource_daily\profile.md
D:\resource_daily\diary.md
```

也可以指定目录：

```powershell
py -3 plugins\consulter\scripts\init_resource_daily.py --dir "E:\resource_daily"
```

## 在 Codex 中安装

如果你把本仓库 clone 到本地，可以添加 marketplace 后安装：

```powershell
codex plugin marketplace add <本仓库路径>
codex plugin add consulter@consulter-marketplace
```

安装后建议新开一个 Codex 对话，让新的 skill 和 hook 生效。

## 使用方式

普通 prompt：

```text
帮我规划一下香港研究生申请路线
```

结果：只读取 `profile.md`。

显式咨询 prompt：

```text
/consulter 根据我的资料和日记，帮我分析最近状态
```

结果：读取 `profile.md` 和 `diary.md`，但 `diary.md` 只读。

## 隐私原则

不要把真实资料上传到 GitHub。

不要上传：

```text
profile.md
profile_summary.md
diary.md
*.docx
```

本仓库只应该包含插件逻辑和示例文件。

## English

Consulter is a Codex personal context plugin. It injects a compact local profile into ordinary prompts and reads a private diary only when the prompt contains `/consulter`.

## What It Does

- Uses `profile.md` as long-term personal context.
- Keeps `diary.md` opt-in and read-only.
- Helps Codex tailor advice, resume writing, application materials, and learning plans.
- Provides scripts for initializing local resources and appending durable facts to the profile.

## Default Local Path

On Windows:

```text
D:\resource_daily
```

On other systems:

```text
~/resource_daily
```

Override with:

```powershell
$env:CONSULTER_RESOURCE_DIR="E:\resource_daily"
```

## Initialize

```powershell
py -3 plugins\consulter\scripts\init_resource_daily.py
```

## Privacy

Do not commit real personal data. Keep `profile.md`, `diary.md`, documents, PDFs, logs, and private resources outside the repository.
