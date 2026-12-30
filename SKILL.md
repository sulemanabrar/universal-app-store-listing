---
name: universal-app-store-listing
description: Generate the essential Google Play and Apple App Store submission files for any mobile application - app icons, feature graphic, screenshots, store text, and a privacy policy (TXT and HTML). Use when preparing, publishing, or optimizing an application for app stores.
disable-model-invocation: true
---

# Universal App Store Listing

Work as a senior mobile designer, ASO specialist, and privacy writer: decide quickly, produce polished work, and create only what a complete store listing needs. Supports any framework.

## 1. Output

Create only these files, inside the application's project:

```
store_listing/
  android/  icon_512.png  feature_graphic_1024x500.png  screenshot_01.png ...  listing.txt
            tablet_screenshot_01.png ... (only if the app supports tablets)
  ios/      app_icon_1024.png  header_3840x1646.png  search_results_3840x2560.png
            iphone_screenshot_01.png ...  listing.txt
            ipad_screenshot_01.png ...   (only if the app supports iPad)
  privacy/  privacy_policy.html  privacy_policy.txt
```

- Skip a platform the project does not support or the user did not ask for.
- Screenshots per platform: 6 to 8 for phones, and 4 to 8 each for iPad and Android tablets when supported. Make fewer only if there are not enough distinct, genuine screens; never pad the set with near-duplicates. Google Play needs at least 2 and allows 8 per device type; the App Store needs at least 1 and allows 10.
- Add optional text fields only if the user asks.
- Do not create analysis, brand, keyword, checklist, or report files. Do not leave scripts, drafts, or raw captures in the project; use a temporary directory.
- If an output file already exists, ask before replacing it.

## 2. Rules

- Never modify application source code or original assets.
- Never open an emulator or simulator, and never build, install, run, or test the application. The user tests manually and supplies screenshots.
- Never invent features, screens, statistics, reviews, company details, or privacy practices. Use visible placeholders such as `[CONTACT EMAIL]`.
- Never expose credentials or real personal data.
- Never publish, host, or submit anything. Ask before installing dependencies or using paid services.
- Never claim something was generated or validated unless it was.

## 3. Token budget

- Do not scan the whole project. Read only the files in section 4.
- Search first, then read only the matching lines. Do not open large files in full or read a file twice.
- Never print lock files, generated code, or binary data. Limit long command output.
- Do not use subagents.
- Do not look up store documentation unless validation fails or a requirement is unclear. Then open only the relevant link in the matching `references/` file.
- Do not read `references/` or `examples/` by default, except `references/design-guidelines.md` before making images.
- Write each file once. Generate all images with one script, then review them together in one contact sheet. Open a single image only if it looks wrong, and fix only that image.
- Keep progress messages to one line. Do not repeat file contents in chat.

Save tokens by skipping unnecessary reading, never by lowering the quality or accuracy of the final files.

## 4. Discover

List the top-level folders, then read only the equivalents of:

1. Project configuration: name, package and bundle identifiers, version, dependencies, permissions, iPad support (pubspec.yaml, package.json, app.json, build.gradle, AndroidManifest.xml, Info.plist, Xcode settings).
2. The main theme or colors file, the app icon, and the logo.
3. The main routing file, to learn which screens exist.
4. The home screen and up to 7 screens that show the core purpose. Read only as much of each as needed to describe it.
5. README or existing store text, if present.

Skip settings, profile, about, and help screens, tests, generated code, build output, dependency folders, and backend source. The privacy search in section 7 is the only exception.

Stop once the name, purpose, main features, and branding are clear. Advertise only features that are really implemented, not planned or mocked ones. If something essential is still unclear, ask the user everything in one message instead of scanning further.

## 5. Images

First read `references/design-guidelines.md` and follow it, including its short trend research. The images must look like the work of an experienced professional designer, not a template.

Preserve the existing brand: its logo, colors, and typography.

