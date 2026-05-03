# ANPR-Extraction-to-Excel

First Try: - using OCR (Optical Character Recognition) - Code Detects all Characters in the photo (struggling with Arabic letters)

Second Try: - using AI API (Plate Recognizer) - Code Doesn't detect the Plate nor the Country as supposed

Best Solution: - applying AI Module and fine tuning it with the photos came from the cameras which the program gonna work on.

difficulties: - lake of permissions to take the needed photage and stream for fine tuning - lake of equipments (high-end comupter) to fine tune and run the module localy - no existence of efficient Arabic-OCR

## ⚙️ التثبيت

قم بإنشاء بيئة عمل جديدة (اختياري) ثم ثبّت المكتبات:

```bash
# إنشاء بيئة عمل (اختياري)
python -m venv venv
source venv/bin/activate   # على Linux/Mac
venv\Scripts\activate      # على Windows

# تثبيت المكتبات المطلوبة
pip install opencv-python easyocr pandas requests

# للتشغيل
python main.py
```
