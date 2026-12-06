"""Generate printable 2-page A4 Catalogue & Choice Sheet PDF for Eid Panjabi Campaign 2027."""
import base64
import html
import os
from playwright.sync_api import sync_playwright

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_PDF = os.path.join(BASE_DIR, "Catalogue_Exium_MUPS_Eid_Panjabi_1Q27.pdf")
LOGO_PATH = os.path.join(BASE_DIR, "Exium MUPS Logo.png")

PANJABI_ITEMS = [
    {
        "code": "01/27",
        "short_name": "Maroon",
        "title": "01/27 — Maroon Striped Panjabi",
        "style": "Maroon Striped with Embroidered Collar & Placket",
        "swatch": "#5a1426",
        "file": os.path.join(BASE_DIR, "Image", "01-27 MAROON.png"),
    },
    {
        "code": "02/27",
        "short_name": "Dark Brown",
        "title": "02/27 — Dark Brown Textured Panjabi",
        "style": "Dark Brown Textured with Embroidered Collar & Placket",
        "swatch": "#43281c",
        "file": os.path.join(BASE_DIR, "Image", "02-27 DK BROWN.png"),
    },
    {
        "code": "04/27",
        "short_name": "Dark Ash",
        "title": "04/27 — Dark Ash Solid Panjabi",
        "style": "Dark Ash Solid with Contrasting Embroidered Collar & Placket",
        "swatch": "#4b5563",
        "file": os.path.join(BASE_DIR, "Image", "04-27 DK ASH.png"),
    },
    {
        "code": "05/27",
        "short_name": "White",
        "title": "05/27 — White Self-Textured Panjabi",
        "style": "White Self-Textured with Embroidered Collar & Placket",
        "swatch": "#f1f5f9",
        "file": os.path.join(BASE_DIR, "Image", "05-27 WHITE.png"),
    },
    {
        "code": "08/27",
        "short_name": "Light Ash",
        "title": "08/27 — Light Ash Textured Panjabi",
        "style": "Light Ash Textured with Embroidered Collar & Placket",
        "swatch": "#94a3b8",
        "file": os.path.join(BASE_DIR, "Image", "08-27 LT ASH.png"),
    },
]

SIZES = ["38", "40", "42", "44", "46", "48"]


