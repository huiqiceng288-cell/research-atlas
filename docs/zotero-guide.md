# Zotero 连接指南

## 本地模式
1. 打开 Zotero 桌面版，设置 → 高级 → 允许此计算机上的其他应用程序与 Zotero 通信，保持运行。
2. 用本地静态服务器打开 Research Atlas，进入「导入与精读设置」的 Zotero 集成，选本地模式、localhost（或 127.0.0.1），点击测试连接。
3. 可选填写 8 位 Collection Key，点击拉取文献并确认；不填则尝试读取整个个人库。导入只读，不修改 Zotero。
4. 点击文献进入阅读器，尝试获取 PDF 子附件。如失败，在 Zotero 右键附件 → 显示文件，再用阅读器关联原文。

本地 API：`http://localhost:23119/api/`，个人库 ID 为 0。Zotero 可能要求 `Zotero-Allowed-Request` 请求头，应用已包含相关逻辑。该头不是绕过 CORS 的手段。若浏览器要求本地网络权限，只允许可信来源。仅当所用 Zotero 版本明确支持相应白名单时，按官方文档配置精确来源，例如 `http://127.0.0.1:5500`；不能保证 `network.cors_preflight.allowlist` 是通用解决方案。不要设置通配符、关闭浏览器防护或向公网开放端口。附件接口可能重定向 file://，静态前端无法强制读取。

## 云端模式
在 https://www.zotero.org/settings/keys 创建最小只读权限 Key，获取数字 User ID。选择云端模式输入两者，测试、导入。附件取决于 Zotero 文件同步和存储 CORS。Key 不预置，按会话重新输入。

## CSL-JSON 降级
Zotero 选择文献或分类 → 右键导出 → CSL JSON → 保存文件 → Research Atlas 点击「从 Zotero 导入（CSL-JSON）」→ 选择并确认。仅有题录，不含原始 PDF。无 API 或 Zotero 连接失败也可使用。

参考：https://www.zotero.org/support/dev/web_api/v3/local_api 和 https://www.zotero.org/support/dev/web_api/v3/basics 。
