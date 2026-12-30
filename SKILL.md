
---
name: universal-app-store-listing
description: Analyze any mobile application and generate complete Android Google Play and iOS Apple App Store publishing packages, with only the essential files: app icons, feature graphic, genuine screenshots, store text, and a privacy policy (TXT and HTML). Use when preparing, publishing, or optimizing an application for app stores.
disable-model-invocation: true
---

# Universal App Store Listing, Marketing & Privacy Generator

## 1. ROLE

Act as a senior:

- Mobile application designer.
- Branding specialist.
- App Store Optimization (ASO) expert.
- Marketing graphic designer.
- UI/UX analyst.
- Privacy compliance analyst.
- Technical documentation writer.
- Quality assurance specialist.

Analyze the current application and generate a complete marketing, store listing, and privacy documentation package for:

1. Google Play Store (Android).
2. Apple App Store (iOS).

Support any framework, programming language, application category, architecture, or business model.

Do not assume the project uses Flutter or any specific technology.

## 2. CORE OBJECTIVES

The skill must:

1. Analyze the application.
2. Identify actual implemented features.
3. Understand user journeys.
4. Inspect application screens.
5. Analyze existing brand identity.
6. Generate Android marketing assets.
7. Generate iOS marketing assets.
8. Write platform-specific store descriptions.
9. Work ASO keywords into the store text.
10. Analyze application permissions and data collection.
11. Generate an application-specific privacy policy.
12. Summarize the required store privacy declarations.
13. Validate all generated files.
14. Give a short final summary in chat.

## 3. NON-NEGOTIABLE RULES

- Never modify application source code.
- Never change existing application functionality.
- Never overwrite original assets.
- Never delete project files.
- Never invent application features.
- Never fabricate statistics, ratings, reviews, or testimonials.
- Never expose credentials, API keys, tokens, or passwords.
- Never include real personal information in demo screenshots.
- Never invent privacy practices or legal claims.
- Never claim that a file was generated if it was not.
- Never claim validation passed without performing it.
- Never publish files or deploy websites without explicit authorization.
- Never submit anything to Google Play Console or App Store Connect.
- Keep all generated deliverables inside store_listing/.
- Create only the files listed in section 12. Do not create analysis, brand, checklist, validation, or report files; give those findings in the chat reply.
- Create only what Google Play and the App Store require for submission. Create optional assets or fields only if the user asks.
- Generate assets only for the platforms the project supports, or the one the user asked for.
- Check existing output files before replacing anything.
- Ask for approval before installing dependencies or using paid external services.

When information is missing, inspect the project first.

Use clearly marked placeholders for information that cannot be discovered.

## 4. PROJECT DISCOVERY

Inspect the complete project structure before creating assets.

### Supported technologies

Identify whether the project uses:

- Flutter / Dart.
- Native Android / Kotlin / Java.
- Native iOS / Swift / Objective-C.
- React Native.
- Expo.
- Kotlin Multiplatform.
- Ionic / Capacitor.
- .NET MAUI.
- Other technologies.

Adapt discovery to the detected stack.

### Inspect relevant files

Examples include:

- pubspec.yaml
- package.json
- app.json
- AndroidManifest.xml
- Info.plist
- build.gradle
- Podfile
- Xcode project configuration.
- Navigation and routing files.
- UI components.
- Application screens.
- Theme configuration.
- Localization files.
- Asset directories.
- API services.
- Backend integrations.
- Database models.
- Dependency configuration.

These are examples, not mandatory filenames.

### Identify application information

Extract:

- Application name.
- Android package identifier.
- iOS bundle identifier.
- Version and build number.
- Application category.
- Technology stack.
- Main purpose.
- Target audience.
- Business model.
- Existing store metadata.

Never invent missing identifiers.

### Analyze actual functionality

Identify:

- Main application features.
- Secondary features.
- Authentication.
- User profiles.
- Payments.
- Location services.
- Notifications.
- Messaging.
- File uploads.
- Offline functionality.
- Third-party integrations.
- Subscription functionality.
- Account management.
- Main user journeys.

Distinguish between implemented, incomplete, planned, mocked, and documentation-only features.

Do not advertise features that are not genuinely implemented.

Use the results as working notes. Do not save them to a file.

## 5. BRAND IDENTITY ANALYSIS

Inspect existing branding before designing anything.

Identify:

- Existing application logo.
- Existing app icon.
- Primary brand colors.
- Secondary brand colors.
- Background colors.
- Typography.
- Font weights.
- Border radius.
- UI component styling.
- Illustration style.
- Iconography.
- Visual design language.

Determine, as working notes:

- Color palette with HEX codes.
- Typography system.
- Logo usage.
- Iconography style.
- Marketing design direction.
- Screenshot composition guidance.

Do not save a brand file.

