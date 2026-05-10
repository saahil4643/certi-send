import pandas as pd
from PIL import Image, ImageDraw, ImageFont
import yagmail
import os
import time

# ==========================
# CONFIGURATION
# ==========================
DATA_FILE = "poster.csv"  
# can be .csv / .xlsx / .xls

CERTIFICATE_TEMPLATE = "POSTER.jpeg"

SENDER_EMAIL = "itsa2k24@gmail.com"
APP_PASSWORD = "jkfa vumf orkt fpku"

DELAY_SECONDS = 8

# ==========================
# AUTO FILE READER
# ==========================
def load_data(file):
    if file.endswith(".csv"):
        return pd.read_csv(file)

    elif file.endswith(".xlsx"):
        return pd.read_excel(file, engine="openpyxl")

    elif file.endswith(".xls"):
        return pd.read_excel(file, engine="xlrd")

    else:
        raise Exception("Unsupported file format")

data = load_data(DATA_FILE)

# ==========================
# EMAIL LOGIN
# ==========================
yag = yagmail.SMTP(SENDER_EMAIL, APP_PASSWORD)

os.makedirs("certificates", exist_ok=True)

# ==========================
# FONT + POSITION
# ==========================
font = ImageFont.truetype("arial.ttf", 80)

NAME_X = 800
NAME_Y = 700

# ==========================
# PROCESS PARTICIPANTS
# ==========================
for _, row in data.iterrows():

    serial_no = str(row["Sr.No"]).strip()
    name = str(row["Names"]).strip()
    email = str(row["Email"]).strip()

    if email == "" or email == "nan":
        print(f"⚠ Skipped {name} (No Email)")
        continue

    img = Image.open(CERTIFICATE_TEMPLATE)
    draw = ImageDraw.Draw(img)

    draw.text(
        (NAME_X, NAME_Y),
        name,
        fill="#0b2a5b",
        font=font,
        anchor="mm"
    )

    output_file = f"certificates/{serial_no}_{name}.pdf"
    img.save(output_file, "PDF")

    # ======================
    # SEND MAIL
    # ======================
    yag.send(
        to=email,
        subject="Pandora Hackathon Participation Certificate",
        contents=f"""
Dear {name},

Please find attached your participation certificate
for Creovision 2026.

Regards,
Creovision 2026 Organizing Committee
""",
        attachments=[output_file]
    )

    print(f"✅ Sent → {name}")

    time.sleep(DELAY_SECONDS)

print("\n🎉 ALL CERTIFICATES SENT SUCCESSFULLY")