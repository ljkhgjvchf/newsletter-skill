# newsletter: a Claude Code skill for promo emails that survive real inboxes

Write a JSON spec (brand colours, offer, prices, steps), get a phone-first HTML promo email that keeps its
layout after an email platform rewrites it, plus phone and desktop previews.

| Phone (390px) | Desktop (600px) |
|---|---|
| ![phone](docs/preview-phone.png) | ![desktop](docs/preview-desktop.png) |

## Why
Most promo emails are opened on a phone, and many email platforms rewrite the HTML you import (forcing
`width:100%` and `border-collapse:collapse` on every cell, stripping `<style>`). This template sets every
cell's width, alignment and font inline, so the layout holds.

## What you get
- **Hero**: big discount, the money saved, deadline box, one CTA.
- **Hero photo** with fades baked into the image (no CSS needed).
- **Price cards**: the best deal first (dark, ribbon, features on the right), the other two side by side.
- **3 steps**, a **final card** that overlaps the footer, a minimal footer.
- Max 2 CTAs, both to the same tracked URL.

## Use
```bash
cp examples/demo.json my-mail.json        # edit brand + content
python3 build.py my-mail.json out/mail.html
python3 hero.py photo.jpg hero.jpg --top "#e6efff" --bottom "#fbf8f2"   # optional
bash preview.sh out/mail.html             # phone + desktop PNGs (needs Google Chrome + Pillow)
```
Host every image at a public https URL before sending (`build.py` refuses local paths).

As a Claude Code skill: clone into `~/.claude/skills/newsletter/` and say "build a newsletter for …".
`SKILL.md` walks Claude through intake, brand tokens, structure, a copy check (with the `humanizer` and
`hemingway` skills if installed), image hosting, rendering and a deliverability check (SPF/DKIM/DMARC,
frequency, bounces). `LESSONS.md` collects the mistakes found so far. Brand-only notes go in `local/`
(gitignored).

## License
MIT
