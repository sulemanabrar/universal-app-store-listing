"""Validate store_listing/. Run from the application's project root."""
from pathlib import Path
import re
import sys

try:
    from PIL import Image
except ImportError:
    sys.exit("ERROR: Pillow is required (pip install Pillow).")

ROOT = Path("store_listing")

IPHONE = {(1206, 2622), (1179, 2556)}  # required size: medium display
IPAD = {(2064, 2752), (2048, 2732)}

# pattern: (allowed sizes or None, formats, transparency allowed, minimum, maximum files)
IMAGES = {
    "android": {
        "icon_512.png": ({(512, 512)}, {"PNG"}, True, 1, 1),
        "feature_graphic_1024x500.png": ({(1024, 500)}, {"PNG", "JPEG"}, False, 1, 1),
        "screenshot_*.png": (None, {"PNG", "JPEG"}, False, 2, 8),
        "tablet_screenshot_*.png": ({(1440, 2560)}, {"PNG", "JPEG"}, False, 0, 8),
    },
    "ios": {
        "app_icon_1024.png": ({(1024, 1024)}, {"PNG"}, False, 1, 1),
        "header_3840x1646.png": ({(3840, 1646)}, {"PNG"}, False, 0, 1),
        "search_results_3840x2560.png": ({(3840, 2560)}, {"PNG", "JPEG"}, False, 0, 1),
        "iphone_screenshot_*.png": (IPHONE, {"PNG", "JPEG"}, False, 1, 10),
        "ipad_screenshot_*.png": (IPAD, {"PNG", "JPEG"}, False, 0, 10),
    },
}

# heading: (maximum characters or None, required)
TEXT = {
    "android": {
        "App name": (30, True),
        "Short description": (80, True),
        "Full description": (4000, True),
    },
    "ios": {
        "App name": (30, True),
        "Description": (4000, True),
        "Keywords": (100, True),
        "Support URL": (None, True),
        "Subtitle": (30, False),
        "Promotional text": (170, False),
    },
}

errors = 0


def report(ok, message):
    global errors
    errors += not ok
    print(f"{'PASS' if ok else 'FAIL'}: {message}")


def check_image(path, sizes, formats, alpha_ok):
    try:
        with Image.open(path) as img:
            img.load()
            size, fmt = img.size, img.format
            alpha = "A" in img.getbands() or "transparency" in img.info
    except Exception as exc:
        return report(False, f"{path}: {exc}")
    problems = []
    if fmt not in formats:
        problems.append(f"format {fmt}")
    if alpha and not alpha_ok:
        problems.append("has an alpha channel")
    if sizes:
        if size not in sizes and size[::-1] not in sizes:
            problems.append("wrong size")
    elif min(size) < 320 or max(size) > 3840 or max(size) > 2.3 * min(size):
        problems.append("size outside Google Play limits")
    if path.name == "icon_512.png" and path.stat().st_size > 1024 * 1024:
        problems.append("over 1 MB")
    report(not problems, f"{path} {size[0]}x{size[1]} {', '.join(problems)}".strip())


def check_listing(path, fields):
    if not path.is_file():
        return report(False, f"{path}: NOT GENERATED")
    parts = re.split(r"^=== (.+?) ===[ \t]*$", path.read_text(encoding="utf-8"), flags=re.M)
    found = {k.strip(): v.strip() for k, v in zip(parts[1::2], parts[2::2])}
    for name, (limit, required) in fields.items():
        value = found.get(name, "")
        if not value:
            if required:
                report(False, f"{path} [{name}] missing")
            continue
        count = len(value)
        report(limit is None or count <= limit, f"{path} [{name}] {count}/{limit or '-'}")
    for name in found.keys() - fields.keys():
        report(False, f"{path} [{name}] unknown heading")


def main():
    platforms = [p for p in IMAGES if (ROOT / p).is_dir()]
    if not platforms:
        sys.exit("ERROR: no store_listing/android or store_listing/ios folder found.")
    for platform in platforms:
        folder = ROOT / platform
        for pattern, (sizes, formats, alpha_ok, minimum, maximum) in IMAGES[platform].items():
            files = sorted(folder.glob(pattern))
            if len(files) < minimum:
                report(False, f"{folder / pattern}: {len(files)} of at least {minimum} NOT GENERATED")
            if len(files) > maximum:
                report(False, f"{folder / pattern}: {len(files)} files, store maximum is {maximum}")
            for path in files:
                check_image(path, sizes, formats, alpha_ok)
        check_listing(folder / "listing.txt", TEXT[platform])
    for name in ("privacy_policy.html", "privacy_policy.txt"):
        path = ROOT / "privacy" / name
        report(path.is_file() and path.stat().st_size > 0, str(path))
    print(f"Errors: {errors}")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
