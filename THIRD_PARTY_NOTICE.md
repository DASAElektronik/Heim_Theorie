# Third-Party Notice

This repository is a reconstruction and audit workspace. It references third-party source material, including Heim-related PDFs, ZIP archives, spreadsheets, OCR text, page images, and external reference data.

Third-party materials are not licensed by this repository's `LICENSE`, `LICENSE-CODE`, or `LICENSE-DOCS` files unless explicitly stated in a source-specific notice.

## Repository Policy

- Do not commit third-party PDFs, ZIP archives, XLSM workbooks, scans, generated page images, or OCR text derived from third-party documents unless the license and redistribution rights are explicitly documented.
- Keep provenance metadata, file inventories, source registers, checksums, notes, and project-authored analysis in Git.
- Keep local copies of third-party source material outside Git or in ignored paths.
- Treat OCR and source-check images as working artifacts, not as redistributable source material.

## Resonance and lifetime references (S012)

The numerical comparisons in `04_reconstruction/alpha_audit/wessel_inputs.json`
and the associated reports use reference values from Michael Wessel’s
[reconstruction](https://github.com/lambdamikel/heim-mass-formula-reconsidered/blob/887848bf39902f4c40bf82693da422f9faa2e479/README.md#L2665-L2680)
of Eli Gildish’s 2006 implementation. Wessel specifies attribution and
non-commercial use for the upstream materials. See the
[source register for this comparison](03_notes/WESSEL_SOURCES_2026-12-14.md)
for individual tables, scripts and outputs. The calculations in this
repository were implemented independently.

The [additional numeric references](04_reconstruction/alpha_audit/wessel_tests.json)
for the ground masses, searches, density tests and appendix comparisons
use the same revision and attribution. The [source notes](03_notes/WESSEL_TESTS_2026-12-14.md)
identify the individual tables and the separately implemented checks.

## Current Excluded Areas

- `01_sources/heim_primary/`
- `01_sources/heim_primary_unpacked_untrusted/`
- `01_sources/heim_secondary/`
- `01_sources/mainstream_reference/`
- `07_outputs/extracted_text/`
- `07_outputs/source_check_images/`
- `07_outputs/xlsm_static_export/`

These paths may exist locally for audit work but are intentionally ignored for public repository publication.
