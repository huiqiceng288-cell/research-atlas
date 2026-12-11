# AI 接口与翻译

本软件不提供账户、免费额度或预置密钥。使用者应自行确认服务可从浏览器访问，并遵守服务条款。

| 服务 | Chat Completions URL |
|---|---|
| DeepSeek | https://api.deepseek.com/chat/completions |
| Kimi / Moonshot | https://api.moonshot.cn/v1/chat/completions |
| OpenAI | https://api.openai.com/v1/chat/completions |
| 自定义 | 可信的兼容 HTTPS 或本机接口 |

双栏翻译：点击「翻译 API」，选服务、填完整 URL、账户可用模型、Key，保存本次会话；测试连接可能收费。左栏原文滚到当前页后点击翻译；确认数据发送。译文缓存按文献及页码管理，可重译、导出。扫描件无文字层时需先 OCR。模型名称随服务变化，以平台官方配置为准。

精读：在「导入与精读设置」的 DeepSeek API 面板配置 Key 和精读模型。先关联原文并「提取全文供精读」，再进入精读笔记生成草稿。该操作进行多轮模型请求，可能产生较多费用。核查环节也是 AI，不等于人工审核。其他服务主要在双栏翻译设置中配置。直接 HTTP 调用受 CORS 约束；本包不提供后端代理。若被拒绝，请使用兼容且允许当前网页来源的可信服务，或手动复制指令并粘贴生成结果。密钥不应出现在 Git、截图及备份中。
