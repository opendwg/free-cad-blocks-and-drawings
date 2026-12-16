# 30-Second Zero-Upload Privacy Verification Guide

OpenDWG processes CAD files entirely inside the user's browser tab. You do not have to trust this statement — verify it in 30 seconds using Airplane Mode and browser DevTools.

## Audit Steps

1. **Preload the local engine (one time):**
   - Open `https://opendwg.app/offline-dwg-viewer`.
   - Click **Preload Engine** so the isolated 7.7 MB LibreDWG WebAssembly worker is cached locally. (ASCII/Binary DXF parsing requires 0 WASM.)
2. **Disconnect the network:**
   - Turn on **Airplane Mode** or disconnect Wi-Fi / Ethernet.
   - Open DevTools (`F12` / `⌥⌘I`) → **Network** tab → enable **Preserve log** → filter **All**.
3. **Open, edit, and export a drawing offline:**
   - Drag in `samples/sample-cnc-part-ascii.dxf` (or your own confidential `.dwg` / `.dxf`).
   - Edit a `TEXT` label, measure a line with magnetic OSNAP, add a Callout markup, and export `<basename>-edited.dxf` plus 2× print-white A4 PDF.
4. **Inspect the Network tab:**
   - Confirm **0 outgoing requests** carry file bytes, filenames, layer names, font files, or exported outputs.
   - Confirm local IndexedDB auto-drafts remain strictly on your device (clearable anytime via browser site storage).
