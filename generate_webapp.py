"""Build the standalone Eid Panjabi Campaign 2027 web portal (index.html & Panjabi_Campaign_Portal.html)."""
import base64
import html
import io
import json
import os
import pandas as pd
from PIL import Image

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FF_LIST_PATH = os.path.join(BASE_DIR, "Updated FF List.xlsx")

PANJABI_ITEMS = [
    {
        "code": "01/27",
        "label": "01/27 - Maroon",
        "short_name": "Maroon",
        "style": "Maroon Striped with Embroidered Collar & Placket",
        "file": os.path.join("Image", "01-27 MAROON.png"),
        "b64_token": "###B64_01###",
    },
    {
        "code": "02/27",
        "label": "02/27 - Dark Brown",
        "short_name": "Dark Brown",
        "style": "Dark Brown Textured with Embroidered Collar & Placket",
        "file": os.path.join("Image", "02-27 DK BROWN.png"),
        "b64_token": "###B64_02###",
    },
    {
        "code": "04/27",
        "label": "04/27 - Dark Ash",
        "short_name": "Dark Ash",
        "style": "Dark Ash Solid with Contrasting Embroidered Collar & Placket",
        "file": os.path.join("Image", "04-27 DK ASH.png"),
        "b64_token": "###B64_04###",
    },
    {
        "code": "05/27",
        "label": "05/27 - White",
        "short_name": "White",
        "style": "White Self-Textured with Embroidered Collar & Placket",
        "file": os.path.join("Image", "05-27 WHITE.png"),
        "b64_token": "###B64_05###",
    },
    {
        "code": "08/27",
        "label": "08/27 - Light Ash",
        "short_name": "Light Ash",
        "style": "Light Ash Textured with Embroidered Collar & Placket",
        "file": os.path.join("Image", "08-27 LT ASH.png"),
        "b64_token": "###B64_08###",
    },
]


def load_territories(ff_path: str):
    """Load Updated FF List.xlsx and normalize fields to campaign keys."""
    df_raw = pd.read_excel(ff_path, sheet_name="FF, 202611")
    df = pd.DataFrame({
        "Zone": df_raw["ZoneName"].astype(str).str.strip(),
        "SAP Region Code": df_raw["SAPRegionCode"].astype(int),
        "Region": df_raw["RegionName"].astype(str).str.strip(),
        "Regional Head": df_raw["RMName"].astype(str).str.strip(),
        "SAP Territory Code": df_raw["SAPAreaCode"].astype(int),
        "Territory": df_raw["AreaName"].astype(str).str.strip(),
    })
    return df, df.to_dict(orient="records")


def get_image_base64(path: str, max_dim: int = 1000, quality: int = 88) -> str:
    """Encode an image into a compressed Base64 data URI."""
    if not os.path.exists(path):
        raise FileNotFoundError(f"Missing required image asset: {path}")
    im = Image.open(path)
    im.thumbnail((max_dim, max_dim), Image.Resampling.LANCZOS)
    buf = io.BytesIO()
    if path.lower().endswith(".png") and im.mode in ("RGBA", "LA", "P"):
        im.save(buf, format="PNG", optimize=True)
        mime = "image/png"
    else:
        if im.mode != "RGB":
            im = im.convert("RGB")
        im.save(buf, format="JPEG", quality=quality, optimize=True)
        mime = "image/jpeg"
    b64_str = base64.b64encode(buf.getvalue()).decode("utf-8")
    return f"data:{mime};base64,{b64_str}"


def build_panjabi_select_options() -> str:
    opts = ['                                                <option value="">-- Select Panjabi --</option>']
    for item in PANJABI_ITEMS:
        lbl = html.escape(item["label"])
        opts.append(f'                                                <option value="{lbl}">{lbl}</option>')
    return "\n".join(opts)


def render_doctor_card(doc_num: int) -> str:
    prefix = f"c2_d{doc_num}"
    options_html = build_panjabi_select_options()
    return f"""                                <!-- Doctor {doc_num} -->
                                <div class="bg-purple-50/50 border border-purple-200 rounded-2xl p-3.5 space-y-2.5">
                                    <div class="flex items-center justify-between">
                                        <span class="text-xs font-bold text-purple-950 flex items-center gap-1.5"><span class="w-4 h-4 rounded-full bg-purple-600 text-white flex items-center justify-center text-[10px] font-black">{doc_num}</span> Doctor {doc_num}</span>
                                        <span id="{prefix}_check_badge"><span class="text-slate-400 text-[10px] font-medium"><i class="fa-regular fa-circle"></i> Pending</span></span>
                                    </div>
                                    <div class="space-y-2">
                                        <div>
                                            <label class="text-[10px] font-bold text-purple-950">Doctor {doc_num} Name <span class="text-rose-500">*</span></label>
                                            <input type="text" id="{prefix}_name" oninput="onDataChanged()" placeholder="Enter Doctor {doc_num} Name..." class="w-full mt-0.5 bg-white border border-purple-300 rounded-xl px-3 py-1.5 text-xs text-slate-900 placeholder-slate-400 focus:outline-none focus:border-purple-500">
                                        </div>
                                        <div>
                                            <div class="flex items-center justify-between"><label class="text-[10px] font-bold text-purple-950">Doctor {doc_num} RPL ID <span class="text-rose-500">*</span></label><span id="{prefix}_rpl_badge" class="text-[9px] font-bold text-slate-400">6 digits</span></div>
                                            <input type="text" inputmode="numeric" maxlength="6" id="{prefix}_rpl" oninput="onRplInput(this, '{prefix}_rpl_badge')" placeholder="6-digit RPL ID..." class="w-full mt-0.5 bg-white border border-purple-300 rounded-xl px-3 py-1.5 text-xs text-slate-900 font-mono font-bold placeholder-slate-400 focus:outline-none focus:border-purple-500 tracking-wider">
                                        </div>
                                    </div>
                                    <div class="flex gap-2.5 sm:gap-3 items-center pt-2 border-t border-purple-200/80">
                                        <div id="{prefix}_img_preview" onclick="zoomSlotImage('{prefix}_panjabi')" class="garment-card-img w-16 h-20 sm:w-20 sm:h-24 rounded-xl bg-white border border-slate-300 overflow-hidden flex-shrink-0 flex items-center justify-center text-slate-400 cursor-pointer shadow-sm relative group"><i class="fa-solid fa-shirt text-lg text-slate-300"></i></div>
                                        <div class="flex-1 space-y-1.5 min-w-0">
                                            <div>
                                                <label class="text-[10px] font-bold text-slate-500">Panjabi Option</label>
                                                <select id="{prefix}_panjabi" onchange="onPanjabiSelectChange('{prefix}', this.value)" class="w-full mt-0.5 bg-white border border-slate-300 rounded-lg px-2 py-1.5 text-xs text-slate-900 font-semibold focus:outline-none focus:border-purple-500">
{options_html}
                                                </select>
                                            </div>
                                            <div>
                                                <label class="text-[10px] font-bold text-slate-500">Size</label>
                                                <select id="{prefix}_size" onchange="onDataChanged()" class="w-full mt-0.5 bg-white border border-slate-300 rounded-lg px-2 py-1 text-xs text-slate-900 font-black focus:outline-none focus:border-purple-500"><option value="">-- Size --</option></select>
                                            </div>
                                        </div>
                                    </div>
                                </div>"""


def render_catalog_cards() -> str:
    cards = []
    for item in PANJABI_ITEMS:
        code_esc = html.escape(item["code"])
        name_esc = html.escape(item["short_name"])
        fallback_esc = html.escape(item["file"].replace("\\", "/"))
        cards.append(f"""                    <div onclick="openImageLightbox('{code_esc}')" class="bg-slate-50 border border-slate-200 hover:border-orange-400 rounded-2xl p-2.5 space-y-2 cursor-pointer transition group shadow-sm">
                        <div class="aspect-[3/4] bg-white rounded-xl overflow-hidden border border-slate-200 relative p-1"><img src="{item['b64_token']}" onerror="this.src='{fallback_esc}'" alt="{code_esc} - {name_esc}" class="w-full h-full object-contain"><span class="absolute top-1.5 left-1.5 bg-slate-900/90 text-white text-[10px] font-black px-2 py-0.5 rounded-md">{code_esc}</span></div>
                        <div><span class="text-[9px] font-bold uppercase text-orange-700 bg-orange-50 px-1.5 py-0.5 rounded">Eid '27</span><h4 class="text-xs font-black text-slate-900 mt-1 leading-tight">{name_esc}</h4><p class="text-[10px] text-slate-500">Sizes: 38 - 48</p></div>
                    </div>""")
    return "\n".join(cards)


