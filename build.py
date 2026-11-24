#!/usr/bin/env python3
"""Build an email-safe, phone-first promo newsletter from a JSON spec.

    python3 build.py spec.json out.html

Layout (every section optional except hero): hero -> hero image -> prices
(1 highlighted "best" card + up to 2 side-by-side cards) -> steps -> final
card overlapping the footer -> footer. See examples/demo.json.

Robust against ESPs that rewrite HTML (LearnyBox forces width:100%,
text-align:left, border-collapse:collapse on every td): every td carries
explicit width/text-align/vertical-align, tables use border-collapse:separate.
"""
import json, sys

T = 'cellpadding="0" cellspacing="0"'
TS = "border-collapse:separate;border-spacing:0;"


def build(spec):
    b = spec["brand"]
    INK, HERO, BODY, ACC, ACCD = b["ink"], b["hero_bg"], b["body_bg"], b["accent"], b["accent_dark"]
    CHECK, SUB, LINE, CARD_DARK = b["check"], b["sub"], b["line"], b.get("dark_card", b["ink"])
    PAGE = b.get("page_bg", "#ece7da")
    SH = b.get("shadow_rgb", "0,0,0")
    FONT = b.get("font", "Nunito,Arial,sans-serif")
    F = f"font-family:{FONT};"
    LIGHT = b.get("light_text", "#fff6e3"); MUTED = b.get("muted_on_dark", "#b8cfc9")
    URL = spec["cta_url"].replace("&", "&amp;")

    def td(style, inner, w="100%", al="left", va="top"):
        return f'<td style="width:{w};text-align:{al};vertical-align:{va};{style}">{inner}</td>'

    def row(style, inner, al="left"):
        return "<tr>" + td(style, inner, al=al) + "</tr>\n"

    def btn(label, w=260):
        return (f'<table {T} align="center" style="width:{w}px;margin:0 auto;{TS}"><tr>'
                + td(f"background:{ACC};border-radius:40px;border-bottom:4px solid {ACCD};",
                     f'<a href="{URL}" style="display:block;padding:17px 0;font:900 18px/22px {FONT};color:#ffffff;text-decoration:none;text-align:center;">{label} →</a>',
                     w=f"{w}px", al="center", va="middle")
                + "</tr></table>")

    def eyebrow(t, c):
        return f'<div style="font:800 12px/16px {FONT};letter-spacing:2px;color:{c};text-transform:uppercase;">{t}</div>'

    def h2(t):
        return f'<div style="font:900 26px/32px {FONT};color:{INK};margin:8px 0 0;">{t}</div>'

    def checks(feats, dark=False, size=15):
        tc = LIGHT if dark else INK; cc = INK if dark else "#ffffff"
        rows = "".join(
            "<tr>" + td("padding:0 10px 10px 0;", f'<div style="width:22px;height:22px;border-radius:11px;background:{CHECK};color:{cc};font:900 13px/22px Arial,sans-serif;text-align:center;">✓</div>', w="22px")
            + td(f"padding:1px 0 10px;font:{size}px/21px {FONT};color:{tc};", x, w="auto") + "</tr>" for x in feats)
        return f'<table {T} style="width:100%;{TS}">{rows}</table>'

    def badge(pct, inv=False):
        return (f'<div style="display:inline-block;background:{"#ffffff" if inv else ACC};color:{ACC if inv else "#ffffff"};'
                f'font:900 13px/17px {FONT};padding:5px 10px;border-radius:20px;">{pct}</div>')

    def best_card(c):
        head = (f'<table {T} style="width:100%;{TS}"><tr>'
                + td(f"{F}color:{LIGHT};padding:0;", f'<div style="font-size:22px;line-height:26px;font-weight:900;">{c["name"]}</div><div style="font-size:14px;line-height:20px;color:{MUTED};margin-top:2px;">{c["term"]}</div>', w="auto")
                + td("padding:2px 0 0;white-space:nowrap;", badge(c["pct"], True), w="70px", al="right") + "</tr></table>")
        left = (f'<div style="{F}font-size:44px;line-height:48px;font-weight:900;color:{b.get("price_on_dark", "#ff7a57")};">{c["price"]}</div>'
                f'<div style="{F}font-size:18px;line-height:22px;color:{MUTED};text-decoration:line-through;">{c["old"]}</div>'
                f'<div style="{F}font-size:14px;line-height:20px;color:{LIGHT};font-weight:800;margin:8px 0 8px;">{c["per_month"]}</div>'
                f'<span style="{F}font-size:13px;line-height:18px;background:{b.get("pill_on_dark", "#1f4a44")};color:{LIGHT};padding:4px 9px;border-radius:8px;font-weight:800;">{c["save"]}</span>')
        body = (f'<table {T} style="width:100%;{TS}margin-top:16px;"><tr>' + td("padding:0 12px 0 0;", left, w="46%")
                + td(f"padding:4px 0 0 14px;border-left:1px solid {b.get('line_on_dark', '#2c4f4a')};", checks(c["features"], True), w="54%") + "</tr></table>")
        ribbon = ("<tr>" + td(f"background:{ACC};border-radius:22px 22px 0 0;padding:9px 16px;", eyebrow(c["ribbon"], "#ffffff"), al="center") + "</tr>") if c.get("ribbon") else ""
        rad = "0 0 22px 22px" if ribbon else "22px"
        return row("padding:0 20px 14px;",
                   f'<table {T} style="width:100%;{TS}background:{CARD_DARK};border-radius:22px;box-shadow:0 10px 28px rgba({SH},0.12);">'
                   + ribbon + "<tr>" + td(f"padding:20px 18px;border-radius:{rad};", head + body) + "</tr></table>")

    def half(c):
        return td(f"background:#ffffff;border:1px solid {LINE};border-radius:20px;padding:16px 14px;box-shadow:0 10px 28px rgba({SH},0.12);{F}color:{INK};",
                  badge(c["pct"]) + f'<div style="font-size:19px;line-height:23px;font-weight:900;margin-top:10px;">{c["name"]}</div><div style="font-size:13px;line-height:18px;color:{SUB};">{c["term"]}</div>'
                  f'<div style="font-size:34px;line-height:38px;font-weight:900;color:{ACC};margin-top:12px;">{c["price"]}</div>'
                  f'<div style="font-size:15px;line-height:20px;color:{SUB};text-decoration:line-through;">{c["old"]}</div>'
                  f'<div style="font-size:13px;line-height:18px;font-weight:800;margin:6px 0 8px;">{c["per_month"]}</div>'
                  f'<span style="font-size:12px;line-height:17px;background:{HERO};padding:3px 8px;border-radius:8px;font-weight:800;">{c["save"]}</span>'
                  f'<div style="height:1px;line-height:1px;font-size:1px;background:{LINE};margin:14px 0 12px;">&nbsp;</div>' + checks(c["features"], False, 14), w="50%")

    h = spec["hero"]; R = ""
    R += row(f"background:{HERO};padding:30px 20px 0;{F}color:{INK};",
             (f'<img src="{b["logo_on_light"]}" width="110" alt="{b["name"]}" style="display:block;width:110px;max-width:110px;height:auto;margin:0 auto 28px;border:0;">' if b.get("logo_on_light") else "")
             + eyebrow(h["eyebrow"], INK)
             + (f'<div style="font:900 22px/26px {FONT};margin:14px 0 0;color:{INK};">{h["kicker"]}</div>' if h.get("kicker") else "")
             + f'<div style="font:900 96px/96px {FONT};color:{ACC};letter-spacing:-3px;margin:0 0 10px;">{h["big"]}</div>'
             + f'<div style="font:900 30px/36px {FONT};margin:0 0 14px;">{h["headline"]}</div>'
             + f'<div style="font:17px/26px {FONT};margin:0 0 22px;color:{INK};">{h["intro"]}</div>'
             + (f'<div style="display:inline-block;border:2px dashed {INK};border-radius:12px;padding:9px 16px;font:800 15px/20px {FONT};color:{INK};margin:0 0 24px;background:#ffffff;">{h["deadline"]}</div>' if h.get("deadline") else "")
             + btn(h["cta"]), al="center")
    if spec.get("hero_image"):
        i = spec["hero_image"]
        R += row(f"background:{HERO};padding:0;line-height:0;font-size:0;",
                 f'<img src="{i["src"]}" width="600" alt="{i["alt"]}" style="display:block;width:100%;max-width:600px;height:auto;border:0;">')
    R += row("padding:0;height:36px;line-height:36px;font-size:1px;", "&nbsp;")
    if spec.get("prices"):
        p = spec["prices"]
        R += row(f"padding:0 20px 26px;{F}", eyebrow(p["eyebrow"], ACC) + h2(p["title"]), al="center")
        if p.get("best"):
            R += best_card(p["best"])
        pair = p.get("pair", [])
        if len(pair) == 2:
            R += row("padding:0 20px 44px;", f'<table {T} style="width:100%;table-layout:fixed;{TS}"><tr>' + half(pair[0])
                     + td("padding:0;font-size:1px;", "&nbsp;", w="12px") + half(pair[1]) + "</tr></table>")
        elif len(pair) == 1:
            R += row("padding:0 20px 44px;", f'<table {T} style="width:100%;{TS}"><tr>' + half(pair[0]).replace("width:50%", "width:100%") + "</tr></table>")
    if spec.get("steps"):
        s = spec["steps"]; n = len(s["items"])
        R += row(f"background:#ffffff;padding:44px 24px 10px;{F}", eyebrow(s["eyebrow"], ACC) + h2(s["title"]), al="center")
        st = ""
        for k, (title, txt) in enumerate(s["items"], 1):
            pb = 0 if k == n else 22
            st += ("<tr>" + td(f"padding:0 14px {pb}px 0;", f'<div style="width:40px;height:40px;border-radius:20px;background:{ACC};color:#ffffff;font:900 18px/40px {FONT};text-align:center;">{k}</div>', w="40px")
                   + td(f"padding:0 0 {pb}px;{F}color:{INK};", f'<div style="font-size:18px;line-height:24px;font-weight:900;">{title}</div><div style="font-size:16px;line-height:23px;color:{SUB};margin-top:2px;">{txt}</div>', w="auto") + "</tr>")
        R += row("background:#ffffff;padding:22px 28px 48px;", f'<table {T} style="width:100%;{TS}">{st}</table>')
    fz = spec["final"]
    fin = (f'<table {T} style="width:100%;{TS}background:#ffffff;border-radius:24px;box-shadow:0 10px 28px rgba({SH},0.18);"><tr>'
           + td(f"padding:30px 22px;{F}color:{INK};", eyebrow(fz["eyebrow"], ACC) + h2(fz["title"])
                + f'<div style="font:16px/24px {FONT};color:{SUB};margin:10px 0 22px;">{fz["text"]}</div>' + btn(fz["cta"])
                + (f'<div style="font:16px/24px {FONT};margin-top:22px;color:{INK};">{fz["signoff"]}</div>' if fz.get("signoff") else ""), al="center")
           + "</tr></table>")
    top = "#ffffff" if spec.get("steps") else BODY
    R += row(f"background:{INK};background-image:linear-gradient({top} 50%,{INK} 50%);padding:0 20px;", fin)
    ft = spec["footer"]
    R += row(f"background:{INK};padding:36px 20px 30px;{F}color:{LIGHT};",
             (f'<img src="{b["logo_on_dark"]}" width="130" alt="{b["name"]}" style="display:block;width:130px;max-width:130px;height:auto;margin:0 auto 18px;border:0;">' if b.get("logo_on_dark") else "")
             + f'<a href="{ft["site_url"]}" style="display:inline-block;border:1.5px solid {SUB};border-radius:30px;padding:10px 22px;font:800 14px/18px {FONT};color:{LIGHT};text-decoration:none;">{ft["site_label"]}</a>'
             + (f'<div style="font:12px/18px {FONT};color:{MUTED};margin-top:16px;">{ft["note"]}</div>' if ft.get("note") else ""), al="center")
    return (f'<!doctype html><html lang="{spec.get("lang", "it")}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<meta name="color-scheme" content="light only"><title>{spec["title"]}</title></head>\n'
            f'<body style="margin:0;background:{PAGE};"><div style="display:none;max-height:0;overflow:hidden;">{spec["preheader"]}</div>\n'
            f'<table {T} style="width:100%;{TS}"><tr><td style="width:100%;text-align:center;vertical-align:top;padding:16px 0;">\n'
            f'<table {T} align="center" width="600" style="width:100%;max-width:600px;margin:0 auto;{TS}background:{BODY};">\n{R}</table></td></tr></table></body></html>')


if __name__ == "__main__":
    spec = json.load(open(sys.argv[1], encoding="utf-8"))
    html = build(spec)
    open(sys.argv[2], "w", encoding="utf-8").write(html)
    kb = len(html.encode()) / 1024
    print(f"{sys.argv[2]}: {kb:.1f} KB" + ("  WARNING: Gmail clips over ~100 KB incl. ESP code" if kb > 60 else ""))
    assert "src=\"" not in html.replace('src="https://', ""), "every <img> src must be a public https URL"
