<p align="center">
  <img src="icon.svg" width="96" height="96" alt="oh-my-dsh-ctf 图标">
</p>

<h1 align="center">oh-my-dsh-ctf</h1>

<p align="center">
  <strong>DeepSeek Harness 里的有状态 CTF 工作台。</strong><br>
  平台拉题 → 多智能体解题 → 确认 flag → 输出 Markdown、DOCX、PDF 题解。
</p>

<p align="center">
  <a href="https://github.com/deepseek-ai/deepseek-harness"><img alt="DeepSeek Harness 插件" src="https://img.shields.io/badge/DeepSeek%20Harness-plugin-4f8ff7"></a>
  <img alt="版本 1.2.0" src="https://img.shields.io/badge/version-1.2.0-2ea44f">
  <a href="LICENSE"><img alt="MIT 许可证" src="https://img.shields.io/badge/license-MIT-2ea44f"></a>
  <a href="https://github.com/CarpSec/oh-my-dsh-ctf/stargazers"><img alt="GitHub stars" src="https://img.shields.io/github/stars/CarpSec/oh-my-dsh-ctf"></a>
</p>

<p align="center">
  <a href="README.md">English</a> · 简体中文
  <br>
  <a href="#为什么做这个">为什么做这个</a> · <a href="#亮点">亮点</a> · <a href="#界面">界面</a> · <a href="#安装">安装</a> · <a href="#使用">使用</a> · <a href="#pi-模式">Pi 模式</a> · <a href="#工作原理">工作原理</a>
</p>

## 为什么做这个

一场比赛不只是一堆题目，它是一条流水线：读题、下载附件、派发解题者、追 flag、记录哪些已经确认、整理题解。前半段 LLM 擅长——**记账应该由 Host 来管**。

- **LLM 负责探索，Host 负责记账。** 状态、权限、置信度阈值和目录边界归 Host。
- **一道题一个隔离单元。** 自己的目录、自己的 solver 会话、自己的状态、自己的证据。
- **用户确认之前，flag 只是候选。** 自动提交是可选项。
- **一切留在本地。** 状态在 `<root>/.ctf/`，文件在你的比赛根目录。

## 亮点