def build_webapp():
    df, territories = load_territories(FF_LIST_PATH)

    region_map = {}
    for t in territories:
        reg_code = str(t["SAP Region Code"])
        if reg_code not in region_map:
            region_map[reg_code] = {
                "sap_region_code": reg_code,
                "region_name": t["Region"],
                "zone": t["Zone"],
                "regional_head": t["Regional Head"],
                "territories": [],
            }
        region_map[reg_code]["territories"].append({
            "sap_territory_code": str(t["SAP Territory Code"]),
            "territory_name": t["Territory"],
        })

    zones = sorted(list(set(df["Zone"].tolist())))
    total_territories = len(territories)
    total_regions = len(region_map)
    total_zones = len(zones)

    print("Encoding Panjabi images & logo to Base64...")
    b64_logo = get_image_base64(os.path.join(BASE_DIR, "Exium MUPS Logo.png"), max_dim=600)
    b64_images = {
        item["b64_token"]: get_image_base64(os.path.join(BASE_DIR, item["file"]), max_dim=1000, quality=88)
        for item in PANJABI_ITEMS
    }

    zone_options = f'<option value="">-- Choose Your Zone ({total_zones} Zones) --</option>\n'
    for z in zones:
        z_esc = html.escape(z)
        zone_options += f'                        <option value="{z_esc}">{z_esc}</option>\n'

    # Embedded live Google Apps Script Web App URL for automatic cloud sync across all devices
    DEFAULT_CLOUD_URL = "https://script.google.com/macros/s/AKfycbyL3wfpjcNk8IXV4_qisM3IeclPuE8kPyQh40HEzkTKECEW2dzf0yh5QuNzk6r1vO1sOg/exec"

    doctor_cards_html = "\n\n".join([render_doctor_card(1), render_doctor_card(2)])
    catalog_cards_html = render_catalog_cards()

    panjabi_details_js = json.dumps({
        item["code"]: {
            "code": item["code"],
            "name": f"{item['code']} - {item['short_name']}",
            "color": item["style"],
            "category": "Eid Collection 2027",
            "sizes": "38, 40, 42, 44, 46, 48",
            "img": item["b64_token"],
            "fallback_img": item["file"].replace("\\", "/"),
        }
        for item in PANJABI_ITEMS
    }, indent=12)

    html_template = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <title>Exium MUPS - Panjabi for Doctors</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
    <script src="https://cdn.jsdelivr.net/npm/xlsx@0.18.5/dist/xlsx.full.min.js"></script>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800;900&display=swap');
        * { box-sizing: border-box; }
        html { scroll-behavior: smooth; }
        body {
            font-family: 'Plus Jakarta Sans', sans-serif;
            background-color: #f1f5f9;
            color: #1e293b;
            -webkit-tap-highlight-color: transparent;
        }
        .custom-scrollbar::-webkit-scrollbar { width: 5px; height: 5px; }
        .custom-scrollbar::-webkit-scrollbar-track { background: #f8fafc; }
        .custom-scrollbar::-webkit-scrollbar-thumb { background: #cbd5e1; border-radius: 4px; }
        .garment-card-img {
            image-rendering: -webkit-optimize-contrast;
            transition: transform 0.2s ease, box-shadow 0.2s ease;
        }
        .garment-card-img:active { transform: scale(0.96); }
        @media (hover: hover) {
            .garment-card-img:hover { transform: scale(1.03); }
        }
        .sticky-territory-banner {
            position: -webkit-sticky;
            position: sticky;
            top: 78px;
            z-index: 30;
        }
        @media (min-width: 640px) {
            .sticky-territory-banner { top: 54px; }
        }
    </style>
</head>
<body class="min-h-screen flex flex-col bg-slate-100 text-slate-800 antialiased">

    <!-- Top Navigation Header -->
    <header class="bg-white border-b border-slate-200 shadow-sm sticky top-0 z-40">
        <div class="max-w-7xl mx-auto px-3 sm:px-6 lg:px-8 py-2 sm:py-2.5">
            <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
                
                <!-- Line 1: Logo + Title -->
                <div class="flex items-center justify-between sm:justify-start gap-2.5">
                    <div class="flex items-center gap-2 sm:gap-2.5 min-w-0">
                        <img src="###B64_LOGO###" onerror="this.src='Exium MUPS Logo.png'" alt="Exium MUPS" class="h-7 sm:h-8 md:h-9 w-auto object-contain flex-shrink-0">
                        <div class="border-l-2 border-slate-300 pl-2 sm:pl-2.5 flex items-center gap-1.5 sm:gap-2 min-w-0">
                            <h1 class="text-sm sm:text-base md:text-lg font-black text-slate-900 tracking-tight leading-none whitespace-nowrap">Panjabi for Doctors</h1>
                            <span class="text-[10px] sm:text-xs bg-orange-500 text-white font-black px-1.5 sm:px-2 py-0.5 rounded-full leading-none shadow-sm flex-shrink-0">1Q'27</span>
                        </div>
                    </div>

                    <!-- Desktop Buttons -->
                    <div class="hidden sm:flex items-center gap-2">
                        <button onclick="openCatalogModal()" class="px-3.5 py-1.5 bg-orange-50 hover:bg-orange-100 text-orange-800 border border-orange-200 rounded-xl text-xs font-bold flex items-center gap-1.5 transition shadow-sm active:scale-95 whitespace-nowrap">
                            <i class="fa-solid fa-shirt text-orange-600"></i>
                            <span>Catalogue & Sizes</span>
                        </button>
                        <div id="header-admin-btn-container">
                            <button onclick="openAdminModal()" class="px-3.5 py-1.5 bg-slate-900 hover:bg-slate-800 text-white rounded-xl text-xs font-bold flex items-center gap-1.5 transition shadow-sm active:scale-95 whitespace-nowrap">
                                <i class="fa-solid fa-shield-halved text-orange-400"></i>
                                <span>Admin</span>
                            </button>
                        </div>
                    </div>
                </div>

                <!-- Line 2 on Mobile -->
                <div class="flex sm:hidden items-center gap-2 pt-1 border-t border-slate-100">
                    <button onclick="openCatalogModal()" class="flex-1 py-1.5 px-3 bg-orange-50 hover:bg-orange-100 text-orange-800 border border-orange-200 rounded-xl text-xs font-bold flex items-center justify-center gap-1.5 shadow-sm active:scale-95">
                        <i class="fa-solid fa-shirt text-orange-600"></i>
                        <span>Catalogue & Sizes</span>
                    </button>
                    <div id="mobile-admin-btn-container" class="flex-shrink-0">
                        <button onclick="openAdminModal()" class="py-1.5 px-3 bg-slate-900 hover:bg-slate-800 text-white rounded-xl text-xs font-bold flex items-center gap-1 shadow-sm active:scale-95">
                            <i class="fa-solid fa-shield-halved text-orange-400"></i>
                            <span>Admin</span>
                        </button>
                    </div>
                </div>

            </div>
        </div>
    </header>

    <!-- Floating Toast Notification -->
    <div id="toast-notification" class="fixed bottom-5 right-5 z-50 transform translate-y-10 opacity-0 pointer-events-none transition-all duration-300">
        <div class="bg-slate-900 text-white text-xs sm:text-sm font-bold px-4 py-3 rounded-2xl shadow-2xl border border-slate-700 flex items-center gap-2.5">
            <i class="fa-solid fa-circle-check text-emerald-400 text-base"></i>
            <span id="toast-msg">Territory saved successfully!</span>
        </div>
    </div>

    <!-- Main Content Area -->
    <main class="max-w-7xl mx-auto px-3 sm:px-6 lg:px-8 py-3 sm:py-6 flex-1 w-full flex flex-col gap-4 sm:gap-6">
        
        <!-- Global Lock Banner -->
        <div id="login-global-locked-alert" class="hidden bg-amber-500 text-slate-950 font-bold px-4 py-2.5 rounded-2xl shadow-sm text-xs sm:text-sm flex items-center gap-2">
            <i class="fa-solid fa-triangle-exclamation text-base"></i>
            <span><strong>Notice:</strong> Submissions are currently locked by Central Admin. Inputs are in Read-Only mode.</span>
        </div>

        <!-- VIEW 1: REGIONAL LOGIN -->
        <section id="selection-view" class="flex-1 flex items-center justify-center py-4 sm:py-8">
            <div class="bg-white border border-slate-200 rounded-3xl shadow-xl p-5 sm:p-8 max-w-lg w-full">
                
                <div class="text-center space-y-1.5 mb-6">
                    <div class="inline-flex p-3 rounded-2xl bg-orange-50 text-orange-600 mb-1 border border-orange-100">
                        <i class="fa-solid fa-user-shield text-2xl"></i>
                    </div>
                    <h2 class="text-xl sm:text-2xl font-black text-slate-900 tracking-tight">Regional Manager Login</h2>
                    <p class="text-xs sm:text-sm text-slate-500">Select your Zone and Region to access your territory portal</p>
                </div>

                <div class="space-y-4">
                    <div>
                        <label class="block text-xs font-bold text-slate-700 uppercase tracking-wider mb-1.5">
                            1. Select Zone
                        </label>
                        <select id="select-zone" onchange="onZoneChanged()" class="w-full bg-slate-50 border border-slate-300 rounded-xl px-3.5 py-2.5 text-xs sm:text-sm font-semibold text-slate-800 focus:ring-2 focus:ring-orange-500 focus:border-orange-500 focus:outline-none transition">
###ZONE_OPTIONS###                        </select>
                    </div>

                    <div>
                        <label class="block text-xs font-bold text-slate-700 uppercase tracking-wider mb-1.5">
                            2. Select Region
                        </label>
                        <select id="select-region" onchange="onRegionChanged()" disabled class="w-full bg-slate-100 border border-slate-300 rounded-xl px-3.5 py-2.5 text-xs sm:text-sm font-semibold text-slate-800 focus:ring-2 focus:ring-orange-500 focus:border-orange-500 focus:outline-none transition disabled:opacity-50">
                            <option value="">-- Select Zone First --</option>
                        </select>
                    </div>

                    <div id="rh-info-card" class="hidden bg-slate-50 border border-slate-200 rounded-2xl p-3.5 space-y-1">
                        <span class="text-[10px] font-bold text-slate-400 uppercase tracking-wider">Regional Head</span>
                        <div id="rh-name-display" class="text-sm font-black text-slate-900 flex items-center gap-2">
                            <i class="fa-solid fa-user-tie text-orange-500"></i>
                            <span>-</span>
                        </div>
                        <div id="rh-territory-count" class="text-xs text-slate-500 font-medium">
                            Total Territories: <strong>0</strong>
                        </div>
                    </div>

                    <div id="password-section" class="hidden space-y-1.5">
                        <label class="block text-xs font-bold text-slate-700 uppercase tracking-wider">
                            3. Enter Password
                        </label>
                        <div class="relative">
                            <input type="password" id="region-password" onkeydown="handlePasswordKey(event)" placeholder="Enter password..." class="w-full bg-slate-50 border border-slate-300 rounded-xl px-3.5 py-2.5 text-xs sm:text-sm font-semibold text-slate-800 focus:ring-2 focus:ring-orange-500 focus:border-orange-500 focus:outline-none transition pr-10">
                            <button type="button" onclick="togglePasswordVisibility('region-password', this)" class="absolute right-3 top-2.5 text-slate-400 hover:text-slate-600">
                                <i class="fa-regular fa-eye"></i>
                            </button>
                        </div>
                    </div>

                    <div id="unlock-btn-container" class="hidden">
                        <button onclick="unlockRegion()" class="w-full py-3 bg-orange-500 hover:bg-orange-600 text-white font-black text-sm rounded-xl shadow-lg shadow-orange-500/25 transition flex items-center justify-center gap-2 active:scale-98">
                            <i class="fa-solid fa-right-to-bracket"></i>
                            <span>Login</span>
                        </button>
                    </div>

                </div>

            </div>
        </section>

        <!-- VIEW 2: REGIONAL MANAGER WORKSPACE -->
        <section id="workspace-view" class="hidden flex-col gap-4 sm:gap-6">
            
            <div class="bg-white border border-slate-200 rounded-3xl p-4 sm:p-6 shadow-sm flex flex-col sm:flex-row sm:items-center justify-between gap-4">
                <div class="space-y-1">
                    <div class="flex items-center gap-2">
                        <span id="banner-zone" class="px-2.5 py-0.5 rounded-full text-[10px] font-black uppercase tracking-wider bg-orange-100 text-orange-800 border border-orange-200">Zone</span>
                        <span id="banner-region" class="px-2.5 py-0.5 rounded-full text-[10px] font-bold bg-slate-100 text-slate-600 border border-slate-200">SAP: 00000</span>
                    </div>
                    <h2 id="banner-rh" class="text-lg sm:text-2xl font-black text-slate-900 tracking-tight">Region Name</h2>
                </div>
                
                <div class="flex items-center gap-2 self-start sm:self-auto">
                    <button onclick="exportCurrentRegionExcel()" class="px-3.5 py-2 bg-emerald-600 hover:bg-emerald-500 text-white rounded-xl text-xs font-bold flex items-center gap-1.5 shadow-sm transition active:scale-95">
                        <i class="fa-solid fa-file-excel"></i>
                        <span>Export Region Excel</span>
                    </button>
                    <button onclick="exitRegionWorkspace()" class="px-3.5 py-2 bg-slate-100 hover:bg-slate-200 text-slate-700 border border-slate-300 rounded-xl text-xs font-bold flex items-center gap-1.5 shadow-sm transition active:scale-95">
                        <i class="fa-solid fa-right-from-bracket"></i>
                        <span>Exit</span>
                    </button>
                </div>
            </div>

            <!-- Layout -->
            <div class="grid grid-cols-1 lg:grid-cols-12 gap-4 sm:gap-6">
                
                <!-- Left Nav -->
                <div class="lg:col-span-3 space-y-3">
                    <div class="block lg:hidden bg-white border border-slate-200 rounded-2xl p-3 shadow-sm">
                        <label class="block text-xs font-bold text-slate-500 uppercase tracking-wider mb-1.5">Switch Territory</label>
                        <select id="mobile-territory-select" onchange="selectTerritoryTab(parseInt(this.value))" class="w-full bg-slate-50 border border-slate-300 rounded-xl px-3 py-2 text-xs font-bold text-slate-800 focus:outline-none">
                        </select>
                    </div>

                    <div class="hidden lg:flex flex-col bg-white border border-slate-200 rounded-3xl p-4 shadow-sm space-y-3">
                        <div class="flex items-center justify-between border-b border-slate-100 pb-2">
                            <h3 class="text-xs font-black uppercase tracking-wider text-slate-500">Territories</h3>
                            <span id="region-progress-badge" class="text-[10px] font-black px-2 py-0.5 rounded-full bg-slate-100 text-slate-700">0/0 Done</span>
                        </div>
                        <div id="desktop-territory-list" class="space-y-1.5 max-h-[600px] overflow-y-auto custom-scrollbar pr-1">
                        </div>
                    </div>
                </div>

                <!-- Right Form Entries -->
                <div class="lg:col-span-9 space-y-4 sm:space-y-5">

                    <!-- STICKY ACTIVE TERRITORY BAR -->
                    <div id="active-territory-banner-card" class="sticky-territory-banner bg-slate-900/95 backdrop-blur-md border border-slate-800 rounded-2xl p-3 sm:px-5 sm:py-3.5 flex items-center justify-between shadow-xl text-white">
                        <div class="flex items-center gap-2.5 sm:gap-3 min-w-0">
                            <div class="w-8 h-8 sm:w-9 sm:h-9 rounded-xl bg-orange-500 text-slate-950 font-black flex items-center justify-center text-xs sm:text-sm flex-shrink-0 shadow">
                                <i class="fa-solid fa-map-pin"></i>
                            </div>
                            <div class="min-w-0">
                                <div class="flex items-center gap-2">
                                    <span class="text-[9px] sm:text-[10px] font-bold uppercase tracking-wider text-orange-400 block leading-none">Active Territory</span>
                                    <span id="current-territory-status" class="text-[9px] sm:text-[10px] font-bold px-2 py-0.2 rounded-full bg-white/10 text-slate-200 border border-white/20">Not Started</span>
                                </div>
                                <h3 id="current-territory-title" class="text-xs sm:text-base font-black text-white truncate leading-tight mt-0.5">Territory Name</h3>
                                <p id="current-territory-code" class="text-[10px] sm:text-[11px] text-slate-400 font-mono truncate">SAP Code: -</p>
                            </div>
                        </div>
                        <div class="flex items-center gap-2 flex-shrink-0">
                            <span id="cloud-sync-pill" class="inline-flex items-center gap-1 text-[10px] font-bold px-2.5 py-1 rounded-full bg-slate-800 text-slate-300 border border-slate-700 whitespace-nowrap">
                                <i class="fa-solid fa-cloud"></i><span>Cloud Ready</span>
                            </span>
                            <button onclick="saveCurrentTerritoryClick()" class="px-3.5 sm:px-4 py-2 bg-emerald-500 hover:bg-emerald-400 text-slate-950 text-xs font-black rounded-xl flex items-center gap-1.5 shadow-lg shadow-emerald-500/20 transition active:scale-95">
                                <i class="fa-solid fa-floppy-disk text-xs"></i>
                                <span>Save</span>
                            </button>
                        </div>
                    </div>

                    <!-- Locked Notice -->
                    <div id="territory-locked-notice" class="hidden bg-rose-50 border border-rose-200 rounded-2xl p-3 sm:p-3.5 text-xs text-rose-800 flex items-center gap-2">
                        <i class="fa-solid fa-lock text-rose-600 text-base flex-shrink-0"></i>
                        <div>
                            <strong>Locked by Admin:</strong> Submissions are locked in view-only mode.
                        </div>
                    </div>

                    <!-- CAMPAIGN: CORE DOCTOR MAXIMIZATION (2 DOCTORS) -->
                    <div class="bg-white border-2 border-purple-500/60 rounded-3xl shadow-sm overflow-hidden">
                        <div class="bg-gradient-to-r from-purple-700 via-purple-800 to-indigo-800 text-white px-3.5 sm:px-6 py-2.5 sm:py-3 flex flex-col sm:flex-row sm:items-center justify-between gap-2">
                            <div class="flex items-start sm:items-center gap-2.5 sm:gap-3 min-w-0">
                                <div class="w-7 h-7 sm:w-8 sm:h-8 rounded-xl bg-white text-purple-800 flex items-center justify-center font-black text-xs sm:text-sm flex-shrink-0 shadow-sm mt-0.5 sm:mt-0"><i class="fa-solid fa-shirt"></i></div>
                                <div class="min-w-0">
                                    <h4 class="text-xs sm:text-sm md:text-base font-black text-white leading-snug">Core Doctor Maximization</h4>
                                    <p class="text-[10px] sm:text-xs text-purple-100 mt-0.5 leading-tight">2 Doctors per Territory &bull; 1 Panjabi Each</p>
                                </div>
                            </div>
                            <div class="self-start sm:self-auto pl-9 sm:pl-0">
                                <span id="c2_dynamic_counter_badge" class="text-[10px] sm:text-xs font-black bg-purple-950/80 text-purple-200 border border-purple-400/40 px-2.5 py-0.5 rounded-full inline-block whitespace-nowrap shadow-sm"><span id="c2_count_display">0</span> / 2 Panjabis Selected</span>
                            </div>
                        </div>

                        <div class="p-4 sm:p-6 space-y-4">
                            <!-- 2 Doctors Side-by-Side -->
                            <div class="grid grid-cols-1 md:grid-cols-2 gap-3 sm:gap-4">
###DOCTOR_CARDS_HTML###
                            </div>
                        </div>
                    </div>

                    <!-- Bottom Nav -->
                    <div class="flex items-center justify-between bg-white border border-slate-200 rounded-2xl p-3 sm:p-4 shadow-sm gap-2">
                        <button onclick="saveCurrentTerritoryClick()" class="px-4 sm:px-6 py-2.5 bg-emerald-600 hover:bg-emerald-500 text-white rounded-xl text-xs font-black flex items-center gap-1.5 shadow-sm transition active:scale-95">
                            <i class="fa-solid fa-floppy-disk"></i>
                            <span>Save Territory</span>
                        </button>
                        <div class="flex items-center gap-2">
                            <button onclick="navigateTerritory(-1)" class="px-3 sm:px-4 py-2.5 bg-slate-100 hover:bg-slate-200 text-slate-700 rounded-xl text-xs font-bold flex items-center gap-1 border border-slate-200 transition active:scale-95">
                                <i class="fa-solid fa-chevron-left"></i> <span class="hidden sm:inline">Previous</span>
                            </button>
                            <button onclick="navigateTerritory(1)" class="px-4 sm:px-5 py-2.5 bg-orange-500 hover:bg-orange-600 text-white font-black rounded-xl text-xs flex items-center gap-1 transition shadow-sm active:scale-95">
                                <span>Next</span> <i class="fa-solid fa-chevron-right"></i>
                            </button>
                        </div>
                    </div>

                </div>

            </div>

        </section>

    </main>

    <!-- LIGHTBOX MODAL -->
    <div id="image-lightbox-modal" class="fixed inset-0 z-[100] bg-slate-950/90 backdrop-blur-md hidden flex items-center justify-center p-3 sm:p-4" onclick="closeImageLightbox()">
        <div class="bg-white border border-slate-200 rounded-3xl shadow-2xl max-w-2xl w-full max-h-[92vh] overflow-y-auto custom-scrollbar relative" onclick="event.stopPropagation()">
            <button onclick="closeImageLightbox()" class="absolute top-3.5 right-3.5 z-20 w-8 h-8 sm:w-9 sm:h-9 rounded-full bg-slate-100 text-slate-700 hover:bg-slate-200 flex items-center justify-center transition border border-slate-200 shadow-sm">
                <i class="fa-solid fa-xmark text-sm sm:text-base"></i>
            </button>
            <div class="p-4 sm:p-6 flex flex-col sm:flex-row gap-4 sm:gap-6 items-center">
                <div class="w-full sm:w-1/2 aspect-[3/4] bg-white rounded-2xl overflow-hidden border border-slate-200 shadow-sm flex-shrink-0 relative p-2">
                    <img id="lightbox-img" src="" alt="Panjabi HD" class="w-full h-full object-contain">
                    <span id="lightbox-code-badge" class="absolute top-3 left-3 bg-slate-900 text-white text-xs font-black px-2.5 py-1 rounded-lg shadow">01/27</span>
                </div>
                <div class="w-full sm:w-1/2 space-y-3">
                    <div>
                        <span id="lightbox-category" class="text-[10px] font-bold uppercase tracking-wider text-orange-700 bg-orange-50 px-2 py-0.5 rounded-full border border-orange-200">Eid Collection 2027</span>
                        <h3 id="lightbox-title" class="text-sm sm:text-base font-black text-slate-900 mt-1 leading-snug">Panjabi Name</h3>
                        <p id="lightbox-color" class="text-xs text-slate-500 mt-0.5">Color &amp; Workmanship</p>
                    </div>
                    <div class="bg-slate-50 rounded-2xl p-3 border border-slate-200 space-y-2 text-xs">
                        <div class="flex justify-between border-b border-slate-200/60 pb-1.5"><span class="text-slate-500">Collection:</span><span class="font-bold text-slate-800">Eid Collection 2027</span></div>
                        <div class="flex justify-between border-b border-slate-200/60 pb-1.5"><span class="text-slate-500">Details:</span><span class="font-bold text-slate-800">Embroidered Collar &amp; Placket</span></div>
                        <div class="flex justify-between pb-0.5"><span class="text-slate-500">Available Sizes:</span><span id="lightbox-sizes" class="font-black text-orange-600">38, 40, 42, 44, 46, 48</span></div>
                    </div>
                    <button onclick="closeImageLightbox()" class="w-full py-2.5 bg-slate-900 hover:bg-slate-800 text-white text-xs font-bold rounded-xl transition shadow">Close Preview</button>
                </div>
            </div>
        </div>
    </div>

    <!-- CATALOGUE MODAL -->
    <div id="catalog-modal" class="fixed inset-0 z-50 bg-slate-950/80 backdrop-blur-sm hidden flex items-center justify-center p-3 sm:p-6" onclick="closeCatalogModal()">
        <div class="bg-white border border-slate-200 rounded-3xl shadow-2xl max-w-4xl w-full max-h-[90vh] flex flex-col overflow-hidden" onclick="event.stopPropagation()">
            <div class="px-5 py-4 border-b border-slate-200 flex items-center justify-between bg-slate-50">
                <div class="flex items-center gap-2.5">
                    <div class="w-8 h-8 rounded-xl bg-orange-500 text-white flex items-center justify-center font-bold text-sm shadow-sm"><i class="fa-solid fa-shirt"></i></div>
                    <div>
                        <h3 class="font-bold text-xs sm:text-sm text-slate-900">Eid Panjabi Collection 2027 &mdash; Catalogue &amp; Sizes</h3>
                        <p class="text-[10px] sm:text-xs text-slate-500">5 Designs &bull; Embroidered Collar &amp; Placket &bull; Sizes 38 &ndash; 48</p>
                    </div>
                </div>
                <button onclick="closeCatalogModal()" class="w-8 h-8 rounded-full bg-white border border-slate-300 text-slate-600 hover:bg-slate-100 flex items-center justify-center transition"><i class="fa-solid fa-xmark text-sm"></i></button>
            </div>
            <div class="p-4 sm:p-6 overflow-y-auto custom-scrollbar space-y-6">
                <!-- 5 Panjabi Image Cards -->
                <div class="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-5 gap-3 sm:gap-4">
###CATALOG_CARDS_HTML###
                </div>

                <!-- SIZE REFERENCE -->
                <div class="space-y-4 pt-2 border-t border-slate-200">
                    <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
                        <div>
                            <h4 class="text-sm sm:text-base font-black text-slate-900 flex items-center gap-2">
                                <i class="fa-solid fa-ruler-combined text-orange-500"></i>
                                <span>Available Panjabi Sizes (38 &ndash; 48)</span>
                            </h4>
                            <p class="text-[11px] text-slate-500">Standard Panjabi sizes available across all 5 Eid Collection 2027 designs</p>
                        </div>
                        <span class="text-[10px] font-bold bg-orange-100 text-orange-800 border border-orange-200 px-2.5 py-1 rounded-full self-start sm:self-auto">
                            Sizes: 38, 40, 42, 44, 46, 48
                        </span>
                    </div>

                    <div class="bg-slate-50 rounded-2xl p-4 border border-slate-200 space-y-2.5">
                        <div class="overflow-x-auto">
                            <table class="w-full text-xs text-center border-collapse bg-white rounded-xl overflow-hidden border border-slate-200 shadow-sm">
                                <thead class="bg-slate-900 text-white text-[11px] font-bold">
                                    <tr>
                                        <th class="p-2.5 text-left">Panjabi Size</th>
                                        <th class="p-2.5">Chest Tag Size (Inches)</th>
                                        <th class="p-2.5 text-left">Available Designs</th>
                                    </tr>
                                </thead>
                                <tbody class="divide-y divide-slate-100 font-medium">
                                    <tr class="hover:bg-slate-50"><td class="p-2.5 text-left font-black text-orange-600">38</td><td class="p-2.5 font-bold text-slate-800">38"</td><td class="p-2.5 text-left text-slate-600">01/27, 02/27, 04/27, 05/27, 08/27</td></tr>
                                    <tr class="hover:bg-slate-50"><td class="p-2.5 text-left font-black text-orange-600">40</td><td class="p-2.5 font-bold text-slate-800">40"</td><td class="p-2.5 text-left text-slate-600">01/27, 02/27, 04/27, 05/27, 08/27</td></tr>
                                    <tr class="hover:bg-slate-50"><td class="p-2.5 text-left font-black text-orange-600">42</td><td class="p-2.5 font-bold text-slate-800">42"</td><td class="p-2.5 text-left text-slate-600">01/27, 02/27, 04/27, 05/27, 08/27</td></tr>
                                    <tr class="hover:bg-slate-50"><td class="p-2.5 text-left font-black text-orange-600">44</td><td class="p-2.5 font-bold text-slate-800">44"</td><td class="p-2.5 text-left text-slate-600">01/27, 02/27, 04/27, 05/27, 08/27</td></tr>
                                    <tr class="hover:bg-slate-50"><td class="p-2.5 text-left font-black text-orange-600">46</td><td class="p-2.5 font-bold text-slate-800">46"</td><td class="p-2.5 text-left text-slate-600">01/27, 02/27, 04/27, 05/27, 08/27</td></tr>
                                    <tr class="hover:bg-slate-50"><td class="p-2.5 text-left font-black text-orange-600">48</td><td class="p-2.5 font-bold text-slate-800">48"</td><td class="p-2.5 text-left text-slate-600">01/27, 02/27, 04/27, 05/27, 08/27</td></tr>
                                </tbody>
                            </table>
                        </div>
                    </div>

                    <div class="bg-amber-50 border border-amber-200 rounded-2xl p-3.5 flex items-start gap-3 text-xs text-amber-900">
                        <i class="fa-solid fa-circle-info text-amber-600 text-base mt-0.5 flex-shrink-0"></i>
                        <div class="space-y-1">
                            <p class="font-bold">Selection Instructions:</p>
                            <ul class="list-disc pl-4 space-y-0.5 text-[11px] text-amber-800">
                                <li>Click any Panjabi thumbnail above (or in the selection form) to inspect an enlarged HD view.</li>
                                <li>All 5 designs feature embroidered collar and placket detailing and are available in sizes <strong>38 to 48</strong>.</li>
                            </ul>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <!-- ADMIN MODAL -->
    <div id="admin-modal" class="fixed inset-0 z-50 bg-slate-950/80 backdrop-blur-sm hidden flex items-center justify-center p-2 sm:p-4 lg:p-6" onclick="closeAdminModal()">
        <div class="bg-white border border-slate-200 rounded-3xl shadow-2xl max-w-6xl w-full max-h-[95vh] flex flex-col overflow-hidden" onclick="event.stopPropagation()">
            
            <div class="px-4 sm:px-6 py-3.5 border-b border-slate-200 flex items-center justify-between bg-slate-900 text-white flex-shrink-0">
                <div class="flex items-center gap-3">
                    <div class="w-9 h-9 rounded-2xl bg-orange-500 text-slate-950 flex items-center justify-center font-black text-base shadow">
                        <i class="fa-solid fa-shield-halved"></i>
                    </div>
                    <div>
                        <h3 class="font-black text-sm sm:text-base tracking-tight">Central Admin Control &amp; Live Dashboard</h3>
                        <p class="text-[10px] sm:text-xs text-slate-400">Total ###TOTAL_ZONES### Zones &bull; ###TOTAL_REGIONS### Regions &bull; ###TOTAL_TERRITORIES_FMT### Territories</p>
                    </div>
                </div>
                <button onclick="closeAdminModal()" class="w-8 h-8 rounded-full bg-slate-800 border border-slate-700 text-slate-300 hover:text-white flex items-center justify-center transition">
                    <i class="fa-solid fa-xmark text-sm"></i>
                </button>
            </div>

            <div class="p-4 sm:p-6 overflow-y-auto custom-scrollbar space-y-6 flex-1 bg-slate-50/50">
                <div id="admin-auth-view" class="max-w-sm mx-auto py-10 text-center space-y-4 bg-white p-6 rounded-3xl border border-slate-200 shadow-sm">
                    <div class="w-14 h-14 rounded-2xl bg-orange-50 text-orange-600 flex items-center justify-center mx-auto text-2xl border border-orange-200 shadow-inner">
                        <i class="fa-solid fa-key"></i>
                    </div>
                    <div>
                        <h4 class="text-base font-black text-slate-900">Admin Authentication</h4>
                        <p class="text-xs text-slate-500">Enter master password to access central dashboard</p>
                    </div>
                    <div class="space-y-3">
                        <input type="password" id="admin-pass-input" onkeydown="handleAdminPasswordKey(event)" placeholder="Enter Admin Password..." class="w-full bg-slate-50 border border-slate-300 rounded-xl px-3.5 py-2.5 text-xs text-slate-900 text-center font-bold focus:ring-2 focus:ring-orange-500 focus:outline-none">
                        <button onclick="verifyAdminPassword()" class="w-full py-2.5 bg-slate-900 hover:bg-slate-800 text-white rounded-xl text-xs font-black shadow transition active:scale-98">Unlock Dashboard</button>
                        <div id="admin-auth-err" class="hidden text-xs text-rose-600 font-bold">Incorrect password! Try again.</div>
                    </div>
                </div>

                <div id="admin-dashboard-view" class="hidden space-y-6">
                    <div class="bg-white p-4 rounded-3xl border border-slate-200 shadow-sm flex flex-col md:flex-row md:items-center justify-between gap-3">
                        <div class="flex flex-wrap items-center gap-2">
                            <button onclick="pullCloudData(true)" class="px-3.5 py-2 bg-blue-600 hover:bg-blue-500 text-white text-xs font-black rounded-xl flex items-center gap-1.5 shadow-sm transition active:scale-95">
                                <i class="fa-solid fa-rotate"></i>
                                <span>Pull Cloud Data</span>
                            </button>
                            <button onclick="exportMasterExcelFromAdmin()" class="px-4 py-2 bg-emerald-600 hover:bg-emerald-500 text-white text-xs font-black rounded-xl flex items-center gap-1.5 shadow-md shadow-emerald-600/20 transition active:scale-95">
                                <i class="fa-solid fa-file-excel text-sm"></i>
                                <span>Export Live Master Excel (.xlsx)</span>
                            </button>
                            <button onclick="toggleCloudSettings()" class="px-3.5 py-2 bg-slate-100 hover:bg-slate-200 text-slate-700 border border-slate-300 text-xs font-bold rounded-xl flex items-center gap-1.5 transition">
                                <i class="fa-brands fa-google-drive text-amber-600"></i>
                                <span>Google Drive / Cloud API</span>
                            </button>
                        </div>

                        <div class="flex items-center gap-2 self-start md:self-auto">
                            <button onclick="deleteAllCampaignData()" class="px-3.5 py-2 bg-rose-50 hover:bg-rose-100 text-rose-700 border border-rose-200 text-xs font-black rounded-xl flex items-center gap-1.5 transition shadow-sm active:scale-95" title="Reset and Delete All Submissions">
                                <i class="fa-solid fa-triangle-exclamation"></i>
                                <span>Delete All Data</span>
                            </button>
                            <div class="flex items-center gap-1.5 bg-slate-50 border border-slate-200 px-3 py-1.5 rounded-xl text-xs">
                                <span class="text-slate-500 font-medium">Access:</span>
                                <button id="toggle-global-access-btn" onclick="toggleGlobalSubmissionsAccess()" class="font-bold text-emerald-600 hover:underline">Open</button>
                            </div>
                            <button onclick="logoutAdmin()" class="px-3 py-2 bg-slate-100 hover:bg-slate-200 text-slate-700 text-xs font-bold rounded-xl transition" title="Logout"><i class="fa-solid fa-lock"></i></button>
                        </div>
                    </div>

                    <!-- Cloud Settings Box -->
                    <div id="admin-cloud-settings-box" class="hidden bg-gradient-to-br from-slate-900 to-slate-800 text-white p-5 rounded-3xl border border-slate-700 shadow-xl space-y-4">
                        <div class="flex items-center justify-between border-b border-slate-700 pb-3">
                            <div class="flex items-center gap-2">
                                <i class="fa-brands fa-google-drive text-orange-400 text-lg"></i>
                                <h4 class="text-sm font-black text-white">Google Drive / Cloud Synchronization Setup</h4>
                            </div>
                            <button onclick="toggleCloudSettings()" class="text-slate-400 hover:text-white text-xs"><i class="fa-solid fa-xmark text-sm"></i></button>
                        </div>
                        <div class="space-y-2">
                            <label class="block text-xs font-bold text-slate-300">Google Apps Script Web App URL (Google Sheets API):</label>
                            <div class="flex flex-col sm:flex-row gap-2">
                                <input type="text" id="custom-cloud-url-input" placeholder="https://script.google.com/macros/s/.../exec" class="flex-1 bg-slate-950 border border-slate-700 rounded-xl px-3 py-2 text-xs text-white font-mono focus:outline-none focus:border-orange-500">
                                <button onclick="saveCloudUrlSetting()" class="px-4 py-2 bg-orange-500 hover:bg-orange-400 text-slate-950 text-xs font-black rounded-xl transition whitespace-nowrap">Save URL</button>
                                <button onclick="testGoogleDriveConnection()" class="px-4 py-2 bg-blue-600 hover:bg-blue-500 text-white text-xs font-black rounded-xl transition whitespace-nowrap">Test Connection</button>
                            </div>
                            <div id="cloud-test-result" class="hidden text-xs font-bold p-2 rounded-xl"></div>
                        </div>
                        <div class="pt-3 border-t border-slate-800 flex flex-wrap items-center justify-between gap-3">
                            <div class="flex flex-wrap items-center gap-2">
                                <button onclick="pushAllStoredDataToGoogleSheet()" class="px-3.5 py-2 bg-emerald-600 hover:bg-emerald-500 text-white rounded-xl text-xs font-black shadow transition">
                                    <i class="fa-solid fa-cloud-arrow-up"></i> Push All Stored Data to Google Sheet
                                </button>
                                <button onclick="downloadAllDataJson()" class="px-3 py-2 bg-slate-800 hover:bg-slate-700 border border-slate-600 rounded-xl text-xs font-bold text-slate-200">
                                    <i class="fa-solid fa-download"></i> Backup JSON
                                </button>
                                <label class="px-3 py-2 bg-slate-800 hover:bg-slate-700 border border-slate-600 rounded-xl text-xs font-bold text-slate-200 cursor-pointer">
                                    <i class="fa-solid fa-upload"></i> Restore JSON
                                    <input type="file" id="import-json-file" accept=".json" onchange="importDataJson(event)" class="hidden">
                                </label>
                            </div>
                        </div>
                    </div>

                    <!-- Summary Cards -->
                    <div class="grid grid-cols-2 md:grid-cols-4 gap-3 sm:gap-4">
                        <div class="bg-white border border-slate-200 rounded-3xl p-4 sm:p-5 shadow-sm space-y-2">
                            <div class="flex items-center justify-between text-slate-400"><span class="text-[10px] sm:text-xs font-black uppercase tracking-wider">Total Territories</span><i class="fa-solid fa-map-location-dot text-base text-slate-400"></i></div>
                            <div class="flex items-baseline gap-1.5"><span id="kpi-total-territories" class="text-2xl sm:text-3xl font-black text-slate-900">###TOTAL_TERRITORIES_FMT###</span><span class="text-[11px] font-bold text-slate-500">Territories</span></div>
                            <p class="text-[10px] text-slate-400">###TOTAL_REGIONS### Regions across ###TOTAL_ZONES### Zones</p>
                        </div>
                        <div class="bg-white border-2 border-emerald-500/40 rounded-3xl p-4 sm:p-5 shadow-sm space-y-2">
                            <div class="flex items-center justify-between text-emerald-600"><span class="text-[10px] sm:text-xs font-black uppercase tracking-wider">Completed</span><i class="fa-solid fa-circle-check text-base"></i></div>
                            <div class="flex items-baseline gap-1.5"><span id="kpi-completed-count" class="text-2xl sm:text-3xl font-black text-emerald-600">0</span><span id="kpi-completed-pct" class="text-xs font-black text-emerald-700 bg-emerald-50 px-1.5 py-0.5 rounded-md">0%</span></div>
                            <div class="w-full bg-slate-100 h-1.5 rounded-full overflow-hidden"><div id="kpi-completed-bar" class="bg-emerald-500 h-full rounded-full transition-all duration-500" style="width: 0%"></div></div>
                        </div>
                        <div class="bg-white border border-amber-300 rounded-3xl p-4 sm:p-5 shadow-sm space-y-2">
                            <div class="flex items-center justify-between text-amber-600"><span class="text-[10px] sm:text-xs font-black uppercase tracking-wider">In Progress</span><i class="fa-solid fa-spinner text-base"></i></div>
                            <div class="flex items-baseline gap-1.5"><span id="kpi-inprogress-count" class="text-2xl sm:text-3xl font-black text-amber-600">0</span><span id="kpi-inprogress-pct" class="text-xs font-black text-amber-700 bg-amber-50 px-1.5 py-0.5 rounded-md">0%</span></div>
                            <div class="w-full bg-slate-100 h-1.5 rounded-full overflow-hidden"><div id="kpi-inprogress-bar" class="bg-amber-500 h-full rounded-full transition-all duration-500" style="width: 0%"></div></div>
                        </div>
                        <div class="bg-white border border-slate-200 rounded-3xl p-4 sm:p-5 shadow-sm space-y-2">
                            <div class="flex items-center justify-between text-slate-400"><span class="text-[10px] sm:text-xs font-black uppercase tracking-wider">Remaining</span><i class="fa-solid fa-clock text-base text-slate-400"></i></div>
                            <div class="flex items-baseline gap-1.5"><span id="kpi-pending-count" class="text-2xl sm:text-3xl font-black text-slate-700">###TOTAL_TERRITORIES_FMT###</span><span id="kpi-pending-pct" class="text-xs font-black text-slate-600 bg-slate-100 px-1.5 py-0.5 rounded-md">100%</span></div>
                            <div class="w-full bg-slate-100 h-1.5 rounded-full overflow-hidden"><div id="kpi-pending-bar" class="bg-slate-400 h-full rounded-full transition-all duration-500" style="width: 100%"></div></div>
                        </div>
                    </div>

                    <!-- Zone Progress -->
                    <div class="bg-white rounded-3xl border border-slate-200 p-4 sm:p-5 shadow-sm space-y-3">
                        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-slate-100 pb-3">
                            <div><h4 class="text-xs sm:text-sm font-black uppercase tracking-wider text-slate-900">Zone-Wise Completion Progress (###TOTAL_ZONES### Zones)</h4><p class="text-[10px] sm:text-xs text-slate-500">Live submission status across all pharmaceutical sales zones</p></div>
                            <span id="zone-summary-badge" class="text-xs font-black px-2.5 py-1 bg-orange-100 text-orange-800 rounded-xl self-start sm:self-auto">0 / ###TOTAL_ZONES### Zones Finished</span>
                        </div>
                        <div class="overflow-x-auto max-h-[300px] overflow-y-auto custom-scrollbar">
                            <table class="w-full text-xs text-left border-collapse">
                                <thead class="bg-slate-100 text-slate-700 uppercase text-[10px] sticky top-0 border-b border-slate-200">
                                    <tr><th class="p-2.5">Zone Name</th><th class="p-2.5 text-center">Regions</th><th class="p-2.5 text-center">Territories</th><th class="p-2.5 text-center">Done</th><th class="p-2.5 text-center">Remaining</th><th class="p-2.5">Progress Bar</th><th class="p-2.5 text-right">Status</th></tr>
                                </thead>
                                <tbody id="admin-zone-table-body" class="divide-y divide-slate-100 font-semibold"></tbody>
                            </table>
                        </div>
                    </div>

                    <!-- Matrix -->
                    <div class="bg-white rounded-3xl border border-slate-200 p-4 sm:p-5 shadow-sm space-y-3">
                        <div class="border-b border-slate-100 pb-3"><h4 class="text-xs sm:text-sm font-black uppercase tracking-wider text-slate-900">Live Production Requirement Breakdown by Size</h4><p class="text-[10px] sm:text-xs text-slate-500">Exact Panjabi counts across all 5 designs and sizes (38 &ndash; 48)</p></div>
                        <div class="overflow-x-auto">
                            <table class="w-full text-xs text-center border-collapse">
                                <thead class="bg-slate-900 text-white text-[11px] font-bold">
                                    <tr><th class="p-2.5 text-left">Item Code &amp; Name</th><th class="p-2.5">38</th><th class="p-2.5">40</th><th class="p-2.5">42</th><th class="p-2.5">44</th><th class="p-2.5">46</th><th class="p-2.5">48</th><th class="p-2.5 bg-orange-600 text-white">Total</th></tr>
                                </thead>
                                <tbody id="admin-matrix-body" class="divide-y divide-slate-100 font-semibold"></tbody>
                            </table>
                        </div>
                    </div>

                    <!-- Regions Table -->
                    <div class="bg-white rounded-3xl border border-slate-200 p-4 sm:p-5 shadow-sm space-y-3">
                        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-slate-100 pb-3">
                            <div><h4 class="text-xs sm:text-sm font-black uppercase tracking-wider text-slate-900">All ###TOTAL_REGIONS### Regions Status &amp; Actions</h4><p class="text-[10px] sm:text-xs text-slate-500">Manage individual regional submissions and lock states</p></div>
                            <div class="flex flex-wrap items-center gap-2">
                                <div class="inline-flex bg-slate-100 p-1 rounded-xl text-xs font-bold">
                                    <button onclick="setAdminRegionFilter('all')" id="rf-tab-all" class="px-2.5 py-1 rounded-lg bg-white text-slate-900 shadow-sm">All (###TOTAL_REGIONS###)</button>
                                    <button onclick="setAdminRegionFilter('complete')" id="rf-tab-complete" class="px-2.5 py-1 rounded-lg text-slate-600 hover:text-slate-900">Complete</button>
                                    <button onclick="setAdminRegionFilter('progress')" id="rf-tab-progress" class="px-2.5 py-1 rounded-lg text-slate-600 hover:text-slate-900">In Progress</button>
                                    <button onclick="setAdminRegionFilter('pending')" id="rf-tab-pending" class="px-2.5 py-1 rounded-lg text-slate-600 hover:text-slate-900">Remaining</button>
                                </div>
                                <input type="text" id="admin-region-search" oninput="filterAdminRegions(this.value)" placeholder="Search Region, Zone, or RH..." class="bg-slate-50 border border-slate-300 rounded-xl px-3 py-1.5 text-xs text-slate-800 placeholder-slate-400 focus:outline-none focus:border-orange-500 w-48 sm:w-56">
                            </div>
                        </div>
                        <div class="overflow-x-auto max-h-[360px] overflow-y-auto custom-scrollbar">
                            <table class="w-full text-xs text-left border-collapse">
                                <thead class="bg-slate-100 text-slate-600 uppercase text-[10px] sticky top-0 border-b border-slate-200">
                                    <tr><th class="p-2.5">SAP Code</th><th class="p-2.5">Region</th><th class="p-2.5">Zone</th><th class="p-2.5">Regional Head</th><th class="p-2.5">Progress</th><th class="p-2.5">Lock State</th><th class="p-2.5 text-right">Actions</th></tr>
                                </thead>
                                <tbody id="admin-regions-table-body" class="divide-y divide-slate-100 font-medium"></tbody>
                            </table>
                        </div>
                    </div>

                </div>

            </div>
        </div>
    </div>

    <!-- JAVASCRIPT LOGIC -->
    <script>
        const REGION_MAP = ###REGION_MAP###;
        const ALL_TERRITORIES = ###ALL_TERRITORIES###;
        const ZONES = ###ZONES###;
        const DEFAULT_CLOUD_URL = "###DEFAULT_CLOUD_URL###";

        const PANJABI_DETAILS = ###PANJABI_DETAILS###;
        const PANJABI_CODES = ["01/27", "02/27", "04/27", "05/27", "08/27"];
        const PANJABI_SIZES = ["38", "40", "42", "44", "46", "48"];

        const CLOUD_URL_BUILD_TAG = "20261206_gas_live_v1";
        const STORAGE_KEYS = {
            STORE: 'EXIUM_PANJABI_2027_STORE',
            REGION_LOCKS: 'EXIUM_PANJABI_2027_REGION_LOCKS',
            GLOBAL_ACCESS: 'EXIUM_PANJABI_2027_GLOBAL_ACCESS',
            CLOUD_URL: 'EXIUM_PANJABI_2027_CLOUD_URL',
            CLOUD_URL_TAG: 'EXIUM_PANJABI_2027_CLOUD_URL_TAG',
            SESSION: 'EXIUM_PANJABI_2027_ACTIVE_SESSION'
        };

        // Ensure browsers that cached pre-embed blank/stale Cloud URL pick up DEFAULT_CLOUD_URL automatically
        if (DEFAULT_CLOUD_URL && localStorage.getItem(STORAGE_KEYS.CLOUD_URL_TAG) !== CLOUD_URL_BUILD_TAG) {
            localStorage.setItem(STORAGE_KEYS.CLOUD_URL, DEFAULT_CLOUD_URL);
            localStorage.setItem(STORAGE_KEYS.CLOUD_URL_TAG, CLOUD_URL_BUILD_TAG);
        }

        let store = JSON.parse(localStorage.getItem(STORAGE_KEYS.STORE) || '{}');
        let regionLocks = JSON.parse(localStorage.getItem(STORAGE_KEYS.REGION_LOCKS) || '{}');
        let isGlobalAccessOpen = JSON.parse(localStorage.getItem(STORAGE_KEYS.GLOBAL_ACCESS) || 'true');
        let cloudApiUrl = localStorage.getItem(STORAGE_KEYS.CLOUD_URL) || DEFAULT_CLOUD_URL;

        let currentRegionCode = null;
        let activeTerritoryIndex = 0;
        let isAdminLoggedIn = false;
        let currentAdminRegionFilter = 'all';
        let autoSyncTimeout = null;
        let pendingSyncTerrCode = null;
        let editedInCurrentSession = new Set();
        let dataVersionEpoch = 0;
        let isMasterResetting = false;

        window.addEventListener('storage', (evt) => {
            if (evt.key === STORAGE_KEYS.STORE) {
                dataVersionEpoch++;
                store = JSON.parse(evt.newValue || '{}');
                if (isAdminLoggedIn) showAdminDashboard();
                if (currentRegionCode) {
                    renderTerritoryTabs();
                    selectTerritoryTab(activeTerritoryIndex, false);
                }
            }
        });

        function extractPanjabiCode(val) {
            if (!val) return '';
            return String(val).split(' - ')[0].trim();
        }

        window.addEventListener('DOMContentLoaded', () => {
            populateZoneDropdown();
            checkGlobalLockBanner();

            // Background auto-fetch latest cloud data if configured
            pullCloudData(false);

            const savedSession = JSON.parse(localStorage.getItem(STORAGE_KEYS.SESSION) || 'null');
            if (savedSession && savedSession.region_code && REGION_MAP[savedSession.region_code]) {
                unlockRegion(savedSession.region_code, true);
                if (typeof savedSession.territory_idx === 'number') {
                    selectTerritoryTab(savedSession.territory_idx, false);
                }
            }
        });

        function populateZoneDropdown() {
            const sel = document.getElementById('select-zone');
            if (!sel) return;
            if (sel.options.length <= 1) {
                sel.innerHTML = `<option value="">-- Choose Your Zone (${ZONES.length} Zones) --</option>`;
                ZONES.forEach(z => {
                    const opt = document.createElement('option');
                    opt.value = z;
                    opt.textContent = z;
                    sel.appendChild(opt);
                });
            }
        }

        function onZoneChanged() {
            const zone = document.getElementById('select-zone').value;
            const regSel = document.getElementById('select-region');
            const rhCard = document.getElementById('rh-info-card');
            const passCard = document.getElementById('password-section');
            const unlockBtn = document.getElementById('unlock-btn-container');

            if (rhCard) rhCard.classList.add('hidden');
            if (passCard) passCard.classList.add('hidden');
            if (unlockBtn) unlockBtn.classList.add('hidden');

            if (!zone) {
                regSel.innerHTML = '<option value="">-- Select Zone First --</option>';
                regSel.disabled = true;
                return;
            }

            const matchingRegions = Object.values(REGION_MAP).filter(r => r.zone === zone);
            matchingRegions.sort((a, b) => a.region_name.localeCompare(b.region_name));

            regSel.innerHTML = '<option value="">-- Choose Region (' + matchingRegions.length + ' Regions) --</option>';
            matchingRegions.forEach(r => {
                const opt = document.createElement('option');
                opt.value = r.sap_region_code;
                opt.textContent = `${r.region_name} (${r.sap_region_code})`;
                regSel.appendChild(opt);
            });
            regSel.disabled = false;
        }

        function onRegionChanged() {
            const regCode = document.getElementById('select-region').value;
            const rhCard = document.getElementById('rh-info-card');
            const passCard = document.getElementById('password-section');
            const unlockBtn = document.getElementById('unlock-btn-container');
            const passInput = document.getElementById('region-password');

            if (passInput) passInput.value = '';

            if (!regCode || !REGION_MAP[regCode]) {
                if (rhCard) rhCard.classList.add('hidden');
                if (passCard) passCard.classList.add('hidden');
                if (unlockBtn) unlockBtn.classList.add('hidden');
                return;
            }

            const r = REGION_MAP[regCode];
            document.getElementById('rh-name-display').querySelector('span').textContent = r.regional_head;
            document.getElementById('rh-territory-count').innerHTML = `Total Territories: <strong>${r.territories.length}</strong>`;

            if (rhCard) rhCard.classList.remove('hidden');
            if (passCard) passCard.classList.remove('hidden');
            if (unlockBtn) unlockBtn.classList.remove('hidden');
            if (passInput) passInput.focus();
        }

        function handlePasswordKey(e) {
            if (e.key === 'Enter') unlockRegion();
        }

        function scrollToTop(smooth = false) {
            const htmlEl = document.documentElement;
            if (!smooth) {
                const prevBehavior = htmlEl.style.scrollBehavior;
                htmlEl.style.scrollBehavior = 'auto';
                window.scrollTo(0, 0);
                htmlEl.scrollTop = 0;
                if (document.body) document.body.scrollTop = 0;
                requestAnimationFrame(() => {
                    window.scrollTo(0, 0);
                    htmlEl.scrollTop = 0;
                    if (document.body) document.body.scrollTop = 0;
                    htmlEl.style.scrollBehavior = prevBehavior;
                });
            } else {
                window.scrollTo({ top: 0, behavior: 'smooth' });
                htmlEl.scrollTo({ top: 0, behavior: 'smooth' });
            }
        }

        function unlockRegion(bypassCode = null, isRestoringSession = false) {
            const code = bypassCode || document.getElementById('select-region').value;
            const passInput = document.getElementById('region-password');
            const pass = passInput ? passInput.value.trim() : '';

            if (!bypassCode && pass !== code && pass !== 'Exium MUPS') {
                alert('Invalid Password! Please enter the correct password.');
                return;
            }

            if (!REGION_MAP[code]) return;

            if (document.activeElement && typeof document.activeElement.blur === 'function') {
                document.activeElement.blur();
            }

            currentRegionCode = code;
            editedInCurrentSession.clear();
            const r = REGION_MAP[code];

            localStorage.setItem(STORAGE_KEYS.SESSION, JSON.stringify({
                region_code: code,
                territory_idx: isRestoringSession ? activeTerritoryIndex : 0
            }));

            document.getElementById('selection-view').classList.add('hidden');
            document.getElementById('workspace-view').classList.remove('hidden');

            document.getElementById('banner-zone').textContent = r.zone;
            document.getElementById('banner-region').textContent = `SAP: ${r.sap_region_code}`;
            document.getElementById('banner-rh').textContent = `Region: ${r.region_name} (${r.regional_head})`;

            renderTerritoryTabs();
            if (!isRestoringSession) {
                selectTerritoryTab(0, false);
            }
            scrollToTop(false);

            // Pull latest cloud data in background and refresh only unedited territories
            pullCloudData(false).then(res => {
                if (res && res.success && currentRegionCode === code) {
                    const activeTerr = REGION_MAP[code].territories[activeTerritoryIndex];
                    const activeCode = activeTerr ? String(activeTerr.sap_territory_code) : null;
                    renderTerritoryTabs();
                    if (!activeCode || !editedInCurrentSession.has(activeCode)) {
                        selectTerritoryTab(activeTerritoryIndex, false);
                    }
                }
            });
        }

        function exitRegionWorkspace() {
            onDataChanged(false);
            flushPendingAutoSync();
            localStorage.removeItem(STORAGE_KEYS.SESSION);
            currentRegionCode = null;
            editedInCurrentSession.clear();
            document.getElementById('workspace-view').classList.add('hidden');
            document.getElementById('selection-view').classList.remove('hidden');
            const passInput = document.getElementById('region-password');
            if (passInput) passInput.value = '';
            scrollToTop(false);
        }

        function renderTerritoryTabs() {
            if (!currentRegionCode || !REGION_MAP[currentRegionCode]) return;
            const r = REGION_MAP[currentRegionCode];
            const deskList = document.getElementById('desktop-territory-list');
            const mobSelect = document.getElementById('mobile-territory-select');

            deskList.innerHTML = '';
            mobSelect.innerHTML = '';

            let completedCount = 0;

            r.territories.forEach((t, idx) => {
                const d = store[String(t.sap_territory_code)] || {};
                const status = getTerritoryStatus(d);
                if (status === 'Complete') completedCount++;

                const mobOpt = document.createElement('option');
                mobOpt.value = idx;
                mobOpt.textContent = `${t.territory_name} (${status})`;
                if (idx === activeTerritoryIndex) mobOpt.selected = true;
                mobSelect.appendChild(mobOpt);

                const isActive = (idx === activeTerritoryIndex);

                let btnClasses = '';
                let titleClasses = '';
                let sapClasses = '';
                let badgeClasses = '';
                let badgeText = status;

                if (status === 'Complete') {
                    badgeText = '✓ Complete';
                    if (isActive) {
                        btnClasses = 'bg-emerald-600 text-white border-2 border-emerald-800 shadow-xl ring-2 ring-emerald-500/50';
                        titleClasses = 'text-white font-black';
                        sapClasses = 'text-emerald-100';
                        badgeClasses = 'bg-white text-emerald-950 font-black shadow-md';
                    } else {
                        btnClasses = 'bg-emerald-100 hover:bg-emerald-200/80 text-emerald-950 border border-emerald-300';
                        titleClasses = 'text-emerald-950 font-bold';
                        sapClasses = 'text-emerald-700';
                        badgeClasses = 'bg-emerald-200 text-emerald-950 border border-emerald-400 font-bold';
                    }
                } else if (status === 'In Progress') {
                    badgeText = '⏳ In Progress';
                    if (isActive) {
                        btnClasses = 'bg-amber-500 text-white border-2 border-amber-700 shadow-xl ring-2 ring-amber-500/50';
                        titleClasses = 'text-white font-black';
                        sapClasses = 'text-amber-100';
                        badgeClasses = 'bg-white text-amber-950 font-black shadow-md';
                    } else {
                        btnClasses = 'bg-amber-100 hover:bg-amber-200/80 text-amber-950 border border-amber-300';
                        titleClasses = 'text-amber-950 font-bold';
                        sapClasses = 'text-amber-700';
                        badgeClasses = 'bg-amber-200 text-amber-950 border border-amber-400 font-bold';
                    }
                } else {
                    badgeText = '○ Not Started';
                    if (isActive) {
                        btnClasses = 'bg-slate-200 text-slate-950 border-2 border-slate-950 shadow-xl ring-2 ring-slate-900/40';
                        titleClasses = 'text-slate-950 font-black';
                        sapClasses = 'text-slate-700 font-bold';
                        badgeClasses = 'bg-slate-950 text-white font-black shadow-md';
                    } else {
                        btnClasses = 'bg-slate-200 hover:bg-slate-300/80 text-slate-950 border border-slate-300';
                        titleClasses = 'text-slate-950 font-bold';
                        sapClasses = 'text-slate-600 font-medium';
                        badgeClasses = 'bg-slate-300 text-slate-900 border border-slate-400 font-bold';
                    }
                }

                const btn = document.createElement('button');
                btn.type = 'button';
                btn.onclick = () => selectTerritoryTab(idx);
                btn.id = `terr-tab-btn-${idx}`;
                btn.className = `w-full text-left p-2.5 sm:p-3 rounded-2xl text-xs transition flex items-center justify-between ${btnClasses}`;

                btn.innerHTML = `
                    <div class="truncate pr-1 min-w-0">
                        <div class="truncate text-xs ${titleClasses}">${t.territory_name}</div>
                        <div class="text-[10px] ${sapClasses} font-mono">SAP: ${t.sap_territory_code}</div>
                    </div>
                    <span class="text-[9px] px-2 py-0.5 rounded-full flex-shrink-0 whitespace-nowrap ${badgeClasses}">${badgeText}</span>
                `;
                deskList.appendChild(btn);
            });

            document.getElementById('region-progress-badge').textContent = `${completedCount}/${r.territories.length} Done`;
        }

        function selectTerritoryTab(idx, shouldScroll = true) {
            if (currentRegionCode && REGION_MAP[currentRegionCode] && idx !== activeTerritoryIndex) {
                flushPendingAutoSync();
            }
            activeTerritoryIndex = idx;
            setCloudSyncPill('idle');
            renderTerritoryTabs();

            const r = REGION_MAP[currentRegionCode];
            const t = r.territories[idx];
            const terrCode = String(t.sap_territory_code);
            const d = store[terrCode] || {};

            localStorage.setItem(STORAGE_KEYS.SESSION, JSON.stringify({
                region_code: currentRegionCode,
                territory_idx: idx
            }));

            const mobSelect = document.getElementById('mobile-territory-select');
            if (mobSelect) mobSelect.value = idx;
            document.getElementById('current-territory-title').textContent = t.territory_name;
            document.getElementById('current-territory-code').textContent = `SAP Code: ${terrCode}`;

            const status = getTerritoryStatus(d);
            const statusBadge = document.getElementById('current-territory-status');
            if (statusBadge) {
                statusBadge.textContent = status;
                statusBadge.className = `text-[10px] sm:text-xs font-black px-3 py-1 rounded-full ${
                    status === 'Complete' ? 'bg-emerald-500 text-slate-950 font-black shadow-sm' :
                    status === 'In Progress' ? 'bg-amber-400 text-slate-950 font-black shadow-sm' :
                    'bg-slate-800 text-slate-300 border border-slate-700'
                }`;
            }

            const isLocked = isRegionLocked();
            const lockedNotice = document.getElementById('territory-locked-notice');
            if (lockedNotice) {
                if (isLocked) lockedNotice.classList.remove('hidden');
                else lockedNotice.classList.add('hidden');
            }

            ['d1', 'd2'].forEach(dItem => {
                const dNameInput = document.getElementById(`c2_${dItem}_name`);
                if (dNameInput) {
                    dNameInput.value = d[`c2_${dItem}_name`] || '';
                    dNameInput.disabled = isLocked;
                }

                const dRplInput = document.getElementById(`c2_${dItem}_rpl`);
                if (dRplInput) {
                    dRplInput.value = d[`c2_${dItem}_rpl`] || '';
                    dRplInput.disabled = isLocked;
                    updateRplBadgeState(dRplInput, `c2_${dItem}_rpl_badge`);
                }

                const pj = d[`c2_${dItem}_panjabi`] || '';
                const sz = d[`c2_${dItem}_size`] ? String(d[`c2_${dItem}_size`]) : '';
                const pjSel = document.getElementById(`c2_${dItem}_panjabi`);
                const szSel = document.getElementById(`c2_${dItem}_size`);

                if (pjSel) {
                    pjSel.value = pj;
                    pjSel.disabled = isLocked;
                }
                updateSizeOptionsForSelect(`c2_${dItem}_panjabi`, `c2_${dItem}_size`, sz);
                if (szSel) szSel.disabled = isLocked;
                updateSlotImagePreview(`c2_${dItem}_img_preview`, pj);
                updateSlotIndicator(`c2_${dItem}`);
            });

            updateC2DynamicCounter();

            if (shouldScroll) {
                scrollToTop(true);
            }
        }

        function onRplInput(inputEl, badgeId) {
            inputEl.value = inputEl.value.replace(/[^0-9]/g, '').slice(0, 6);
            updateRplBadgeState(inputEl, badgeId);
            onDataChanged();
        }

        function updateRplBadgeState(inputEl, badgeId) {
            const val = inputEl.value || '';
            const badge = document.getElementById(badgeId);
            if (!badge) return;

            if (val.length === 0) {
                badge.textContent = "6 digits";
                badge.className = "text-[9px] sm:text-[10px] font-bold text-slate-400";
            } else if (val.length < 6) {
                badge.textContent = `${val.length}/6 digits`;
                badge.className = "text-[9px] sm:text-[10px] font-black text-amber-600";
            } else if (val.length === 6) {
                badge.innerHTML = '<i class="fa-solid fa-check text-emerald-600"></i> Valid 6-Digit';
                badge.className = "text-[9px] sm:text-[10px] font-black text-emerald-600";
            }
        }

        function updateSlotIndicator(slotPrefix) {
            const name = (document.getElementById(`${slotPrefix}_name`)?.value || '').trim();
            const rpl = (document.getElementById(`${slotPrefix}_rpl`)?.value || '').trim();
            const pj = document.getElementById(`${slotPrefix}_panjabi`)?.value || '';
            const sz = document.getElementById(`${slotPrefix}_size`)?.value || '';
            const badge = document.getElementById(`${slotPrefix}_check_badge`);
            if (!badge) return;

            if (name && rpl.length === 6 && pj && sz) {
                badge.innerHTML = `<span class="bg-emerald-100 text-emerald-800 border border-emerald-300 text-[10px] font-black px-2 py-0.5 rounded-full flex items-center gap-1 shadow-sm"><i class="fa-solid fa-circle-check text-emerald-600"></i> Complete</span>`;
            } else if (name || rpl || pj || sz) {
                badge.innerHTML = `<span class="bg-amber-100 text-amber-800 border border-amber-300 text-[10px] font-bold px-2 py-0.5 rounded-full flex items-center gap-1 shadow-sm"><i class="fa-solid fa-clock text-amber-600"></i> In Progress</span>`;
            } else {
                badge.innerHTML = `<span class="text-slate-400 text-[10px] font-medium"><i class="fa-regular fa-circle"></i> Pending</span>`;
            }
        }

        function setCloudSyncPill(state, detail = '') {
            const pill = document.getElementById('cloud-sync-pill');
            if (!pill) return;
            if (state === 'syncing') {
                pill.className = 'inline-flex items-center gap-1 text-[10px] font-bold px-2.5 py-1 rounded-full bg-amber-500/20 text-amber-300 border border-amber-400/40 whitespace-nowrap';
                pill.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i><span>Syncing Sheet...</span>';
            } else if (state === 'synced') {
                pill.className = 'inline-flex items-center gap-1 text-[10px] font-bold px-2.5 py-1 rounded-full bg-emerald-500/20 text-emerald-300 border border-emerald-400/40 whitespace-nowrap';
                pill.innerHTML = '<i class="fa-solid fa-circle-check"></i><span>Sheet Synced</span>';
            } else if (state === 'error') {
                pill.className = 'inline-flex items-center gap-1 text-[10px] font-bold px-2.5 py-1 rounded-full bg-rose-500/20 text-rose-300 border border-rose-400/40 whitespace-nowrap';
                pill.innerHTML = `<i class="fa-solid fa-triangle-exclamation"></i><span>${detail || 'Sync Error'}</span>`;
            } else {
                pill.className = 'inline-flex items-center gap-1 text-[10px] font-bold px-2.5 py-1 rounded-full bg-slate-800 text-slate-300 border border-slate-700 whitespace-nowrap';
                pill.innerHTML = '<i class="fa-solid fa-cloud"></i><span>Cloud Ready</span>';
            }
        }

        function flushPendingAutoSync() {
            if (autoSyncTimeout) {
                clearTimeout(autoSyncTimeout);
                autoSyncTimeout = null;
            }
            if (pendingSyncTerrCode) {
                const codeToFlush = pendingSyncTerrCode;
                pendingSyncTerrCode = null;
                if (store[codeToFlush] && !isTerritoryDataEmpty(store[codeToFlush])) {
                    syncTerritoryToCloud(codeToFlush, store[codeToFlush]);
                }
            }
        }

        function triggerAutoSync(terrCode) {
            if (!terrCode) return;
            const targetCode = String(terrCode);
            if (pendingSyncTerrCode && pendingSyncTerrCode !== targetCode) {
                flushPendingAutoSync();
            }
            pendingSyncTerrCode = targetCode;
            setCloudSyncPill('syncing');
            if (autoSyncTimeout) clearTimeout(autoSyncTimeout);
            autoSyncTimeout = setTimeout(() => {
                autoSyncTimeout = null;
                const codeToSync = pendingSyncTerrCode || targetCode;
                pendingSyncTerrCode = null;
                syncTerritoryToCloud(codeToSync, store[codeToSync]);
            }, 700);
        }

        function updateC2DynamicCounter() {
            let completedPanjabis = 0;
            ['d1', 'd2'].forEach(d => {
                const pj = document.getElementById(`c2_${d}_panjabi`)?.value;
                const sz = document.getElementById(`c2_${d}_size`)?.value;
                if (pj && sz) completedPanjabis++;
            });

            const countEl = document.getElementById('c2_count_display');
            const badgeEl = document.getElementById('c2_dynamic_counter_badge');

            if (countEl) countEl.textContent = completedPanjabis;

            if (badgeEl) {
                if (completedPanjabis === 2) {
                    badgeEl.className = 'text-[10px] sm:text-xs font-black bg-emerald-500 text-slate-950 border border-emerald-300 px-2.5 py-0.5 rounded-full inline-block whitespace-nowrap shadow-sm';
                } else if (completedPanjabis > 0) {
                    badgeEl.className = 'text-[10px] sm:text-xs font-black bg-amber-400 text-slate-950 border border-amber-300 px-2.5 py-0.5 rounded-full inline-block whitespace-nowrap shadow-sm';
                } else {
                    badgeEl.className = 'text-[10px] sm:text-xs font-black bg-purple-950/80 text-purple-200 border border-purple-400/40 px-2.5 py-0.5 rounded-full inline-block whitespace-nowrap shadow-sm';
                }
            }
        }

        function onDataChanged(shouldSync = true) {
            if (isRegionLocked() || !currentRegionCode) return;

            const r = REGION_MAP[currentRegionCode];
            const t = r.territories[activeTerritoryIndex];
            const terrCode = String(t.sap_territory_code);
            editedInCurrentSession.add(terrCode);

            const terrData = {
                c2_d1_name: document.getElementById('c2_d1_name')?.value.trim() || '',
                c2_d1_rpl: document.getElementById('c2_d1_rpl')?.value.trim() || '',
                c2_d1_panjabi: document.getElementById('c2_d1_panjabi')?.value || '',
                c2_d1_size: document.getElementById('c2_d1_size')?.value || '',
                c2_d2_name: document.getElementById('c2_d2_name')?.value.trim() || '',
                c2_d2_rpl: document.getElementById('c2_d2_rpl')?.value.trim() || '',
                c2_d2_panjabi: document.getElementById('c2_d2_panjabi')?.value || '',
                c2_d2_size: document.getElementById('c2_d2_size')?.value || '',
            };

            if (isTerritoryDataEmpty(terrData) && store[terrCode] && !isTerritoryDataEmpty(store[terrCode])) {
                // Preserve existing stored data
            } else {
                store[terrCode] = terrData;
                localStorage.setItem(STORAGE_KEYS.STORE, JSON.stringify(store));
            }

            ['c2_d1', 'c2_d2'].forEach(p => updateSlotIndicator(p));

            const effectiveData = store[terrCode] || terrData;
            const status = getTerritoryStatus(effectiveData);
            const statusBadge = document.getElementById('current-territory-status');
            if (statusBadge) {
                statusBadge.textContent = status;
                statusBadge.className = `text-[10px] sm:text-xs font-black px-3 py-1 rounded-full ${
                    status === 'Complete' ? 'bg-emerald-500 text-slate-950 font-black shadow-sm' :
                    status === 'In Progress' ? 'bg-amber-400 text-slate-950 font-black shadow-sm' :
                    'bg-slate-800 text-slate-300 border border-slate-700'
                }`;
            }

            updateC2DynamicCounter();
            renderTerritoryTabs();
            if (shouldSync && !isTerritoryDataEmpty(terrData)) {
                triggerAutoSync(terrCode);
            }
        }

        async function saveCurrentTerritoryClick() {
            if (autoSyncTimeout) {
                clearTimeout(autoSyncTimeout);
                autoSyncTimeout = null;
            }
            pendingSyncTerrCode = null;
            onDataChanged(false);
            const r = REGION_MAP[currentRegionCode];
            const t = r ? r.territories[activeTerritoryIndex] : null;
            const name = t ? t.territory_name : 'Territory';
            const terrCode = t ? String(t.sap_territory_code) : '';

            const url = (cloudApiUrl && cloudApiUrl.startsWith('http')) ? cloudApiUrl : DEFAULT_CLOUD_URL;
            if (terrCode && t && url) {
                const cloudRes = await syncTerritoryToCloud(terrCode, store[terrCode]);
                if (cloudRes && cloudRes.error) {
                    showToast(`⚠️ ${name} saved locally, Google Sheet error: ${cloudRes.error}`);
                } else {
                    showToast(`✅ ${name} saved & synced to Google Sheet!`);
                }
            } else if (terrCode && t) {
                showToast(`⚠️ ${name} saved locally ONLY (Cloud API URL not configured).`);
            } else {
                showToast(`✅ ${name} saved successfully!`);
            }
        }

        function showToast(msg) {
            const toast = document.getElementById('toast-notification');
            const msgEl = document.getElementById('toast-msg');
            msgEl.textContent = msg;
            toast.classList.remove('opacity-0', 'pointer-events-none', 'translate-y-10');
            toast.classList.add('opacity-100', 'translate-y-0');

            setTimeout(() => {
                toast.classList.remove('opacity-100', 'translate-y-0');
                toast.classList.add('opacity-0', 'pointer-events-none', 'translate-y-10');
            }, 2200);
        }

        function getTerritoryStatus(d) {
            if (!d || typeof d !== 'object') return 'Not Started';

            const doc1Ok = Boolean(
                d.c2_d1_name && String(d.c2_d1_name).trim() !== '' &&
                d.c2_d1_rpl && String(d.c2_d1_rpl).trim().length === 6 &&
                d.c2_d1_panjabi && d.c2_d1_size
            );
            const doc2Ok = Boolean(
                d.c2_d2_name && String(d.c2_d2_name).trim() !== '' &&
                d.c2_d2_rpl && String(d.c2_d2_rpl).trim().length === 6 &&
                d.c2_d2_panjabi && d.c2_d2_size
            );

            if (doc1Ok && doc2Ok) return 'Complete';

            const fields = [
                d.c2_d1_name, d.c2_d1_rpl, d.c2_d1_panjabi, d.c2_d1_size,
                d.c2_d2_name, d.c2_d2_rpl, d.c2_d2_panjabi, d.c2_d2_size
            ];
            for (let i = 0; i < fields.length; i++) {
                const val = fields[i];
                if (val && String(val).trim() !== '') {
                    return 'In Progress';
                }
            }

            return 'Not Started';
        }

        function navigateTerritory(dir) {
            onDataChanged(false);
            flushPendingAutoSync();
            const r = REGION_MAP[currentRegionCode];
            const nextIdx = activeTerritoryIndex + dir;
            if (nextIdx >= 0 && nextIdx < r.territories.length) {
                selectTerritoryTab(nextIdx, true);
            }
        }

        function onPanjabiSelectChange(slotPrefix, panjabiVal) {
            updateSizeOptionsForSelect(`${slotPrefix}_panjabi`, `${slotPrefix}_size`, '');
            updateSlotImagePreview(`${slotPrefix}_img_preview`, panjabiVal);
            onDataChanged();
        }

        function updateSizeOptionsForSelect(pjSelectId, szSelectId, currentVal) {
            const pjVal = document.getElementById(pjSelectId).value;
            const szSel = document.getElementById(szSelectId);
            szSel.innerHTML = '<option value="">-- Size --</option>';

            if (!pjVal) return;

            PANJABI_SIZES.forEach(s => {
                const opt = document.createElement('option');
                opt.value = s;
                opt.textContent = s;
                if (s === String(currentVal)) opt.selected = true;
                szSel.appendChild(opt);
            });
        }

        function updateSlotImagePreview(previewContainerId, panjabiVal) {
            const el = document.getElementById(previewContainerId);
            if (!el) return;

            const code = extractPanjabiCode(panjabiVal);
            const item = PANJABI_DETAILS[code];

            if (item) {
                el.innerHTML = `
                    <img src="${item.img}" onerror="this.src='${item.fallback_img}'" alt="${item.name}" class="w-full h-full object-contain bg-white p-0.5">
                    <span class="absolute top-1 left-1 bg-slate-950/85 text-white text-[8px] font-black px-1 py-0.5 rounded shadow">${code}</span>
                `;
            } else {
                el.innerHTML = '<i class="fa-solid fa-shirt text-lg text-slate-300"></i>';
            }
        }

        function zoomSlotImage(selectId) {
            const pjVal = document.getElementById(selectId).value;
            const code = extractPanjabiCode(pjVal) || '01/27';
            openImageLightbox(code);
        }

        function openImageLightbox(key) {
            const item = PANJABI_DETAILS[key] || PANJABI_DETAILS["01/27"];
            const modal = document.getElementById('image-lightbox-modal');
            const imgEl = document.getElementById('lightbox-img');
            imgEl.src = item.img;
            imgEl.onerror = function() { this.src = item.fallback_img; };

            document.getElementById('lightbox-code-badge').textContent = item.code;
            document.getElementById('lightbox-category').textContent = item.category;
            document.getElementById('lightbox-title').textContent = item.name;
            document.getElementById('lightbox-color').textContent = item.color;
            document.getElementById('lightbox-sizes').textContent = item.sizes;

            modal.classList.remove('hidden');
        }

        function closeImageLightbox() {
            document.getElementById('image-lightbox-modal').classList.add('hidden');
        }

        function openCatalogModal() {
            document.getElementById('catalog-modal').classList.remove('hidden');
        }

        function closeCatalogModal() {
            document.getElementById('catalog-modal').classList.add('hidden');
        }

        function isRegionLocked() {
            if (!isGlobalAccessOpen) return true;
            if (currentRegionCode && regionLocks[currentRegionCode]) return true;
            return false;
        }

        function checkGlobalLockBanner() {
            const b = document.getElementById('login-global-locked-alert');
            if (b) {
                if (!isGlobalAccessOpen) {
                    b.classList.remove('hidden');
                } else {
                    b.classList.add('hidden');
                }
            }
        }

        function togglePasswordVisibility(inputId, btn) {
            const inp = document.getElementById(inputId);
            const icon = btn.querySelector('i');
            if (inp.type === 'password') {
                inp.type = 'text';
                icon.className = 'fa-regular fa-eye-slash';
            } else {
                inp.type = 'password';
                icon.className = 'fa-regular fa-eye';
            }
        }

        // =========================================================================
        // CLOUD & GOOGLE DRIVE INTEGRATION
        // =========================================================================
        function toggleCloudSettings() {
            const box = document.getElementById('admin-cloud-settings-box');
            if (box) {
                box.classList.toggle('hidden');
                const input = document.getElementById('custom-cloud-url-input');
                if (input) input.value = cloudApiUrl;
            }
        }

        function saveCloudUrlSetting() {
            const url = document.getElementById('custom-cloud-url-input').value.trim();
            cloudApiUrl = url || DEFAULT_CLOUD_URL;
            if (cloudApiUrl) {
                localStorage.setItem(STORAGE_KEYS.CLOUD_URL, cloudApiUrl);
                localStorage.setItem(STORAGE_KEYS.CLOUD_URL_TAG, CLOUD_URL_BUILD_TAG);
                showCloudTestResult("✅ Cloud URL saved to local session. Testing connection...", "text-emerald-300 bg-emerald-950/60");
                testGoogleDriveConnection();
            } else {
                localStorage.removeItem(STORAGE_KEYS.CLOUD_URL);
                localStorage.removeItem(STORAGE_KEYS.CLOUD_URL_TAG);
                showCloudTestResult("⚠️ Cleared Cloud URL. Paste a Google Apps Script Web App URL to enable cloud sync.", "text-amber-300 bg-amber-950/60");
            }
        }

        async function testGoogleDriveConnection() {
            const url = (cloudApiUrl && cloudApiUrl.startsWith('http')) ? cloudApiUrl : DEFAULT_CLOUD_URL;
            if (!url) {
                showCloudTestResult("⚠️ Please paste your Google Apps Script Web App URL first.", "text-amber-300 bg-amber-950/60");
                return;
            }

            showCloudTestResult("⏳ Testing connection to Google Sheet...", "text-blue-300 bg-blue-950/60");

            try {
                const res = await fetch(url + (url.includes('?') ? '&' : '?') + 'action=ping');
                const json = await res.json();
                if (json && json.status === 'success') {
                    showCloudTestResult(`✅ Connected successfully to Google Sheet! (${json.message || 'OK'})`, "text-emerald-300 bg-emerald-950/60");
                } else {
                    showCloudTestResult("⚠️ Received response, but status was not success. Check script permissions.", "text-amber-300 bg-amber-950/60");
                }
            } catch (err) {
                showCloudTestResult(`❌ Connection test failed: ${err.message}. Make sure the Web App deployment is set to 'Anyone'.`, "text-rose-300 bg-rose-950/60");
            }
        }

        function showCloudTestResult(msg, className) {
            const el = document.getElementById('cloud-test-result');
            if (!el) return;
            el.innerHTML = msg;
            el.className = `text-xs font-bold p-2.5 rounded-xl border border-slate-700 ${className}`;
            el.classList.remove('hidden');
        }

        function isTerritoryDataEmpty(data) {
            if (!data) return true;
            return !Boolean(
                (data.c2_d1_name && String(data.c2_d1_name).trim() !== '') ||
                (data.c2_d1_rpl && String(data.c2_d1_rpl).trim() !== '') ||
                (data.c2_d1_panjabi && String(data.c2_d1_panjabi).trim() !== '') ||
                (data.c2_d1_size && String(data.c2_d1_size).trim() !== '') ||
                (data.c2_d2_name && String(data.c2_d2_name).trim() !== '') ||
                (data.c2_d2_rpl && String(data.c2_d2_rpl).trim() !== '') ||
                (data.c2_d2_panjabi && String(data.c2_d2_panjabi).trim() !== '') ||
                (data.c2_d2_size && String(data.c2_d2_size).trim() !== '')
            );
        }

        async function postToCloudApi(url, payload) {
            if (!url) return { sent: false, verified: false, error: 'Missing Cloud API URL' };
            try {
                const res = await fetch(url, {
                    method: 'POST',
                    redirect: 'follow',
                    headers: { 'Content-Type': 'text/plain;charset=utf-8' },
                    body: JSON.stringify(payload)
                });
                const text = await res.text();
                try {
                    const parsed = JSON.parse(text);
                    if (parsed && parsed.status === 'error') {
                        return { sent: true, verified: true, error: parsed.message || 'Apps Script error' };
                    }
                    if (parsed && parsed.status === 'success') {
                        return { sent: true, verified: true, error: null, data: parsed };
                    }
                } catch (_) {
                    // Non-JSON HTML (e.g. Google login page if not deployed as "Anyone")
                    if (text && (text.includes('accounts.google.com') || text.includes('Sign in'))) {
                        return { sent: true, verified: true, error: 'Apps Script requires "Who has access: Anyone"' };
                    }
                }
                return { sent: true, verified: res.ok, error: res.ok ? null : `HTTP ${res.status}` };
            } catch (err) {
                // Fallback to opaque no-cors POST if browser blocks CORS redirect read
                try {
                    await fetch(url, {
                        method: 'POST',
                        mode: 'no-cors',
                        headers: { 'Content-Type': 'text/plain;charset=utf-8' },
                        body: JSON.stringify(payload)
                    });
                    return { sent: true, verified: false, error: null };
                } catch (fallbackErr) {
                    return { sent: false, verified: false, error: fallbackErr.message || err.message };
                }
            }
        }

        async function syncTerritoryToCloud(terrCode, terrData) {
            const url = (cloudApiUrl && cloudApiUrl.startsWith('http')) ? cloudApiUrl : DEFAULT_CLOUD_URL;
            if (!url || !terrData || !terrCode) {
                if (!url) setCloudSyncPill('error', 'No Cloud URL');
                return { sent: false, verified: false, error: null };
            }

            if (isTerritoryDataEmpty(terrData)) {
                console.log(`[Cloud Sync Guard] Skipped blank territory ${terrCode} to protect cloud data.`);
                return { sent: false, verified: false, skippedEmpty: true, error: null };
            }

            setCloudSyncPill('syncing');
            const payload = {
                action: "save_territory",
                sap_territory_code: String(terrCode).trim(),
                data: terrData
            };
            const res = await postToCloudApi(url, payload);
            if (res.error) {
                console.warn("[Cloud Sync Error]:", res.error);
                setCloudSyncPill('error', 'Sync Failed');
            } else {
                console.log(`[Cloud Sync] Synced territory ${terrCode} to Google Sheet.`);
                setCloudSyncPill('synced');
            }
            return res;
        }

        async function pushAllStoredDataToGoogleSheet() {
            const url = (cloudApiUrl && cloudApiUrl.startsWith('http')) ? cloudApiUrl : DEFAULT_CLOUD_URL;
            if (!url) {
                alert("Please enter and save your Google Apps Script URL first!");
                return;
            }

            const allCodes = Object.keys(store);
            if (allCodes.length === 0) {
                alert("There are no stored submissions to push yet.");
                return;
            }

            if (!confirm(`Push all ${allCodes.length} territory submissions to your Google Sheet now?`)) return;

            showToast("⏳ Pushing all submissions to Google Sheet...");

            try {
                const res = await postToCloudApi(url, {
                    action: "save_batch",
                    batch: store
                });
                if (res.error) {
                    alert(`❌ Google Sheet returned an error: ${res.error}`);
                    return;
                }

                showToast(`✅ Successfully pushed ${allCodes.length} territories to Google Sheet!`);
                alert(`✅ Successfully pushed ${allCodes.length} territory submissions to your Google Sheet in Google Drive!`);
            } catch (err) {
                alert(`❌ Failed to push data: ${err.message}`);
            }
        }

        function fetchCloudDataJsonp(url) {
            return new Promise((resolve, reject) => {
                const cbName = 'gas_cb_' + Date.now() + '_' + Math.floor(Math.random() * 10000);
                const script = document.createElement('script');
                const sep = url.includes('?') ? '&' : '?';
                script.src = `${url}${sep}action=get_all&callback=${cbName}&_t=${Date.now()}`;
                
                let isResolved = false;
                window[cbName] = function(data) {
                    isResolved = true;
                    delete window[cbName];
                    if (script.parentNode) script.parentNode.removeChild(script);
                    resolve(data);
                };
                script.onerror = function(err) {
                    if (!isResolved) {
                        delete window[cbName];
                        if (script.parentNode) script.parentNode.removeChild(script);
                        reject(err);
                    }
                };
                document.head.appendChild(script);

                setTimeout(() => {
                    if (!isResolved) {
                        delete window[cbName];
                        if (script.parentNode) script.parentNode.removeChild(script);
                        reject(new Error("Timeout pulling from Google Sheet"));
                    }
                }, 15000);
            });
        }

        async function pullCloudData(showFeedback = false) {
            const url = (cloudApiUrl && cloudApiUrl.startsWith('http')) ? cloudApiUrl : DEFAULT_CLOUD_URL;
            if (!url) {
                if (showFeedback) {
                    showToast("⚠️ Cloud API URL not configured yet (open Google Drive / Cloud API to set it).");
                }
                return null;
            }
            if (isMasterResetting) return { success: false, staleAborted: true, count: 0 };

            const myEpoch = dataVersionEpoch;
            if (showFeedback) showToast("🔄 Fetching latest live data from Google Sheet...");

            let json = null;

            try {
                const sep = url.includes('?') ? '&' : '?';
                const res = await fetch(`${url}${sep}action=get_all&_t=${Date.now()}`);
                if (res.ok) {
                    json = await res.json();
                }
            } catch (fetchErr) {
                console.warn("[Cloud Fetch Failed, Trying JSONP fallback]:", fetchErr);
            }

            if (!json || json.status !== 'success' || !json.store) {
                try {
                    json = await fetchCloudDataJsonp(url);
                } catch (jsonpErr) {
                    console.warn("[JSONP Pull Failed]:", jsonpErr);
                }
            }

            if (myEpoch !== dataVersionEpoch || isMasterResetting) {
                console.log("[Cloud Pull] Discarded stale cloud response captured before reset/clear.");
                return { success: false, staleAborted: true, count: 0 };
            }

            if (json && json.status === 'success' && json.store) {
                let populatedCount = 0;
                for (let k in json.store) {
                    if (pendingSyncTerrCode && String(k) === String(pendingSyncTerrCode)) {
                        populatedCount++;
                        continue;
                    }
                    const item = json.store[k];
                    if (item && typeof item === 'object') {
                        if (isTerritoryDataEmpty(item)) {
                            delete store[k];
                        } else {
                            store[k] = Object.assign(store[k] || {}, item);
                            populatedCount++;
                        }
                    }
                }
                localStorage.setItem(STORAGE_KEYS.STORE, JSON.stringify(store));
                if (isAdminLoggedIn) {
                    renderAdminKpisAndSummaries();
                    renderAdminZoneProgress();
                    renderAdminProductionMatrix();
                    renderAdminRegionsTable(document.getElementById('admin-region-search')?.value || '');
                }
                if (showFeedback) {
                    showToast(`✅ Synced with Google Sheet! (${populatedCount} active entries updated)`);
                }
                return { success: true, count: populatedCount };
            } else {
                if (showFeedback) {
                    showToast("⚠️ Could not pull cloud data. Please verify your connection.");
                }
                return { success: false, count: 0 };
            }
        }

        function downloadAllDataJson() {
            const blob = new Blob([JSON.stringify(store, null, 2)], { type: 'application/json' });
            const url = URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url;
            a.download = `Exium_Panjabi_Backup_${new Date().toISOString().slice(0,10)}.json`;
            a.click();
            URL.revokeObjectURL(url);
        }

        function importDataJson(e) {
            const file = e.target.files[0];
            if (!file) return;
            const reader = new FileReader();
            reader.onload = function(evt) {
                try {
                    const imported = JSON.parse(evt.target.result);
                    Object.assign(store, imported);
                    localStorage.setItem(STORAGE_KEYS.STORE, JSON.stringify(store));
                    if (isAdminLoggedIn) showAdminDashboard();
                    alert(`✅ Successfully imported backup data!`);
                } catch (err) {
                    alert('Invalid JSON backup file.');
                }
            };
            reader.readAsText(file);
        }

        // =========================================================================
        // ADMIN DASHBOARD & SUMMARY MATRIX
        // =========================================================================
        async function openAdminModal() {
            document.getElementById('admin-modal').classList.remove('hidden');
            if (isAdminLoggedIn) {
                showAdminDashboard();
                await pullCloudData(false);
            } else {
                document.getElementById('admin-auth-view').classList.remove('hidden');
                document.getElementById('admin-dashboard-view').classList.add('hidden');
                document.getElementById('admin-pass-input').value = '';
                document.getElementById('admin-auth-err').classList.add('hidden');
            }
        }

        function closeAdminModal() {
            document.getElementById('admin-modal').classList.add('hidden');
        }

        function handleAdminPasswordKey(e) {
            if (e.key === 'Enter') verifyAdminPassword();
        }

        async function verifyAdminPassword() {
            const p = document.getElementById('admin-pass-input').value.trim();
            if (p === 'Exium MUPS') {
                isAdminLoggedIn = true;
                showAdminDashboard();
                await pullCloudData(false);
            } else {
                document.getElementById('admin-auth-err').classList.remove('hidden');
            }
        }

        function logoutAdmin() {
            isAdminLoggedIn = false;
            document.getElementById('admin-auth-view').classList.remove('hidden');
            document.getElementById('admin-dashboard-view').classList.add('hidden');
        }

        function showAdminDashboard() {
            document.getElementById('admin-auth-view').classList.add('hidden');
            document.getElementById('admin-dashboard-view').classList.remove('hidden');

            const accessBtn = document.getElementById('toggle-global-access-btn');
            if (isGlobalAccessOpen) {
                accessBtn.className = 'font-bold text-emerald-600 hover:underline';
                accessBtn.innerHTML = '<i class="fa-solid fa-lock-open"></i> Open';
            } else {
                accessBtn.className = 'font-bold text-rose-600 hover:underline';
                accessBtn.innerHTML = '<i class="fa-solid fa-lock"></i> Locked';
            }

            renderAdminKpisAndSummaries();
            renderAdminZoneProgress();
            renderAdminProductionMatrix();
            renderAdminRegionsTable();
        }

        function renderAdminKpisAndSummaries() {
            const totalTerrs = ALL_TERRITORIES.length;
            let completed = 0;
            let inProgress = 0;
            let pending = 0;

            ALL_TERRITORIES.forEach(t => {
                const d = store[String(t['SAP Territory Code'])];
                const status = getTerritoryStatus(d);

                if (status === 'Complete') completed++;
                else if (status === 'In Progress') inProgress++;
                else pending++;
            });

            const compPct = ((completed / totalTerrs) * 100).toFixed(1);
            const inProgPct = ((inProgress / totalTerrs) * 100).toFixed(1);
            const pendPct = ((pending / totalTerrs) * 100).toFixed(1);

            document.getElementById('kpi-total-territories').textContent = totalTerrs.toLocaleString();
            
            document.getElementById('kpi-completed-count').textContent = completed.toLocaleString();
            document.getElementById('kpi-completed-pct').textContent = `${compPct}%`;
            document.getElementById('kpi-completed-bar').style.width = `${compPct}%`;

            document.getElementById('kpi-inprogress-count').textContent = inProgress.toLocaleString();
            document.getElementById('kpi-inprogress-pct').textContent = `${inProgPct}%`;
            document.getElementById('kpi-inprogress-bar').style.width = `${inProgPct}%`;

            document.getElementById('kpi-pending-count').textContent = pending.toLocaleString();
            document.getElementById('kpi-pending-pct').textContent = `${pendPct}%`;
            document.getElementById('kpi-pending-bar').style.width = `${pendPct}%`;
        }

        function renderAdminZoneProgress() {
            const tbody = document.getElementById('admin-zone-table-body');
            tbody.innerHTML = '';

            let finishedZones = 0;

            ZONES.forEach(z => {
                const zoneRegions = Object.values(REGION_MAP).filter(r => r.zone === z);
                const zoneTerrs = ALL_TERRITORIES.filter(t => t.Zone === z);
                
                let zoneCompleted = 0;
                zoneTerrs.forEach(t => {
                    if (getTerritoryStatus(store[String(t['SAP Territory Code'])]) === 'Complete') {
                        zoneCompleted++;
                    }
                });

                const totalInZone = zoneTerrs.length;
                const remainingInZone = totalInZone - zoneCompleted;
                const pct = totalInZone > 0 ? Math.round((zoneCompleted / totalInZone) * 100) : 0;

                if (pct === 100) finishedZones++;

                const tr = document.createElement('tr');
                tr.className = 'hover:bg-slate-50 border-b border-slate-100';
                tr.innerHTML = `
                    <td class="p-2.5 font-bold text-slate-900">${z}</td>
                    <td class="p-2.5 text-center font-mono text-slate-600">${zoneRegions.length}</td>
                    <td class="p-2.5 text-center font-mono font-bold text-slate-900">${totalInZone}</td>
                    <td class="p-2.5 text-center font-black text-emerald-600">${zoneCompleted}</td>
                    <td class="p-2.5 text-center font-bold text-slate-500">${remainingInZone}</td>
                    <td class="p-2.5 w-40">
                        <div class="flex items-center gap-2">
                            <div class="flex-1 bg-slate-200 h-2 rounded-full overflow-hidden">
                                <div class="bg-orange-500 h-full rounded-full" style="width: ${pct}%"></div>
                            </div>
                            <span class="text-[10px] font-black text-slate-700 w-8 text-right">${pct}%</span>
                        </div>
                    </td>
                    <td class="p-2.5 text-right">
                        <span class="px-2 py-0.5 rounded-full text-[10px] font-black ${
                            pct === 100 ? 'bg-emerald-100 text-emerald-800 border border-emerald-300' :
                            pct > 0 ? 'bg-amber-100 text-amber-800 border border-amber-300' :
                            'bg-slate-100 text-slate-600'
                        }">
                            ${pct === 100 ? 'Finished' : (pct > 0 ? 'In Progress' : 'Pending')}
                        </span>
                    </td>
                `;
                tbody.appendChild(tr);
            });

            document.getElementById('zone-summary-badge').textContent = `${finishedZones} / ${ZONES.length} Zones Finished`;
        }

        function setAdminRegionFilter(filterKey) {
            currentAdminRegionFilter = filterKey;
            ['all', 'complete', 'progress', 'pending'].forEach(k => {
                const btn = document.getElementById(`rf-tab-${k}`);
                if (btn) {
                    if (k === filterKey) {
                        btn.className = 'px-2.5 py-1 rounded-lg bg-white text-slate-900 shadow-sm';
                    } else {
                        btn.className = 'px-2.5 py-1 rounded-lg text-slate-600 hover:text-slate-900';
                    }
                }
            });
            renderAdminRegionsTable(document.getElementById('admin-region-search').value);
        }

        function renderAdminRegionsTable(query = '') {
            const tbody = document.getElementById('admin-regions-table-body');
            tbody.innerHTML = '';

            const q = query.toLowerCase();
            const regions = Object.values(REGION_MAP).filter(r => {
                const matchText = !q || (
                    r.region_name.toLowerCase().includes(q) ||
                    r.regional_head.toLowerCase().includes(q) ||
                    r.zone.toLowerCase().includes(q) ||
                    r.sap_region_code.includes(q)
                );
                if (!matchText) return false;

                let completed = 0;
                r.territories.forEach(t => {
                    if (getTerritoryStatus(store[String(t.sap_territory_code)]) === 'Complete') completed++;
                });

                if (currentAdminRegionFilter === 'complete') return completed === r.territories.length;
                if (currentAdminRegionFilter === 'progress') return completed > 0 && completed < r.territories.length;
                if (currentAdminRegionFilter === 'pending') return completed === 0;
                return true;
            });

            regions.forEach(r => {
                let completed = 0;
                r.territories.forEach(t => {
                    if (getTerritoryStatus(store[String(t.sap_territory_code)]) === 'Complete') completed++;
                });

                const isLocked = Boolean(regionLocks[r.sap_region_code]);
                const tr = document.createElement('tr');
                tr.className = 'hover:bg-slate-50';
                tr.innerHTML = `
                    <td class="p-2.5 font-mono text-slate-500">${r.sap_region_code}</td>
                    <td class="p-2.5 font-bold text-slate-900">${r.region_name}</td>
                    <td class="p-2.5 text-slate-600">${r.zone}</td>
                    <td class="p-2.5 text-slate-700">${r.regional_head}</td>
                    <td class="p-2.5">
                        <span class="px-2 py-0.5 rounded-full text-[10px] font-bold ${completed === r.territories.length ? 'bg-emerald-100 text-emerald-800' : (completed > 0 ? 'bg-amber-100 text-amber-800' : 'bg-slate-100 text-slate-600')}">
                            ${completed}/${r.territories.length} Done
                        </span>
                    </td>
                    <td class="p-2.5">
                        <button onclick="toggleSingleRegionLock('${r.sap_region_code}')" class="px-2.5 py-1 rounded-lg text-[10px] font-black ${isLocked ? 'bg-rose-100 text-rose-700 hover:bg-rose-200' : 'bg-emerald-100 text-emerald-700 hover:bg-emerald-200'} transition">
                            <i class="fa-solid ${isLocked ? 'fa-lock' : 'fa-lock-open'}"></i> ${isLocked ? 'Locked' : 'Unlocked'}
                        </button>
                    </td>
                    <td class="p-2.5 text-right space-x-1">
                        <button onclick="deleteSingleRegionData('${r.sap_region_code}')" class="px-2.5 py-1 bg-rose-50 hover:bg-rose-100 text-rose-700 border border-rose-200 rounded-lg text-[10px] font-bold transition">
                            <i class="fa-solid fa-trash-can"></i> Clear
                        </button>
                    </td>
                `;
                tbody.appendChild(tr);
            });
        }

        function filterAdminRegions(val) {
            renderAdminRegionsTable(val);
        }

        function toggleGlobalSubmissionsAccess() {
            isGlobalAccessOpen = !isGlobalAccessOpen;
            localStorage.setItem(STORAGE_KEYS.GLOBAL_ACCESS, JSON.stringify(isGlobalAccessOpen));
            checkGlobalLockBanner();
            showAdminDashboard();
            if (currentRegionCode) selectTerritoryTab(activeTerritoryIndex, false);
        }

        function toggleSingleRegionLock(regCode) {
            regionLocks[regCode] = !regionLocks[regCode];
            localStorage.setItem(STORAGE_KEYS.REGION_LOCKS, JSON.stringify(regionLocks));
            renderAdminRegionsTable(document.getElementById('admin-region-search').value);
            if (currentRegionCode === regCode) {
                selectTerritoryTab(activeTerritoryIndex, false);
            }
        }

        async function deleteSingleRegionData(regCode) {
            const r = REGION_MAP[regCode];
            if (!confirm(`Are you sure you want to delete all entries for ${r.region_name} (${regCode})?`)) return;

            dataVersionEpoch++;
            if (pendingSyncTerrCode && r.territories.some(t => String(t.sap_territory_code) === pendingSyncTerrCode)) {
                if (autoSyncTimeout) { clearTimeout(autoSyncTimeout); autoSyncTimeout = null; }
                pendingSyncTerrCode = null;
            }
            r.territories.forEach(t => {
                const tc = String(t.sap_territory_code);
                delete store[tc];
                editedInCurrentSession.delete(tc);
            });

            localStorage.setItem(STORAGE_KEYS.STORE, JSON.stringify(store));
            renderAdminKpisAndSummaries();
            renderAdminZoneProgress();
            renderAdminProductionMatrix();
            renderAdminRegionsTable(document.getElementById('admin-region-search')?.value || '');
            
            if (currentRegionCode === regCode) {
                renderTerritoryTabs();
                selectTerritoryTab(activeTerritoryIndex, false);
            }

            const url = (cloudApiUrl && cloudApiUrl.startsWith('http')) ? cloudApiUrl : DEFAULT_CLOUD_URL;
            if (url) {
                const delRes = await postToCloudApi(url, { action: "delete_region", sap_region_code: regCode });
                if (delRes.error) {
                    alert(`⚠️ Cleared locally, but Google Sheet reported: ${delRes.error}`);
                    return;
                }
            } else {
                alert(`⚠️ Cleared locally ONLY — Google Sheet was not updated because Cloud API URL is not configured.`);
                return;
            }

            alert(`🗑️ All data for ${r.region_name} has been cleared.`);
        }

        async function deleteAllCampaignData() {
            const pass = prompt("⚠️ MASTER RESET WARNING: This will delete ALL territory entries across all regions!\\n\\nType 'DELETE ALL' to confirm:");
            if (pass !== 'DELETE ALL') {
                alert("Master reset cancelled.");
                return;
            }

            isMasterResetting = true;
            dataVersionEpoch++;
            if (autoSyncTimeout) {
                clearTimeout(autoSyncTimeout);
                autoSyncTimeout = null;
            }
            pendingSyncTerrCode = null;
            editedInCurrentSession.clear();

            showToast("⏳ Resetting all campaign data...");

            store = {};
            localStorage.removeItem(STORAGE_KEYS.STORE);
            localStorage.removeItem(STORAGE_KEYS.SESSION);

            renderAdminKpisAndSummaries();
            renderAdminZoneProgress();
            renderAdminProductionMatrix();
            renderAdminRegionsTable();
            if (currentRegionCode) {
                renderTerritoryTabs();
                selectTerritoryTab(activeTerritoryIndex, false);
            }

            let cloudMsg = "";
            try {
                const url = (cloudApiUrl && cloudApiUrl.startsWith('http')) ? cloudApiUrl : DEFAULT_CLOUD_URL;
                if (url) {
                    const postRes = await postToCloudApi(url, { action: "reset_all" });
                    let sheetPopulated = null;
                    try {
                        const sep = url.includes('?') ? '&' : '?';
                        const verifyJson = await fetch(`${url}${sep}action=get_all&_t=${Date.now()}`).then(r => r.json()).catch(() => fetchCloudDataJsonp(url));
                        if (verifyJson && verifyJson.status === 'success') {
                            sheetPopulated = typeof verifyJson.populated_territories === 'number'
                                ? verifyJson.populated_territories
                                : Object.values(verifyJson.store || {}).filter(v => !isTerritoryDataEmpty(v)).length;
                        }
                    } catch (_) {}

                    if (postRes.error) {
                        cloudMsg = `\\n\\n⚠️ Google Sheet Error: ${postRes.error}`;
                    } else if (sheetPopulated !== null && sheetPopulated > 0) {
                        cloudMsg = `\\n\\n⚠️ Warning: Local data was cleared, but Google Sheet still shows ${sheetPopulated} entries. Please update & re-deploy Google_Apps_Script_Backend.js (Manage deployments → New version, 'Anyone' access).`;
                    } else if (sheetPopulated === 0) {
                        cloudMsg = `\\n\\n✅ Verified: Google Sheet was also cleared successfully!`;
                    } else {
                        cloudMsg = `\\n\\n✅ Reset signal sent to Google Sheet.`;
                    }
                } else {
                    cloudMsg = `\\n\\n⚠️ Note: Local portal data was cleared ONLY. Google Sheet was NOT cleared because Cloud API URL is not configured on this portal yet (open Admin → Google Drive / Cloud API to connect it).`;
                }
            } finally {
                isMasterResetting = false;
            }

            showToast(cloudMsg.includes('⚠️') ? "⚠️ Local reset done — check Google Sheet notice" : "✅ All campaign data reset!");
            alert(`🗑️ All local campaign data has been reset.${cloudMsg}`);
        }

        function computeSizeCounts(targetStore) {
            const counts = {};
            PANJABI_CODES.forEach(code => {
                counts[code] = { "38": 0, "40": 0, "42": 0, "44": 0, "46": 0, "48": 0, total: 0 };
            });

            Object.values(targetStore).forEach(d => {
                if (!d || typeof d !== 'object') return;
                ['d1', 'd2'].forEach(di => {
                    const pj = d[`c2_${di}_panjabi`];
                    const sz = d[`c2_${di}_size`] ? String(d[`c2_${di}_size`]).trim() : '';
                    if (pj && sz) {
                        const code = extractPanjabiCode(pj);
                        if (counts[code] && counts[code][sz] !== undefined) {
                            counts[code][sz]++;
                            counts[code].total++;
                        }
                    }
                });
            });
            return counts;
        }

        function renderAdminProductionMatrix() {
            const counts = computeSizeCounts(store);

            const tbody = document.getElementById('admin-matrix-body');
            tbody.innerHTML = '';

            let grandTotal = 0;
            const sizeTotals = { "38": 0, "40": 0, "42": 0, "44": 0, "46": 0, "48": 0 };

            PANJABI_CODES.forEach(code => {
                const item = PANJABI_DETAILS[code];
                const c = counts[code];
                grandTotal += c.total;
                PANJABI_SIZES.forEach(s => sizeTotals[s] += c[s]);

                const tr = document.createElement('tr');
                tr.className = 'hover:bg-slate-50';
                tr.innerHTML = `
                    <td class="p-2.5 text-left font-bold text-slate-900">${item.name}</td>
                    <td class="p-2.5">${c["38"]}</td>
                    <td class="p-2.5">${c["40"]}</td>
                    <td class="p-2.5">${c["42"]}</td>
                    <td class="p-2.5">${c["44"]}</td>
                    <td class="p-2.5">${c["46"]}</td>
                    <td class="p-2.5">${c["48"]}</td>
                    <td class="p-2.5 font-black text-orange-600 bg-orange-50">${c.total}</td>
                `;
                tbody.appendChild(tr);
            });

            const trTotal = document.createElement('tr');
            trTotal.className = 'bg-slate-100 font-black text-slate-900 border-t-2 border-slate-300';
            trTotal.innerHTML = `
                <td class="p-2.5 text-left uppercase text-slate-700">Total Count</td>
                <td class="p-2.5">${sizeTotals["38"]}</td>
                <td class="p-2.5">${sizeTotals["40"]}</td>
                <td class="p-2.5">${sizeTotals["42"]}</td>
                <td class="p-2.5">${sizeTotals["44"]}</td>
                <td class="p-2.5">${sizeTotals["46"]}</td>
                <td class="p-2.5">${sizeTotals["48"]}</td>
                <td class="p-2.5 text-emerald-600 bg-emerald-100 text-sm">${grandTotal}</td>
            `;
            tbody.appendChild(trTotal);
        }

        // =========================================================================
        // EXCEL EXPORTS (LIVE FETCH FROM CLOUD BEFORE DOWNLOAD)
        // =========================================================================
        function exportCurrentRegionExcel() {
            if (!currentRegionCode || !REGION_MAP[currentRegionCode]) return;
            const r = REGION_MAP[currentRegionCode];
            const terrList = ALL_TERRITORIES.filter(t => String(t['SAP Region Code']) === String(currentRegionCode));
            const safeName = r.region_name.replace(/[^a-zA-Z0-9]/g, '_');
            generateAndDownloadExcel(terrList, `Exium_Panjabi_${safeName}_Region_Export.xlsx`);
        }

        async function exportMasterExcelFromAdmin() {
            showToast("⏳ Fetching live data from Google Sheet...");
            const res = await pullCloudData(false);
            if (res && res.success) {
                showToast(`📊 Generating Master Excel (${res.count} active territories found)...`);
            } else {
                showToast("📊 Generating Excel with available data...");
            }
            generateAndDownloadExcel(ALL_TERRITORIES, "Exium_MUPS_Eid_Panjabi_2027_Master_Export.xlsx");
        }

        function generateAndDownloadExcel(territoryList, filename) {
            const currentStore = Object.assign({}, JSON.parse(localStorage.getItem(STORAGE_KEYS.STORE) || '{}'), store);
            const filteredStore = {};
            const c2Rows = [];

            territoryList.forEach(t => {
                const terrCode = String(t['SAP Territory Code']).trim();
                const d = currentStore[terrCode] || {};
                filteredStore[terrCode] = d;
                const c2Status = getTerritoryStatus(d);

                c2Rows.push({
                    "Zone": t.Zone,
                    "SAP Region Code": t['SAP Region Code'],
                    "Region": t.Region,
                    "Regional Head": t['Regional Head'],
                    "SAP Territory Code": t['SAP Territory Code'],
                    "Territory": t.Territory,
                    "Doctor 1 Name": d.c2_d1_name || '',
                    "Doctor 1 RPL ID": d.c2_d1_rpl || '',
                    "Panjabi 1": d.c2_d1_panjabi || '',
                    "Size 1": d.c2_d1_size ? String(d.c2_d1_size) : '',
                    "Doctor 2 Name": d.c2_d2_name || '',
                    "Doctor 2 RPL ID": d.c2_d2_rpl || '',
                    "Panjabi 2": d.c2_d2_panjabi || '',
                    "Size 2": d.c2_d2_size ? String(d.c2_d2_size) : '',
                    "Status": c2Status
                });
            });

            const counts = computeSizeCounts(filteredStore);
            const summaryRows = [];
            const sizeTotals = { "38": 0, "40": 0, "42": 0, "44": 0, "46": 0, "48": 0, total: 0 };

            PANJABI_CODES.forEach(code => {
                const item = PANJABI_DETAILS[code];
                const c = counts[code];
                PANJABI_SIZES.forEach(s => sizeTotals[s] += c[s]);
                sizeTotals.total += c.total;
                summaryRows.push({
                    "Panjabi Design & Code": item.name,
                    "38": c["38"],
                    "40": c["40"],
                    "42": c["42"],
                    "44": c["44"],
                    "46": c["46"],
                    "48": c["48"],
                    "TOTAL ORDER": c.total
                });
            });
            summaryRows.push({
                "Panjabi Design & Code": "GRAND TOTAL PIECES",
                "38": sizeTotals["38"],
                "40": sizeTotals["40"],
                "42": sizeTotals["42"],
                "44": sizeTotals["44"],
                "46": sizeTotals["46"],
                "48": sizeTotals["48"],
                "TOTAL ORDER": sizeTotals.total
            });

            const wb = XLSX.utils.book_new();
            const ws2 = XLSX.utils.json_to_sheet(c2Rows);
            const wsSum = XLSX.utils.json_to_sheet(summaryRows);

            XLSX.utils.book_append_sheet(wb, ws2, "Core Doctor Maximization");
            XLSX.utils.book_append_sheet(wb, wsSum, "Procurement_Summary");

            XLSX.writeFile(wb, filename);
            showToast(`📥 Excel file downloaded with all live data!`);
        }
    </script>
</body>
</html>
"""

    final_html = html_template.replace("###B64_LOGO###", b64_logo)
    final_html = final_html.replace("###DOCTOR_CARDS_HTML###", doctor_cards_html)
    final_html = final_html.replace("###CATALOG_CARDS_HTML###", catalog_cards_html)
    final_html = final_html.replace("###ZONE_OPTIONS###", zone_options)
    final_html = final_html.replace("###DEFAULT_CLOUD_URL###", DEFAULT_CLOUD_URL)
    final_html = final_html.replace("###TOTAL_ZONES###", str(total_zones))
    final_html = final_html.replace("###TOTAL_REGIONS###", str(total_regions))
    final_html = final_html.replace("###TOTAL_TERRITORIES_FMT###", f"{total_territories:,}")
    final_html = final_html.replace("###REGION_MAP###", json.dumps(region_map, ensure_ascii=False))
    final_html = final_html.replace("###ALL_TERRITORIES###", json.dumps(territories, ensure_ascii=False))
    final_html = final_html.replace("###ZONES###", json.dumps(zones, ensure_ascii=False))
    final_html = final_html.replace("###PANJABI_DETAILS###", panjabi_details_js)
    for tok, b64_val in b64_images.items():
        final_html = final_html.replace(tok, b64_val)

    portal_path = os.path.join(BASE_DIR, "Panjabi_Campaign_Portal.html")
    index_path = os.path.join(BASE_DIR, "index.html")

    with open(portal_path, "w", encoding="utf-8") as f:
        f.write(final_html)
    with open(index_path, "w", encoding="utf-8") as f:
        f.write(final_html)

    print(f"Generated {portal_path} ({os.path.getsize(portal_path) / 1024:.1f} KB)")
    print(f"Generated {index_path} ({os.path.getsize(index_path) / 1024:.1f} KB)")


if __name__ == "__main__":
    build_webapp()
