import re
import zlib

pdf_path = "G_gemini_stage1a_phaseA_package/source/Michalski_Dragan_2026_arXiv_2512.24424v2.pdf"

with open(pdf_path, "rb") as f:
    content = f.read()

stream_regex = re.compile(b"stream\r?\n(.*?)\r?\nendstream", re.DOTALL)
streams = stream_regex.findall(content)

all_text = []

for i, stream in enumerate(streams):
    try:
        decompressed = zlib.decompress(stream)
        text = decompressed.decode("utf-8", errors="ignore")
        all_text.append(f"=== STREAM {i} ===")
        all_text.append(text)
    except Exception as e:
        pass

with open("pdf_text.txt", "w", encoding="utf-8") as out:
    out.write("\n".join(all_text))

print("Extracted all text to pdf_text.txt")