def encode_png_data_uri(path: str) -> str:
    """Read PNG file and return base64 data URI."""
    with open(path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("ascii")
    return f"data:image/png;base64,{b64}"


def build_product_cards_html() -> str:
    """Build the 5 stacked printable Panjabi catalogue cards for Page 1."""
    cards = []
    for item in PANJABI_ITEMS:
        img_uri = encode_png_data_uri(item["file"])
        size_boxes = "".join(
            f'''
            <span class="size-option">
                <span class="chk-box"></span>
                <span class="size-num">{html.escape(sz)}</span>
            </span>
            '''
            for sz in SIZES
        )
        swatch_border = "#94a3b8" if item["code"] == "05/27" else item["swatch"]
        cards.append(
            f'''
            <div class="product-card">
                <div class="card-code-col">
                    <div class="card-code">{html.escape(item["code"])}</div>
                    <span class="swatch-pill">
                        <span class="swatch-dot" style="background:{item['swatch']}; border-color:{swatch_border};"></span>
                        <span>{html.escape(item["short_name"])}</span>
                    </span>
                </div>

                <div class="card-thumb-frame">
                    <img src="{img_uri}" alt="{html.escape(item['title'])}">
                </div>

                <div class="card-main">
                    <div class="card-top-row">
                        <div>
                            <div class="card-title">{html.escape(item["title"])}</div>
                            <div class="card-subtitle">{html.escape(item["style"])}</div>
                            <div class="card-tags">
                                <span class="card-tag">Embroidered Collar &amp; Placket</span>
                                <span class="card-tag">Sizes: 38 &ndash; 48</span>
                            </div>
                        </div>
                        <div class="select-design-box">
                            <span class="chk-box chk-lg"></span>
                            <span>SELECT</span>
                        </div>
                    </div>

                    <div class="size-strip">
                        <span class="size-strip-label">SIZE :</span>
                        <div class="size-options-row">
                            {size_boxes}
                        </div>
                    </div>
                </div>
            </div>
            '''
        )
    return "\n".join(cards)


def build_doctor_block_html(doc_num: int) -> str:
    """Build one printable doctor choice section for Page 2."""
    rpl_cells = '<span class="digit-box"></span>' * 6
    design_checks = "".join(
        f'''
        <span class="form-chk-item">
            <span class="chk-box"></span>
            <span><strong>{html.escape(item["code"])}</strong> {html.escape(item["short_name"])}</span>
        </span>
        '''
        for item in PANJABI_ITEMS
    )
    size_checks = "".join(
        f'''
        <span class="form-chk-item">
            <span class="chk-box"></span>
            <span><strong>{html.escape(sz)}</strong></span>
        </span>
        '''
        for sz in SIZES
    )
    return f'''
    <div class="doc-card">
        <div class="doc-card-head">
            <span class="doc-badge">DOCTOR 0{doc_num}</span>
            <span class="doc-head-note">Core Doctor Maximization &bull; Allocation: 1 Panjabi Piece</span>
        </div>
        <div class="doc-card-body">
            <div class="form-row-2col">
                <div class="field-group field-wide">
                    <span class="field-label">Doctor Name (Capital Letters):</span>
                    <span class="fill-line"></span>
                </div>
                <div class="field-group field-rpl">
                    <span class="field-label">6-Digit RPL ID:</span>
                    <span class="digit-box-row">{rpl_cells}</span>
                </div>
            </div>

            <div class="form-row-2col">
                <div class="field-group field-wide">
                    <span class="field-label">Specialty / Degree &amp; Chamber:</span>
                    <span class="fill-line"></span>
                </div>
                <div class="field-group field-sig">
                    <span class="field-label">Doctor Signature:</span>
                    <span class="fill-line"></span>
                </div>
            </div>

            <div class="choice-row">
                <span class="choice-row-label">Panjabi Choice (Tick ONE):</span>
                <div class="choice-items-wrap">{design_checks}</div>
            </div>

            <div class="choice-row">
                <span class="choice-row-label">Size Choice (Tick ONE):</span>
                <div class="choice-items-wrap choice-sizes-wrap">{size_checks}</div>
            </div>
        </div>
    </div>
    '''


def build_html_document() -> str:
    """Assemble full 2-page printable A4 HTML."""
    logo_uri = encode_png_data_uri(LOGO_PATH)
    product_cards_html = build_product_cards_html()
    doctor_1_html = build_doctor_block_html(1)
    doctor_2_html = build_doctor_block_html(2)

    size_rows = "".join(
        f'''
        <tr>
            <td class="td-strong">{sz}</td>
            <td><strong>{sz}&quot;</strong></td>
            <td class="td-left">01/27, 02/27, 04/27, 05/27, 08/27</td>
        </tr>
        '''
        for sz in SIZES
    )

    design_rows = "".join(
        f'''
        <tr>
            <td class="td-strong nowrap-cell">{html.escape(item["code"])}</td>
            <td class="td-left nowrap-cell"><strong>{html.escape(item["short_name"])}</strong></td>
            <td class="td-left">{html.escape(item["style"])}</td>
        </tr>
        '''
        for item in PANJABI_ITEMS
    )

    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Exium MUPS - Eid Panjabi Collection 2027 (1Q'27) Catalogue</title>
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
    body {{
        font-family: "Segoe UI", "Calibri", Arial, sans-serif;
        color: #0f172a;
        background: #ffffff;
    }}
    .sheet {{
        width: 210mm;
        height: 297mm;
        padding: 8.5mm 11mm 8mm 11mm;
        display: flex;
        flex-direction: column;
        page-break-after: always;
        overflow: hidden;
        background: #ffffff;
    }}
    .sheet:last-child {{
        page-break-after: auto;
    }}

    /* ===== SHARED HEADER (Sweater Reference Style) ===== */
    .top-header {{
        display: flex;
        flex-direction: column;
        align-items: center;
        text-align: center;
        padding-bottom: 2.2mm;
        border-bottom: 1.8px solid #0277bd;
        margin-bottom: 2.4mm;
    }}
    .header-main-title {{
        font-size: 20pt;
        font-weight: 800;
        letter-spacing: 0.14em;
        color: #0277bd;
        line-height: 1.05;
        text-transform: uppercase;
    }}
    .header-brand-pill {{
        margin-top: 1.6mm;
        display: inline-flex;
        align-items: center;
        gap: 3mm;
        border: 1.2px solid #cbd5e1;
        border-radius: 6px;
        padding: 1.1mm 4mm;
        background: #ffffff;
    }}
    .header-brand-pill img {{
        height: 6.2mm;
        width: auto;
        display: block;
    }}
    .brand-divider {{
        width: 1px;
        height: 4.5mm;
        background: #cbd5e1;
    }}
    .brand-campaign-tag {{
        font-size: 8.2pt;
        font-weight: 800;
        letter-spacing: 0.08em;
        color: #0f2c59;
        text-transform: uppercase;
    }}

    /* ===== NAVY SECTION BAR ===== */
    .section-bar {{
        background: #0c2d57;
        color: #ffffff;
        border-radius: 5px;
        padding: 1.7mm 3.5mm;
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin-bottom: 2.4mm;
    }}
    .section-bar-left {{
        font-size: 9.5pt;
        font-weight: 800;
        letter-spacing: 0.07em;
        text-transform: uppercase;
    }}
    .section-bar-right {{
        font-size: 8pt;
        font-weight: 700;
        letter-spacing: 0.04em;
        color: #fbbf24;
    }}

    /* ===== PAGE 1: 5 PRODUCT CARDS ===== */
    .cards-stack {{
        display: flex;
        flex-direction: column;
        gap: 2.5mm;
        flex: 1;
    }}
    .product-card {{
        display: flex;
        align-items: stretch;
        border: 1.3px solid #334155;
        border-radius: 7px;
        background: #ffffff;
        padding: 2.1mm 3.2mm;
        gap: 3.2mm;
        height: 43.2mm;
    }}
    .card-code-col {{
        width: 21mm;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        border-right: 1px dashed #cbd5e1;
        padding-right: 2.2mm;
        flex-shrink: 0;
    }}
    .card-code {{
        font-size: 14.5pt;
        font-weight: 900;
        color: #0c2d57;
        letter-spacing: 0.02em;
        line-height: 1.1;
    }}
    .swatch-pill {{
        margin-top: 1.5mm;
        display: inline-flex;
        align-items: center;
        gap: 1.1mm;
        background: #f8fafc;
        border: 1px solid #cbd5e1;
        border-radius: 99px;
        padding: 0.6mm 1.8mm;
        font-size: 6.7pt;
        font-weight: 700;
        color: #334155;
        white-space: nowrap;
    }}
    .swatch-dot {{
        width: 2.3mm;
        height: 2.3mm;
        border-radius: 50%;
        border: 1px solid #64748b;
        display: inline-block;
        flex-shrink: 0;
    }}
    .card-thumb-frame {{
        width: 27mm;
        height: 100%;
        border: 1.1px solid #cbd5e1;
        border-radius: 5px;
        background: #f8fafc;
        padding: 1mm;
        display: flex;
        align-items: center;
        justify-content: center;
        flex-shrink: 0;
        overflow: hidden;
    }}
    .card-thumb-frame img {{
        max-width: 100%;
        max-height: 100%;
        object-fit: contain;
        display: block;
    }}
    .card-main {{
        flex: 1;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        padding: 0.6mm 0;
        min-width: 0;
    }}
    .card-top-row {{
        display: flex;
        align-items: flex-start;
        justify-content: space-between;
        gap: 2mm;
    }}
    .card-title {{
        font-size: 11.5pt;
        font-weight: 800;
        color: #0f172a;
        line-height: 1.18;
    }}
    .card-subtitle {{
        font-size: 8.2pt;
        font-weight: 600;
        color: #475569;
        margin-top: 0.7mm;
    }}
    .card-tags {{
        display: flex;
        align-items: center;
        gap: 1.6mm;
        margin-top: 1.6mm;
    }}
    .card-tag {{
        font-size: 6.9pt;
        font-weight: 700;
        color: #0c2d57;
        background: #eff6ff;
        border: 1px solid #bfdbfe;
        border-radius: 99px;
        padding: 0.45mm 2.1mm;
        white-space: nowrap;
    }}
    .select-design-box {{
        display: inline-flex;
        align-items: center;
        gap: 1.4mm;
        border: 1.2px solid #0c2d57;
        border-radius: 5px;
        padding: 1mm 2.2mm;
        background: #f8fafc;
        font-size: 7.4pt;
        font-weight: 800;
        color: #0c2d57;
        letter-spacing: 0.04em;
        flex-shrink: 0;
    }}
    .size-strip {{
        display: flex;
        align-items: center;
        gap: 2.8mm;
        border: 1.2px solid #64748b;
        border-radius: 5px;
        background: #f8fafc;
        padding: 1.7mm 2.8mm;
    }}
    .size-strip-label {{
        font-size: 8.8pt;
        font-weight: 900;
        color: #0c2d57;
        letter-spacing: 0.06em;
        white-space: nowrap;
    }}
    .size-options-row {{
        flex: 1;
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 1.5mm;
    }}
    .size-option {{
        display: inline-flex;
        align-items: center;
        gap: 1.5mm;
    }}
    .chk-box {{
        width: 3.6mm;
        height: 3.6mm;
        border: 1.4px solid #0f172a;
        border-radius: 2px;
        background: #ffffff;
        display: inline-block;
        flex-shrink: 0;
    }}
    .chk-lg {{
        width: 3.9mm;
        height: 3.9mm;
    }}
    .size-num {{
        font-size: 10pt;
        font-weight: 800;
        color: #0f172a;
    }}

    /* ===== PAGE 1 BOTTOM QUICK RECORD STRIP ===== */
    .quick-record-box {{
        margin-top: 2.5mm;
        border: 1.2px solid #0c2d57;
        border-radius: 6px;
        background: #f8fafc;
        padding: 2mm 3mm;
    }}
    .quick-record-title {{
        font-size: 7.3pt;
        font-weight: 800;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        color: #0c2d57;
        margin-bottom: 1.3mm;
        display: flex;
        justify-content: space-between;
    }}
    .quick-fields {{
        display: flex;
        align-items: flex-end;
        gap: 3mm;
        font-size: 8pt;
        font-weight: 700;
        color: #1e293b;
    }}
    .qf-item {{
        display: flex;
        align-items: flex-end;
        gap: 1.2mm;
    }}
    .qf-grow {{
        flex: 1;
    }}
    .fill-line {{
        display: inline-block;
        flex: 1;
        border-bottom: 1.1px solid #475569;
        height: 4mm;
        min-width: 14mm;
    }}
    .digit-box-row {{
        display: inline-flex;
        gap: 0.8mm;
        align-items: center;
    }}
    .digit-box {{
        width: 4.3mm;
        height: 4.8mm;
        border: 1.2px solid #0f172a;
        background: #ffffff;
        border-radius: 2px;
        display: inline-block;
    }}

    /* ===== FOOTER ===== */
    .page-footer {{
        margin-top: 1.8mm;
        display: flex;
        align-items: center;
        justify-content: space-between;
        font-size: 7pt;
        font-weight: 600;
        color: #64748b;
        border-top: 1px solid #e2e8f0;
        padding-top: 1.2mm;
    }}

    /* ===== PAGE 2: SIZE REFERENCE & DOCTOR CHOICE SHEET ===== */
    .p2-content {{
        flex: 1;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        gap: 3.2mm;
    }}
    .ref-card {{
        border: 1.3px solid #334155;
        border-radius: 7px;
        overflow: hidden;
        background: #ffffff;
    }}
    .ref-card-header {{
        background: #0c2d57;
        color: #ffffff;
        padding: 1.7mm 3.2mm;
        font-size: 8.8pt;
        font-weight: 800;
        letter-spacing: 0.06em;
        text-transform: uppercase;
        display: flex;
        justify-content: space-between;
        align-items: center;
    }}
    .ref-card-header span.sub {{
        font-size: 7.4pt;
        font-weight: 700;
        color: #cbd5e1;
    }}
    .ref-grid {{
        display: grid;
        grid-template-columns: 0.88fr 1.12fr;
        gap: 3mm;
        padding: 2.8mm 3.2mm;
    }}
    .ref-table-title {{
        font-size: 7.8pt;
        font-weight: 800;
        color: #0c2d57;
        text-transform: uppercase;
        letter-spacing: 0.04em;
        margin-bottom: 1.2mm;
    }}
    table.clean-tbl {{
        width: 100%;
        border-collapse: collapse;
        font-size: 7.6pt;
    }}
    table.clean-tbl th {{
        background: #e2e8f0;
        color: #0f172a;
        font-weight: 800;
        padding: 1.2mm 1.8mm;
        border: 1px solid #cbd5e1;
        text-align: center;
    }}
    table.clean-tbl td {{
        padding: 1.15mm 1.8mm;
        border: 1px solid #cbd5e1;
        text-align: center;
        color: #334155;
    }}
    table.clean-tbl th.th-left,
    table.clean-tbl td.td-left {{
        text-align: left;
    }}
    table.clean-tbl td.td-strong {{
        font-weight: 900;
        color: #0c2d57;
    }}
    .nowrap-cell {{
        white-space: nowrap;
    }}

    /* TERRITORY META BOX */
    .territory-box {{
        border: 1.3px solid #334155;
        border-radius: 7px;
        padding: 2.8mm 3.4mm;
        background: #f8fafc;
        display: flex;
        flex-direction: column;
        gap: 2.8mm;
    }}
    .terr-title {{
        font-size: 8.6pt;
        font-weight: 900;
        color: #0c2d57;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        display: flex;
        justify-content: space-between;
        border-bottom: 1px solid #cbd5e1;
        padding-bottom: 1.1mm;
    }}
    .form-row-balanced {{
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 5mm;
        align-items: end;
    }}
    .form-row-3col {{
        display: grid;
        grid-template-columns: 1.35fr 0.95fr 0.7fr;
        gap: 4mm;
        align-items: end;
    }}
    .form-row-2col {{
        display: grid;
        grid-template-columns: 1.45fr 1fr;
        gap: 4mm;
        align-items: end;
    }}
    .field-group {{
        display: flex;
        align-items: flex-end;
        gap: 1.6mm;
    }}
    .field-label {{
        font-size: 8pt;
        font-weight: 700;
        color: #1e293b;
        white-space: nowrap;
    }}

    /* DOCTOR CARDS */
    .doc-card {{
        border: 1.4px solid #0c2d57;
        border-radius: 7px;
        overflow: hidden;
        background: #ffffff;
    }}
    .doc-card-head {{
        background: #4a154b;
        color: #ffffff;
        padding: 1.7mm 3.4mm;
        display: flex;
        align-items: center;
        justify-content: space-between;
    }}
    .doc-badge {{
        font-size: 9.2pt;
        font-weight: 900;
        letter-spacing: 0.07em;
    }}
    .doc-head-note {{
        font-size: 7.5pt;
        font-weight: 600;
        color: #f3e8ff;
    }}
    .doc-card-body {{
        padding: 3.3mm 3.4mm;
        display: flex;
        flex-direction: column;
        gap: 3.1mm;
    }}
    .choice-row {{
        display: flex;
        align-items: center;
        gap: 2.5mm;
        background: #f8fafc;
        border: 1px solid #cbd5e1;
        border-radius: 5px;
        padding: 1.6mm 2.4mm;
    }}
    .choice-row-label {{
        font-size: 7.8pt;
        font-weight: 800;
        color: #0c2d57;
        white-space: nowrap;
        min-width: 39mm;
    }}
    .choice-items-wrap {{
        flex: 1;
        display: flex;
        align-items: center;
        justify-content: space-between;
        flex-wrap: wrap;
        gap: 2mm;
        font-size: 7.8pt;
        color: #0f172a;
    }}
    .choice-sizes-wrap {{
        justify-content: flex-start;
        gap: 6mm;
    }}
    .form-chk-item {{
        display: inline-flex;
        align-items: center;
        gap: 1.3mm;
        white-space: nowrap;
    }}

    /* INSTRUCTIONS NOTE */
    .note-box {{
        border: 1.2px solid #cbd5e1;
        border-left: 4px solid #0277bd;
        border-radius: 6px;
        background: #f0f9ff;
        padding: 2.2mm 3.2mm;
        font-size: 7.6pt;
        line-height: 1.42;
        color: #0f172a;
    }}
    .note-box strong.note-head {{
        display: block;
        font-size: 8pt;
        color: #0c2d57;
        margin-bottom: 0.8mm;
        text-transform: uppercase;
        letter-spacing: 0.04em;
    }}
    .note-list {{
        padding-left: 4mm;
    }}
</style>
</head>
<body>

    <!-- ==================== PAGE 1: CATALOGUE ==================== -->
    <section class="sheet">
        <header class="top-header">
            <div class="header-main-title">CATALOGUE</div>
            <div class="header-brand-pill">
                <img src="{logo_uri}" alt="Exium MUPS">
                <span class="brand-divider"></span>
                <span class="brand-campaign-tag">1Q'27 &bull; Eid Panjabi Collection 2027</span>
            </div>
        </header>

        <div class="section-bar">
            <span class="section-bar-left">Men's Eid Panjabi Collection (01/27 &ndash; 08/27)</span>
            <span class="section-bar-right">Core Doctor Maximization &bull; Sizes: 38 &ndash; 48</span>
        </div>

        <main class="cards-stack">
            {product_cards_html}
        </main>

        <div class="quick-record-box">
            <div class="quick-record-title">
                <span>Quick Doctor Selection Slip (Per Doctor Allocation: 1 Panjabi)</span>
                <span>Territory Limit: 2 Core Doctors Only</span>
            </div>
            <div class="quick-fields">
                <span class="qf-item qf-grow">Doctor Name: <span class="fill-line"></span></span>
                <span class="qf-item">RPL ID: <span class="digit-box-row">{'<span class="digit-box"></span>' * 6}</span></span>
                <span class="qf-item">Territory: <span class="fill-line" style="min-width:26mm;"></span></span>
                <span class="qf-item">Sign: <span class="fill-line" style="min-width:20mm;"></span></span>
            </div>
        </div>

        <footer class="page-footer">
            <span>Exium MUPS &bull; Eid Panjabi Campaign 2027 (1Q'27)</span>
            <span>All 5 Designs Feature Embroidered Collar &amp; Placket &bull; Page 1 of 2</span>
        </footer>
    </section>

    <!-- ==================== PAGE 2: SIZE REFERENCE & TERRITORY CHOICE FORM ==================== -->
    <section class="sheet">
        <header class="top-header">
            <div class="header-main-title">SIZE &amp; CHOICE SHEET</div>
            <div class="header-brand-pill">
                <img src="{logo_uri}" alt="Exium MUPS">
                <span class="brand-divider"></span>
                <span class="brand-campaign-tag">Core Doctor Maximization &bull; 2 Doctors / Territory</span>
            </div>
        </header>

        <div class="p2-content">
            <div class="ref-card">
                <div class="ref-card-header">
                    <span>Panjabi Size &amp; Design Reference Guide</span>
                    <span class="sub">1Q'27 Campaign Standard Sizes: 38 &ndash; 48</span>
                </div>
                <div class="ref-grid">
                    <div>
                        <div class="ref-table-title">Available Size Chart (Chest Tag)</div>
                        <table class="clean-tbl">
                            <thead>
                                <tr>
                                    <th>Size</th>
                                    <th>Chest Tag</th>
                                    <th class="th-left">Available Designs</th>
                                </tr>
                            </thead>
                            <tbody>
                                {size_rows}
                            </tbody>
                        </table>
                    </div>
                    <div>
                        <div class="ref-table-title">Design Code &amp; Detailing Summary</div>
                        <table class="clean-tbl">
                            <thead>
                                <tr>
                                    <th>Code</th>
                                    <th class="th-left">Color</th>
                                    <th class="th-left">Workmanship &amp; Style</th>
                                </tr>
                            </thead>
                            <tbody>
                                {design_rows}
                            </tbody>
                        </table>
                    </div>
                </div>
            </div>

            <div class="territory-box">
                <div class="terr-title">
                    <span>Territory &amp; Field Force Identification</span>
                    <span style="font-weight:700; color:#475569;">Fill in Capital Letters</span>
                </div>
                <div class="form-row-balanced">
                    <div class="field-group">
                        <span class="field-label">Zone / Region:</span>
                        <span class="fill-line"></span>
                    </div>
                    <div class="field-group">
                        <span class="field-label">Territory Name:</span>
                        <span class="fill-line"></span>
                    </div>
                </div>
                <div class="form-row-3col">
                    <div class="field-group">
                        <span class="field-label">MIO / Colleague Name:</span>
                        <span class="fill-line"></span>
                    </div>
                    <div class="field-group">
                        <span class="field-label">SAP Territory Code:</span>
                        <span class="digit-box-row">{'<span class="digit-box"></span>' * 5}</span>
                    </div>
                    <div class="field-group">
                        <span class="field-label">Date:</span>
                        <span class="fill-line"></span>
                    </div>
                </div>
            </div>

            {doctor_1_html}
            {doctor_2_html}

            <div class="note-box">
                <strong class="note-head">Campaign Guidelines &amp; Portal Submission</strong>
                <ul class="note-list">
                    <li><strong>Eligibility:</strong> Only <strong>Core Doctor Maximization</strong> applies &mdash; maximum <strong>2 Doctors per territory</strong> (1 Panjabi per doctor).</li>
                    <li><strong>Required Fields:</strong> Verify each doctor's exact <strong>6-digit RPL ID</strong>, <strong>Panjabi Code</strong> (01/27&ndash;08/27), and <strong>Size</strong> (38&ndash;48).</li>
                    <li><strong>Online Entry:</strong> Enter collected selections into your Regional Tab at <strong>https://didarul2911-netizen.github.io/panjabi-campaign-2027/</strong></li>
                </ul>
            </div>
        </div>

        <footer class="page-footer">
            <span>Exium MUPS &bull; Eid Panjabi Campaign 2027 (1Q'27)</span>
            <span>Printable Doctor Choice Collection Form &bull; Page 2 of 2</span>
        </footer>
    </section>

</body>
</html>
'''


def main() -> None:
    html_str = build_html_document()
    temp_html = os.path.join(BASE_DIR, "_catalogue_print_tmp.html")
    with open(temp_html, "w", encoding="utf-8") as f:
        f.write(html_str)

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            file_url = "file:///" + temp_html.replace("\\", "/")
            page.goto(file_url, wait_until="networkidle")
            page.pdf(
                path=OUTPUT_PDF,
                format="A4",
                print_background=True,
                margin={"top": "0mm", "right": "0mm", "bottom": "0mm", "left": "0mm"},
                prefer_css_page_size=True,
            )
            browser.close()
    finally:
        if os.path.exists(temp_html):
            os.remove(temp_html)

    size_kb = os.path.getsize(OUTPUT_PDF) / 1024
    print(f"Generated printable PDF: {OUTPUT_PDF} ({size_kb:.1f} KB)")


if __name__ == "__main__":
    main()
