# Exium MUPS — 1Q'27 Eid Panjabi Campaign
### Official Data Collection & Sizing Selection Portal

**Live Web Portal:** https://didarul2911-netizen.github.io/panjabi-campaign-2027/  
**GitHub Repository:** https://github.com/didarul2911-netizen/panjabi-campaign-2027

---

## 📋 Campaign Overview

Under the **Exium MUPS 1Q'27 Eid Panjabi Campaign**, **5 Embroidered Eid Collection 2027 Panjabis** are allocated across **1,869 Territories** in **252 Regions** and **35 Zones**.

### Total Volume:
* **2 Doctors per Territory** (Core Doctor Maximization &bull; 1 Panjabi Each) &times; **1,869 Territories** = **3,738 Panjabis**.

---

## 🎯 Campaign Structure & Allocation

| Scheme | Scope | Required Inputs | Volume |
| :--- | :--- | :--- | :---: |
| **Core Doctor Maximization** | **2 Doctors** per Territory | 2 Doctors' Names + **6-Digit RPL IDs** + **1 Panjabi & Size each** | **2 Panjabis** |

---

## 🧥 Eid Panjabi Designs (5 Available Options)

| Code | Color / Design | Workmanship / Style | Available Sizes |
| :---: | :--- | :--- | :---: |
| **01/27** | Maroon | Maroon Striped with Embroidered Collar & Placket | **38, 40, 42, 44, 46, 48** |
| **02/27** | Dark Brown | Dark Brown Textured with Embroidered Collar & Placket | **38, 40, 42, 44, 46, 48** |
| **04/27** | Dark Ash | Dark Ash Solid with Contrasting Embroidered Collar & Placket | **38, 40, 42, 44, 46, 48** |
| **05/27** | White | White Self-Textured with Embroidered Collar & Placket | **38, 40, 42, 44, 46, 48** |
| **08/27** | Light Ash | Light Ash Textured with Embroidered Collar & Placket | **38, 40, 42, 44, 46, 48** |

---

## 🔐 How to Log In & Submit Data

1. Open `index.html` (or `Panjabi_Campaign_Portal.html`, or your hosted GitHub Pages link once published).
2. **Step 1:** Select your **Zone** (`35` Zones).
3. **Step 2:** Select your **Region** (`252` Regions). The Regional Head's name appears automatically.
4. **Step 3:** Enter your **5-digit SAP Region Code** as password.
5. Fill up **Doctor 1** and **Doctor 2** (Name, 6-digit RPL ID, Panjabi Option, Size `38`–`48`) for each territory.
6. Click **Save** / **Save Territory** and **Next** to move through territories.

---

## 🛡️ Central Admin Dashboard & Google Sheets Sync

* **Admin Password:** `Exium MUPS`
* **Cloud Sync Setup:**
  1. Upload `Panjabi_Campaign_2027_Master_Format.xlsx` to Google Drive and **Save as Google Sheets**.
  2. Open **Extensions → Apps Script**, paste `Google_Apps_Script_Backend.js`, save, and deploy as a **Web app** (*Execute as: Me*, *Who has access: Anyone*).
  3. Paste the Web App URL into **Admin → Google Drive / Cloud API → Save URL** (or set `DEFAULT_CLOUD_URL` in `generate_webapp.py` and re-run `python generate_webapp.py`).

---

## 📁 Folder Contents

* `index.html` / `Panjabi_Campaign_Portal.html` — Standalone single-page responsive portal with embedded Base64 Panjabi photos.
* `Panjabi_Campaign_2027_Master_Format.xlsx` — Pre-formatted master Excel workbook (1,869 territories, dropdown validations, `Procurement_Summary`).
* `Google_Apps_Script_Backend.js` / `google_apps_script.js` — Google Apps Script for 2-way Google Sheets sync with anti-overwrite protection.
* `generate_webapp.py` & `generate_master_excel.py` — Build scripts.
* `Updated FF List.xlsx` & `territories.json` — Master field force territory mapping dataset.
* `Campaign_Email_and_Instructions.md` / `.txt` — Launch email draft for Regional Heads & Field Force.
