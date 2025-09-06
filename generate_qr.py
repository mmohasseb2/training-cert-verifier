import pandas as pd
import qrcode
import os

# IP الداخلي لجهازك (غيره على حسب جهازك)
local_ip = "192.168.1.100"

df = pd.read_csv("trainees.csv")

df['national_id'] = df['national_id'].astype(str).str.strip().str.replace('.0', '', regex=False)

os.makedirs("qrcodes", exist_ok=True)

for nid in df['national_id'].unique():
    url = f"http://{local_ip}:5000/verify?nid={nid}"
    img = qrcode.make(url)
    img.save(f"qrcodes/{nid}.png")

print("✅ تم توليد QR Code لكل متدرب مع IP الشبكة الداخلية")
