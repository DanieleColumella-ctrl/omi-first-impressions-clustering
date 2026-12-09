import sys, os, pandas as pd
from PIL import Image, ImageDraw, ImageFont
csv, imgdir, out = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(out, exist_ok=True)
df = pd.read_csv(csv).set_index("stimulus")
F = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def font(p, s):
    try: return ImageFont.truetype(p, s)
    except Exception: return ImageFont.load_default()
SZ, PAD = 700, 60
KEYS = [("trustworthy", "affidabilità"), ("happy", "felicità"), ("outgoing", "estroversione"), ("dominant", "dominanza")]
PAIRS = [((515, 103), "donne"), ((122, 810), "uomini"), ((730, 839), "uomini_maturi"),
         ((513, 143), "donne_mature"), ((838, 119), "asiatiche"), ((750, 27), "ispaniche"),
         ((548, 345), "mediorientali")]
CL = {}
for (neg, pos), _ in PAIRS: CL[neg] = 0; CL[pos] = 1

def panel(pair, reveal, name):
    H = SZ + 2 * PAD + (330 if reveal else 120)
    g = Image.new("RGB", (2 * SZ + 3 * PAD, H), "white"); d = ImageDraw.Draw(g)
    for k, (lab, s) in enumerate(zip("AB", pair)):
        x = PAD + k * (SZ + PAD)
        im = Image.open(f"{imgdir}/{s}.jpg").convert("RGB").resize((SZ, SZ)); g.paste(im, (x, PAD))
        d.text((x, PAD + SZ + 20), f"Volto {lab}", font=font(FB, 54), fill="#12233a")
        if reveal:
            c = CL[s]; col = "#20a39e" if c == 1 else "#e07b6a"
            d.text((x + 300, PAD + SZ + 34), f"id {s} · cluster {c}", font=font(F, 34), fill=col)
            for j, (key, it) in enumerate(KEYS):
                v = df.loc[s, key]; y = PAD + SZ + 105 + j * 52
                d.text((x, y), f"{it}", font=font(F, 34), fill="#12233a")
                d.rectangle([x + 270, y + 8, x + 270 + 3.6 * v, y + 36], fill=col)
                d.text((x + 270 + 3.6 * v + 12, y), f"{v:.0f}", font=font(FB, 34), fill="#12233a")
    g.save(f"{out}/{name}")

for pair, tag in PAIRS:
    panel(pair, False, f"test_{tag}_domanda.png")
    panel(pair, True, f"test_{tag}_risposta.png")
    for s in pair:
        Image.open(f"{imgdir}/{s}.jpg").save(f"{out}/volto_{s}.jpg")

cols = ["trustworthy", "happy", "outgoing", "alert", "dominant", "attractive", "gender", "age", "white"]
t = df.loc[[i for p, _ in PAIRS for i in p], cols].round(1)
t.insert(0, "cluster", [CL[i] for i in t.index])
t.to_csv(f"{out}/punteggi.csv")
print(t.to_string())
