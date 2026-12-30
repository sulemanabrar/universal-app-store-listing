# Marketing Design Guidelines

Read once, before making images.

## 1. Research first

Base the direction on evidence, not on personal taste.

- Run one web search for current app store screenshot and feature graphic
  trends in the app's category. Open at most 2 recent, credible sources.
- If the user gives competitor or reference images, study those first.
- Take principles from them: layout, message order, type scale. Never copy
  another app's artwork, wording, or brand.
- If web access is unavailable, say so and use the rules below. Do not claim
  that trends were checked.
- The app's own brand always wins over a trend.

## 2. Choose one direction

Before drawing, tell the user in one or two lines: the trend or pattern
used, the background treatment, the typeface, and the message of each image.
Then continue without waiting. Use this one direction for every image.

## 3. Layout

- One message per image. The first screenshot carries the main benefit.
- Screenshot: headline in the top 20%, device below it as the largest
  element. The device may run off the bottom edge if no key UI is lost.
- Margins of at least 6% of the image width. Align everything to one grid.
- Banners (feature graphic, App Store header, search results): name or logo,
  one line of text, and a brand visual or a cropped piece of genuine UI
  without a device frame. Keep key content in the safe area given in SKILL.md;
  let only background reach the edges, since stores crop them.
- Leave generous empty space. Remove anything that does not help the message.

## 4. Typography

- Use the app's own typeface if its license and files allow; otherwise one
  clean, modern sans serif already installed.
- Headline: 2 to 5 words, bold, about 7 to 9% of the image width in height,
  at most 2 lines. It must be readable at thumbnail size.
- At most 2 weights and 2 text sizes per image.
- For Arabic, Urdu, Hindi, and similar scripts, use a font and renderer that
  shape the script correctly, and lay out right-to-left languages that way.

## 5. Color and depth

- Use the brand's primary color, one accent, and neutrals.
- Text contrast of at least 4.5:1.
- Backgrounds: solid color, or a subtle gradient between related brand tones.
- One soft shadow under the device. No glow, bevel, or heavy effects.

## 6. Device and screenshots

- Use a thin, simple frame with accurate corner radius. Show Android screens
  in an Android-style frame and iPhone screens in an iPhone-style frame.
- Never stretch, redraw, or retouch the UI.
- Never upscale a screenshot so far that it looks soft.

## 7. Rendering

- Prefer HTML and CSS rendered by an installed headless browser, which gives
  better type and shadows. Otherwise use Pillow at 2x size, then downscale.
- Compose Android and iOS separately at their own sizes. Never stretch one
  into the other.

## 8. Avoid

Stock-looking clip art, random blobs, emoji, rainbow gradients, crowded
badges, tiny text, fake UI, "No. 1" or "Best" claims, prices, and
"Download now" text.

## 9. Designer's review

Check the contact sheet at full size and again at thumbnail size:

- Is the message clear within two seconds?
- Do all images look like one set, and like this app?
- Are alignment, spacing, spelling, and contrast right?
- Would a senior designer send this to a client?

If any answer is no, fix it before finishing.
