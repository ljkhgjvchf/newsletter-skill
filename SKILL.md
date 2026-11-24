---
name: newsletter
description: Build a promo / sales newsletter (HTML email) for any brand. Phone-first, ESP-proof HTML (LearnyBox, Brevo, Mailchimp), the offer on top, price cards, steps, a final card over the footer, images hosted online, previews at 390px and 600px, copy checked with humanizer + hemingway, plus a spam/deliverability check. Use when the user says "newsletter", "promo mail", "email campaign", "create the mail for the list", "Black Friday mail", "sales email", or wants a new HTML mail for a brand.
---

# /newsletter: HTML promo email, phone-first

Goal of every mail: **one offer, one action**. The reader sees the discount in the first screen and clicks
through to buy. Anything that doesn't serve that click gets cut.

Files in this skill (run them, don't rewrite them):
- `build.py spec.json out.html`: the generator. All layout and ESP-proofing lives here.
- `examples/demo.json`: reference spec. Copy it to start.
- `hero.py photo out.jpg --top HEX --bottom HEX`: crops the hero photo and bakes in the fades.
- `preview.sh out.html`: renders phone (390px, split into -a/-b) and desktop (600px) PNGs.
- `LESSONS.md`: **read first, update last**.
- `local/<brand>.md` (optional, gitignored): brand-specific notes (ESP tags, UTM, image hosting, wording rules,
  approved spec). Read it if it exists for the brand you're working on.

## Step 0: Read LESSONS.md and local/<brand>.md, then intake (ask once, in one batch, only what's missing)
- Brand + list (which database, which ESP), language, send date.
- The offer: exact prices, old prices, deadline (date + hour), what each plan includes. **Facts only from
  source files or the user.** No invented reviews, ratings, "most chosen", or counters.
- Landing URL + UTM: `utm_source=email&utm_medium=<list>&utm_campaign=<campaign>`. One spec per list,
  or swap the medium after building.
- Hero photo (brand-owned preferred). Stock photos of identifiable children: flag the consent risk.
- Previous mails in the same sequence (don't repeat the same angle; one mail per day is the cap).

## Step 1: Brand tokens
Pull the real colours and fonts from the brand's site or brand kit (computed CSS); never design from memory.
Fill `brand` in the spec: `ink` (text/footer), `hero_bg`, `body_bg`, `accent` (CTA + prices),
`accent_dark` (button bottom edge), `check` (✓ circles), `sub` (muted text), `line` (borders), `font`,
`shadow_rgb`, plus the optional dark-card colours (see examples/demo.json).
Logos: one for light backgrounds, one for dark. If the brand only has a white logo, recolour it (PIL: keep
alpha, fill with `ink` or a dark brand colour) and host it.

## Step 2: Structure (landing-page conversion rules, applied to email)
Use this order. Drop a section only if there's nothing true to put in it.
1. **Hero**: small eyebrow → kicker ("up to") → BIG discount (96px, accent) → headline with the money
   saved → one-line intro with the ESP's first-name tag → dashed deadline box → CTA.
2. **Hero image**: full width, with fades baked in by `hero.py` (top = `hero_bg`, bottom = `body_bg`).
3. **Prices**: biggest saving first. `best` = dark card with ribbon, price block on the left, ✓ features
   on the right. `pair` = the other 2 plans side by side. Each card: % badge, name, term, price, old price
   struck, per-month, "Save X" pill, ✓ features (short, ≤ 5 words each).
4. **Steps**: 3 numbered steps on white ("How it works"). Turns paragraphs into something scannable.
5. **Final card**: overlaps the footer. Urgency ("Prices go up on Saturday") + old prices + CTA + sign-off.
6. **Footer**: logo on dark, website as a pill link, one legal/validity line. No social icons unless asked.

Rules:
- **Max 2 CTAs**: hero + final card, same URL. Text = action + benefit ("Get the discount", "Claim it").
  Never "Learn more" unless the user insists.
- Turn text blocks into visual elements (cards, ✓ lists, numbered steps). No paragraph longer than 2 lines on a phone.
- One type scale: hero number 96, H1 30, H2 26, card title 22/19, body 16-17, small 13-14, eyebrow 12.
- Generous spacing between sections (36-48px); 20px side padding.
- Show both the price and the saving in money; % only where it's exact (round honestly: 64/249 = 26%).

## Step 3: Copy check
Run every visible string (subject, preheader, hero, cards, steps, final card) through the **humanizer**
skill, then the **hemingway** skill (grade 5; Italian: Gulpease ≥ 80). Short sentences, no AI tells.
Also write the **subject** (≤ 45 chars, the saving or the deadline, no ALL CAPS, no "!!!", no "FREE")
and the **preheader** (adds what the subject lacks).

## Step 4: Images: host them so the mail is 100% HTML
Every `<img src>` must be a public https URL (build.py asserts it). The user does nothing inside the ESP.
- Best host: the brand's own site (e.g. WordPress Media library via REST `POST /wp-json/wp/v2/media`).
  **Live site: announce the file names, wait for the user's OK, then upload**, set alt text, verify each
  URL returns 200. Upload media only; never touch pages.
- Otherwise the brand's CDN or the ESP's media library. Never Google Drive (Gmail blocks it).
- Reuse assets that are already hosted.

## Step 5: Build + verify (never call it done without rendering)
```
python3 ~/.claude/skills/newsletter/build.py spec.json email.html
bash ~/.claude/skills/newsletter/preview.sh email.html
```
Open the 390 -a/-b PNGs and the 600 PNG. Check: discount visible in the first screen, no horizontal
overflow, no word broken mid-word, pair cards readable, CTA text on one line, footer ok.
Size: build.py warns over 60 KB (Gmail clips at ~102 KB including the ESP's own code).

## Step 6: Hand over
- Save the deliverable in the project folder with spec.json next to the HTML (edits = change JSON + rebuild).
- Give the user: subject, preheader, file link, PNG previews. Paste the HTML in chat only if asked.
- Tell them to send 1 test from the ESP to their phone before the real send.

## Step 7: Deliverability check (brief, before the send)
- Domain auth: `curl "https://dns.google/resolve?name=<domain>&type=TXT"` and `_dmarc.<domain>`. Does SPF
  include the ESP? Is DMARC present? DKIM: ask for Gmail "Show original" = PASS ×3.
- ESP unsubscribe footer in the list's language (people who can't read it click "Spam" instead).
- Frequency: ≤ 1 mail/day per list. Gmail's complaint ceiling is 0.3% (6 people on a 2,000 list).
- Old or reactivated lists: watch bounces; above 2%, clean the list before the next send.
- Content is low risk with this template: real text, few images, links and images on the brand domain.

## Step 8: Update LESSONS.md (or local/<brand>.md for brand-only facts)
One line per new mistake or correction, with the date.
