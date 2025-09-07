import os
import base64
import PyPDF2

# FILE_PATH = "--PA--.txt"
FILE_PATH = "wordpress-pdf-invoice-plugin-sample.pdf"
# try:
#     with open(FILE_PATH, "rb") as f:
#         # STEP 2: Read the entire content as bytes
#         file_bytes = f.read()
# except Exception as e:
#     file_bytes = []
#     print(f"Failed to read file: {e}")

# file_data_b64 = base64.b64encode(file_bytes).decode('utf-8')
# # file_data = base64.b64decode(file_data_b64)
# original_bytes = base64.b64decode(file_data_b64)

# print(original_bytes)


try:
    with open(FILE_PATH, "rb") as f:
        reader = PyPDF2.PdfReader(f)
        text = ""
        for page in reader.pages:
            text += page.extract_text() or ""
    print(text)
except Exception as e:
    print(f"Failed to read file: {e}")