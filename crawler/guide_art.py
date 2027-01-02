"""Small inline-SVG and HTML figure builders for the career guides. No images to host: every figure is text,
so it scales, follows the light and dark theme (currentColor and the page's CSS variables) and is readable by search engines."""
import html

W = 720


def _e(s):
    return html.escape(str(s), quote=True)


def _wrap(text, n):
    words, lines, cur = str(text).split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > n and cur:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    if cur:
        lines.append(cur)
    return lines or [""]


def _fig(svg, caption, alt):
    return (f'<figure class="fig" role="img" aria-label="{_e(alt)}">{svg}<figcaption>{_e(caption)}</figcaption></figure>')


def flow(steps, caption, alt=None, per_row=4):
    """Boxes joined by arrows, wrapping to several rows. steps: [(title, small text)]"""
    rows = [steps[i:i + per_row] for i in range(0, len(steps), per_row)]
    bw, bh, gap = 150, 78, 28
    total_w = per_row * bw + (per_row - 1) * gap
    x0 = (W - total_w) / 2
    h = len(rows) * (bh + 34) + 6
    out = [f'<svg viewBox="0 0 {W} {h}" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="system-ui,sans-serif">',
           '<defs><marker id="ar" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="var(--hem)"/></marker></defs>']
    n = 0
    for r, row in enumerate(rows):
        y = 6 + r * (bh + 34)
        for c, (t, sub) in enumerate(row):
            x = x0 + c * (bw + gap)
            n += 1
            out.append(f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="10" fill="var(--paper)" stroke="var(--hem)" stroke-width="1.5"/>')
            out.append(f'<text x="{x + 12}" y="{y + 22}" font-size="13" font-weight="700" fill="var(--hem)">{n}. {_e(t)}</text>')
            for k, line in enumerate(_wrap(sub, 24)[:3]):
                out.append(f'<text x="{x + 12}" y="{y + 40 + k * 14}" font-size="11.5" fill="currentColor">{_e(line)}</text>')
            if c < len(row) - 1:
                out.append(f'<line x1="{x + bw + 3}" y1="{y + bh / 2}" x2="{x + bw + gap - 3}" y2="{y + bh / 2}" stroke="var(--hem)" stroke-width="1.6" marker-end="url(#ar)"/>')
        if r < len(rows) - 1:
            out.append(f'<line x1="{W / 2}" y1="{y + bh + 3}" x2="{W / 2}" y2="{y + bh + 28}" stroke="var(--hem)" stroke-width="1.6" stroke-dasharray="4 3" marker-end="url(#ar)"/>')
    out.append("</svg>")
    return _fig("".join(out), caption, alt or caption)


def ladder(levels, caption, alt=None):
    """A rising staircase. levels: [(title, small text)] from lowest to highest."""
    n = len(levels)
    bh, step = 46, 30
    h = n * step + bh - step + 16
    bw = W - (n - 1) * 34 - 20
    out = [f'<svg viewBox="0 0 {W} {h}" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="system-ui,sans-serif">']
    for i, (t, sub) in enumerate(levels):
        x = 10 + i * 34
        y = h - 8 - bh - i * step
        shade = 0.10 + 0.07 * i
        out.append(f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="8" fill="var(--hem)" fill-opacity="{shade:.2f}" stroke="var(--hem)" stroke-width="1.2"/>')
        out.append(f'<text x="{x + 14}" y="{y + 19}" font-size="13" font-weight="700" fill="currentColor">{_e(t)}</text>')
        out.append(f'<text x="{x + 14}" y="{y + 36}" font-size="11.5" fill="currentColor" fill-opacity="0.8">{_e(sub[:92])}</text>')
    out.append("</svg>")
    return _fig("".join(out), caption, alt or caption)


def bars(items, caption, unit="", alt=None):
    """Horizontal bars. items: [(label, number)]"""
    mx = max(v for _, v in items) or 1
    rh = 30
    h = len(items) * rh + 10
    out = [f'<svg viewBox="0 0 {W} {h}" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="system-ui,sans-serif">']
    for i, (lab, v) in enumerate(items):
        y = 6 + i * rh
        w = max(3, (W - 300) * v / mx)
        out.append(f'<text x="196" y="{y + 17}" font-size="12.5" text-anchor="end" fill="currentColor">{_e(lab[:34])}</text>')
        out.append(f'<rect x="206" y="{y + 3}" width="{w:.0f}" height="18" rx="4" fill="var(--hem)" fill-opacity="0.85"/>')
        out.append(f'<text x="{206 + w + 6:.0f}" y="{y + 17}" font-size="12" fill="currentColor">{v:,}{_e(unit)}</text>')
    out.append("</svg>")
    return _fig("".join(out), caption, alt or caption)


def timeline(items, caption, alt=None):
    """A horizontal timeline. items: [(when, what)]"""
    n = len(items)
    h = 150
    xs = [50 + i * (W - 100) / max(1, n - 1) for i in range(n)]
    out = [f'<svg viewBox="0 0 {W} {h}" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="system-ui,sans-serif">',
           f'<line x1="30" y1="62" x2="{W - 30}" y2="62" stroke="var(--hem)" stroke-width="3"/>']
    for i, (when, what) in enumerate(items):
        x = xs[i]
        out.append(f'<circle cx="{x:.0f}" cy="62" r="8" fill="var(--paper)" stroke="var(--hem)" stroke-width="3"/>')
        out.append(f'<text x="{x:.0f}" y="40" font-size="12.5" font-weight="700" text-anchor="middle" fill="var(--hem)">{_e(when)}</text>')
        for k, line in enumerate(_wrap(what, 15)[:4]):
            out.append(f'<text x="{x:.0f}" y="{86 + k * 14}" font-size="11.5" text-anchor="middle" fill="currentColor">{_e(line)}</text>')
    out.append("</svg>")
    return _fig("".join(out), caption, alt or caption)


def cards(cols, caption=""):
    """Side-by-side comparison cards. cols: [(title, [bullets])]"""
    body = "".join(f'<div><h4>{_e(t)}</h4><ul>{"".join(f"<li>{_e(b)}</li>" for b in bl)}</ul></div>' for t, bl in cols)
    cap = f"<figcaption>{_e(caption)}</figcaption>" if caption else ""
    return f'<figure class="fig"><div class="cmp">{body}</div>{cap}</figure>'


def callout(title, text):
    return f'<aside class="callout"><b>{_e(title)}</b><br>{text}</aside>'


def checklist(title, items):
    lis = "".join(f"<li>{i}</li>" for i in items)
    return f'<aside class="callout"><b>{_e(title)}</b><ul class="chk">{lis}</ul></aside>'
