
from pathlib import Path
from PIL import Image
import sys

ROOT = Path("store_listing")

IMAGE_RULES = {
    "android/icon_512.png": {
        "size": (512, 512),
        "formats": ["PNG"],
    },
    "android/feature_graphic_1024x500.png": {
        "size": (1024, 500),
        "formats": ["PNG", "JPEG"],
    },
    "ios/app_icon_1024.png": {
        "size": (1024, 1024),
        "formats": ["PNG"],
    },
}

TEXT_RULES = {
    "android/short_description.txt": 80,
    "android/full_description.txt": 4000,
    "ios/app_name.txt": 30,
    "ios/subtitle.txt": 30,
    "ios/promotional_text.txt": 170,
    "ios/description.txt": 4000,
    "ios/keywords.txt": 100,
}

errors = 0


def check_images():
    global errors

    print("\n=== IMAGE VALIDATION ===")

    for relative, rule in IMAGE_RULES.items():
        path = ROOT / relative

        if not path.is_file():
            print(f"NOT GENERATED: {relative}")
            continue

        try:
            with Image.open(path) as img:
                img.verify()

            with Image.open(path) as img:
                valid_size = img.size == rule["size"]
                valid_format = img.format in rule["formats"]

                status = "PASS" if valid_size and valid_format else "FAIL"

                print(
                    f"{status}: {relative} | "
                    f"Size: {img.size} | Format: {img.format}"
                )

                if not valid_size or not valid_format:
                    errors += 1

        except Exception as exc:
            print(f"FAIL: {relative} | {exc}")
            errors += 1


def check_text():
    global errors

    print("\n=== TEXT VALIDATION ===")

    for relative, maximum in TEXT_RULES.items():
        path = ROOT / relative

        if not path.is_file():
            print(f"NOT GENERATED: {relative}")
            continue

        content = path.read_text(encoding="utf-8").strip()
        count = len(content)

        passed = count <= maximum

        print(
            f"{'PASS' if passed else 'FAIL'}: {relative} | "
            f"{count}/{maximum} characters"
        )

        if not passed:
            errors += 1


def check_screenshots():
    print("\n=== SCREENSHOT FILES ===")

    folders = ["android", "ios"]

    for folder in folders:
        directory = ROOT / folder

        if not directory.exists():
            print(f"MISSING DIRECTORY: {directory}")
            continue

        files = list(directory.glob("*screenshot*.png"))

        print(f"{folder}: {len(files)} screenshot files")

        for file in files:
            try:
                with Image.open(file) as img:
                    img.verify()

                with Image.open(file) as img:
                    print(
                        f"PASS: {file.name} | "
                        f"{img.size[0]}x{img.size[1]}"
                    )
            except Exception as exc:
                print(f"FAIL: {file.name} | {exc}")


def main():
    if not ROOT.exists():
        print("ERROR: store_listing directory not found.")
        sys.exit(1)

    check_images()
    check_text()
    check_screenshots()

    print("\n=== FINAL RESULT ===")
    print(f"Validation errors: {errors}")

    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
