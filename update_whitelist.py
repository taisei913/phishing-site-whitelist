import csv
import io
import json
import os
import urllib.request
import zipfile

TRANCO_URL = "https://tranco-list.eu" + "/top-1m.csv.zip"
LIMIT = 10000
CUSTOM_FILE = "custom_whitelist.json"
OUTPUT_FILE = "whitelist.json"

def main():
    custom_domains = []
    if os.path.exists(CUSTOM_FILE):
        with open(CUSTOM_FILE, "r", encoding="utf-8") as f:
            custom_domains = json.load(f)

    print("リストをダウンロード中...")
    req = urllib.request.urlopen(TRANCO_URL)
    tranco_domains = []
    with zipfile.ZipFile(io.BytesIO(req.read())) as z:
        csv_filename = z.namelist()[0]
        with z.open(csv_filename) as f:
            reader = csv.reader(io.TextIOWrapper(f, encoding="utf-8"))
            for row in reader:
                if len(tranco_domains) >= LIMIT:
                    break
                tranco_domains.append(row[1])

    merged_domains = list(dict.fromkeys(custom_domains + tranco_domains))

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(merged_domains, f, separators=(",", ":"))
    
    print(f"合計 {len(merged_domains)} 件のドメインを {OUTPUT_FILE} に保存しました。")

if __name__ == "__main__":
    main()
