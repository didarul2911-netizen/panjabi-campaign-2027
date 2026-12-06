"""Generate Master Excel Workbook and territories.json for Eid Panjabi Campaign 2027."""
import json
import os
import pandas as pd
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

PANJABI_OPTIONS = [
    "01/27 - Maroon",
    "02/27 - Dark Brown",
    "04/27 - Dark Ash",
    "05/27 - White",
    "08/27 - Light Ash",
]

PANJABI_SIZES = ["38", "40", "42", "44", "46", "48"]


def load_normalized_territories(ff_path: str) -> pd.DataFrame:
    """Load Updated FF List.xlsx and normalize columns to campaign schema."""
    df_raw = pd.read_excel(ff_path, sheet_name="FF, 202611")
    df = pd.DataFrame({
        "Zone": df_raw["ZoneName"].astype(str).str.strip(),
        "SAP Region Code": df_raw["SAPRegionCode"].astype(int),
        "Region": df_raw["RegionName"].astype(str).str.strip(),
        "Regional Head": df_raw["RMName"].astype(str).str.strip(),
        "SAP Territory Code": df_raw["SAPAreaCode"].astype(int),
        "Territory": df_raw["AreaName"].astype(str).str.strip(),
    })
    return df


def create_master_workbook():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    ff_path = os.path.join(base_dir, "Updated FF List.xlsx")
    output_path = os.path.join(base_dir, "Panjabi_Campaign_2027_Master_Format.xlsx")
    json_path = os.path.join(base_dir, "territories.json")

    print(f"Reading FF List from: {ff_path}")
    df_ff = load_normalized_territories(ff_path)
    total_territories = len(df_ff)
    max_row = total_territories + 2
    print(f"Loaded {total_territories} territories across {df_ff['Region'].nunique()} regions and {df_ff['Zone'].nunique()} zones.")

    with open(json_path, "w", encoding="utf-8") as jf:
        json.dump(df_ff.to_dict(orient="records"), jf, indent=2, ensure_ascii=False)
    print(f"Exported {total_territories} records to {json_path}")

    wb = openpyxl.Workbook()

    font_main_title = Font(name="Segoe UI", size=11, bold=True, color="FFFFFF")
    font_sub_header = Font(name="Segoe UI", size=10, bold=True, color="FFFFFF")
    font_data = Font(name="Segoe UI", size=10)
    font_bold_data = Font(name="Segoe UI", size=10, bold=True)

    fill_territory_group = PatternFill(start_color="1F4E79", end_color="1F4E79", fill_type="solid")
    fill_territory_sub = PatternFill(start_color="2F5597", end_color="2F5597", fill_type="solid")

    fill_c2_group = PatternFill(start_color="4A154B", end_color="4A154B", fill_type="solid")
    fill_c2_sub = PatternFill(start_color="6B2D5C", end_color="6B2D5C", fill_type="solid")
    fill_c2_sub_alt = PatternFill(start_color="8338EC", end_color="8338EC", fill_type="solid")
    fill_c2_rpl = PatternFill(start_color="3B0944", end_color="3B0944", fill_type="solid")

    fill_status_sub = PatternFill(start_color="2B2D42", end_color="2B2D42", fill_type="solid")

    align_center = Alignment(horizontal="center", vertical="center", wrap_text=True)
    align_left = Alignment(horizontal="left", vertical="center")

    thin_border = Border(
        left=Side(style="thin", color="D3D3D3"),
        right=Side(style="thin", color="D3D3D3"),
        top=Side(style="thin", color="D3D3D3"),
        bottom=Side(style="thin", color="D3D3D3"),
    )
    header_border = Border(
        left=Side(style="thin", color="FFFFFF"),
        right=Side(style="thin", color="FFFFFF"),
        top=Side(style="thin", color="FFFFFF"),
        bottom=Side(style="thin", color="FFFFFF"),
    )

    # 1. Hidden Dropdown_Lists sheet
    ws_dropdown = wb.create_sheet(title="Dropdown_Lists")
    ws_dropdown.sheet_state = "hidden"

    ws_dropdown.cell(row=1, column=1, value="Panjabi_Codes").font = Font(bold=True)
    for idx, val in enumerate(PANJABI_OPTIONS, start=2):
        ws_dropdown.cell(row=idx, column=1, value=val)

    ws_dropdown.cell(row=1, column=2, value="Sizes").font = Font(bold=True)
    for idx, val in enumerate(PANJABI_SIZES, start=2):
        c = ws_dropdown.cell(row=idx, column=2, value=str(val))
        c.number_format = "@"

    # 2. SHEET 1: Core Doctor Maximization (2 Doctors / Territory)
    ws_c2 = wb.create_sheet(title="Core Doctor Maximization", index=0)
    ws_c2.views.sheetView[0].showGridLines = True

    ws_c2.merge_cells("A1:F1")
    ws_c2["A1"] = "TERRITORY INFORMATION (EXIUM FIELD FORCE LIST)"
    for c in range(1, 7):
        cell = ws_c2.cell(row=1, column=c)
        cell.fill = fill_territory_group
        cell.font = font_main_title
        cell.alignment = align_center
        cell.border = header_border

    ws_c2.merge_cells("G1:N1")
    ws_c2["G1"] = "CORE DOCTOR MAXIMIZATION (1 PANJABI / DOCTOR - 2 DOCTORS / TERRITORY)"
    for c in range(7, 15):
        cell = ws_c2.cell(row=1, column=c)
        cell.fill = fill_c2_group
        cell.font = font_main_title
        cell.alignment = align_center
        cell.border = header_border

    ws_c2["O1"] = "STATUS"
    ws_c2["O1"].fill = fill_status_sub
    ws_c2["O1"].font = font_main_title
    ws_c2["O1"].alignment = align_center
    ws_c2["O1"].border = header_border

    c2_headers = [
        ("Zone", fill_territory_sub),
        ("SAP Region Code", fill_territory_sub),
        ("Region", fill_territory_sub),
        ("Regional Head", fill_territory_sub),
        ("SAP Territory Code", fill_territory_sub),
        ("Territory", fill_territory_sub),
        ("Doctor 1 Name", fill_c2_sub),
        ("Doctor 1 RPL ID", fill_c2_rpl),
        ("Panjabi 1", fill_c2_sub),
        ("Size 1", fill_c2_sub),
        ("Doctor 2 Name", fill_c2_sub_alt),
        ("Doctor 2 RPL ID", fill_c2_rpl),
        ("Panjabi 2", fill_c2_sub_alt),
        ("Size 2", fill_c2_sub_alt),
        ("Territory Status", fill_status_sub),
    ]

    ws_c2.row_dimensions[1].height = 28
    ws_c2.row_dimensions[2].height = 30

    for c_idx, (h_text, fill_c) in enumerate(c2_headers, start=1):
        cell = ws_c2.cell(row=2, column=c_idx, value=h_text)
        cell.fill = fill_c
        cell.font = font_sub_header
        cell.alignment = align_center
        cell.border = header_border

    for row_idx, r in df_ff.iterrows():
        e_row = row_idx + 3
        ws_c2.cell(row=e_row, column=1, value=r["Zone"])
        ws_c2.cell(row=e_row, column=2, value=int(r["SAP Region Code"]))
        ws_c2.cell(row=e_row, column=3, value=r["Region"])
        ws_c2.cell(row=e_row, column=4, value=r["Regional Head"])
        ws_c2.cell(row=e_row, column=5, value=int(r["SAP Territory Code"]))
        ws_c2.cell(row=e_row, column=6, value=r["Territory"])

        for c_idx in range(1, 7):
            c = ws_c2.cell(row=e_row, column=c_idx)
            c.font = font_data
            c.border = thin_border
            c.alignment = align_center if c_idx in [2, 5] else align_left

        for c_idx in range(7, 15):
            c = ws_c2.cell(row=e_row, column=c_idx)
            c.font = font_data
            c.border = thin_border
            c.alignment = align_center if c_idx in [8, 9, 10, 12, 13, 14] else align_left
            if c_idx in [8, 10, 12, 14]:
                c.number_format = "@"

        status_f = (
            f'=IF(AND(G{e_row}<>"",LEN(H{e_row})=6,I{e_row}<>"",J{e_row}<>"",'
            f'K{e_row}<>"",LEN(L{e_row})=6,M{e_row}<>"",N{e_row}<>""), "Complete", '
            f'IF(OR(G{e_row}<>"",H{e_row}<>"",I{e_row}<>"",J{e_row}<>"",'
            f'K{e_row}<>"",L{e_row}<>"",M{e_row}<>"",N{e_row}<>""), "In Progress", "Not Started"))'
        )
        sc = ws_c2.cell(row=e_row, column=15, value=status_f)
        sc.font = font_bold_data
        sc.alignment = align_center
        sc.border = thin_border

    dv_panjabi = DataValidation(type="list", formula1="=Dropdown_Lists!$A$2:$A$6", allow_blank=True)
    dv_panjabi.error = "Please select a valid Panjabi from the list."
    dv_size = DataValidation(type="list", formula1="=Dropdown_Lists!$B$2:$B$7", allow_blank=True)
    dv_size.error = "Please select a valid Size (38 to 48)."

    ws_c2.add_data_validation(dv_panjabi)
    ws_c2.add_data_validation(dv_size)
    for col_l in ["I", "M"]:
        dv_panjabi.add(f"{col_l}3:{col_l}{max_row}")
    for col_l in ["J", "N"]:
        dv_size.add(f"{col_l}3:{col_l}{max_row}")

    ws_c2.freeze_panes = "G3"
    c2_widths = {
        "A": 20, "B": 16, "C": 20, "D": 24, "E": 18, "F": 22,
        "G": 26, "H": 16, "I": 24, "J": 10,
        "K": 26, "L": 16, "M": 24, "N": 10,
        "O": 16,
    }
    for col_l, w in c2_widths.items():
        ws_c2.column_dimensions[col_l].width = w

    # 3. SHEET 2: Procurement_Summary
    ws_summary = wb.create_sheet(title="Procurement_Summary", index=1)
    ws_summary.views.sheetView[0].showGridLines = True

    ws_summary.merge_cells("A1:H1")
    ws_summary["A1"] = "EXIUM 1Q'27 EID PANJABI CAMPAIGN - TOTAL PROCUREMENT REQUIREMENT"
    ws_summary["A1"].font = Font(name="Segoe UI", size=14, bold=True, color="FFFFFF")
    ws_summary["A1"].fill = PatternFill(start_color="1F4E79", end_color="1F4E79", fill_type="solid")
    ws_summary["A1"].alignment = align_center
    ws_summary.row_dimensions[1].height = 35

    ws_summary.merge_cells("A2:H2")
    ws_summary["A2"] = "Live automated aggregation across Core Doctor Maximization (2 Doctors / Territory)"
    ws_summary["A2"].font = Font(name="Segoe UI", size=10, italic=True, color="555555")
    ws_summary["A2"].alignment = align_left
    ws_summary.row_dimensions[2].height = 20

    matrix_headers = ["Panjabi Design & Code", "38", "40", "42", "44", "46", "48", "TOTAL ORDER"]
    ws_summary.row_dimensions[4].height = 26
    for col_idx, h in enumerate(matrix_headers, start=1):
        cell = ws_summary.cell(row=4, column=col_idx, value=str(h))
        cell.fill = PatternFill(start_color="2F5597", end_color="2F5597", fill_type="solid")
        cell.font = Font(name="Segoe UI", size=11, bold=True, color="FFFFFF")
        cell.alignment = align_center
        cell.border = header_border
        if 2 <= col_idx <= 7:
            cell.number_format = "@"

    c2_panjabi_cols = ["I", "M"]
    c2_size_cols = ["J", "N"]

    for row_offset, p_opt in enumerate(PANJABI_OPTIONS, start=5):
        ws_summary.row_dimensions[row_offset].height = 24
        cell_name = ws_summary.cell(row=row_offset, column=1, value=p_opt)
        cell_name.font = font_bold_data
        cell_name.border = thin_border
        cell_name.alignment = align_left

        for col_offset in range(2, 8):
            col_letter = get_column_letter(col_offset)
            terms = [
                f"COUNTIFS('Core Doctor Maximization'!${sc}$3:${sc}${max_row}, $A{row_offset}, "
                f"'Core Doctor Maximization'!${szc}$3:${szc}${max_row}, {col_letter}$4)"
                for sc, szc in zip(c2_panjabi_cols, c2_size_cols)
            ]
            formula = "=" + " + ".join(terms)
            cell_val = ws_summary.cell(row=row_offset, column=col_offset, value=formula)
            cell_val.font = font_data
            cell_val.alignment = align_center
            cell_val.border = thin_border

        tot_cell = ws_summary.cell(row=row_offset, column=8, value=f"=SUM(B{row_offset}:G{row_offset})")
        tot_cell.font = font_bold_data
        tot_cell.alignment = align_center
        tot_cell.border = thin_border
        tot_cell.fill = PatternFill(start_color="F2F2F2", end_color="F2F2F2", fill_type="solid")

    ws_summary.row_dimensions[10].height = 26
    tot_label = ws_summary.cell(row=10, column=1, value="GRAND TOTAL PIECES")
    tot_label.font = Font(name="Segoe UI", size=11, bold=True, color="FFFFFF")
    tot_label.fill = PatternFill(start_color="137547", end_color="137547", fill_type="solid")
    tot_label.alignment = align_left
    tot_label.border = header_border

    for col_offset in range(2, 8):
        col_letter = get_column_letter(col_offset)
        c = ws_summary.cell(row=10, column=col_offset, value=f"=SUM({col_letter}5:{col_letter}9)")
        c.font = Font(name="Segoe UI", size=11, bold=True, color="FFFFFF")
        c.fill = PatternFill(start_color="137547", end_color="137547", fill_type="solid")
        c.alignment = align_center
        c.border = header_border

    gt_cell = ws_summary.cell(row=10, column=8, value="=SUM(H5:H9)")
    gt_cell.font = Font(name="Segoe UI", size=11, bold=True, color="FFFFFF")
    gt_cell.fill = PatternFill(start_color="137547", end_color="137547", fill_type="solid")
    gt_cell.alignment = align_center
    gt_cell.border = header_border

    ws_summary.column_dimensions["A"].width = 30
    for col_l in ["B", "C", "D", "E", "F", "G"]:
        ws_summary.column_dimensions[col_l].width = 12
    ws_summary.column_dimensions["H"].width = 16

    # 4. SHEET 3: Catalog_&_Size_Chart
    ws_catalog = wb.create_sheet(title="Catalog_&_Size_Chart", index=2)
    ws_catalog.views.sheetView[0].showGridLines = True

    ws_catalog.merge_cells("A1:E1")
    ws_catalog["A1"] = "EXIUM MUPS - EID PANJABI COLLECTION 2027 CATALOG & SIZES"
    ws_catalog["A1"].font = Font(name="Segoe UI", size=14, bold=True, color="FFFFFF")
    ws_catalog["A1"].fill = PatternFill(start_color="1F4E79", end_color="1F4E79", fill_type="solid")
    ws_catalog["A1"].alignment = align_center
    ws_catalog.row_dimensions[1].height = 35

    cat_headers = ["Code", "Color / Design", "Workmanship / Style", "Available Sizes", "Image File"]
    ws_catalog.row_dimensions[3].height = 25
    for c_idx, h in enumerate(cat_headers, start=1):
        cell = ws_catalog.cell(row=3, column=c_idx, value=h)
        cell.fill = PatternFill(start_color="2F5597", end_color="2F5597", fill_type="solid")
        cell.font = Font(name="Segoe UI", size=10, bold=True, color="FFFFFF")
        cell.alignment = align_center
        cell.border = header_border

    cat_rows = [
        ("01/27", "Maroon", "Maroon Striped Panjabi with Embroidered Collar & Placket", "38, 40, 42, 44, 46, 48", "01-27 MAROON.png"),
        ("02/27", "Dark Brown", "Dark Brown Textured Panjabi with Embroidered Collar & Placket", "38, 40, 42, 44, 46, 48", "02-27 DK BROWN.png"),
        ("04/27", "Dark Ash", "Dark Ash Solid Panjabi with Contrasting Embroidered Collar & Placket", "38, 40, 42, 44, 46, 48", "04-27 DK ASH.png"),
        ("05/27", "White", "White Self-Textured Panjabi with Embroidered Collar & Placket", "38, 40, 42, 44, 46, 48", "05-27 WHITE.png"),
        ("08/27", "Light Ash", "Light Ash Textured Panjabi with Embroidered Collar & Placket", "38, 40, 42, 44, 46, 48", "08-27 LT ASH.png"),
    ]

    for r_offset, r_data in enumerate(cat_rows, start=4):
        ws_catalog.row_dimensions[r_offset].height = 24
        for c_offset, val in enumerate(r_data, start=1):
            c = ws_catalog.cell(row=r_offset, column=c_offset, value=val)
            c.font = font_data
            c.border = thin_border
            c.alignment = align_center if c_offset in [1, 4] else align_left

    cat_widths = {"A": 12, "B": 18, "C": 58, "D": 26, "E": 24}
    for col_l, w in cat_widths.items():
        ws_catalog.column_dimensions[col_l].width = w

    if "Sheet" in wb.sheetnames:
        wb.remove(wb["Sheet"])

    wb.save(output_path)
    print(f"Master Excel file successfully generated at: {output_path}")


if __name__ == "__main__":
    create_master_workbook()
