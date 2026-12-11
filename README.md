<p align="center"><img src="assets/logo/logo.svg" width="88" alt="Research Atlas logo"></p>

# Research Atlas

Research Atlas helps researchers organize a literature review in their browser. Map papers by topic, compare the theories and methods they use, and keep notes alongside the passages that support them.

**[Open Research Atlas](https://huiqiceng288-cell.github.io/research-atlas/)** · [Try the sample library](examples/demo-library.csl.json) · [Run locally](#run-locally)

The workspace opens with an empty library. You can import, organize, and annotate papers without an account or an AI key. The current app interface is in Chinese.

## Explore a research question

1. **Create a project.** Give it a name and a short description. Define keywords for up to six themes and add a glossary for recurring terms.
2. **Build your library.** Import PDFs, ZIP archives, CSL-JSON records, or items from Zotero. Check titles, authors, and publication years. If a record has no PDF, attach the file when you open it.
3. **Compare papers.** Explore the topic map and timeline. Use the theory and method matrix to see which approaches appear across studies. The map suggests connections based on the papers in your project. It does not establish citation relationships.
4. **Read and annotate.** Highlight passages in six colors, take notes, and mark papers for a second reading. If you enable translation, you can compare the original PDF with a Chinese translation page by page.
5. **Record open questions.** Use the research gaps view to capture questions for further investigation. Export reading progress as CSV and save a JSON backup of your project.

## Features

| Tool | What you can do |
| --- | --- |
| Library | Add records manually, search and filter papers, and follow DOI and Google Scholar links. |
| Topic map and timeline | Explore related studies and see how a topic develops over time. |
| Theory and method matrix | Review labels extracted locally from PDF text. Correct suggestions or add missing labels manually. Each project starts with an empty matrix. |
| PDF reader | Scroll continuously, zoom, jump to a page, and highlight selectable text. |
| Optional AI translation | Translate individual pages, reuse cached translations, revise terminology, and export translated text. |
| Optional AI reading notes | Extract full text, review sections, and check draft notes against the original evidence. |
| Zotero import | Read items from a local or online library, filter by collection, and retrieve attachments when available. Import is read-only. |
| Project management | Keep papers, PDFs, annotations, and translations separate across projects. Export a project as HTML or share an empty template. |

## Run locally

The hosted app requires no installation. To run your own copy, download and extract the ZIP from **Code → Download ZIP**, or clone the repository with Git.

```bash
git clone https://github.com/huiqiceng288-cell/research-atlas.git
cd research-atlas
python3 start-local.py
```

On Windows, use `py start-local.py`. Alternatively, run the following command in the project folder and open [localhost on port 8000](http://127.0.0.1:8000/).

```bash
python3 -m http.server 8000 --bind 127.0.0.1
```

You can also open `index.html` with the Live Server extension in [VS Code](https://code.visualstudio.com/). Use the same browser profile, address, and port each time so the app can find your saved projects. Opening the file directly with `file://` may limit storage and network access.

To explore the app without using your own papers, import [demo-library.csl.json](examples/demo-library.csl.json). It contains fictional bibliographic records.

## Optional integrations

**Zotero.** To import from [Zotero Desktop](https://www.zotero.org/download/), enable communication with other applications in the advanced settings. Keep Zotero running, select local mode in Research Atlas, and test the connection. The default endpoint is `http://localhost:23119/api/`. Browser permissions and cross-origin rules may restrict access to local files and attachments. Keep browser security protections enabled. See the [Zotero guide](docs/zotero-guide.md).

**AI services.** For page translation, choose DeepSeek, Kimi, OpenAI, or a compatible provider and enter the endpoint, model, and your own API key. Configure DeepSeek separately for full-text reading notes. Provider fees may apply. See the [API setup guide](docs/api-configuration.md).

## Storage and privacy

Research Atlas stores the project list and active project ID in localStorage. It uses IndexedDB for project data, figures, and PDFs. The hosted site and a local installation have separate storage.

- **Back up your work.** Clearing site data can erase your projects. Export JSON backups and keep the original PDFs.
- **Share carefully.** A project HTML export can contain research data. Use the empty template when sharing the app. Keep private papers, API keys, and confidential material out of public uploads.
- **Review what you send.** AI requests transmit selected text to your provider. Use only material you have permission to share. Local storage alone does not provide encryption or anonymity.

## Technical notes and limitations

The application uses HTML, CSS, and vanilla JavaScript in [index.html](index.html). It requires no build step, npm installation, or dedicated backend. The static server serves files only. The browser connects directly to Zotero and AI providers.

Recent versions of Chrome or Edge are recommended. The browser loads PDF.js 4.10.38 and JSZip 3.10.1 from a CDN as needed, so some features require internet access. Scanned PDFs may need OCR before text extraction.

Check translations, figures, formulas, citations, and AI-generated notes against the original paper. Attachment access and API compatibility vary by browser and provider. See the [validation notes](docs/validation.md) for test coverage.

## Documentation and contributions

The [user manual](docs/user-manual.md), [troubleshooting guide](docs/troubleshooting.md), and [publishing guide](docs/publishing.md) are available in Chinese.

Contributions to documentation, accessibility, features, and tests are welcome. Read the [contribution guidelines](CONTRIBUTING.md) and [security policy](SECURITY.md) before submitting changes. Use fictional or authorized test data.

## License

Research Atlas is released under the [MIT License](LICENSE). Third-party components retain their respective licenses. See [third-party notices](THIRD_PARTY_NOTICES.md).