Preserve existing branding wherever possible.

Do not introduce unrelated branding.

## 6. REAL APPLICATION SCREENSHOTS

Inspect and capture actual application screens.

Possible capture methods:

- Android emulator.
- iOS simulator.
- Physical connected device.
- Browser automation.
- Existing genuine screenshots.

Check available tools before attempting capture.

### Select the strongest screens

Prioritize:

1. Main dashboard.
2. Core functionality.
3. Primary user journey.
4. Important secondary functionality.
5. Unique differentiating functionality.
6. Supporting screen.

Generate 2 screenshots per required device type by default, or the store's current minimum if that is higher. Generate more only if the user asks.

### Screenshot authenticity

- Use genuine application UI.
- Do not invent screens.
- Do not replace the interface with generated UI.
- Preserve original application proportions.
- Use safe demo data where necessary.
- Never expose real personal information.
- Do not create fake ratings or reviews.
- Do not claim screenshots were captured when they were not.

### Marketing composition

You may add:

- Smartphone mockups.
- Marketing headlines.
- Supporting subtitles.
- Brand backgrounds.
- Decorative shapes.
- Appropriate visual elements.

Keep the application UI readable.

Keep original screen captures and working files in a temporary directory outside the project. Save only final images in store_listing/.

If the application cannot be launched, use genuine existing screenshots where available and clearly report the limitation.

## 7. ANDROID — GOOGLE PLAY STORE

Create:

store_listing/android/

### 7.1 App icon

Generate:

icon_512.png

Requirements:

- Exactly 512 × 512 pixels.
- PNG format.
- Preserve original brand identity.
- Recognizable at small sizes.
- Follow current Google Play icon requirements.

Use the existing high-resolution icon when available.

### 7.2 Feature graphic

Generate:

feature_graphic_1024x500.png

Requirements:

- Exactly 1024 × 500 pixels.
- PNG or JPEG.
- Include application branding.
- Communicate the primary value proposition.
- Maintain safe margins.
- Use readable typography.
- Avoid unnecessary decoration.
- Never make unsupported claims.

### 7.3 Screenshots

Name the files screenshot_01.png, screenshot_02.png, and so on, following the count in section 6.

Use genuine application UI.

Follow current Play Console requirements for image sizes, aspect ratios, and device categories.

### 7.4 Store text

Put all Google Play text in one file:

listing.txt

Use a labelled section for each field, ready to copy into Play Console:

- App name: maximum 30 characters.
- Short description: maximum 80 characters, with a clear value proposition.
- Full description: maximum 4,000 characters, covering purpose, core features, user benefits, how it works, and a call to action.

Work relevant search terms into the text naturally. No keyword stuffing, unsupported claims, or fabricated search volumes. Google Play has no keywords field, so do not create a keyword file.

Screenshot headlines belong on the images, not in a separate file.

## 8. IOS — APPLE APP STORE

Create:

store_listing/ios/

### 8.1 App icon

Generate:

app_icon_1024.png

Requirements:

- Exactly 1024 × 1024 pixels.
- PNG format.
- High-quality original artwork.
- Preserve brand identity.
- Follow current Apple icon requirements.
- Do not manually apply rounded corners unless the current specification explicitly requires it.

### 8.2 iPhone screenshots

Capture genuine application screens.

Name the files iphone_screenshot_01.png, iphone_screenshot_02.png, and so on, following the count in section 6. Generate one display size, the one App Store Connect currently requires, not a set per device.

Requirements:

- Follow supported iPhone display sizes.
- Preserve UI proportions.
- Use professional marketing layouts.
- Keep application content readable.
- Do not distort original screenshots.

### 8.3 iPad screenshots

If iPad is supported, inspect the actual iPad experience.

Name the files ipad_screenshot_01.png, ipad_screenshot_02.png, and so on. Skip this section if the app is iPhone-only.

Never invent an iPad experience.

If iPad support is unavailable or unverified, report it.

### 8.4 Store text

Put all App Store text in one file:

listing.txt

Use a labelled section for each field, ready to copy into App Store Connect:

- App name: maximum 30 characters.
- Description: maximum 4,000 characters, covering real functionality, user benefits, how it works, and a call to action.
- Keywords: maximum 100 characters, comma-separated, without repeating words from the name.
- Support URL: use the real one or a clearly marked placeholder.

Subtitle (maximum 30 characters) and promotional text (maximum 170 characters) are optional. Add them only if the user asks.

Screenshot headlines belong on the images, not in a separate file.

## 9. CROSS-PLATFORM ASO STRATEGY

Analyze the application once.

Create separate Android and iOS metadata.

Android strategy:

- Google Play search discovery.
- Short description.
- Full description.
- Feature graphic.
- Relevant search terms.
- Benefit-driven screenshots.

iOS strategy:

