# GitHub 发布指南（维护者）

本包已包含实际 `index.html`，不要替换为含个人文献的版本。先确认 MIT 版权主体（默认 Research Atlas Contributors）、第三方代码来源和全部许可证，并完成真实浏览器、Zotero、AI 联调。不要上传旧版个人 HTML、PDF、密钥或浏览器数据库。先创建 Private 仓库测试，再自行公开。

1. 解压并在终端进入 `research-atlas` 文件夹。
2. 在 https://github.com/new 创建名为 `research-atlas` 的空仓库；不额外初始化 README / license。
3. 执行以下命令（替换 GitHub 用户名和提交者身份）：

```bash
git init
git branch -M main
git config user.name "YOUR_NAME"
git config user.email "YOUR_NOREPLY_EMAIL"
python3 tests/check_release.py
git status --short --ignored
git add index.html start-local.py .nojekyll README.md LICENSE .gitignore CHANGELOG.md CONTRIBUTING.md SECURITY.md THIRD_PARTY_NOTICES.md CITATION.cff assets examples docs licenses tests .github
git diff --cached --name-only
git diff --cached --stat
git commit -m "feat: prepare Research Atlas public release"
git remote add origin https://github.com/YOUR_USERNAME/research-atlas.git
git push -u origin main
```

使用 GitHub CLI、SSH 或安全凭证管理器认证，不把 Token 写入源代码。检查 GitHub 仓库所有文件后，再添加标签与 Release：

```bash
git tag -a initial-release -m "Research Atlas"
git push origin initial-release
```

GitHub Releases 创建版本，上传公开 ZIP 作为可选下载附件；GitHub Pages 可设置 main / root，在线地址以实际仓库为准。HTTPS 页面本地 Zotero 访问仍受浏览器限制，推荐本地运行。更新版本尽量保留原公开存储命名空间，否则先备份迁移。

**About:** Local-first AI research workspace for literature maps, bilingual PDF reading, Zotero import, and academic knowledge management.

**Topics:** research-tools, literature-review, zotero, pdf-reader, ai-translation, local-first, javascript, indexeddb, academic-research

**Quick start:** Download ZIP → Extract → Open index.html with Live Server → Import literature → Configure your own API (optional).

正式发布前：确认此前暴露过的 API Key 已撤销；核对当前 Git 暂存内容、版权、许可证、截图、示例和测试报告；更新 CITATION.cff 中的维护者与仓库链接（如愿意公开）。.gitignore 不会阻止嵌入 HTML 的隐私，也不会移除 Git 已跟踪的文件。
