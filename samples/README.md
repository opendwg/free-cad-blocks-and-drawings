# Synthetic Open-License CAD Test Drawings

All files in this directory are clean, synthetic 2D CAD test drawings created specifically for verifying offline rendering, surgical DXF round-trip editing, and markup layers without proprietary customer data.

- `sample-cnc-part-ascii.dxf`: Minimal AC1009 ASCII DXF 2D mounting plate (100×60 mm outer profile, 4 corner mounting holes, center bore, and `TEXT` part label across `OUTLINE`, `HOLES`, and `ANNOTATIONS` layers).
- `sample-expected-edit.dxf`: Expected surgical round-trip diff after updating the `TEXT` revision label (`REV A` → `REV B`) and adding a review callout on the dedicated `OPENDWG_MARKUP` layer while preserving `HEADER`, `TABLES`, and untouched geometry.