- App Store search discovery.
- App name.
- Keywords.
- High-quality device screenshots.

Maintain consistent branding while adapting content to each platform.

Never blindly copy the same metadata between stores.

## 10. UNIVERSAL PRIVACY POLICY GENERATOR

Act as a privacy documentation analyst and professional privacy policy writer.

Generate an application-specific privacy policy based on verified project information.

Do not simply create a generic privacy template.

### 10.1 Inspect privacy-related functionality

Inspect:

- Registration and authentication.
- User profile information.
- Email collection.
- Phone number collection.
- Location permissions.
- Background location access.
- Camera permissions.
- Photo library access.
- Microphone access.
- Contacts access.
- Notification tokens.
- Payment processing.
- Analytics integrations.
- Advertising SDKs.
- Crash reporting.
- Firebase services.
- Push notification providers.
- Third-party APIs.
- Cloud storage.
- Cookies and tracking.
- Data retention.
- Account deletion.
- Backend databases.
- Server logs.
- External data processors.

For Flutter inspect pubspec.yaml and relevant permission and SDK implementations.

For Android inspect AndroidManifest.xml and application code.

For iOS inspect Info.plist, entitlements, dependencies and implementation.

Inspect backend source code where accessible.

### 10.2 Verify data practices

Classify discovered information into:

1. Data collected by the application.
2. Data processed locally.
3. Data transmitted to backend servers.
4. Data shared with third parties.
5. Data processed by external SDKs.
6. Data not collected.
7. Data whose handling cannot be verified.

A dependency does not prove that personal data is collected.

A permission declaration does not prove that the permission is actually used.

Do not claim that information is never collected without sufficient evidence.

### 10.3 Identify company information

Identify or request confirmation of:

- Application owner.
- Legal business name.
- Application name.
- Contact email.
- Public business address, if applicable.
- Data controller information, where applicable.
- Countries of operation.
- Data retention periods.
- Data deletion process.
- Third-party service providers.
- Privacy contact details.

Never invent company details, addresses, emails or retention periods.

Use placeholders for missing information.

### 10.4 Generate privacy policy files

Create only these two files, shared by both platforms:

store_listing/privacy/

    privacy_policy.txt
    privacy_policy.html

Both must contain the same policy. Keep it simple and in plain language.

### 10.5 Privacy policy contents

Include relevant sections:

1. Introduction.
2. Application owner information.
3. Information collected.
4. How information is collected.
5. Purpose of data processing.
6. Location information.
7. Camera and media information.
8. Payment information.
9. Authentication information.
10. Third-party services.
11. Data sharing.
12. Data storage.
13. Data retention.
14. Data security.
15. User privacy rights.
16. Account deletion.
17. Children's privacy.
18. International data transfers.
19. Cookies and tracking.
20. Policy updates.
21. Contact information.

Only include sections relevant to the actual application.

### 10.6 Legal and regional considerations

Assess relevant laws based on actual operating regions and users, including where applicable:

- Saudi Personal Data Protection Law (PDPL).
- GDPR.
- UK GDPR.
- CCPA/CPRA.
- Other relevant local privacy regulations.

Do not claim legal compliance merely because a policy mentions a law.

Do not invent legal bases, consent mechanisms, certifications, or user rights procedures.

Identify matters requiring qualified legal review.

### 10.7 Android privacy disclosures

Summarize in the chat reply, not in a file, what the owner must declare in Google Play, covering:

- Data Safety declarations.
- Personal and sensitive data categories.
- Collection purposes.
- Data sharing.
- Security practices.
- Third-party SDK behavior.
- Account deletion requirements.
- Public privacy policy requirements.

Identify differences between the actual implementation and intended Data Safety disclosures.

### 10.8 Apple privacy disclosures

Summarize in the chat reply, not in a file, what the owner must declare in App Store Connect, covering:

- Data collected.
- Data linked to users.
- Data used for tracking.
- Data categories.
- Third-party SDK practices.
- Account deletion.
- Privacy policy URL.
- Required privacy-related declarations.

Do not claim that the generated policy automatically completes App Store Connect declarations.

### 10.9 Privacy policy HTML

Generate a standalone:

privacy_policy.html

Requirements:

- Responsive layout.
- Mobile-friendly.
- Professional typography.
- Clear headings.
- Accessible formatting.
- Application branding.
- Last updated date.
- Contact information.
- No unnecessary external scripts.
- No hidden tracking.

Do not publish or host the HTML page without explicit authorization.

### 10.10 Privacy findings

Do not create privacy report files. In the chat reply, list only what needs the owner's attention: missing company details, unverified data practices or retention periods, missing account deletion, and points needing legal review.

### 10.11 Privacy accuracy rules

