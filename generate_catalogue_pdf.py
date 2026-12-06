"""Generate a clean 1-page printable A4 PDF catalogue for Exium MUPS 1Q'27 Eid Panjabi.

Modeled on Page 1 of the 4Q'26 Sweater catalogue: minimalist white layout,
Exium MUPS + INFINITY Mega Mall branding, prominently displayed Color names
(without vendor/campaign codes or extra details), and printable Size checkboxes
(38-48) on a single page.
"""

import base64
import mimetypes
import os
import tempfile

from playwright.sync_api import sync_playwright

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_PDF = os.path.join(BASE_DIR, "Catalogue_Exium_MUPS_Eid_Panjabi_1Q27.pdf")
EXIUM_LOGO_PATH = os.path.join(BASE_DIR, "Exium MUPS Logo.png")
INFINITY_LOGO_PATH = os.path.join(BASE_DIR, "Image", "Infinity Logo.png")

PANJABI_ITEMS = [
    {
        "num": "01",
        "color": "MAROON",
        "file": os.path.join(BASE_DIR, "Image", "01-27 MAROON.png"),
    },
    {
        "num": "02",
        "color": "DARK BROWN",
        "file": os.path.join(BASE_DIR, "Image", "02-27 DK BROWN.png"),
    },
    {
        "num": "03",
        "color": "DARK ASH",
        "file": os.path.join(BASE_DIR, "Image", "04-27 DK ASH.png"),
    },
    {
        "num": "04",
        "color": "WHITE",
        "file": os.path.join(BASE_DIR, "Image", "05-27 WHITE.png"),
    },
    {
        "num": "05",
        "color": "LIGHT ASH",
        "file": os.path.join(BASE_DIR, "Image", "08-27 LT ASH.png"),
    },
]

SIZES = ["38", "40", "42", "44", "46", "48"]


def to_data_uri(path: str) -> str:
    """Encode an image file as a base64 data URI for deterministic PDF rendering."""
    if not os.path.exists(path):
        raise FileNotFoundError(f"Missing image asset: {path}")
    mime, _ = mimetypes.guess_type(path)
    mime = mime or "image/png"
    with open(path, "rb") as fh:
        encoded = base64.b64encode(fh.read()).decode("ascii")
    return f"data:{mime};base64,{encoded}"


def build_size_options_html() -> str:
    """Build printable square checkboxes for sizes 38 through 48."""
    return "".join(
        f'<span class="size-option"><span class="checkbox"></span><span>{sz}</span></span>'
        for sz in SIZES
    )


def build_cards_html() -> str:
    """Build the 5 stacked minimalist product cards matching Sweater Page 1."""
    sizes_html = build_size_options_html()
    cards = []
    for item in PANJABI_ITEMS:
        img_uri = to_data_uri(item["file"])
        cards.append(
            f"""
        <div class="product-card">
          <div class="card-index">{item['num']}</div>
          <div class="card-photo-frame">
            <img src="{img_uri}" alt="{item['color']} Panjabi" />
          </div>
          <div class="card-info">
            <div class="color-heading">{item['color']}</div>
            <div class="size-bar">
              <span class="size-label">SIZE:</span>
              <div class="size-options">{sizes_html}</div>
            </div>
          </div>
        </div>
            """
        )
    return "\n".join(cards)


