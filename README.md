# SAMB-2 — Syarikat Air Melaka Berhad portal redesign (v1-1)

Static HTML/CSS/JS design mock-up of the SAMB portal: homepage, main menu with submenus, and 8 inner pages.

Live preview: https://ui-mockup.github.io/SAMB-2/

## Pages
- `index.html` — Utama (homepage)
- Korporat: `latar-belakang.html`, `visi-misi.html`, `carta-organisasi.html`, `pengurusan.html`
- Perkhidmatan: `permohonan-bekalan-air-baru.html`, `pembayaran-bil.html`, `kadar-tarif.html`
- `hubungi-kami.html`

## Editing the menu / header / footer
The inner pages are generated from `index.html`. Change the top bar, menu or footer in `index.html` only, then run:

```
python3 tools/build_pages.py
```

Inner page content (text, tables, people) lives in `tools/build_pages.py`, one `build(...)` block per page.
Do not edit the generated inner `.html` pages directly — the next build overwrites them.

## Notes
- Bahasa Melayu by default, English via the BM/EN switch (`assets/js/main.js`).
- Accessibility panel: `accessibility/a11y.js`.
- Images: from samb.com.my, plus CC0 stock photos for the service tabs (see `assets/img/site/CREDITS.txt`).
- Some figures on the homepage (about-section statistics, visitor counts) are placeholders, not official SAMB data.
