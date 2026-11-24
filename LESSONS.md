# /newsletter lessons (read first, add one line per correction)

## ESP quirks
- 2026-11-23 (LearnyBox): it rewrites imported HTML. Every td gets width:100%, text-align:left,
  vertical-align:top, font-size:14px, border-collapse:collapse (kills border-radius); img gets width:auto.
  Fix = explicit styles on every td, `border-collapse:separate`, pixel width on every img. build.py does this.
- 2026-11-23 (LearnyBox): `<style>` and media queries are stripped. Design must work on a phone with inline styles only.
- 2026-11-23 (LearnyBox): white strips at the sides on a phone come from a container setting in the ESP, not the
  HTML. Fix it in the ESP; negative-margin hacks are not worth it.
- 2026-11-23: an image referenced by a local filename 404s in the sent mail. Host every image (Step 4).
- 2026-11-23: the ESP's default unsubscribe footer may be in another language than the list. Check it.

## Layout
- 2026-11-23: two-column cards with a fixed 150px price column broke words mid-word on phones.
  Current template: best card = price left / features right; other plans side by side, stacked inside each card.
- 2026-11-23: `width:600px;max-width:100%` on the container overflowed at 390px. Use
  `width:100%;max-width:600px` plus the `width="600"` attribute.
- 2026-11-23: Chrome headless can't render narrower than ~500px; preview.sh uses a 390px iframe.

## Design calls from review
- 2026-11-23: "improved" means a real redesign, not a new header on the old body: more space, more graphic
  elements, text blocks turned into visuals, less packed.
- 2026-11-23: 3 icon tiles under the hero were clutter; a middle CTA was one too many (2 CTAs max).
- 2026-11-23: the user wants everything in HTML, nothing to set up in the ESP; edit the file, don't paste
  code in chat unless asked.
- 2026-11-23: generic CTA ("Learn more") replaced by action + benefit ("Get the discount", "Claim it").