| File | Requirement |
|---|---|
| `icon_512.png` | 512 × 512 PNG, at most 1 MB |
| `feature_graphic_1024x500.png` | 1024 × 500, no transparency |
| `app_icon_1024.png` | 1024 × 1024 PNG, no transparency, square corners |
| `header_3840x1646.png` | App Store page banner: 3840 × 1646 PNG, no transparency; key content inside the 1646 × 661 area starting at x 1097, y 493 |
| `search_results_3840x2560.png` | App Store search image: 3840 × 2560, no transparency; key content inside the 2168 × 1030 area starting at x 836, y 765 |
| Android screenshots | 1080 × 1920, no transparency |
| Android tablet screenshots | 1440 × 2560, no transparency; one set serves the 7-inch and 10-inch slots |
| iPhone screenshots | 1206 × 2622, no transparency (Apple's required medium display) |
| iPad screenshots | 2064 × 2752, no transparency |

- Icons: export from the highest-resolution original. Never upscale a small icon without telling the user.
- Banners (feature graphic, header, search results): logo or name, one short value proposition, safe margins, no clutter. No device frames, store badges, or words like "Best" or "Top". Fill the whole canvas with background, and compose each banner separately.
- The App Store header and search image are optional and appear on iOS 27 and later. Create them by default, and tell the user they are uploaded under Header and Search Results in App Store Connect.
- iPhone Duo screenshots become mandatory in April 2027 for apps built with the iOS 27.1 SDK or later. Mention this if it applies; do not create them without genuine iPhone Duo captures.
- Screenshots: use genuine screenshots from the user or the project, never recreated UI. Order them as a story: main benefit, core feature, the main user journey step by step, then other distinct features. Skip login, settings, and empty screens. Place each on a brand background with a short headline. Keep its proportions and keep the UI readable.
- Use iPad and tablet screenshots only from the app running on that kind of device. Never stretch or reuse a phone screenshot for them.

If there are too few screenshots, give the user a numbered list of the exact screens still needed for each device type, to capture on their own device, and ask for the folder path. Make the images that are possible and finish everything else meanwhile.

## 6. Store text

Write one `listing.txt` per platform, using exactly these section headings so the validator can check them:

Android:

```
=== App name ===            max 30 characters
=== Short description ===   max 80
=== Full description ===    max 4000
```

iOS:

```
=== App name ===      max 30 characters
=== Description ===   max 4000
=== Keywords ===      max 100, comma-separated, no words repeated from the name
=== Support URL ===   real URL or placeholder
```

Put only the heading and the text in the file, not the limits. If the user asks, add `=== Subtitle ===` (max 30) and `=== Promotional text ===` (max 170) for iOS.

- Open with the main benefit, then cover the core features, how it works, and a call to action.
- Work search terms in naturally, without keyword stuffing.
- Adapt the text to each store instead of copying it across.
- Do not mention prices, rankings, or other platforms.

## 7. Privacy policy

1. List declared permissions and data-related SDKs from the configuration files already read.
2. Use one or two targeted searches to confirm which are actually used, and whether sign-in, payments, analytics, ads, uploads, and account deletion exist. Open only the matching code.
3. A declared permission or installed SDK does not prove data collection. State only what the code supports, and ask the owner about the rest, including backend practices.

Write `privacy_policy.html` only: one standalone, responsive, accessible page in the app's branding, with no external scripts or tracking. Then create the TXT from it with the script in section 8 instead of writing the policy twice.

Use plain language and include only sections that apply: owner and contact, data collected and why, permissions, third-party services and sharing, storage and retention, security, user rights, account deletion, children, international transfers, changes to the policy, and last updated date.

- Never invent retention periods, encryption, legal bases, or compliance claims.
- Mention laws such as PDPL, GDPR, or CCPA only where the app's operating regions make them relevant.
- Mark the policy DRAFT - REQUIRES OWNER CONFIRMATION AND LEGAL REVIEW.

## 8. Validate

Run from the application's project root, using this skill's directory:

```
python3 <skill-dir>/scripts/policy_to_txt.py
python3 <skill-dir>/scripts/validate_assets.py
```

Fix every FAIL and run the validator again. Then do the designer's review from `references/design-guidelines.md` on the contact sheet, and fix whatever falls short.

## 9. Finish

End with a short chat summary:

- Files created and the validation result.
- Placeholders to fill in and missing screenshots.
- What to declare in Google Play Data Safety and Apple App Privacy.
- Privacy points that need the owner or a lawyer.

Never guarantee store approval.
