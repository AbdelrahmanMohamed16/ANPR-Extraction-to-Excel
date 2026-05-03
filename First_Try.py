import cv2
import easyocr
import pandas as pd
import os

# تهيئة OCR
reader = easyocr.Reader(['ar','en'])

results = []

folder = "images"

import re

def clean_plate(text):
    # الاحتفاظ فقط بالعربي والأرقام
    text = re.sub(r'[^0-9\u0600-\u06FF ]', '', text)

    # إزالة المسافات الكتير
    text = re.sub(r'\s+', ' ', text).strip()

    return text

def is_valid_plate(text):
    if len(text) < 4:
        return False
    
    # لازم يحتوي رقم
    if not re.search(r'\d', text):
        return False

    return True


for file in os.listdir(folder):
    path = os.path.join(folder, file)

    img = cv2.imread(path)

    if img is None:
        continue

    # تحسين بسيط للصورة
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # قراءة النص
    detections = reader.readtext(gray)

    plate_text = ""

    for (bbox, text, prob) in detections:
        if prob > 0.5:
            cleaned = clean_plate(text)
            if cleaned:
                plate_text += cleaned + " "
        plate_text = plate_text.strip()

    if is_valid_plate(plate_text):
        results.append({
            "image": file,
            "plate": plate_text
        })

# حفظ في Excel
df = pd.DataFrame(results)
df.to_excel("plates.xlsx", index=False)

print("Done ✅")