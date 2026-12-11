# Third-party notices

The top-level MIT license covers only eligible Research Atlas code. Dependencies retain their own terms.

| Component | Version / usage | License and source |
|---|---|---|
| JSZip | 3.10.1, loaded on demand from a version-pinned CDN | MIT selected from MIT/GPLv3; [upstream license](https://github.com/Stuk/jszip/blob/v3.10.1/LICENSE.markdown), [local copy](licenses/JSZip-MIT.txt) |
| pako | Included in JSZip upstream browser bundle | MIT and applicable zlib portions; [source](https://github.com/nodeca/pako), [MIT text](licenses/pako-MIT.txt) |
| PDF.js | 4.10.38; external version-pinned CDN module and worker | Apache 2.0, [upstream license](https://github.com/mozilla/pdf.js/blob/v4.10.38/LICENSE), [local Apache text](licenses/PDFJS-Apache-2.0.txt) |
| Zotero | Documented local and web API; not distributed | [API documentation](https://www.zotero.org/support/dev/web_api/v3/local_api) |

JSZip and PDF.js assets are not vendored in this release. They are loaded from version-pinned CDNs when needed. The listed license texts are provided for reference; consult the upstream package and transitive notices before vendoring or redistributing those libraries. No separate academic skill package or Python translation workflow is bundled or required. No implied affiliation with Zotero, Mozilla or AI providers.

**Maintainer review:** the public candidate is prepared with the requested MIT choice. The maintainer must confirm code provenance and all applicable notices before public release; the package is not a legal audit.