def build_html() -> str:
    """Build the single-page A4 HTML document."""
    exium_uri = to_data_uri(EXIUM_LOGO_PATH)
    infinity_uri = to_data_uri(INFINITY_LOGO_PATH)
    cards_html = build_cards_html()

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<title>Exium MUPS — Eid Panjabi Catalogue</title>
<style>
  @page {{
    size: A4 portrait;
    margin: 0;
  }}

  * {{
    box-sizing: border-box;
    margin: 0;
    padding: 0;
    -webkit-print-color-adjust: exact !important;
    print-color-adjust: exact !important;
  }}

  html, body {{
    width: 210mm;
    height: 297mm;
    background: #ffffff;
    font-family: "Segoe UI", "Helvetica Neue", Arial, sans-serif;
    color: #0f172a;
    overflow: hidden;
  }}

  .page {{
    width: 210mm;
    height: 297mm;
    padding: 9mm 12mm 9mm 12mm;
    display: flex;
    flex-direction: column;
    background: #ffffff;
  }}

  .top-header {{
    display: flex;
    flex-direction: column;
    align-items: center;
    flex-shrink: 0;
  }}

  .catalogue-title {{
    font-size: 20pt;
    font-weight: 800;
    letter-spacing: 0.08em;
    color: #0077b6;
    line-height: 1.05;
    margin-bottom: 3.2mm;
  }}

  .brand-pill {{
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 14px;
    padding: 5.5px 20px;
    border: 1.1px solid #cbd5e1;
    border-radius: 9px;
    background: #ffffff;
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.05);
    margin-bottom: 3.8mm;
  }}

  .brand-pill img.logo-exium {{
    height: 21px;
    width: auto;
    display: block;
    object-fit: contain;
  }}

  .brand-divider {{
    width: 1.2px;
    height: 22px;
    background: #cbd5e1;
  }}

  .brand-pill img.logo-infinity {{
    height: 22px;
    width: auto;
    display: block;
    object-fit: contain;
  }}

  .header-rule {{
    width: 100%;
    height: 2px;
    background: #0077b6;
    margin-bottom: 3.4mm;
  }}

  .section-bar {{
    width: 100%;
    height: 10.5mm;
    background: linear-gradient(90deg, #0c2642 0%, #163b63 100%);
    border-radius: 7px;
    padding: 0 10px 0 16px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 3.4mm;
    flex-shrink: 0;
  }}

  .section-bar-title {{
    color: #ffffff;
    font-size: 11.2pt;
    font-weight: 800;
    letter-spacing: 0.05em;
    text-transform: uppercase;
  }}

  .section-brand-badge {{
    background: #ffffff;
    border-radius: 5px;
    padding: 3.5px 10px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    box-shadow: 0 1px 3px rgba(0, 0, 0, 0.14);
  }}

  .section-brand-badge img {{
    height: 16.5px;
    width: auto;
    display: block;
    object-fit: contain;
  }}

  .cards-list {{
    flex: 1;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 3mm;
  }}

  .product-card {{
    flex: 1;
    min-height: 0;
    background: #ffffff;
    border: 1.3px solid #cbd5e1;
    border-radius: 10px;
    padding: 2.2mm 5.5mm 2.2mm 4.5mm;
    display: flex;
    align-items: center;
    gap: 5mm;
  }}

  .card-index {{
    width: 9.5mm;
    text-align: center;
    font-size: 15.5pt;
    font-weight: 800;
    color: #0f172a;
    flex-shrink: 0;
  }}

  .card-photo-frame {{
    height: 100%;
    width: 26mm;
    background: #ffffff;
    border: 1px solid #cbd5e1;
    border-radius: 6px;
    padding: 1.2mm;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
  }}

  .card-photo-frame img {{
    max-width: 100%;
    max-height: 100%;
    width: auto;
    height: auto;
    object-fit: contain;
    display: block;
  }}

  .card-info {{
    flex: 1;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: 3.6mm;
  }}

  .color-heading {{
    font-size: 21pt;
    font-weight: 800;
    letter-spacing: 0.04em;
    color: #0c2642;
    text-align: center;
    line-height: 1.05;
  }}

  .size-bar {{
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 11px;
    background: #f8fafc;
    border: 1.15px solid #cbd5e1;
    border-radius: 7px;
    padding: 6.5px 15px;
  }}

  .size-label {{
    font-size: 9.8pt;
    font-weight: 800;
    letter-spacing: 0.04em;
    color: #0f172a;
    margin-right: 2px;
  }}

  .size-options {{
    display: inline-flex;
    align-items: center;
    gap: 12px;
  }}

  .size-option {{
    display: inline-flex;
    align-items: center;
    gap: 5px;
    font-size: 10.5pt;
    font-weight: 700;
    color: #1e293b;
  }}

  .checkbox {{
    display: inline-block;
    width: 12.5px;
    height: 12.5px;
    border: 1.5px solid #334155;
    border-radius: 2.5px;
    background: #ffffff;
    flex-shrink: 0;
  }}
</style>
</head>
<body>
  <div class="page">
    <header class="top-header">
      <div class="catalogue-title">CATALOGUE</div>
      <div class="brand-pill">
        <img class="logo-exium" src="{exium_uri}" alt="Exium MUPS" />
        <span class="brand-divider"></span>
        <img class="logo-infinity" src="{infinity_uri}" alt="INFINITY Mega Mall" />
      </div>
      <div class="header-rule"></div>
    </header>

    <div class="section-bar">
      <div class="section-bar-title">MEN'S EID PANJABI COLLECTION</div>
      <div class="section-brand-badge">
        <img src="{infinity_uri}" alt="INFINITY Mega Mall" />
      </div>
    </div>

    <main class="cards-list">
      {cards_html}
    </main>
  </div>
</body>
</html>
"""


def main() -> None:
    """Render HTML and export single-page A4 PDF."""
    html_content = build_html()
    with tempfile.NamedTemporaryFile(
        "w", suffix=".html", encoding="utf-8", delete=False
    ) as tmp:
        tmp.write(html_content)
        tmp_path = tmp.name

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            page.goto(f"file:///{tmp_path.replace(os.sep, '/')}", wait_until="load")
            page.pdf(
                path=OUTPUT_PDF,
                format="A4",
                print_background=True,
                margin={"top": "0mm", "right": "0mm", "bottom": "0mm", "left": "0mm"},
                prefer_css_page_size=True,
            )
            browser.close()
    finally:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)

    print(f"Generated 1-page PDF: {OUTPUT_PDF} ({os.path.getsize(OUTPUT_PDF)} bytes)")


if __name__ == "__main__":
    main()
