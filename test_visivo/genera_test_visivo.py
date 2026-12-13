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
# (volto A del cluster 0, volto B del cluster 1), descrizione (genere, età ed etnia percepiti)
PAIRS = [((515, 103), "donne, circa 26 anni"), ((513, 143), "donne, circa 45 anni"),
         ((122, 810), "uomini, circa 28 anni"), ((730, 839), "uomini, circa 51 anni"),
         ((838, 119), "donne asiatiche, circa 30 anni"), ((750, 27), "donne ispaniche, circa 33 anni"),
         ((548, 345), "uomini mediorientali, circa 40 anni")]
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

for n, (pair, _) in enumerate(PAIRS, 1):
    panel(pair, False, f"coppia{n}_domanda.png")
    panel(pair, True, f"coppia{n}_risposta.png")

# panoramica di tutte le coppie
FW, GAP, M, ROW = 260, 10, 20, 340
W = 2 * (2 * FW + GAP) + 3 * M + 20
g = Image.new("RGB", (W, M + ROW * ((len(PAIRS) + 1) // 2) + 20), "white"); d = ImageDraw.Draw(g)
for n, (pair, desc) in enumerate(PAIRS):
    x0 = M + (n % 2) * (2 * FW + GAP + M + 20); y0 = M + (n // 2) * ROW
    d.text((x0, y0), f"{n + 1}. {desc}", font=font(FB, 23), fill="#12233a")
    for k, s in enumerate(pair):
        x = x0 + k * (FW + GAP)
        im = Image.open(f"{imgdir}/{s}.jpg").convert("RGB").resize((FW, FW)).crop((0, 0, FW, 226))
        g.paste(im, (x, y0 + 32))
        col = "#20a39e" if CL[s] == 1 else "#e07b6a"
        d.rectangle([x, y0 + 258, x + FW, y0 + 292], fill=col)
        d.text((x + 8, y0 + 262), f"id {s}  affidabilità {df.loc[s, 'trustworthy']:.0f}", font=font(F, 21), fill="white")
g.save(f"{out}/tutte_le_coppie.png")

cols = ["trustworthy", "happy", "outgoing", "alert", "dominant", "attractive", "gender", "age", "white"]
t = df.loc[[i for p, _ in PAIRS for i in p], cols].round(1)
t.insert(0, "cluster", [CL[i] for i in t.index])
t.to_csv(f"{out}/punteggi.csv")
print(t.to_string())
