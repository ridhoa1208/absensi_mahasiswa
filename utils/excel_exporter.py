from openpyxl import Workbook
from datetime import datetime
import os

def export_absensi_to_excel(data):
    wb = Workbook()
    ws = wb.active
    ws.title = "Data Absensi"

    # Header
    headers = ["No", "NIM", "Tanggal", "Status", "Waktu"]
    ws.append(headers)

    # Data
    for i, row in enumerate(data, start=1):
        ws.append([
            i,
            row['nim'],
            row['tanggal'],
            row['status'],
            row['waktu']
        ])

    folder = "exports"
    os.makedirs(folder, exist_ok=True)

    filename = f"{folder}/absensi_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
    wb.save(filename)

    return filename