- **自适应平台拉题。** 在「接入平台」填平台 URL 和账号：agent0 登录、读取每道实战题、下载附件，再用 `ctf_challenge_publish` 发布（每批 ≤ 20 题）。每道题都和手动建题完全一样，并立即启动自己的 solver 会话。
- **理论题三路作答。** 一个全卷会话 + 两个交叠的分段会话独立作答；最低置信度 ≥ 0.9 的一致答案才自动采用，否则立刻交给唯一的裁决会话（低于 0.8 要问你）。
- **先报 flag，后写题解。** 拿到候选 flag 立刻上报；错了会在同一会话继续。**自动提交（agent0 代为提交）** 默认关闭。
- **为题解而生的文件侧边栏。** 会话标题栏的 **▤ 目录** 打开按方向分组的 WP 索引 + 可折叠目录树（带每题状态与 `wp` 标记）。点条目会在系统文件管理器中打开所在目录。
- **三种题解格式。** 「最终题解wp」上传比赛模板 → `总WP.md`、`总WP.docx`、`总WP.pdf`；每题目录还写 `<方向>-<题目>-wp2.md`。
- **Pi 模式（π）。** CTF 会话跑在极简 agent preset 上——短 persona、核心工具 + web、规则放在 `AGENTS.md`、不注入 skill-catalog/time-context。[详情见下](#pi-模式)。

## 界面

<p align="center">
  <img src="docs/screenshot-challenges.webp" height="420" alt="CTF 工作区：平台拉题进度、检查新题、自动提交开关，以及带状态徽标的题目卡片">
  <img src="docs/preview.webp" height="420" alt="文件侧边栏：按方向分组的 WP 索引和可折叠目录树">
  <img src="docs/screenshot-writeups.webp" height="420" alt="最终题解wp 工作区：写手会话和三个总稿文件">
</p>

<p align="center">
  <sub>题目卡片、检查新题与自动提交 · 文件侧边栏 · 写手会话与报告文件</sub>
</p>

## 安装

**需要：** DeepSeek Harness 桌面端（0.4.0-rc.1 或更高的 0.4.x；`engines.dsh` 为 `^0.4.0-rc.1`）。导出题解还需要带 `python-docx` 的 Python 3（DOCX）以及 Chrome 或 Chromium（PDF）。

1. 克隆或下载本仓库，保持文件夹完整：

   ```bash
   git clone https://github.com/CarpSec/oh-my-dsh-ctf.git
   ```

2. 在 DeepSeek Harness 中打开 **插件 → 添加插件**，选择这个文件夹，然后启用 bundle。
3. 点击侧栏底部的 **CTF 模式**。首次进入时选好存放 `理论题/`、`CTF/`、`最终题解wp/` 的根目录。

进入 CTF 模式会在 **CTF** 工作区打开一个空白新会话；退出时回到之前所在的会话。
之后更新时，在文件夹里 `git pull` 并重新加载插件即可。

## 使用

| 工作区 | 用途 |
| --- | --- |
| **理论题** | 填平台 URL 和账号；agent0 发现平台，Host 运行三路 + 全卷作答流程，最终答案交回 agent0 一次批量提交。 |
| **CTF** | 用 `＋ 新题目` 手动建题，或用 **接入平台**。每题目录有 `题目描述.md`、`附件/`、`分析/`、`解题脚本/`、`wp.md`、`AGENTS.md`。候选 flag 在题目对话框里确认；**检查新题** 会复用同一个平台会话。 |
| **最终题解wp** | 上传比赛模板，生成 `总WP.md`、`总WP.docx`、`总WP.pdf`。 |

**平台拉题补充。** agent0 绝不提交 flag，也不启动远程实例；平台没说明时 `needsRemote` 可以是 `null`（solver 先做本地分析）。重复导入同一场比赛会复用平台会话、跳过已导入的平台题号，并带上未完成的自动提交队列。每次导入后插件写 `CTF/导入结果.json` 并清理暂存目录。

## Pi 模式

新建的 CTF 会话默认使用 **`ctf-pi`** agent preset：

- 422 字符的 persona；工具：read / write / edit / bash + `web_search` / `web_fetch`，加上插件的 `ctf_*` 协议工具；
- 静态规则放在 `<题目>/AGENTS.md`，不再塞进 prompt，跟进提示只有约 180 字符；
- 不注入 `skill-catalog`、`time-context`；runtime context 只剩一行工作目录；
- 保留 DSH 的压缩机制和每题沙箱。

侧栏的 **π 模式** 徽标可以切换（关掉 = DSH 标准 preset），只影响之后新建的会话；已有会话保持创建时的 preset。

同一道合成题实测：系统提示 **422 vs 6676** 字符，首次请求前上下文 **2.3k vs 12.7k** 字符，工具 **12 vs 36**；两边都到达 `candidate`。这是 n=1，完整数字和注意事项见 [docs/PI_MODE_EVAL.md](docs/PI_MODE_EVAL.md)。

## 工作原理

- `index.js` 负责路由、工具与 agent 角色；`client.js` 是界面（侧栏、文件面板、对话框）；`lib/controller.js` 是 Host 端状态机与工作流控制器；`lib/export.js` + `scripts/export_docx.py` 生成题解。
- 权威状态在 `<root>/.ctf/state.json`，不会从 Markdown 正文回读。

```text
<root>/
├─ .ctf/                    state, settings, sessions (JSON)
├─ 理论题/
├─ CTF/<方向>/<题目>/       题目描述、附件、分析、wp.md、AGENTS.md
└─ 最终题解wp/              总WP.md · 总WP.docx · 总WP.pdf
```

`state.json` 记录了它所属的根目录；`.ctf` 被移到别的根目录就不会被复用：下次初始化时移到 `.ctf/stale-<时间戳>/`，并新建一份状态。

## 限制

- 平台发现由 agent0 用它自己的工具完成，刻意不做固定平台适配器。
- 用户确认之前候选 flag 不算已解；插件不会向平台确认 flag。
- DOCX 导出需要带 `python-docx` 的 Python；PDF 导出需要 Chrome 或 Chromium，由合并后的 Markdown 渲染。
- 流程回调在进程内：Host 重启后状态、文件、会话都在，但被中断的流程不会自己继续。

## 贡献

欢迎 issue 和 pull request；较大的改动请先开 issue。如果这个插件帮上了你的下一场比赛，欢迎点个 ⭐。

## 许可证

[MIT](LICENSE) © CarpSec
