import json
from getpass import getpass
from pathlib import Path


def main():
    key = getpass("Yangi Gemini API kalitini kiriting: ").strip()
    if not key or any(char.isspace() for char in key):
        print("Kalit kiritilmadi yoki unda bo‘sh joy bor.")
        return

    model = input("Model [gemini-3.5-flash-lite]: ").strip()
    config = {
        "api_key": key,
        "model": model or "gemini-3.5-flash-lite",
    }
    path = Path(__file__).resolve().parent / ".gemini-local.json"
    path.write_text(json.dumps(config), encoding="utf-8")
    print("Lokal sozlama saqlandi. Serverni qayta ishga tushiring.")


if __name__ == "__main__":
    main()
