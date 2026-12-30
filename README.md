# Universal App Store Listing

A Claude Code skill that prepares the essential files for publishing a mobile
app on Google Play and the Apple App Store.

It works with Flutter, React Native, Expo, Swift, Kotlin, Java, Kotlin
Multiplatform, and other mobile frameworks.

## Installation

```bash
git clone https://github.com/sulemanabrar/universal-app-store-listing.git \
  ~/.claude/skills/universal-app-store-listing
```

## Usage

1. Take screenshots of your app's main screens on your own device.
2. Open Claude Code in your app's project folder.
3. Run the skill and say where the screenshots are:

```text
/universal-app-store-listing Screenshots are in ~/Desktop/screenshots
```

To prepare one store only, add "Android only" or "iOS only". The skill runs
only when you type its command.

## Output

```text
store_listing/
  android/  icon_512.png, feature_graphic_1024x500.png, 2 screenshots, listing.txt
  ios/      app_icon_1024.png, 2 iPhone screenshots, listing.txt
            (plus 2 iPad screenshots if the app supports iPad)
  privacy/  privacy_policy.html, privacy_policy.txt
```

`listing.txt` holds the store text, ready to copy into Play Console or App
Store Connect. Ask for more screenshots, an iOS subtitle, or promotional text
if you want them.

## How it works

- Reads only the key project files, not the whole codebase.
- Never changes your source code, and never builds or runs your app.
- Never opens an emulator or simulator.
- Checks current design trends, but keeps your app's own branding.
- Uses only genuine screenshots and features that exist in your app.
- Checks image sizes, formats, and text limits with a script.

## Requirements

- Claude Code
- Python 3 with [Pillow](https://pypi.org/project/pillow/)
- Screenshots of your app, and a high-resolution icon or logo

## Before you publish

The privacy policy is a draft. Fill in the placeholders, confirm that it
matches your app and backend, and have it legally reviewed. You also need to
host it at a public URL and complete each store's privacy form yourself.

The skill does not guarantee legal compliance or store approval.

## License

MIT
