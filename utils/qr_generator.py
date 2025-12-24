import qrcode
import os
from datetime import date

def generate_qr(nim, mahasiswa):
    hari_ini = date.today().isoformat()
    data = f"{nim}|{hari_ini}"

    folder = "assets/qr_codes"
    os.makedirs(folder, exist_ok=True)

    filename = f"{folder}/{nim}_{mahasiswa}.png"

    qr = qrcode.make(data)
    qr.save(filename)

    return filename
