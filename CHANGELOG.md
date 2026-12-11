# Changelog

## Generic classification
- Empty theory and method catalogue; dynamic open-vocabulary candidate extraction from imported texts, no field-specific presets.
- Blank configurable topic slots and independent new storage namespace.
- Method filter and matrix are derived only from current-project records.
- Local extraction of candidate evidence from PDF and available abstracts; manual correction and explicit re-identification.
- Adds cross-domain smoke tests for the classification logic.


## Initial public release candidate

- Empty initial library and independent public storage namespace.
- Preserves multi-project management, Zotero read-only import, bilingual reader, on-demand translation, highlighting, notes and backups.
- Removes the external academic skill workflow and the obsolete local PDF-layout API route; uses independent evidence-based academic reading prompts.
- Uses the same PDF.js 4.10.38 for import and reader, with script evaluation disabled. JSZip 3.10.1 is loaded on demand instead of embedding a vendor bundle; PDF/ZIP functions need CDN access.
- Adds documentation, fictional CSL-JSON records, logo, contribution and security guidance.
- Known limits: CDN access, Zotero browser restrictions, AI API access and machine-output verification.
