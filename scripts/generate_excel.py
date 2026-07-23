"""
Builds products.xlsx — the price list that mirrors data/products.js.
Run: python scripts/generate_excel.py

Keep this list identical (same names, images, rates) to the PRODUCTS array
in data/products.js so the website and the price list never drift apart.
"""
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.drawing.image import Image as XLImage

ROOT = Path(__file__).resolve().parent.parent

# Keep in sync with data/products.js
PRODUCTS = [
    dict(image="black-galaxy.jpg", name="Black Galaxy",
         description="Deep black granite flecked with golden crystals. Premium, high-contrast stone for countertops and statement flooring.",
         rate=185, unit="sq.ft", origin="Andhra Pradesh, India"),
    dict(image="kashmir-white.jpg", name="Kashmir White",
         description="Elegant white base with fine black and burgundy speckles. Brightens interiors, pairs well with dark cabinetry.",
         rate=140, unit="sq.ft", origin="Andhra Pradesh, India"),
    dict(image="tan-brown.jpg", name="Tan Brown",
         description="Warm brown tones with black and burgundy grains. Durable, richly patterned; popular for countertops and flooring.",
         rate=110, unit="sq.ft", origin="Andhra Pradesh, India"),
    dict(image="steel-grey.jpg", name="Steel Grey",
         description="Cool grey granite with a fine, even speckle. Versatile neutral for modern and traditional spaces.",
         rate=95, unit="sq.ft", origin="Karnataka, India"),
    dict(image="ivory-brown.jpg", name="Ivory Brown",
         description="Soft ivory background with warm brown veining. Adds subtle texture to walls, floors and vanity tops.",
         rate=105, unit="sq.ft", origin="Andhra Pradesh, India"),
    dict(image="colonial-gold.jpg", name="Colonial Gold",
         description="Golden-beige stone with earthy brown flecks. Adds warmth to flooring, staircases and outdoor cladding.",
         rate=90, unit="sq.ft", origin="Rajasthan, India"),
]

wb = Workbook()
ws = wb.active
ws.title = "Granite Price List"

headers = ["Image File", "Name", "Description", "Rate", "Unit", "Origin", "Preview"]
ws.append(headers)

header_fill = PatternFill(start_color="14141A", end_color="14141A", fill_type="solid")
header_font = Font(color="E7CD8A", bold=True, size=11, name="Calibri")
thin = Side(style="thin", color="DDDDDD")
border = Border(left=thin, right=thin, top=thin, bottom=thin)

for col in range(1, len(headers) + 1):
    cell = ws.cell(row=1, column=col)
    cell.fill = header_fill
    cell.font = header_font
    cell.alignment = Alignment(horizontal="center", vertical="center")
    cell.border = border

ROW_HEIGHT = 70
for i, p in enumerate(PRODUCTS, start=2):
    ws.cell(row=i, column=1, value=p["image"])
    ws.cell(row=i, column=2, value=p["name"]).font = Font(bold=True)
    ws.cell(row=i, column=3, value=p["description"]).alignment = Alignment(wrap_text=True, vertical="center")
    ws.cell(row=i, column=4, value=p["rate"])
    ws.cell(row=i, column=5, value=p["unit"])
    ws.cell(row=i, column=6, value=p["origin"])
    ws.row_dimensions[i].height = ROW_HEIGHT

    for col in range(1, 8):
        ws.cell(row=i, column=col).border = border
        if col != 3:
            ws.cell(row=i, column=col).alignment = Alignment(horizontal="center", vertical="center")

    img_path = ROOT / "images" / p["image"]
    if img_path.exists():
        xl_img = XLImage(str(img_path))
        xl_img.width = 90
        xl_img.height = 68
        ws.add_image(xl_img, f"G{i}")

widths = {"A": 20, "B": 18, "C": 55, "D": 10, "E": 10, "F": 20, "G": 14}
for col, w in widths.items():
    ws.column_dimensions[col].width = w

ws.freeze_panes = "A2"

out = ROOT / "products.xlsx"
wb.save(out)
print("wrote", out)
