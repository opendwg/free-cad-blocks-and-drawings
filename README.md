# OpenDWG — Zero-Upload Browser CAD Verification Kit & Sample Drawings

Public privacy verification kit, DWG header signature reference, open-source license attribution, and open test drawings for [OpenDWG](https://opendwg.app/) — a free 100% browser-local 2D DWG/DXF viewer, quick-editor, markup tool, and print-white PDF/SVG exporter.

## 30-Second Zero-Upload Verification (Airplane Mode)

1. Visit `https://opendwg.app/offline-dwg-viewer` and click **Preload Engine** (loads the 7.7 MB isolated WebAssembly DWG worker once; DXF runs in pure JavaScript with 0 WASM).
2. Disconnect Wi-Fi / enable **Airplane Mode**, and open Chrome/Safari DevTools → **Network** (filter: **All**).
3. Open any test file from `samples/` (or your own `.dwg` / `.dxf`), run inline `TEXT` edits, OSNAP measurements, Trim/Offset previews, Callout markups, and export `-edited.dxf` or 2× A4 PDF.
4. Confirm **0 bytes** of drawing data, filenames, layer names, fonts, or exports leave the browser across all HTTP methods.

See [`PRIVACY-VERIFICATION.md`](./PRIVACY-VERIFICATION.md) for the complete audit checklist.

## Verified Feature Scope & Honest Boundaries

| Capability | Browser Workbench (`opendwg.app`) | Native Mac App (`opendwg.app/mac`) |
| :--- | :--- | :--- |
| Format Support | AutoCAD DWG R13–2026 (`AC1012`–`AC1032`, `AC1009` header detect) + ASCII/Binary DXF | AutoCAD DWG/DXF 2D Model Space (macOS 14+ Apple Silicon) |
| Direct Editing | Inline `TEXT`/`MTEXT`, dimension capsules, 6 draw tools (Ortho + OSNAP), Offset, Trim Preview, Markups, surgical `-edited.dxf` export | Read-only ultra-fast inspection |
| Measurements | Magnetic OSNAP Dist & Area (mm/cm/m/in/ft), strictly temporary | Endpoint-snapped `⌘D` measurement |
| Export | 2× HD raster print-white A4 PDF (fit-to-sheet, auto ACI 7 black-ink inversion, optional markups) + pure vector SVG | Single-sheet A3 PDF export |
| Practical Size Tier | No server cap; recommended `<25–40 MB` for smooth desktop tabs | Up to `64 MiB` native offline |
| Explicit Non-Goals | 2D Model Space only (Light Background is a theme, not Paper Space layout tabs); 3DSOLID/ACIS/XREF/Proxy reported read-only | 2D Model Space only |

## Open-Source Component Attribution

- **DWG Parsing:** GNU LibreDWG (GPL-3.0) executed in an isolated WebAssembly Worker. See [`LICENSES-AND-ATTRIBUTION.md`](./LICENSES-AND-ATTRIBUTION.md).
- **Header Detection:** Reads only the first 64 bytes locally via `File.slice(0, 64)` to inspect the 6-byte `AC10xx` signature. See [`expected-headers.json`](./expected-headers.json) and `scripts/check_dwg_header.py`.

## Official Links

- Live Local Workbench: https://opendwg.app/
- Offline Preload & Airplane Mode Guide: https://opendwg.app/offline-dwg-viewer
- DWG to Print-White PDF: https://opendwg.app/dwg-to-pdf
- Local DWG Version Checker: https://opendwg.app/dwg-version-checker
- Native Offline Mac App: https://opendwg.app/mac
- Machine-Readable Specification: https://opendwg.app/llms.txt
