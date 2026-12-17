# Free 2D CAD Blocks & Reference Drawings (`.dxf`) + 2026 Free & Offline DWG Viewer Guide

[![License: MIT / CC0](https://img.shields.io/badge/License-MIT%20%2F%20CC0-blue.svg)](#license)
[![Format: Standard 2D DXF](https://img.shields.io/badge/Format-Metric%20mm%202D%20DXF-teal.svg)](#cad-block-gallery-20-free-drawings)
[![Works With](https://img.shields.io/badge/Compatible-AutoCAD%20%7C%20LibreCAD%20%7C%20QCAD%20%7C%20Browser-brightgreen.svg)](#how-to-use-these-cad-blocks)

Downloading a simple door swing, title block, or electrical symbol online shouldn't mean clicking through spam pop-ups, broken RAR archives, or mandatory account walls.

This repository provides **20 clean, standard metric (mm) 2D CAD blocks and reference drawings in open `.dxf` format** across 5 everyday categories — **MIT / CC0 free for commercial projects, zero sign-up, zero ads, clean named layers**, ready to drop into AutoCAD, LibreCAD, QCAD, BricsCAD, DraftSight, or a local browser CAD viewer.

It also includes a **neutral 2026 comparison of free and offline DWG/DXF viewers** (highlighting cloud-upload NDA risks and real feature trade-offs) plus a **3-minute troubleshooting guide** for the 4 most common DWG headaches.

---

## Quick Navigation

- [CAD Block Gallery (20 Free Drawings Across 5 Categories)](#cad-block-gallery-20-free-drawings)
- [How to Use These CAD Blocks](#how-to-use-these-cad-blocks)
- [2026 Free & Offline DWG / DXF Viewers: Honest Comparison](#2026-free--offline-dwg--dxf-viewers-honest-comparison)
- [3-Minute DWG Troubleshooting Guide (4 Common Headaches)](#3-minute-dwg-troubleshooting-guide-4-common-headaches)
- [License](#license)

---

## CAD Block Gallery (20 Free Drawings)

All drawings use **metric millimeters (`$INSUNITS = 4`)**, clean 2D Model Space geometry at `Z = 0`, standard semantic layer names, and standard ASCII DXF so every file can be audited in plain text and opened in virtually any CAD tool.

### 1. Architecture (`drawings/architecture/` — 5 Drawings)

| # | Preview | Drawing & Download | Key Specs & Dimensions | Layers & Entities |
| :-: | :---: | :--- | :--- | :--- |
| 01 | <img src="previews/architecture/single-swing-door-900mm.png" width="180" alt="Single Swing Door (900 mm)"> | **[Single Swing Door (900 mm)](drawings/architecture/single-swing-door-900mm.dxf)** | Standard 900mm clear opening hinged door in 200mm wall (1806.15 × 1285.3 mm) | `0`, `A-ANNO-DIMS`, `A-ANNO-TEXT`, `A-DOOR` (+4 more) · 32 entities |
| 02 | <img src="previews/architecture/double-sliding-window-1800mm.png" width="180" alt="Double Sliding Window (1800 mm)"> | **[Double Sliding Window (1800 mm)](drawings/architecture/double-sliding-window-1800mm.dxf)** | 1800mm wide double-track aluminum sliding window in 200mm wall (2763.79 × 644.9 mm) | `0`, `A-ANNO-DIMS`, `A-ANNO-TEXT`, `A-GLAZ` (+1 more) · 31 entities |
| 03 | <img src="previews/architecture/l-shape-staircase-plan.png" width="180" alt="L-Shape Staircase Plan"> | **[L-Shape Staircase Plan](drawings/architecture/l-shape-staircase-plan.dxf)** | 90-degree quarter-turn staircase (1000mm flight, 280mm treads, 14 risers) (3366.03 × 3831.6 mm) | `0`, `A-ANNO-DIMS`, `A-ANNO-TEXT`, `A-FURN` (+2 more) · 61 entities |
| 04 | <img src="previews/architecture/studio-apartment-floorplan.png" width="180" alt="Studio Apartment Floorplan (7.2 x 5.4 m)"> | **[Studio Apartment Floorplan (7.2 x 5.4 m)](drawings/architecture/studio-apartment-floorplan.dxf)** | Complete 39 m2 studio apartment plan with walls, doors, windows, kitchen, bath & furniture (8072.4 × 6075.93 mm) | `0`, `A-ANNO-DIMS`, `A-ANNO-TEXT`, `A-DOOR` (+6 more) · 100 entities |
| 05 | <img src="previews/architecture/office-meeting-room-layout.png" width="180" alt="Office Meeting Room Layout (10-Person)"> | **[Office Meeting Room Layout (10-Person)](drawings/architecture/office-meeting-room-layout.dxf)** | 6600x4500mm executive conference room with 10 seats, AV wall & glazed corridor (7401.2 × 5118.27 mm) | `0`, `A-ANNO-DIMS`, `A-ANNO-TEXT`, `A-DOOR` (+5 more) · 199 entities |

### 2. Furniture (`drawings/furniture/` — 5 Drawings)

| # | Preview | Drawing & Download | Key Specs & Dimensions | Layers & Entities |
| :-: | :---: | :--- | :--- | :--- |
| 06 | <img src="previews/furniture/living-room-sofa-set.png" width="180" alt="Living Room Sofa Set"> | **[Living Room Sofa Set](drawings/furniture/living-room-sofa-set.dxf)** | 3-seat sofa, 2 armchairs, coffee table, side table & area rug (4105.2 × 3378.85 mm) | `0`, `A-ANNO-DIMS`, `A-EQPM`, `A-FURN` (+2 more) · 94 entities |
| 07 | <img src="previews/furniture/dining-table-6-seat.png" width="180" alt="Dining Table (6-Seat Set)"> | **[Dining Table (6-Seat Set)](drawings/furniture/dining-table-6-seat.dxf)** | 1800x950mm dining table with 6 chairs and clearance zone (3205.38 × 2238.75 mm) | `0`, `A-ANNO-DIMS`, `A-ANNO-TEXT`, `A-EQPM` (+2 more) · 127 entities |
| 08 | <img src="previews/furniture/bedroom-queen-bed-nightstands.png" width="180" alt="Bedroom Queen Bed & Nightstands"> | **[Bedroom Queen Bed & Nightstands](drawings/furniture/bedroom-queen-bed-nightstands.dxf)** | 1600x2050mm queen bed with pillows, duvet fold & dual 500mm nightstands (3244.64 × 2632.32 mm) | `0`, `A-ANNO-DIMS`, `A-EQPM`, `A-FURN` (+2 more) · 58 entities |
| 09 | <img src="previews/furniture/office-workstation-desk-chair.png" width="180" alt="Office Workstation Desk & Chair"> | **[Office Workstation Desk & Chair](drawings/furniture/office-workstation-desk-chair.dxf)** | 1600x800mm desk with dual monitors, pedestal drawer & ergonomic swivel chair (1926.16 × 1618.88 mm) | `0`, `A-ANNO-DIMS`, `A-EQPM`, `A-FURN` (+1 more) · 85 entities |
| 10 | <img src="previews/furniture/bathroom-vanity-toilet-shower.png" width="180" alt="Bathroom Vanity, Toilet & Shower"> | **[Bathroom Vanity, Toilet & Shower](drawings/furniture/bathroom-vanity-toilet-shower.dxf)** | 3-fixture bathroom layout (2600x1800mm) with vanity, WC & 900x900 shower (2900.0 × 2247.92 mm) | `0`, `A-ANNO-DIMS`, `A-ANNO-TEXT`, `A-DOOR-SWING` (+4 more) · 63 entities |

### 3. Title Blocks (`drawings/title-blocks/` — 3 Drawings)

| # | Preview | Drawing & Download | Key Specs & Dimensions | Layers & Entities |
| :-: | :---: | :--- | :--- | :--- |
| 11 | <img src="previews/title-blocks/iso-a4-landscape-titleblock.png" width="180" alt="ISO A4 Landscape Title Block (297 x 210 mm)"> | **[ISO A4 Landscape Title Block (297 x 210 mm)](drawings/title-blocks/iso-a4-landscape-titleblock.dxf)** | ISO 5457 / 7200 compliant A4 landscape drawing border, zone grid & title block (297.0 × 210.0 mm) | `0`, `T-BRDR`, `T-GRID`, `T-TEXT` · 72 entities |
| 12 | <img src="previews/title-blocks/iso-a3-landscape-titleblock.png" width="180" alt="ISO A3 Landscape Title Block (420 x 297 mm)"> | **[ISO A3 Landscape Title Block (420 x 297 mm)](drawings/title-blocks/iso-a3-landscape-titleblock.dxf)** | ISO 5457 / 7200 A3 landscape border, zone grid, title block & revision table (420.0 × 297.0 mm) | `0`, `T-BRDR`, `T-GRID`, `T-TEXT` · 102 entities |
| 13 | <img src="previews/title-blocks/arch-d-metric-border-titleblock.png" width="180" alt="ARCH D Metric Title Block (914 x 610 mm)"> | **[ARCH D Metric Title Block (914 x 610 mm)](drawings/title-blocks/arch-d-metric-border-titleblock.dxf)** | Architectural ARCH D sheet border with vertical right-hand title strip, north arrow & revision log (914.0 × 610.0 mm) | `0`, `T-BRDR`, `T-GRID`, `T-TEXT` · 28 entities |

### 4. Mechanical (`drawings/mechanical/` — 4 Drawings)

| # | Preview | Drawing & Download | Key Specs & Dimensions | Layers & Entities |
| :-: | :---: | :--- | :--- | :--- |
| 14 | <img src="previews/mechanical/mounting-bracket-plate-100x60.png" width="180" alt="Mounting Bracket Plate (100 x 60 mm)"> | **[Mounting Bracket Plate (100 x 60 mm)](drawings/mechanical/mounting-bracket-plate-100x60.dxf)** | CNC 100x60x8mm bracket plate with R8 fillets, 4x M8 holes & central Ø26 bore (158.98 × 102.62 mm) | `0`, `M-CNTR`, `M-DIMS`, `M-HIDN` (+2 more) · 57 entities |
| 15 | <img src="previews/mechanical/pipe-flange-dn50-4bolt.png" width="180" alt="Pipe Flange DN50 (4-Bolt PN16)"> | **[Pipe Flange DN50 (4-Bolt PN16)](drawings/mechanical/pipe-flange-dn50-4bolt.dxf)** | EN 1092-1 DN50 4-bolt pipe flange with OD 165, PCD 125, Bore 60.3 & side cross-section (297.0 × 214.74 mm) | `0`, `M-CNTR`, `M-DIMS`, `M-HIDN` (+2 more) · 45 entities |
| 16 | <img src="previews/mechanical/spur-gear-24-teeth-profile.png" width="180" alt="Spur Gear (24 Teeth, Module 3)"> | **[Spur Gear (24 Teeth, Module 3)](drawings/mechanical/spur-gear-24-teeth-profile.dxf)** | 24-tooth spur gear profile (m=3, PCD=72mm, OD=78mm, Ø24 bore with 8mm keyway) (107.88 × 102.54 mm) | `0`, `M-CNTR`, `M-DIMS`, `M-PART` (+1 more) · 26 entities |
| 17 | <img src="previews/mechanical/hex-bolt-m10-orthographic.png" width="180" alt="Hex Bolt M10 x 50 (Orthographic)"> | **[Hex Bolt M10 x 50 (Orthographic)](drawings/mechanical/hex-bolt-m10-orthographic.dxf)** | ISO 4014 M10x50 hex bolt orthographic front & top views with thread lines (83.86 × 78.66 mm) | `0`, `M-CNTR`, `M-DIMS`, `M-HIDN` (+2 more) · 38 entities |

### 5. Electrical (`drawings/electrical/` — 3 Drawings)

| # | Preview | Drawing & Download | Key Specs & Dimensions | Layers & Entities |
| :-: | :---: | :--- | :--- | :--- |
| 18 | <img src="previews/electrical/lighting-and-switch-symbols.png" width="180" alt="Lighting & Switch CAD Symbols (IEC/AIA)"> | **[Lighting & Switch CAD Symbols (IEC/AIA)](drawings/electrical/lighting-and-switch-symbols.dxf)** | 12 standard architectural lighting luminaire and control switch symbols (3600.0 × 3040.0 mm) | `0`, `E-BUS`, `E-LITE`, `E-SYMB` (+3 more) · 56 entities |
| 19 | <img src="previews/electrical/power-outlet-panel-symbols.png" width="180" alt="Power Outlet & Panel Symbols"> | **[Power Outlet & Panel Symbols](drawings/electrical/power-outlet-panel-symbols.dxf)** | 12 standard power receptacle, data, distribution panel & grounding symbols (3600.0 × 3040.0 mm) | `0`, `E-BUS`, `E-POWR`, `E-SYMB` (+3 more) · 58 entities |
| 20 | <img src="previews/electrical/single-line-distribution-diagram.png" width="180" alt="Single-Line Distribution Diagram (400V 3P)"> | **[Single-Line Distribution Diagram (400V 3P)](drawings/electrical/single-line-distribution-diagram.dxf)** | Commercial 400V/230V 3-phase main distribution panel single-line schematic with 6 outgoing feeders (5292.8 × 3672.0 mm) | `0`, `E-BUS`, `E-POWR`, `E-SYMB` (+2 more) · 85 entities |

---

## How to Use These CAD Blocks

- **Single file**: Click any drawing link above → click **Download raw file**.
- **Full pack (all 20 files)**: Click the green **Code** button → **Download ZIP**.
- **Insert in desktop CAD**: Use `INSERT` (AutoCAD / BricsCAD / DraftSight) or `File → Import → Block` (LibreCAD / QCAD). All blocks are drawn 1:1 in millimeters.
- **Inspect or mark up in your browser without installing CAD**: Open any `.dxf` (or your own `.dwg`) locally in [OpenDWG](https://opendwg.app/) — zero uploads, zero sign-up.

---

## 2026 Free & Offline DWG / DXF Viewers: Honest Comparison

Choosing the wrong DWG viewer wastes time — or worse, uploads confidential NDA client drawings to a third-party cloud server. Here is an objective side-by-side comparison of the 6 main free options in 2026.

| Viewer | Cloud Upload Required? (NDA Risk) | Platforms | Works Offline? | Formats & AutoCAD Versions | Editing, Markup & White-BG PDF | Honest Limitations |
| :--- | :---: | :--- | :---: | :--- | :--- | :--- |
| **Autodesk Viewer** | **Yes** (uploads to Autodesk cloud, 30-day temporary link) | Web browser (all OS) | No | Broadest: 2D & 3D DWG (all versions), DXF, RVT, STEP, Paper Space layouts, XREFs | View, markups, comments, measurements, section planes; print view | Requires Autodesk sign-in and cloud upload — unsuitable for NDA or air-gapped drawings; no direct geometry editing |
| **Autodesk DWG TrueView** | **No** (100% local desktop) | **Windows only** | **Yes** | Official engine: full 2D & 3D DWG/DXF, Paper Space layouts, XREFs, CTB/STB + DWG TrueConvert downgrading | True scaled engineering PDF plotting (A4–A0, CTB/STB); read-only viewer | Windows only; heavy multi-GB installation — impractical on macOS, Linux, Chromebook, or quick laptop checks |
| **ShareCAD** | **Yes** (server-side rendering) | Web browser | No | DWG, DXF, DWF, HPGL, STEP, IGES, STL; 2D & basic 3D | Layer toggle, basic distance measurement, black/white bg, PDF export | Uploads files to external servers (avoid for NDA work); ad-supported free tier; view-only |
| **Moonforge DWG Viewer** | **No** (100% browser-local; zero analytics/cookies) | Web browser (open-source GPL; self-hostable) | Yes (especially when self-hosted) | 2D DWG & DXF (client-side WASM) | Geometric snapping measurements + **scaled vector PDF export (A4–A0 / Letter)** | View-only (no direct text/geometry edits or redline callout export); PDF text is outlined (not searchable); standard open-source limits on complex 3D/proxies |
| **LibreCAD** | **No** (100% local open-source desktop) | Windows, macOS, Linux | **Yes** | Native **2D DXF**; **DWG import is experimental/limited** | Full 2D drafting, layers, blocks, OSNAP, scaled PDF/SVG export | Requires desktop install; modern binary `.dwg` files (`AC1027`–`AC1032`) often need conversion to `.dxf` first |
| **OpenDWG** (`opendwg.app`) | **No** (0 bytes uploaded; verifiable in Airplane Mode) | Web browser (all OS) + native offline Apple Silicon Mac app (`/mac`) | **Yes** (browser engine preload + permanent offline Mac app) | 2D Model Space DWG (R13–2026 / `AC1012`–`AC1032`, `<1 ms` version check) + ASCII/Binary DXF (0 WASM) + custom local `.SHX`/`.TTF` fonts | **Direct local 2D editing** (inline `TEXT`/`MTEXT`, length/radius capsules, 6 draw tools with Ortho & OSNAP, Offset, Trim Preview + Undo), callout markups, `-edited.dxf` export, 2× HD print-white A4 PDF (auto ACI 7 black-ink inversion) & vector SVG | Strictly **2D Model Space** (Light Background is a color theme, not Paper Space layout tabs); `3DSOLID`/XREF/Proxy/original `DIMENSION`/hatches stay read-only; binary `.dwg` edits save as `.dxf` copies; browser PDF is 2× raster fit-to-sheet A4 (use SVG for vectors, or Moonforge/TrueView for scaled plots); recommended `<25–40 MB` in desktop browser tabs |

### Quick Decision Rule
- Need **Windows scaled engineering plots (CTB/STB) or 3D/XREF/Paper Space**? Use **Autodesk DWG TrueView** (offline) or **Autodesk Viewer** (non-NDA web).
- Need **browser-local scaled vector PDF (A4–A0) with open-source self-hosting**? Use **Moonforge DWG Viewer**.
- Need **full offline desktop 2D drafting in `.dxf`**? Use **LibreCAD**.
- Need **zero-upload browser viewing on Mac/Windows/Chromebook with custom `.SHX`/`.TTF` fonts, quick 2D edits (text/trim/offset/markups), and clean white-background review PDFs**? Use **[OpenDWG](https://opendwg.app/)**.

---

## 3-Minute DWG Troubleshooting Guide (4 Common Headaches)

### 1. Chinese / Japanese / Engineering Labels Turn Into `???` or Garbled Boxes
**Why it happens:** AutoCAD drawings frequently reference proprietary `.SHX` bigfonts (like `hztxt.shx`, `gbcbig.shx`, `simplex.shx`) or local `.TTF` fonts that aren't bundled inside the `.dwg` file itself.
**3-minute fix:**
- Ask the sender for the matching `.shx` or `.ttf` font file (or grab standard `.shx`/`.ttf` fonts from your CAD Fonts folder).
- In desktop CAD, drop them into your Support Font Search Path and run `REGEN`.
- In the browser, load the `.SHX` / `.TTF` file directly into **[OpenDWG](https://opendwg.app/)** locally (fonts stay in browser memory — nothing is uploaded) so missing CJK or engineering symbols render cleanly immediately.

### 2. "Incompatible Version" / File Won't Open Because It's Too New (`AC1032`)
**Why it happens:** Every binary `.dwg` stores a 6-byte version header in its first 6 bytes (`AC1015` = R2000, `AC1021` = R2007, `AC1024` = R2010, `AC1027` = R2013, `AC1032` = AutoCAD 2018–2026). Older CAD suites refuse newer headers.
**3-minute fix:**
- **Identify the exact version in <1 ms without opening the full file**: Drop the file into [opendwg.app/dwg-version-checker](https://opendwg.app/dwg-version-checker) (reads only the first 64 bytes locally via `File.slice(0, 64)`).
- **Downgrade if your desktop CAD is older**: On Windows, run **Autodesk DWG TrueView → DWG Convert** to save down to AutoCAD 2010/2013 DWG or DXF. On macOS/Linux, open the drawing locally in OpenDWG and export a standard `.dxf` copy (or use ODA File Converter for batch DWG-to-DWG version conversion).

### 3. Dark-Background Drawings Print as Black-on-Black or Unreadable White Lines on PDF
**Why it happens:** Most CAD drafters work on a dark canvas using **ACI Color 7** (displays as white on dark backgrounds, meant to invert to black on paper). Simple screenshot or naive PDF exports forget to invert ACI 7 or leave the dark background intact.
**3-minute fix:**
- In desktop AutoCAD / TrueView, choose `monochrome.ctb` (or `acad.ctb` with white background) in the Plot dialog.
- In the browser without installing AutoCAD, use [opendwg.app/dwg-to-pdf](https://opendwg.app/dwg-to-pdf): switch on **Light Background** (auto-inverts ACI 7 white lines to crisp black ink), hide unnecessary construction layers, optionally toggle **Include markups**, and export a clean 2× high-res white-background A4 review PDF (or **Export SVG** if you need pure scalable vector paths).

### 4. How to Verify "Zero Uploads" on an NDA Drawing in 30 Seconds (Airplane Mode Test)
Never take a website's "private & local" badge on faith when handling client NDA drawings. Test it yourself:
1. Open [opendwg.app/offline-dwg-viewer](https://opendwg.app/offline-dwg-viewer) and preload the local engine (loads the 7.7 MB isolated DWG WebAssembly worker once; `.dxf` needs 0 WASM).
2. **Turn on Airplane Mode** (disconnect Wi-Fi and Ethernet) — and open Browser DevTools (`F12`) → **Network** tab set to **All**.
3. Open your confidential `.dwg` or `.dxf`, inspect layers, measure with OSNAP, add markups, and export PDF or `-edited.dxf`.
4. Confirm the drawing works completely offline with **0 bytes** sent across every network method. *(Note: closing the browser tab releases memory, though standard browser memory release is not cryptographic disk wiping.)*

---

## Contributing

Pull requests for additional clean, metric (mm) 2D `.dxf` blocks are welcome. Please ensure submissions:
- Are drawn 1:1 in millimeters (`$INSUNITS = 4`) at `Z = 0` in 2D Model Space
- Use plain ASCII DXF with clean, semantic layer names (no proprietary vendor logos or copyrighted manufacturer catalogs)
- Include a clean PNG preview in `previews/<category>/<name>.png`

## License

All `.dxf` CAD blocks and preview images in this repository are released under **CC0 1.0 Universal (Public Domain)** / **MIT License** — free for personal, academic, and commercial architecture, engineering, and fabrication projects with no attribution required.
