# Contributing

1. Fork and clone the repository. Create `feature/...`, `fix/...` or `docs/...` branch.
2. Run `index.html` on a local static server; use fictional demo data, never private research.
3. Make a focused change. Run `python3 tests/check_release.py`; test the affected browser flow and record actual results.
4. Commit with a clear message and submit a pull request describing changes, tests and limitations.

Keep the single-file app runnable without a build step. Preserve project isolation and safe export; no API keys in sources, test fixtures or screenshots. Retain third-party notices. Only contribute code you have permission to license under the project terms.