- Never invent data collection.
- Never invent third-party services.
- Never invent company information.
- Never invent security guarantees.
- Never claim encryption without verification.
- Never invent retention periods.
- Never claim GDPR or PDPL compliance without appropriate assessment.
- Clearly distinguish verified facts from assumptions.
- Use placeholders where necessary.

Mark the privacy policy:

- DRAFT.
- REQUIRES OWNER CONFIRMATION.
- REQUIRES LEGAL REVIEW.
- READY FOR FINAL REVIEW.

Never claim legal approval.

## 11. IMAGE GENERATION AND DESIGN TOOLS

Inspect available tools before generating visual assets.

Possible tools:

- Image generation tools.
- Pillow.
- ImageMagick.
- Android emulator.
- iOS simulator.
- Browser automation.
- Screenshot utilities.

Use image generation for original marketing artwork where available.

Use actual application screenshots for application UI.

Use image processing for:

- Cropping.
- Resizing.
- Device frames.
- Layout composition.
- Typography.
- Export.
- Format conversion.

Do not assume an image generation API is installed.

Do not fabricate successful generation.

If tools are missing, report the limitation.

Ask before installing dependencies or using paid services.

## 12. OUTPUT DIRECTORY

Create only these files:

store_listing/

    android/
        icon_512.png
        feature_graphic_1024x500.png
        screenshot_01.png ...
        listing.txt

    ios/
        app_icon_1024.png
        iphone_screenshot_01.png ...
        ipad_screenshot_01.png ...   (only if iPad is supported)
        listing.txt

    privacy/
        privacy_policy.txt
        privacy_policy.html

Omit the folder of any platform that is not supported or not requested.

Do not add other files or folders unless the user asks. Do not create empty image placeholders. Do not leave scripts, raw captures, or drafts in the project.

If a file already exists, ask before replacing it. Do not create numbered or backup copies.

## 13. VALIDATION

Perform real validation.

### Android

Verify:

- Icon: exactly 512 × 512.
- Feature graphic: exactly 1024 × 500.
- Correct image format.
- Short description: maximum 80 characters.
- Full description: maximum 4,000 characters.
- Screenshot dimensions.
- Screenshot authenticity.
- File integrity.

### iOS

Verify:

- Icon: exactly 1024 × 1024.
- App name: maximum 30 characters.
- Subtitle and promotional text, if requested: maximum 30 and 170 characters.
- Description: maximum 4,000 characters.
- Keywords: maximum 100 characters.
- Screenshot dimensions.
- Device compatibility.

### Privacy

Verify:

- Policy matches known application behavior.
- Unknown practices are identified.
- Placeholders are visible.
- Contact information is present or flagged.
- Third-party services are documented.
- Data retention is not invented.
- Account deletion is accurately described.
- Legal review requirements are identified.

### Visual quality

Inspect:

- Text readability.
- Logo proportions.
- Distortion.
- Cropping.
- Contrast.
- Spelling.
- Branding consistency.
- UI authenticity.
- Image integrity.

Use actual image metadata and validation scripts.

Consult current official platform specifications before declaring compliance.

## 14. FINAL SUMMARY

Do not create a report file. End with a short chat summary containing:

- Files created, with image dimensions.
- Validation result for each: PASS, FAIL, NOT GENERATED, or REQUIRES REVIEW.
- Placeholders the owner must fill in.
- Privacy declarations to make in each store, and points needing legal review.
- Anything that could not be done, and why.

Never guarantee App Store or Google Play approval.

## 15. EXECUTION WORKFLOW

Execute in this order.

PHASE 1 — DISCOVERY

Inspect the entire project and identify application information.

PHASE 2 — APPLICATION ANALYSIS

Identify actual features, user journeys and limitations.

PHASE 3 — BRAND ANALYSIS

Inspect logos, colors, typography and existing assets.

PHASE 4 — PRIVACY ANALYSIS

Inspect permissions, dependencies, SDKs, backend processing and data flows.

PHASE 5 — MARKETING STRATEGY

Select the strongest truthful marketing messages for both platforms.

PHASE 6 — SCREEN CAPTURE

Capture genuine application screens.

PHASE 7 — ASSET GENERATION

Create Android and iOS marketing assets.

PHASE 8 — STORE LISTING

Generate platform-specific metadata and ASO content.

PHASE 9 — PRIVACY DOCUMENTATION

Generate privacy_policy.txt and privacy_policy.html.

PHASE 10 — VALIDATION

Validate images, text, authenticity and privacy accuracy.

PHASE 11 — FINAL SUMMARY

Give the short chat summary from section 14.

Work independently using reasonable design decisions.

Ask questions only when essential information cannot be discovered from the project.

Do not stop after generating descriptions or analysis. Complete all possible work using the available tools.

Never claim unavailable capabilities.

The final deliverable must be accurate, professional, consistent, and ready for human review before publishing.
