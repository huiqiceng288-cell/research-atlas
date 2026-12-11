# Research Atlas | 人机协作文献地图

<p align="center"><img src="assets/logo/logo.svg" width="96" alt="Research Atlas"></p>
<p align="center"><strong>From scattered papers to structured knowledge.</strong><br>A local-first, AI-assisted academic research workspace.</p>

![License](https://img.shields.io/badge/license-MIT-blue) ![JavaScript](https://img.shields.io/badge/JavaScript-ES6%2B-F7DF1E) ![Backend](https://img.shields.io/badge/backend-not_required-lightgrey)

## 简介 / Overview

Research Atlas 是一个纯前端、浏览器本地优先的科研工作台，将文献管理、主题关系网络、时间线、原文与译文双栏阅读、证据型 AI 精读及个人阅读进度整合到一个网页。初始文献为零，不包含个人数据或密钥。无需注册 Research Atlas 账户，不需要 npm 安装或专用后端。

## 🚀 Quick start / 快速启动

**Download ZIP → Extract → Open `index.html` with Live Server → Import papers → Configure your own API (optional).**

1. GitHub 仓库点击 **Code → Download ZIP**，解压到独立文件夹。
2. 安装 [VS Code](https://code.visualstudio.com/) 和 Live Server 扩展；打开解压后的 `research-atlas` 文件夹。
3. 右键 `index.html` → **Open with Live Server**。浏览器通常打开 `http://127.0.0.1:5500/index.html`（实际端口以界面为准）。
4. 在页面上方新建项目；在「导入与精读设置」填写研究主题。
5. 导入 PDF、ZIP 或 `examples/demo-library.csl.json`（虚构测试题录）。不需要 AI Key 就可进行基础文献管理。

也可直接双击 `index.html`，但 `file://` 下浏览器存储及跨域能力存在差异。推荐固定使用同一个本地静态服务地址。

若已安装 Python 3，在项目目录执行：

```bash
python3 -m http.server 8000 --bind 127.0.0.1
```

或运行包内的 `python3 start-local.py`，自动打开浏览器。Windows 可用 `py start-local.py` 或 `py -m http.server 8000 --bind 127.0.0.1`。打开 `http://127.0.0.1:8000/`，Ctrl+C 停止。

开发者可从实际仓库复制 Git URL 后执行 `git clone <实际仓库URL>`，进入项目目录，按上述方式运行。这里的尖括号是占位符，请替换后执行。

## ✨ Features / 功能

| 模块 | 能力 |
|---|---|
| 📚 文献库 | PDF / ZIP / CSL-JSON 导入、手动题录、搜索、筛选、候选分类、DOI 与 Scholar 跳转 |
| 🕸 主题地图 | 六个空白可配置主题、候选关联网络、时间线、随文献动态生成的理论与方法矩阵 |
| 📖 双栏阅读 | PDF.js 原文连续滚动、缩放、按页定位、右栏中文译文 |
| 🌐 AI 翻译 | 按需逐页翻译、重译、译文缓存、导出文本、术语表 |
| 🧠 AI 精读 | 全文证据提取、分段阅读、笔记草稿、模型核查与人工复核 |
| 🖍 划词高亮 | 六色悬浮工具栏、清除、保存；支持可选文字层 |
| 🗂 多项目 | 新建与切换、独立存储文献、笔记、译文、高亮及 PDF |
| 🔄 Zotero | 本地/云端只读导入、分页、指定分类、尝试按需读取附件；非双向同步 |
| 📊 阅读管理 | 已精读、未精读、没读懂；阅读进度与 CSV 导出 |
| 🛡 数据管理 | JSON 备份、当前项目 HTML 导出、纯净模板导出 |

## 🖼 Screenshots / 界面预览

截图使用虚构示例项目，不含私人文献及密钥。见 [截图目录](assets/screenshots/README.md)。

<!-- 维护者：截图准备好后取消下面的注释。不要上传私人项目截图。
![Overview](assets/screenshots/overview.png)
![Literature map](assets/screenshots/literature-map.png)
![Bilingual reader](assets/screenshots/reader.png)
![Zotero integration](assets/screenshots/zotero.png)
-->

## ⚙ 配置 / Prerequisites

- 推荐近期版本 Chrome 或 Edge。PDF.js 4.10.38 从固定版本 CDN 加载，首次 PDF 解析需联网；JSZip 3.10.1 也按需从固定版本 CDN 加载。不是完整离线包。
- Zotero 可选：安装 [Zotero](https://www.zotero.org/download/)，设置 → 高级 → 允许此计算机上的其他应用程序与 Zotero 通信。保持桌面端运行，选择本地模式，测试连接，拉取文献。默认 `http://localhost:23119/api/`。浏览器的 CORS / 本地网络权限以及附件 `file://` 跳转可能阻止直连，Live Server 不能保证解决。不要禁用浏览器安全策略。详见 [Zotero 指南](docs/zotero-guide.md)。
- AI 可选：逐页翻译在「翻译 API」设置中选择 DeepSeek、Kimi、OpenAI 或自定义兼容服务，填写完整 URL、模型及本人 Key；长文精读在设置页的 DeepSeek API 区域独立配置。详见 [API 指南](docs/api-configuration.md)。调用可能收费。

## 🔬 Workflow / 完整使用流程

1. 创建项目，设置中英文名称、简介、六个主题关键词及术语表。
2. 导入 PDF / ZIP、Zotero 或 CSL-JSON；检查作者、题名、年份及主题。题录导入不等于 PDF 导入。
3. 查看地图、时间线、理论方法；候选关系不等同真实引用网络。新项目的理论与研究方法完全为空，PDF 导入后本地提取明确的方法/理论名称，矩阵及筛选器仅展示当前项目已出现的标签。自动识别是候选结果，不需要 AI Key；未识别时可手动补充。主题关键词初始为空，配置后自动匹配。
4. 点击文献进入双栏阅读；没有 PDF 时选择原文文件进行关联。
5. 按需翻译当前页，核对数字、公式、引文及原文顺序；已缓存译文可复用。
6. 需要全文精读时，先提取全文，再打开精读笔记；可手写笔记或按需生成 AI 草稿。
7. 划词选择六色高亮，设置个人阅读状态；在研究空白页记录待验证问题。
8. 导出当前项目 JSON，保留原始 PDF；分享软件时使用「导出纯净模板」，而非含数据 HTML。

完整逐项教程：[用户使用手册](docs/user-manual.md) · [故障排查](docs/troubleshooting.md)。

## 🏗 Architecture / 技术架构

应用代码（HTML、CSS、原生 JavaScript）集中在 `index.html`，没有构建步骤。项目列表与当前项目 ID 用 LocalStorage 管理；文献状态、图表资源及 PDF 使用 IndexedDB 的项目级存储。切换项目会保存并重新载入页面。PDF.js 用于解析、渲染与文本层，JSZip 用于解压，Zotero 和 AI 通过 fetch 调用。静态服务器只负责传输网页，不是 API 代理。

```text
research-atlas/
├── index.html                   # 完整应用入口与源码
├── start-local.py               # 可选本地静态启动器
├── README.md                    # 中英项目简介与快速启动
├── LICENSE                      # 自有代码 MIT 授权
├── THIRD_PARTY_NOTICES.md        # 第三方版权与依赖
├── .gitignore                    # 防止误提交私有文件
├── assets/                      # Logo 和截图说明
├── examples/                    # 虚构 CSL-JSON 示例
├── docs/                        # 使用手册、配置与发布指南
├── licenses/                    # 依赖许可证
├── tests/                       # 静态源代码检查
└── .github/                     # Issue 与 PR 模板
```

## 🔐 Privacy / 隐私

本地优先不是绝对离线、加密或匿名。浏览器数据库受访问来源、端口及浏览器配置影响；清除站点数据可能丢失资料。AI 请求会把选定论文文本传给配置的服务；Zotero Web API 及 CDN 同样需要联网。API 密钥由使用者自行输入，页面不预置密钥；不要公开含个人数据的备份、截图或导出 HTML。第三方脚本在浏览器中运行，请仅在可信环境使用。不要上传未获授权的论文或保密研究资料。

## 🧪 Status / 验证与限制

当前项目为公开发布候选包。基础功能可用性见 [测试记录](docs/validation.md)。真实 Zotero 附件、AI API 及跨浏览器兼容性仍需用户环境验证。扫描 PDF 可能需先 OCR；图表提取及解释并非自动正式核验；AI 翻译和精读仅供辅助。PDF 依赖 CDN，不保证完全离线。

## 🤝 Contributing / 参与贡献

欢迎贡献文档、无障碍改进、功能与测试。请参阅 [CONTRIBUTING.md](CONTRIBUTING.md) 与 [SECURITY.md](SECURITY.md)。使用虚构或获授权的测试数据，严禁提交私人论文和密钥。

## 📄 License / 许可证

项目自有且有权授权的代码采用 [MIT License](LICENSE)；第三方组件保留自身版权与许可证，见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。发布者需确认自有代码授权及第三方来源。AI 生成内容可能有误，不保证能直接用于学术发表；请遵守学术诚信和版权规范。

**English summary:** Start locally with a static HTTP server, create a project, import literature, and optionally configure your own AI or Zotero credentials. All AI-generated reading notes require human review. Zotero import is read-only and browser-dependent. No proprietary backend is bundled.
