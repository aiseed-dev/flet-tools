# Changelog

## 0.3.1 (2026-12-26)

- **Linux apps start again.** `printing` 5.16.0 (2026-12-18) bundles its PDFium
  as `libpdfium_printing.so`, whose soname is still `libpdfium.so`. `flet build
  linux` links every plugin library into the app, so a new build looked for
  `libpdfium.so` and stopped at launch ("cannot open shared object file"), with
  Flet 1.1 and 1.2 alike. 0.3.1 stays on `printing` 5.15 (`>=5.15.1 <5.16.0`)
  until that is sorted out.
- Checked with Flet 1.2.0 (Flutter 3.50.4) as well as 1.1. `flutter analyze` no
  longer reports the SDK Material import that `PdfPreview` still needs, which
  Flutter 3.50 marks deprecated.

## 0.3.0 (2026-11-08)

- **Flet 1.1.** Requires `flet>=1.1.0` (Dart `flet: ^1.1.0`, Flutter 3.47).
  0.2.0 was built against Flet 0.85 and does not build with Flet 1.x.
- `PdfPreview` keeps working although Flet 1.1 moved Material to
  `material_ui`: `printing`'s preview widget still uses the Flutter SDK's
  Material, so the control now supplies the SDK `Theme`, `Material` and
  `MaterialLocalizations` itself, with colors from the app's theme.
- `printing` ^5.15.1 (iOS/macOS crash fixes, pdf.js security update).

## 0.2.0 (2026-07-14)

- **PdfPreview visual control** — display a PDF (scrollable pages) with
  built-in print/share action buttons. Wraps `printing`'s `PdfPreview`
  widget. Together with the `Printing` service this answers
  [flet-dev/flet#894](https://github.com/flet-dev/flet/issues/894) in
  full — the 2023 request asked to "display a PDF in a widget that
  allows printing or saving it".
  - `src` (PDF bytes or base64), `allow_printing`, `allow_sharing`,
    `use_actions`, `pdf_file_name`, `on_printed`/`on_shared` events
  - `can_change_page_format`/`can_change_orientation` are off by
    default: the PDF passed in is already laid out
- Version is now dynamic (single source: `flet_printing.__version__`).
- Verified: `flutter analyze` clean, `flet build linux` succeeds with
  the widget registered, built binary runs 15s with zero exceptions,
  wheel packaging includes the `flutter/` directory.

## 0.1.0 (2026-07-14)

- Initial release: `Printing` service (`print_pdf` with native print
  dialog and cancel detection, `share_pdf`). No HTML-to-PDF by design
  (`printing`'s `convertHtml` is deprecated — generate the PDF yourself
  and pass bytes).
