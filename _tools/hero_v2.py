"""Replace the three-phone hero fan with one phone plus two floating cards (2026-12-11)."""
import re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
SV = lambda b: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + b + '</svg>'
BELL = SV('<path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10.3 21a1.94 1.94 0 0 0 3.4 0"/>')
CAM = SV('<path d="M14.5 4h-5L7 7H4a2 2 0 0 0-2 2v9a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V9a2 2 0 0 0-2-2h-3z"/><circle cx="12" cy="13" r="3.5"/>')
T = {
  "index.html": ("en", "FreshGarant home screen with What's for dinner tonight?", ("Chicken breast", "Expires tomorrow · reminder"), ("3 dinners, 1 photo", "Using what expires first")),
  "nl/index.html": ("nl", "FreshGarant-startscherm met Wat eet ik vanavond?", ("Kipfilet", "Morgen over datum · herinnering"), ("3 diners, 1 foto", "Met wat het eerst op moet")),
}
for f, (lang, alt, a, b) in T.items():
    p = ROOT / f; s = p.read_text(encoding="utf-8")
    new = (f'<div class="hx-solo">\n'
           f'        <img width="610" height="1289" src="/assets/devices/{lang}/home.webp?v=2026110501" alt="{alt}" fetchpriority="high" />\n'
           f'        <div class="hx-float hx-f1" aria-hidden="true"><span class="fi">{BELL}</span><span><strong>{a[0]}</strong><span class="sub">{a[1]}</span></span></div>\n'
           f'        <div class="hx-float hx-f2" aria-hidden="true"><span class="fi">{CAM}</span><span><strong>{b[0]}</strong><span class="sub">{b[1]}</span></span></div>\n'
           f'      </div>')
    s2, n = re.subn(r'<div class="hero-triptych".*?</div>\s*</div>\s*</div>\s*</div>', lambda m: new + "\n    </div>\n  </div>", s, count=1, flags=re.S)
    assert n == 1, f
    s2 = re.sub(r'/assets/css/global\.css\?v=\w+', '/assets/css/global.css?v=2026121101', s2)
    p.write_text(s2, encoding="utf-8", newline="\n"); print("wrote", f)
