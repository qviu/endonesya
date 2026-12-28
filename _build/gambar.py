# Ilustrasi SVG gaya poster wisata, satu adegan per tujuan. Kanvas 800 x 600, cahaya dari kanan atas.
import random, math
W, H = 800, 600
_n = [0]
def uid(p="g"):
    _n[0] += 1; return f"{p}{_n[0]}"
def f(x): return f"{x:.0f}"
def P(d, c, extra=""): return f'<path d="{d}" fill="{c}"{" "+extra if extra else ""}/>'
def R(x, y, w, h, c, extra=""): return f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="{c}"{" "+extra if extra else ""}/>'
def C(x, y, r, c, extra=""): return f'<circle cx="{f(x)}" cy="{f(y)}" r="{r:.1f}" fill="{c}"{" "+extra if extra else ""}/>'
def E(x, y, a, b, c, extra=""): return f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(a)}" ry="{f(b)}" fill="{c}"{" "+extra if extra else ""}/>'
def G(s, x=0, y=0, k=1, flip=False): return f'<g transform="translate({f(x)} {f(y)}) scale({-k if flip else k} {k})">{s}</g>'
def grad(a, b, x=0, y=0, w=None, h=None, mid=None):
    i = uid(); w = w or W; h = h or H
    m = f'<stop offset=".45" stop-color="{mid}"/>' if mid else ""
    return f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop stop-color="{a}"/>{m}<stop offset="1" stop-color="{b}"/></linearGradient>' + R(x, y, w, h, f"url(#{i})")
def langit(a, b, sx=None, sy=150, sr=46, sc="#fff3c4"):
    s = grad(a, b)
    if sx is not None: s += C(sx, sy, sr*2.1, sc, 'opacity=".18"') + C(sx, sy, sr*1.5, sc, 'opacity=".25"') + C(sx, sy, sr, sc)
    return s
def awan(x, y, k, c="#fff", o=.85):
    return f'<g opacity="{o}">' + G(P("M0 0c4-18 26-24 40-12 8-26 50-28 60-2 18-10 40 0 40 14z", c), x, y, k) + '</g>'
def punggung(seed, y, amp, c, n=7, x0=0, x1=None, bawah=None):
    x1 = x1 or W; bawah = bawah or H
    r = random.Random(seed); xs = [x0 + (x1-x0)*i/n for i in range(n+1)]
    ys = [y - r.random()*amp for _ in xs]
    if x0 > 0: ys[0] = bawah
    if x1 < W: ys[-1] = bawah
    d = f"M{f(x0)} {f(bawah)}V{f(ys[0])}"
    for i in range(n):
        m = (xs[i]+xs[i+1])/2
        d += f"C{f(m)} {f(ys[i])} {f(m)} {f(ys[i+1])} {f(xs[i+1])} {f(ys[i+1])}"
    return P(d + f"V{f(bawah)}z", c)
def gunungapi(cx, dasar, lebar, tinggi, c, gelap, kawah=.13, asap=None):
    k = lebar*kawah/2; t = dasar - tinggi; L = lebar/2; s = ""
    if asap:
        for dx, dy, r in ((0, -18, 20), (18, -48, 28), (46, -86, 36), (90, -118, 42), (146, -134, 34)):
            s += C(cx+dx*lebar/500, t+dy*lebar/500, r*lebar/500, asap, 'opacity=".9"')
    s += P(f"M{f(cx-L)} {f(dasar)}C{f(cx-L*.5)} {f(dasar-tinggi*.18)} {f(cx-L*.28)} {f(dasar-tinggi*.6)} {f(cx-k)} {f(t)}Q{f(cx)} {f(t+tinggi*.07)} {f(cx+k)} {f(t)}C{f(cx+L*.28)} {f(dasar-tinggi*.6)} {f(cx+L*.5)} {f(dasar-tinggi*.18)} {f(cx+L)} {f(dasar)}z", c)
    s += P(f"M{f(cx-L)} {f(dasar)}C{f(cx-L*.5)} {f(dasar-tinggi*.18)} {f(cx-L*.28)} {f(dasar-tinggi*.6)} {f(cx-k)} {f(t)}L{f(cx-k*.2)} {f(t+tinggi*.05)}C{f(cx-L*.12)} {f(dasar-tinggi*.6)} {f(cx-L*.02)} {f(dasar-tinggi*.42)} {f(cx-L*.16)} {f(dasar-tinggi*.24)}C{f(cx-L*.1)} {f(dasar-tinggi*.14)} {f(cx-L*.22)} {f(dasar-tinggi*.06)} {f(cx-L*.1)} {f(dasar)}z", gelap)
    return s
def laut(y, a, b, kilau="#fff", seed=1, h=None, n=26, mid=None):
    h = h or H-y; r = random.Random(seed); s = grad(a, b, 0, y, W, h, mid)
    for _ in range(n):
        t = r.random(); yy = y+6+t*t*(h-12); w = 14+t*70; x = r.random()*W
        s += f'<path d="M{f(x)} {f(yy)}q{f(w/4)} {-2-t*4:.1f} {f(w/2)} 0t{f(w/2)} 0" fill="none" stroke="{kilau}" stroke-width="{1+t*2:.1f}" stroke-linecap="round" opacity="{.25+t*.35:.2f}"/>'
    return s
def palem(x, y, h, c="#123d36", miring=30, daun="#1b5a48"):
    tx, ty = x+miring, y-h
    s = f'<path d="M{f(x)} {f(y)}Q{f(x+miring*.1)} {f(y-h*.6)} {f(tx)} {f(ty)}" fill="none" stroke="{c}" stroke-width="{f(h*.045+2)}" stroke-linecap="round"/>'
    for i, a in enumerate((200, 165, 230, 320, 350, 15, 285)):
        L = h*.42; ra = math.radians(a); ex = tx+math.cos(ra)*L; ey = ty+math.sin(ra)*L*.55+L*.22
        mx = tx+math.cos(ra)*L*.55; my = ty+math.sin(ra)*L*.7-L*.18
        s += P(f"M{f(tx)} {f(ty)}Q{f(mx)} {f(my)} {f(ex)} {f(ey)}Q{f(mx)} {f(my+L*.22)} {f(tx)} {f(ty)}z", daun if i % 2 else c)
    return s
def pohon(x, y, r, a, b2, batang="#3b2a22"):
    return R(x-r*.09, y-r*.9, r*.18, r*.9, batang)+C(x, y-r*1.45, r, a)+C(x-r*.65, y-r*1.05, r*.62, a)+C(x+r*.7, y-r*1.1, r*.62, b2)+C(x+r*.25, y-r*1.7, r*.6, b2)
def rimba(seed, y, a, b2, n=16, r0=26, r1=52):
    r = random.Random(seed); s = ""
    for i in range(n):
        x = W*(i+.5)/n + r.uniform(-14, 14); rr = r.uniform(r0, r1)
        s += C(x, y-rr*.4, rr, a if i % 2 else b2) + C(x+rr*.3, y-rr*.75, rr*.55, b2 if i % 2 else a, 'opacity=".75"')
    return s + R(0, y-4, W, H-y+4, a)
def rumput(seed, y, c, n=60):
    r = random.Random(seed); d = ""
    for _ in range(n):
        x = r.random()*W; h = r.uniform(14, 40); d += f"M{f(x-4)} {f(y+12)}Q{f(x)} {f(y-h*.4)} {f(x+r.uniform(-8,8))} {f(y-h)}Q{f(x+3)} {f(y-h*.3)} {f(x+4)} {f(y+12)}z"
    return P(d, c)+R(0, y+4, W, H-y, c)
def burung(x, y, k, c="#17323a"): return G(f'<path d="M0 0q8-10 16 0q8-10 16 0" fill="none" stroke="{c}" stroke-width="3" stroke-linecap="round"/>', x, y, k)

# --- benda
def pinisi(x, y, k, layar="#fff6e6", bayang="#f2c9a6", lambung="#3a1f24"):
    s = "".join(f'<path d="{d}" stroke="#3a1f24" stroke-width="3" fill="none"/>' for d in ("M70 0V-150", "M150 0V-136", "M210-10L262-30"))
    s += P("M66-146Q20-90 14-14L66-10z", bayang)+P("M74-150Q134-90 140-14L74-10z", layar)+P("M146-132Q118-80 118-16L146-12z", bayang)+P("M154-134Q204-80 208-16L154-12z", layar)+P("M212-20L160-126Q224-74 258-32z", layar)
    s += P("M-6-8Q40 6 110 4T262-26Q246 26 200 34H34Q4 24-6-8z", lambung)+P("M-4 0Q40 14 110 12T256-14L252-6Q180 18 110 20T0 10z", "#ffc928")
    return G(s, x, y, k)
def perahu(x, y, k, c="#e4572e", atap="#fff6e6"):
    s = P("M0 0Q60 16 150 0Q142 26 120 28H30Q8 24 0 0z", c)+P("M2 4Q60 20 148 4l-2 7Q60 26 5 11z", "#fff6e6")
    if atap: s += R(42, -26, 5, 30, "#3a1f24")+R(104, -26, 5, 30, "#3a1f24")+P("M34-26Q75-42 118-26v6H34z", atap)
    return G(s, x, y, k)
def jukung(x, y, k, layar="#ffc928"):
    s = P("M0 0Q70 18 150-6Q140 18 110 20H34Q10 16 0 0z", "#fff6e6")+R(72, -92, 4, 98, "#3a1f24")+P("M74-96L136-10Q100-22 74-10z", layar)+P("M72-88L30-14Q52-20 72-12z", "#fff6e6")
    s += '<path d="M20 28H140" stroke="#3a1f24" stroke-width="4" stroke-linecap="round"/><path d="M50 14V28M108 12V28" stroke="#3a1f24" stroke-width="3"/>'
    return G(s, x, y, k)
def stupa(x, y, k, a="#8a6f63", b2="#5e4a47", t="#b59680"):
    s = R(-62, -14, 124, 14, b2)+R(-54, -26, 108, 13, a)+P("M-48-26C-52-86-28-112 0-114C28-112 52-86 48-26z", a)+P("M-48-26C-52-86-28-112 0-114C-22-96-26-60-22-26z", b2)
    for r, n in ((-44, 5), (-64, 5), (-84, 3)):
        for i in range(n):
            s += G(P("M0-8L7 0L0 8L-7 0z", "#33282c"), (i-(n-1)/2)*(17 if n == 5 else 18), r)
    return G(s+R(-14, -126, 28, 14, a)+R(-6, -166, 12, 42, a)+R(1, -166, 5, 42, t)+P("M20-112C40-100 50-70 47-32L42-32C44-70 36-96 20-112z", t), x, y, k)
def candi(x, y, k, a="#7d5a5c", b2="#523a45", t="#b98672"):
    s = ""
    w = 120; yy = 0
    for i, (ww, hh) in enumerate(((150, 26), (124, 22), (96, 74), (108, 12), (84, 28), (92, 9), (66, 26), (74, 8), (48, 24), (54, 7), (30, 22))):
        s += R(-ww/2, yy-hh, ww, hh, a)+R(-ww/2, yy-hh, ww*.42, hh, b2)+R(ww/2-ww*.1, yy-hh, ww*.1, hh, t)
        if i in (3, 5, 7, 9):
            for sx in (-1, 1): s += P(f"M{f(sx*ww/2-6)} {f(yy-hh)}q6-20 12 0z", a if sx > 0 else b2)
        yy -= hh
    s += P(f"M-15 {f(yy)}C-15 {f(yy-20)}-5 {f(yy-26)} 0 {f(yy-46)}C5 {f(yy-26)} 15 {f(yy-20)} 15 {f(yy)}z", a)
    s += P("M-16-26V-82Q0-104 16-82V-26z", "#2a1d28")+P("M-34 0L-20-48H20L34 0z", b2)+P("M-20 0L-13-46H13L20 0z", t, 'opacity=".55"')
    return G(s, x, y, k)
def meru(x, y, k, tingkat=11, a="#2b2430", emas="#ffc928", dinding="#b5482f"):
    s = R(-44, -18, 88, 18, "#8f8a86")+R(-34, -30, 68, 12, "#b9b2aa")+R(-26, -62, 52, 32, dinding)+R(-7, -56, 14, 26, "#3a1f24")
    y0 = -58
    for i in range(tingkat):
        w = 58-i*(40/tingkat); s += P(f"M{f(-w)} {f(y0)}Q{f(-w*.5)} {f(y0-6)} {f(-w*.42)} {f(y0-19)}H{f(w*.42)}Q{f(w*.5)} {f(y0-6)} {f(w)} {f(y0)}z", a)+P(f"M{f(w*.1)} {f(y0)}L{f(w*.1)} {f(y0-19)}H{f(w*.42)}Q{f(w*.5)} {f(y0-6)} {f(w)} {f(y0)}z", "#4a3f4c")
        y0 -= 21
    return G(s+P(f"M-5 {y0+4}L0 {y0-18}L5 {y0+4}z", emas), x, y, k)
def tongkonan(x, y, k, atap="#5b2b22", dinding="#a8332a"):
    s = "".join(R(i, -50, 9, 50, "#3a1f24") for i in (-62, -36, -8, 20, 48))+R(-74, -112, 144, 62, dinding)
    for i in range(6): s += R(-70+i*24, -106, 15, 22, "#1f1a1d")+R(-68+i*24, -100, 11, 5, "#ffc928")+R(-70+i*24, -78, 15, 20, "#fff6e6", 'opacity=".85"')
    s += P("M-176-214Q-100-150 0-146T176-214Q150-120 84-104H-84Q-150-120-176-214z", atap)+P("M-176-214Q-100-150 0-146T176-214L170-200Q90-134 0-132T-170-200z", "#8a4a35")
    return G(s+R(-120, -146, 7, 146, "#3a1f24")+R(113, -146, 7, 146, "#3a1f24"), x, y, k)
def gadang(x, y, k, atap="#2f2430", dinding="#a8332a"):
    s = "".join(R(i, -34, 8, 34, "#3a1f24") for i in range(-120, 121, 34))+P("M-138-92H138L128-34H-128z", dinding)
    for i in range(8): s += R(-116+i*30, -80, 17, 26, "#ffc928" if i % 3 == 1 else "#fff6e6", 'opacity=".9"')
    s += P("M-172-196Q-130-126-92-122Q-104-150-104-176Q-70-124-30-120Q-40-150-34-172Q-14-136 0-134Q14-136 34-172Q40-150 30-120Q70-124 104-176Q104-150 92-122Q130-126 172-196Q168-104 142-88H-142Q-168-104-172-196z", atap)
    return G(s, x, y, k)
def niang(x, y, k, a="#7a6350", b2="#54443f", t="#a88a69"):
    s = P("M-96 0Q-70-30-46-90Q-24-150 0-190Q24-150 46-90Q70-30 96 0Q0 16-96 0z", a)+P("M-96 0Q-70-30-46-90Q-24-150 0-190Q-14-120-22-60T-34 7Q-70 6-96 0z", b2)+P("M0-190Q24-150 46-90Q70-30 96 0L80 3Q50-40 34-92T0-190z", t)
    for h in (50, 100): s += f'<path d="M{f(-70+h*.35)} {-h}Q0 {-h+12} {f(70-h*.35)} {-h}" fill="none" stroke="{b2}" stroke-width="3" opacity=".7"/>'
    return G(s+P("M-13 8V-26Q0-38 13-26V8z", "#241c20")+R(-3, -210, 6, 26, "#3a1f24"), x, y, k)
def rumahsumba(x, y, k, a="#8b6b4a", b2="#5c4638"):
    s = "".join(R(i, -30, 7, 30, "#3a1f24") for i in (-74, -40, -4, 34, 68))+P("M-104-34Q-60-64-34-84L-20-196H20L34-84Q60-64 104-34z", a)+P("M-104-34Q-60-64-34-84L-20-196H-6L-10-84Q-26-60-40-34z", b2)
    return G(s+R(-24, -202, 48, 8, "#3a1f24")+R(-26, -216, 5, 16, "#3a1f24")+R(21, -216, 5, 16, "#3a1f24"), x, y, k)
def rumahair(x, y, k, dinding="#e4572e", atap="#5b3a35"):
    s = "".join(R(i, -10, 5, 44, "#3a1f24") for i in (-46, -16, 14, 42))+R(-54, -14, 108, 7, "#6b4a3c")+R(-44, -54, 88, 40, dinding)+R(-10, -44, 18, 30, "#3a1f24")+R(18, -42, 16, 14, "#fff6e6")+R(-36, -42, 16, 14, "#fff6e6")
    return G(s+P("M-58-50L-34-88H34L58-50z", atap)+P("M10-50L6-88H34L58-50z", "#7d544a"), x, y, k)
def karst(x, y, w, h, hijau="#2f7d4f", gelap="#1c5a44", batu="#d9c7a6"):
    a, z = x-w/2, x+w/2
    s = P(f"M{f(a+w*.1)} {f(y)}C{f(a-w*.03)} {f(y-h*.3)} {f(a)} {f(y-h*.95)} {f(x)} {f(y-h)}C{f(z+w*.02)} {f(y-h*.96)} {f(z+w*.03)} {f(y-h*.3)} {f(z-w*.1)} {f(y)}z", hijau)
    s += P(f"M{f(a+w*.1)} {f(y)}C{f(a-w*.03)} {f(y-h*.3)} {f(a)} {f(y-h*.95)} {f(x)} {f(y-h)}C{f(x-w*.2)} {f(y-h*.7)} {f(x-w*.02)} {f(y-h*.4)} {f(x-w*.16)} {f(y)}z", gelap)
    s += P(f"M{f(a+w*.1)} {f(y)}Q{f(a+w*.05)} {f(y-h*.14)} {f(a+w*.03)} {f(y-h*.22)}Q{f(x)} {f(y-h*.06)} {f(z-w*.03)} {f(y-h*.24)}Q{f(z-w*.05)} {f(y-h*.14)} {f(z-w*.1)} {f(y)}z", batu)
    return s+E(x, y+3, w*.44, 5, "#fff", 'opacity=".45"')
def penyu(x, y, k, a="#6f8f3a", b2="#3f5f34"):
    s = P("M-6-18Q-46-70-86-64Q-66-30-24-4z", b2)+P("M10 20Q-10 60-40 70Q-34 36-14 14z", b2)+P("M58-4Q92-4 96-10Q86 14 56 10z", b2)+E(0, 0, 62, 36, a)+E(-78, -2, 20, 15, "#a8b56a")+C(-86, -6, 2.6, "#17323a")
    for px, py in ((-26, -8), (0, -14), (27, -8), (-12, 13), (15, 13)): s += G(P("M-12 0L-6-10H6L12 0L6 10H-6z", b2), px, py)
    return G(s, x, y, k)
def manta(x, y, k, c="#17323a", t="#2f5b66"):
    s = P("M0-30Q-40-40-130-6Q-60 0-24 34L0 44L24 34Q60 0 130-6Q40-40 0-30z", c)+P("M0-30Q40-40 130-6Q60-6 0 10z", t)+P("M-14-32Q-22-54-10-58L-4-32zM14-32Q22-54 10-58L4-32z", c)+'<path d="M0 42Q6 90-10 130" fill="none" stroke="#17323a" stroke-width="4" stroke-linecap="round"/>'
    return G(s, x, y, k)
def ikan(x, y, k, c="#ffc928", d="#17323a", flip=False):
    return G(P("M0 0Q24-22 54 0Q24 22 0 0zM50 0L72-14V14z", c)+P("M22-10Q28 0 22 10L30 9Q36 0 30-9z", d)+C(10, -2, 2.4, d), x, y, k, flip)
def karang(seed, y, warna, n=16, mn=40, mx=120):
    r = random.Random(seed); s = ""
    for i in range(n):
        x = W*(i+.5)/n+r.uniform(-16, 16); h = r.uniform(mn, mx); c = warna[i % len(warna)]; j = i % 4
        if j == 0:
            for a in (-34, -16, 0, 18, 36):
                ra = math.radians(a); s += f'<path d="M{f(x)} {f(y)}Q{f(x+math.sin(ra)*h*.3)} {f(y-h*.6)} {f(x+math.sin(ra)*h)} {f(y-math.cos(ra)*h)}" fill="none" stroke="{c}" stroke-width="{f(h*.11)}" stroke-linecap="round"/>'
        elif j == 1: s += E(x, y, h*.55, h*.5, c)+f'<path d="M{f(x-h*.4)} {f(y-h*.16)}q{f(h*.2)} {f(-h*.18)} {f(h*.4)} 0t{f(h*.4)} 0" fill="none" stroke="#fff" stroke-width="3" opacity=".3"/>'
        elif j == 2: s += R(x-h*.05, y-h*.6, h*.1, h*.6, c)+P(f"M{f(x-h*.6)} {f(y-h*.66)}Q{f(x)} {f(y-h*.36)} {f(x+h*.6)} {f(y-h*.66)}Q{f(x)} {f(y-h*.8)} {f(x-h*.6)} {f(y-h*.66)}z", c)
        else:
            for a in (-1, 0, 1): s += f'<path d="M{f(x+a*h*.22)} {f(y)}V{f(y-h*(.8 if a else 1))}" stroke="{c}" stroke-width="{f(h*.17)}" stroke-linecap="round"/>'
    return s
def bawahlaut(a, b2, seed, warna, dasar="#0c3f55", isi="", sinar=True):
    s = grad(a, b2)
    if sinar: s += "".join(P(f"M{x} 0L{x+w} 0L{x+w-120} 600L{x-190} 600z", "#fff", 'opacity=".07"') for x, w in ((240, 60), (380, 110), (580, 50), (700, 90)))
    r = random.Random(seed)
    s += punggung(seed, 470, 90, dasar, 6)
    s += karang(seed+4, 540, [dasar, "#155a6e"], 12, 60, 140) + isi + karang(seed, 602, warna, 13, 50, 130)
    return s+"".join(C(r.random()*W, r.random()*420, r.uniform(2, 6), "#fff", 'opacity=".3"') for _ in range(16))
def komodo(x, y, k, c="#4a4038", t="#75645047"):
    s = P("M-210 6Q-150-10-96-26Q-60-52-6-52Q44-54 74-40Q104-60 132-58Q160-56 170-44Q166-34 138-32Q118-16 92-10L100 14H118Q120 22 112 22H86L70-4Q20 6-28 0L-38 18H-20Q-18 24-26 24H-54L-52-4Q-120-4-210 6z", c)+P("M-96-26Q-60-52-6-52Q44-54 74-40Q104-60 132-58Q150-57 160-50Q110-48 84-30Q20-42-40-32z", "#7b6a57")
    return G(s+C(142, -48, 3, "#ffc928")+'<path d="M170-42q14 2 20-4m-20 4q14 4 20 8" stroke="#e4572e" stroke-width="2.5" fill="none"/>', x, y, k)
def orangutan(x, y, k):
    a, d = "#c4511f", "#8f3518"
    s = P("M-14-60Q-40-120-34-196L-14-198Q-14-130 18-82z", d)+P("M20-70Q70-90 96-190L114-184Q104-80 46-36z", a)+E(8, -20, 46, 58, a)+P("M-34-20Q-42 40-2 40Q-22 6-14-50z", d)+C(2, -88, 33, a)+E(-2, -84, 21, 23, "#5a3b33")+E(-3, -76, 13, 10, "#8b6355")+C(-9, -92, 3, "#17120f")+C(6, -92, 3, "#17120f")
    s += P("M-26 24Q-60 40-50 74L-32 74Q-30 52-4 42z", d)+P("M34 20Q62 40 46 76L28 74Q36 50 14 40z", a)
    return G(s, x, y, k)
def benteng(x, y, k):
    s = P("M-190 0L-176-74H176L190 0z", "#c99c72")+P("M-190 0L-176-74H-40L-60 0z", "#8d6455")
    for t in (-160, -56, 56, 160): s += R(t-26, -122, 52, 122, "#c99c72" if t > 0 else "#a67a5f")+R(t-30, -132, 60, 12, "#e3bd90")+R(t-5, -96, 10, 18, "#3a2a30")
    return G(s+P("M-16 0V-36Q0-56 16-36V0z", "#3a2a30"), x, y, k)
def jamgadang(x, y, k):
    s = R(-56, -30, 112, 30, "#d8d0c4")+R(-36, -200, 72, 172, "#fff6e6")+R(-36, -200, 26, 172, "#e0c9b4")+R(-44, -112, 88, 8, "#c4511f")+R(-46, -206, 92, 10, "#c4511f")+C(2, -162, 25, "#17323a")+C(2, -162, 21, "#fff")
    s += '<path d="M2-162V-177M2-162L12-156" stroke="#17323a" stroke-width="3" stroke-linecap="round"/>'+R(-8, -92, 16, 26, "#3a1f24")+R(-10, -54, 20, 26, "#3a1f24")
    return G(s+P("M-60-248Q-44-212 0-212T60-248Q54-206 42-204H-42Q-54-206-60-248zM-34-272Q-20-230 0-230T34-272Q30-212 0-212T-34-272z", "#2f2430"), x, y, k)
def mercusuar(x, y, k):
    s = P("M-22 0L-14-170H14L22 0z", "#fffaf0")+P("M-22 0L-14-170H-4L-6 0z", "#d5dfe0")+R(-20, -178, 40, 9, "#17323a")+R(-11, -200, 22, 24, "#ffc928")+P("M-15-200Q0-224 15-200z", "#17323a")
    return G(s+R(-6, -24, 12, 24, "#17323a")+R(-4, -120, 8, 12, "#17323a")+R(-4, -76, 8, 12, "#17323a"), x, y, k)
def granit(x, y, w, h, a="#cdbfb2", d="#9a8b86"):
    return P(f"M{f(x-w/2)} {f(y)}C{f(x-w*.6)} {f(y-h*.7)} {f(x-w*.24)} {f(y-h*1.04)} {f(x+w*.08)} {f(y-h)}C{f(x+w*.5)} {f(y-h*.92)} {f(x+w*.58)} {f(y-h*.3)} {f(x+w/2)} {f(y)}z", a)+P(f"M{f(x-w/2)} {f(y)}C{f(x-w*.6)} {f(y-h*.7)} {f(x-w*.24)} {f(y-h*1.04)} {f(x+w*.08)} {f(y-h)}C{f(x-w*.2)} {f(y-h*.7)} {f(x-w*.02)} {f(y-h*.3)} {f(x-w*.16)} {f(y)}z", d)
def sawah(y0, seed, warna, garis="#e9f3b0"):
    s = ""; n = 8
    for i in range(n):
        y = y0+(H-y0)*(i/n)**1.25; c = warna[i % len(warna)]; q = 26+i*7
        a = 1 if i % 2 else -1
        d = f"M0 {f(y+a*q*.4)}C{f(200)} {f(y-q)} {f(330)} {f(y+q*.7)} {f(520)} {f(y)}S{f(720)} {f(y-q*.6)} 800 {f(y+q*.3)}"
        s += P(d+"V600H0z", c)+f'<path d="{d}" fill="none" stroke="{garis}" stroke-width="{2+i*.5:.1f}" opacity=".75"/>'
    return s
def tangga(x, y, n, w, c): return "".join(R(x-w/2-i*w*.03, y+i*9, w*(1+i*.06), 5, c) for i in range(n))

FAJAR = ("#ff8a66", "#ffe2a8"); PAGI = ("#6cc7d8", "#fdf0cf"); SIANG = ("#2fa9c9", "#c9eef0"); SENJA = ("#c43f5f", "#ffb765"); KABUT = ("#8fc3c4", "#f6efd9")
KAR = ["#ff6f59", "#ffc928", "#e8447a", "#f59b4c", "#7ad0c0"]
def mk():
    A = {}
    A["sabang"] = langit(*SENJA, 560, 250, 50)+punggung(3, 334, 60, "#8d3f63", 6)+laut(320, "#ef8a6a", "#1b5f7c", "#ffe2a8", 3, mid="#a2507a")+punggung(9, 400, 110, "#1b5a48", 5, 0, 330, 440)+E(120, 441, 190, 5, "#ffe2a8")+perahu(430, 455, 1.05)+P("M430 600Q560 520 800 510V600z", "#f7cf94")+palem(660, 560, 230, miring=-60)+palem(735, 580, 280, miring=-40)
    A["bukit-lawang"] = langit("#a9d9b0", "#f3f2c4")+punggung(5, 250, 110, "#6fae7a", 6)+rimba(2, 330, "#3a8558", "#4d9c62")+P("M330 600C360 520 300 470 400 410C470 370 430 350 470 330H520C510 370 560 400 510 450C460 510 560 540 560 600z", "#8fd3cf")+rimba(8, 470, "#1f5f45", "#2c7650", 0)+P("M0 470Q200 440 330 600H0z", "#1b5140")+P("M800 440Q640 470 560 600H800z", "#1f5f45")+'<path d="M-10 70C200 150 520 110 810 40" fill="none" stroke="#3b2a22" stroke-width="22" stroke-linecap="round"/>'+orangutan(330, 330, 1.12)+"".join(P(f"M{x} {y}q40-46 96-30q-30 44-96 30z", c) for x, y, c in ((-10, 150, "#1b5140"), (60, 60, "#2c7650"), (610, 110, "#1b5140"), (690, 60, "#2c7650"), (560, 70, "#3a8558"), (180, 90, "#1f5f45")))
    A["toba"] = langit(*PAGI, 620, 130, 40)+awan(90, 120, 1.2)+punggung(11, 300, 150, "#7fb5b4", 5)+punggung(12, 320, 90, "#4d9290", 7)+laut(312, "#6cc2cc", "#0f6f86", seed=6)+punggung(14, 420, 60, "#2f7d5b", 5, 420, 800, 450)+perahu(500, 480, .8, "#fff6e6", "#e4572e")+P("M0 600V470Q180 440 420 540L480 600z", "#3f8f4f")+tongkonan(205, 520, .95, "#4a2a2c", "#a8332a")+palem(40, 540, 170, miring=-14)
    A["bukittinggi"] = langit(*FAJAR, 150, 160, 40)+gunungapi(590, 420, 620, 250, "#c1607a", "#8f4668", asap="#fff0d8")+gunungapi(180, 430, 520, 180, "#a04f70", "#7a3b62")+punggung(21, 440, 40, "#5a7f5a", 8)+rimba(5, 500, "#2f6b4c", "#3f8257", 15, 18, 36)+gadang(170, 520, .95)+gadang(655, 530, .75)+jamgadang(410, 556, 1.35)+R(0, 552, W, 60, "#f2b97e")
    A["belitung"] = langit(*SIANG, 130, 110, 38)+awan(470, 110, 1.3)+awan(250, 180, .8)+laut(300, "#4fc3cf", "#a9ecdf", seed=9)+punggung(4, 318, 24, "#3f8f6a", 3, 520, 760, 322)+mercusuar(640, 306, .85)+granit(130, 470, 300, 230)+granit(300, 490, 170, 120, "#dccfc1", "#a99a92")+granit(700, 520, 260, 190)+granit(560, 530, 130, 80, "#dccfc1", "#a99a92")+P("M0 600V540Q240 480 460 540T800 530V600z", "#fff1d0")+palem(70, 560, 250, miring=50)
    A["jakarta"] = langit("#ffb36b", "#ffe9bd", 650, 150, 42)+"".join(R(x, y, w, 330-y, "#e99a72") for x, y, w in ((40, 170, 50), (110, 120, 40), (180, 200, 70), (560, 150, 46), (620, 210, 60), (720, 130, 44)))+R(0, 320, W, 200, "#f0c08a")+R(90, 270, 620, 220, "#fffaf0")+R(90, 270, 180, 220, "#ecd9c4")+P("M70 272L130 196H670L730 272z", "#b5482f")+P("M70 272L130 196H300L270 272z", "#8f3626")+P("M320 272L400 200L480 272z", "#fffaf0")+R(376, 128, 48, 74, "#fffaf0")+R(376, 128, 17, 74, "#ecd9c4")+P("M366 130Q400 60 434 130z", "#2f5b52")+R(398, 56, 4, 30, "#3a1f24")+"".join(R(x, y, 26, 48, "#2f5b52") for y in (296, 390) for x in (118, 174, 230, 296, 480, 546, 602, 658))+R(340, 380, 120, 110, "#ecd9c4")+P("M372 490V430Q400 400 428 430V490z", "#5b2b22")+R(0, 488, W, 112, "#d98f63")+"".join(f'<path d="M{400+(i-7)*30} 488L{400+(i-7)*92} 600" stroke="#c0754f" stroke-width="2"/>' for i in range(15))+"".join(G(f'<circle cx="0" cy="0" r="22" fill="none" stroke="{c}" stroke-width="5"/><circle cx="62" cy="0" r="22" fill="none" stroke="{c}" stroke-width="5"/><path d="M0 0L18-34H50L62 0M18-34L34 0H0M34 0L50-34L46-46H60M12-38H26" fill="none" stroke="{c}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>', x, 560) for x, c in ((130, "#e4447a"), (240, "#12798a"), (560, "#2f2430")))
    A["dieng"] = langit("#7f8fc4", "#ffd2a8", 560, 230, 40)+gunungapi(180, 400, 460, 200, "#8a86b8", "#6b68a0")+gunungapi(640, 400, 420, 150, "#9a90bb", "#7b73a6")+R(0, 330, W, 60, "#ffe9d6", 'opacity=".55"')+punggung(31, 430, 40, "#5e8a72", 7)+sawah(430, 1, ["#4f8f5e", "#6aa566", "#3f7a55"], "#d7ebc0")+"".join(candi(x, y, k, "#6f6a6d", "#4a4650", "#a39a90") for x, y, k in ((250, 520, .82), (400, 530, .95), (560, 520, .8)))+R(0, 516, W, 100, "#5f9a5c")+"".join(awan(x, y, 1.5, "#fff", .5) for x, y in ((-20, 500), (330, 372), (610, 520)))
    A["borobudur"] = langit(*FAJAR, 400, 230, 62)+gunungapi(170, 420, 520, 190, "#e0836f", "#c2676a", asap="#ffe9cf")+gunungapi(690, 420, 420, 150, "#d67a70", "#b86069")+rimba(3, 430, "#8a5a62", "#9d6863", 18, 14, 30)+"".join(awan(x, 420, 1.6, "#ffeacb", .65) for x in (-40, 210, 520))+"".join(stupa(x, 500, .72, "#8a6a68", "#6a4f58", "#c79a80") for x in (90, 250, 550, 710))+R(0, 496, W, 30, "#6a4f58")+stupa(400, 520, 1.5)+stupa(110, 590, 1.25)+stupa(690, 590, 1.25)+R(0, 580, W, 20, "#463840")
    A["prambanan"] = langit(*SENJA, 600, 210, 48)+awan(80, 130, 1.1, "#ffd9a8", .6)+punggung(7, 420, 50, "#93405f", 7)+rimba(6, 470, "#5f3a56", "#6f4560", 18, 14, 28)+candi(180, 540, .92)+candi(620, 540, .92)+candi(400, 556, 1.28)+R(0, 540, W, 60, "#5b7a45")+P("M340 600L372 540H428L470 600z", "#d9a679")+candi(45, 560, .5)+candi(760, 560, .5)
    A["karimunjawa"] = langit(*SIANG, 640, 100, 38)+awan(120, 110, 1.2)+laut(250, "#2fb3c4", "#8be4d6", seed=12)+E(400, 350, 210, 34, "#b9f3e2")+E(400, 344, 165, 20, "#fff1d0")+"".join(palem(x, 344, h, miring=m) for x, h, m in ((320, 120, -26), (372, 150, 14), (430, 130, 28), (480, 100, 20)))+E(140, 262, 110, 12, "#3f8f6a")+E(700, 266, 90, 10, "#3f8f6a")+R(560, 470, 260, 14, "#a87850")+"".join(R(x, 470, 10, 90, "#7a5238") for x in (580, 660, 740))+perahu(150, 470, 1.4, "#e4572e")+perahu(420, 440, .7, "#ffc928", None)
    A["bromo"] = langit("#f2688a", "#ffd58a", 620, 190, 44)+gunungapi(560, 420, 760, 250, "#b0557c", "#8a406c", .07, "#fff0d8")+punggung(41, 400, 40, "#8a406c", 6)+R(0, 385, W, 60, "#ffd9b0", 'opacity=".55"')+gunungapi(500, 510, 430, 130, "#7c4660", "#5a3150", .2)+gunungapi(260, 520, 460, 190, "#9b5a63", "#6b3a55", .42, "#fff6e6")+"".join(f'<path d="M{260+i*26} {350+abs(i)*9}Q{262+i*42} 430 {262+i*50} 516" fill="none" stroke="#5a3150" stroke-width="5" opacity=".5"/>' for i in range(-3, 4))+R(0, 508, W, 92, "#c98a72")+punggung(43, 560, 26, "#a96a62", 5)+"".join(G(P("M0 0Q-4-20 8-24H34L46-34H50L54-22L46-22L42 0H38L36-10H14L10 0z", "#3a1f34")+P("M18-24V-46Q24-54 30-46V-24z", "#ffc928"), x, y, k) for x, y, k in ((560, 562, 1), (640, 552, .8), (110, 566, .9)))
    A["ijen"] = grad("#0d2b45", "#3f7f93")+"".join(C(x, y, 1.8, "#fff", 'opacity=".8"') for x, y in ((60, 60), (150, 110), (260, 40), (340, 120), (450, 70), (560, 30), (650, 110), (740, 60), (700, 170), (100, 190)))+P("M0 600V230Q90 180 160 230T330 250T520 230T690 210T800 240V600z", "#5c6f78")+P("M0 600V300Q120 260 190 330Q240 400 400 404T620 330Q700 260 800 290V600z", "#3d4f5b")+E(400, 440, 250, 54, "#2ec4b6")+E(420, 430, 180, 30, "#7fe8d2")+P("M0 600V430Q110 420 190 500T400 540T800 440V600z", "#26343f")+"".join(P(f"M{x} {y}Q{x-22} {y-30} {x-4} {y-74}Q{x+4} {y-48} {x+14} {y-60}Q{x+30} {y-22} {x+14} {y}z", c) for x, y, c in ((150, 520, "#3f8cff"), (180, 528, "#7fc4ff"), (214, 536, "#3f8cff"), (120, 510, "#7fc4ff")))+"".join(C(x, y, r, "#e8e3b0", 'opacity=".35"') for x, y, r in ((230, 430, 40), (270, 380, 52), (330, 330, 58), (400, 290, 46)))+G(P("M-6 0L-2-40Q-8-70 6-78Q18-70 14-40L20 0H12L6-32L2 0z", "#0f1a24")+C(6, -88, 10, "#0f1a24")+'<path d="M-44-66Q6-90 56-66" stroke="#caa15a" stroke-width="5" fill="none"/>'+P("M-60-64H-30L-34-36H-56z", "#ffd23f")+P("M42-64H72L68-36H46z", "#ffd23f"), 610, 540, 1.25)
    A["ubud"] = langit(*KABUT, 610, 130, 40)+punggung(51, 280, 90, "#8fbfa5", 6)+rimba(9, 320, "#4f9468", "#63a673", 17, 20, 40)+sawah(330, 2, ["#6fb04f", "#8cc152", "#549a4c", "#a4cf5a"])+G(R(-4, -30, 8, 30, "#3a1f24")+R(-46, -40, 92, 10, "#7a5238")+P("M-64-40L-22-92H22L64-40z", "#5b3a35")+P("M8-40L6-92H22L64-40z", "#7d544a")+R(-40, -30, 5, 34, "#3a1f24")+R(35, -30, 5, 34, "#3a1f24"), 560, 440, 1.1)+palem(110, 480, 270, miring=36)+palem(190, 520, 330, miring=-24)+palem(710, 430, 230, miring=-30)
    A["beratan"] = langit("#a8d4d8", "#fbf0dc")+punggung(61, 300, 150, "#7fb0ae", 4)+R(0, 250, W, 50, "#fff", 'opacity=".45"')+punggung(62, 330, 70, "#4f8f7c", 6)+laut(330, "#a5d6d6", "#3f98a5", seed=15)+f'<g transform="translate(0 860) scale(1 -1)" opacity=".18">{meru(470, 430, 1)}{meru(300, 430, .8, 5)}</g>'+E(400, 440, 250, 24, "#4f8a4a")+meru(480, 440, 1.12)+meru(300, 440, .95, 5)+C(200, 430, 16, "#ff6f59")+C(224, 434, 12, "#ffc928")+C(620, 432, 15, "#e8447a")+perahu(80, 520, .9, "#ffc928", None)+P("M520 600Q640 540 800 548V600z", "#3f7a45")+"".join(C(x, y, 9, c) for x, y, c in ((620, 572, "#ff6f59"), (660, 562, "#ffc928"), (700, 572, "#fff"), (745, 560, "#e8447a"), (775, 580, "#ffc928")))
    A["nusa-penida"] = langit(*SIANG, 120, 110, 36)+awan(520, 90, 1.2)+laut(230, "#1c93b4", "#0d6f98", seed=18)+P("M800 190Q700 170 620 200Q540 214 500 260Q440 270 400 250Q360 236 330 262Q318 300 350 330Q400 350 430 400Q470 450 540 470Q600 520 640 600H800z", "#5fa257")+P("M330 262Q318 300 350 330Q400 350 430 400Q470 450 540 470Q600 520 640 600H560Q520 540 470 520Q410 470 380 410Q330 380 310 330Q300 290 330 262z", "#e9d7b2")+P("M330 262Q318 300 350 330Q400 350 430 400Q440 420 420 430Q390 400 380 400Q330 370 312 330Q302 290 330 262z", "#c4ab8a")+P("M470 520Q520 540 560 600H440Q430 550 470 520z", "#fff1d0")+f'<path d="M462 520Q420 552 428 600M448 522Q404 552 408 600" fill="none" stroke="#fff" stroke-width="6" opacity=".8" stroke-linecap="round"/>'+f'<path d="M300 338Q320 390 372 420" fill="none" stroke="#fff" stroke-width="6" opacity=".7" stroke-linecap="round"/>'+manta(170, 430, .85, "#0c4560", "#175f7d")+rumput(4, 580, "#2f6b3f", 0)[0:0]+palem(740, 380, 130, miring=-20)
    A["gili"] = langit(*FAJAR, 250, 220, 50)+gunungapi(560, 330, 700, 210, "#d3748a", "#b25b80", .05)+laut(322, "#f9a98c", "#1c7f98", "#fff0cf", 21, mid="#c0688c")+E(560, 336, 190, 12, "#5a7f5a")+jukung(330, 440, 1.25)+jukung(560, 400, .6, "#e4572e")+P("M0 600V520Q260 480 520 540T800 560V600z", "#ffe6b8")+palem(80, 560, 280, miring=60)+G(R(-4, -96, 6, 96, "#7a5238")+R(116, -96, 6, 96, "#7a5238")+P("M0-70Q60-10 120-70Q60 14 0-70z", "#e8447a"), 600, 560, 1.2)
    A["rinjani"] = langit("#4a8fc0", "#ffe3c0", 640, 130, 36)+gunungapi(560, 420, 900, 330, "#a5798a", "#7a5676", .03)+punggung(71, 380, 70, "#6f6f86", 5, 0, 420, 460)+P("M0 600V400Q150 360 260 420T560 430T800 380V600z", "#5d6d6a")+E(380, 470, 280, 46, "#2f9fc0")+E(420, 462, 200, 24, "#7fd2de")+gunungapi(500, 474, 190, 76, "#5a3f4c", "#3f2c3c", .2, "#fff0e0")+P("M0 600V500Q180 470 320 540T800 510V600z", "#c9a24f")+punggung(73, 580, 20, "#a37f3a", 5)+"".join(G(P("M-44 0Q-30-44 0-46Q30-44 44 0z", c)+P("M-10 0Q-8-26 0-34Q8-26 10 0z", "#2f2430"), x, y, k) for x, y, k, c in ((130, 536, 1.1, "#ff6f59"), (220, 556, .9, "#ffc928"), (680, 552, 1, "#e4572e")))+"".join(awan(x, y, 1.4, "#fff", .6) for x, y in ((30, 330), (620, 360)))
    A["komodo"] = langit(*PAGI, 130, 120, 38)+punggung(81, 270, 80, "#a9b98a", 6)+laut(258, "#3fb6c8", "#1489a5", seed=24)+punggung(83, 330, 90, "#c9a95a", 4, 0, 360, 350)+P("M0 350Q180 330 360 350Q340 362 180 364T0 362z", "#ffb3a7")+pinisi(420, 390, .75)+P("M800 600V270Q730 230 690 290T560 400Q500 440 470 520L380 600z", "#d9b45c")+P("M800 600V270Q770 250 740 262Q720 340 760 420T700 600z", "#b98f45")+P("M470 520Q440 500 400 520Q300 540 200 530T0 540V600H480z", "#ffb3a7")+rumput(6, 580, "#a37f3a", 50)+komodo(300, 572, 1.35)
    A["wae-rebo"] = langit(*KABUT)+punggung(91, 260, 160, "#7fae9a", 4)+R(0, 200, W, 70, "#fff", 'opacity=".4"')+punggung(92, 340, 130, "#4a8a68", 5)+rimba(12, 390, "#2f6b4c", "#3f8257", 17, 22, 46)+R(0, 384, W, 220, "#6fa553")+E(400, 520, 420, 90, "#8bbd5f")+"".join(niang(x, y, k) for x, y, k in ((160, 430, .72), (300, 412, .66), (500, 412, .66), (640, 430, .72), (90, 520, .95), (710, 520, .95), (400, 490, 1.25)))+E(400, 540, 90, 16, "#a39a90")+"".join(awan(x, y, 1.6, "#fff", .6) for x, y in ((-30, 330), (560, 300)))
    def kawah(d, dd, air, kilap, x, y, a, b2): return P(d, "#8a666a")+P(dd, "#5c4650")+E(x, y, a, b2, air)+E(x+a*.12, y-b2*.2, a*.68, b2*.5, kilap)
    A["kelimutu"] = langit(*FAJAR, 620, 120, 40)+punggung(101, 230, 60, "#cf8f8c", 6)+punggung(102, 270, 50, "#a97578", 5)
    A["kelimutu"] += E(560, 290, 130, 24, "#5c4650")+E(560, 298, 106, 14, "#8a4a35")+punggung(107, 330, 40, "#8a666a", 5)
    A["kelimutu"] += P("M330 340Q560 300 800 330V470Q600 470 420 430Q320 400 330 340z", "#5c4650")+E(600, 396, 200, 40, "#2f7d5b")+E(630, 386, 130, 20, "#55a878")
    A["kelimutu"] += P("M0 330Q160 330 300 420T800 470V600H0z", "#a07a78")+P("M0 400Q200 390 380 470Q560 500 660 600H0z", "#4a3844")+E(190, 560, 380, 92, "#1fb3a6")+E(210, 540, 270, 48, "#5fdcc6")
    A["kelimutu"] += P("M800 480Q700 470 640 520T600 600H800z", "#6f8f4a")+rumput(6, 590, "#4f6f3a", 0)[0:0]+R(690, 440, 5, 52, "#fff6e6")+R(740, 436, 5, 50, "#fff6e6")+R(790, 434, 5, 50, "#fff6e6")+R(690, 452, 110, 5, "#fff6e6")+R(690, 470, 110, 5, "#fff6e6")+burung(330, 150, 1)+burung(390, 180, .8)
    A["sumba"] = langit("#ffa562", "#ffe7b5", 200, 200, 54)+punggung(111, 370, 70, "#d98f4f", 6)+punggung(112, 420, 60, "#c4813f", 5)+R(0, 415, W, 190, "#d9a24f")+rumput(7, 520, "#b57f35", 0)+"".join(rumahsumba(x, y, k) for x, y, k in ((640, 440, .75), (330, 450, .9), (500, 490, 1.35)))+G(R(-60, -46, 120, 16, "#9a8b86")+R(-46, -30, 14, 30, "#7d6f6d")+R(32, -30, 14, 30, "#7d6f6d"), 690, 550, 1.1)+G(P("M0 0L6-40Q-6-60 6-74Q40-84 80-76L100-108Q112-116 120-104L132-92L126-84L112-88L104-56Q100-44 92-40L100 0H90L78-34Q50-28 26-34L10 0zM4-70Q-20-60-18-24Q-6-40 8-52z", "#5b2b22")+P("M46-78L44-116Q52-130 62-118L64-78L70-50H58L54-76z", "#17323a")+C(53, -132, 10, "#5b2b22")+R(42, -146, 24, 8, "#e4572e")+'<path d="M20-128L150-140" stroke="#3a1f24" stroke-width="4"/>', 130, 566, 1.3)
    A["tanjung-puting"] = langit("#9fd4b8", "#fbf3c8", 600, 120, 38)+rimba(13, 300, "#4d9c62", "#5fae6c", 18, 26, 54)+rimba(14, 350, "#2c7650", "#3a8558", 14, 30, 60)+grad("#5a4a34", "#2c2a22", 0, 350, W, 250)+laut(350, "#6b6a48", "#2f3a30", "#f3f2c4", 27)+G(P("M-150 0Q0 26 170-6Q160 34 130 40H-120Q-144 32-150 0z", "#2f6f8a")+P("M-148 6Q0 32 168 0l-3 10Q0 40-144 18z", "#fff6e6")+R(-110, -46, 210, 46, "#a87850")+"".join(R(x, -38, 24, 24, "#fff6e6") for x in (-98, -62, -26, 10, 46))+R(-120, -54, 236, 9, "#6b4a3c")+"".join(R(x, -100, 6, 48, "#6b4a3c") for x in (-108, -40, 30, 100))+P("M-126-100Q0-120 122-100v8H-126z", "#fff6e6")+R(-108, -72, 210, 4, "#6b4a3c"), 420, 470, 1.15)+pohon(70, 460, 80, "#1f5f45", "#2c7650")+R(0, 456, 130, 150, "#1b5140")+orangutan(85, 300, .62)+"".join(f'<path d="M{x} 600Q{x+m} 540 {x+m*1.6:.0f} 500" stroke="#3a8558" stroke-width="7" fill="none" stroke-linecap="round"/>' for x, m in ((650, -20), (680, 10), (710, 30), (740, -10), (770, 20), (180, 16), (150, -12)))
    A["derawan"] = bawahlaut("#5fd3d8", "#0e7f9e", 31, KAR, "#0d5d78", penyu(400, 270, 1.75)+"".join(G(P("M-20 0Q-20-30 0-30T20 0Q10 6 0 0T-20 0z", "#ffd9b8", 'opacity=".9"')+'<path d="M-10 4q-4 14 2 26M0 4q4 14-2 28M10 4q6 12 0 26" stroke="#ffd9b8" stroke-width="4" fill="none" stroke-linecap="round"/>', x, y, k) for x, y, k in ((130, 170, 1.3), (210, 260, .9), (640, 140, 1.2), (690, 250, .9), (100, 330, .8))))
    A["toraja"] = langit(*PAGI, 130, 110, 36)+punggung(121, 280, 150, "#86b3a0", 5)+R(0, 230, W, 60, "#fff", 'opacity=".45"')+punggung(122, 370, 100, "#4f8f68", 6)+sawah(390, 3, ["#7fb554", "#9cc85c", "#649f4d"])+tongkonan(640, 440, .62)+tongkonan(420, 480, .85)+tongkonan(170, 540, 1.15)+G(P("M-60 0Q-70-46-30-52H40Q60-64 78-54L92-40L80-30L64-30Q60-10 56 0V26H46V0H-36V26H-48V0z", "#3a3440")+'<path d="M70-54Q60-90 96-92M78-54Q96-70 110-86" fill="none" stroke="#fff6e6" stroke-width="7" stroke-linecap="round"/>', 620, 540, 1.05)
    A["bunaken"] = bawahlaut("#3fb6d8", "#08506f", 37, KAR, "#0a4460", P("M800 0V600H560Q600 520 560 450T590 300T560 160T640 40L650 0z", "#0a4460")+"".join(C(x, y, r, c) for x, y, r, c in ((600, 120, 26, "#ff6f59"), (640, 190, 34, "#ffc928"), (590, 260, 24, "#e8447a"), (650, 320, 38, "#f59b4c"), (596, 390, 28, "#7ad0c0"), (660, 440, 34, "#ff6f59"), (720, 110, 30, "#7ad0c0"), (740, 250, 36, "#e8447a"), (740, 390, 30, "#ffc928")))+G(P("M-90 0Q-40-26 20-14L70-22L62-6L110 4L60 8Q0 22-50 14z", "#17323a")+C(-92, -4, 15, "#f2b58a")+R(-108, -10, 14, 12, "#ffc928")+R(-54, -36, 66, 18, "#e4572e", 'rx="9"'), 290, 260, 1.15)+"".join(ikan(x, y, k) for x, y, k in ((430, 160, .9), (470, 210, .7), (400, 380, .8), (120, 400, .9), (170, 440, .7), (460, 340, .6))))
    A["togean"] = langit(*SIANG, 640, 90, 34)+awan(90, 90, 1.1)+punggung(131, 270, 80, "#4f9a7c", 5)+laut(262, "#36b9c6", "#7fe0d4", seed=33)+karst(120, 330, 170, 130)+karst(690, 320, 150, 110)+R(180, 432, 460, 10, "#a87850")+"".join(R(x, 432, 6, 34, "#7a5238") for x in range(190, 640, 34))+rumahair(250, 420, 1.05)+rumahair(390, 424, 1.2, "#ffc928")+rumahair(540, 420, 1.05, "#2f9fc0")+jukung(80, 530, .9, "#e4572e")+perahu(560, 540, .9, "#fff6e6", None)
    A["wakatobi"] = bawahlaut("#48c8c9", "#0b6a86", 43, KAR[::-1], "#0b4f6c", manta(420, 250, 1.75)+"".join(ikan(x, y, k, "#fff", "#e4572e", fl) for x, y, k, fl in ((90, 160, .9, False), (150, 200, .8, False), (110, 240, .7, False), (700, 380, .9, True), (650, 420, .7, True), (740, 130, .7, True))))
    A["ternate"] = langit("#ff9a6c", "#ffe6b0", 170, 170, 44)+awan(560, 110, 1.1, "#fff", .7)+gunungapi(560, 370, 640, 280, "#5f8f78", "#3f6f66", .06, "#fff3df")+gunungapi(210, 366, 300, 170, "#8fa088", "#6f8579", .05)+laut(362, "#f5a884", "#176c8a", "#fff0cf", 36, mid="#bd6c86")+E(560, 372, 320, 10, "#2f6b4c")+pinisi(140, 470, .72)+P("M360 600Q420 520 560 500T800 480V600z", "#3f7a4c")+benteng(620, 530, .82)+palem(780, 600, 230, miring=-40)
    A["banda"] = langit(*SENJA, 180, 230, 50)+gunungapi(440, 370, 560, 230, "#7d3a5c", "#5a2a4e", .08, "#ffd9b0")+laut(362, "#e8836c", "#1c3f66", "#ffe2a8", 39, mid="#8c4374")+pinisi(60, 460, .8)+P("M300 600Q400 500 560 480T800 450V600z", "#2f5f45")+benteng(590, 520, .95)+'<path d="M810 90C720 100 640 60 560 90" fill="none" stroke="#3b2a22" stroke-width="12" stroke-linecap="round"/>'+"".join(P(f"M{x} {y}q-8 40 12 66q22-26 6-66z", c) for x, y, c in ((580, 92, "#1f5f45"), (650, 88, "#2c7650"), (720, 98, "#1f5f45"), (770, 96, "#2c7650")))+"".join(C(x, y, 21, "#f2b84b")+P(f"M{x-6} {y+20}Q{x} {y-4} {x+8} {y+19}z", "#c4303a") for x, y in ((622, 132), (694, 138), (750, 148)))
    A["raja-ampat"] = langit(*SIANG, 130, 90, 34)+awan(480, 80, 1.2)+laut(210, "#1ba3bd", "#59d6cc", seed=42)+"".join(E(x, y, a, b2, "#9cf0dd", 'opacity=".75"') for x, y, a, b2 in ((200, 330, 150, 26), (560, 300, 150, 20), (420, 440, 210, 40), (700, 470, 150, 34)))+"".join(karst(*k) for k in ((90, 230, 110, 70), (230, 226, 80, 50), (380, 232, 120, 80), (520, 228, 80, 44), (690, 236, 150, 86), (180, 330, 170, 130), (560, 300, 150, 110), (330, 390, 120, 90), (450, 450, 190, 150), (720, 470, 190, 160)))+perahu(230, 480, .7, "#fff6e6", "#e4572e")+P("M0 600V500Q140 470 260 600z", "#1c5a44")+palem(60, 590, 200, miring=40)
    A["sentani"] = langit(*PAGI, 600, 110, 36)+punggung(141, 260, 160, "#6fa79a", 5)+punggung(142, 310, 70, "#3f8a68", 7)+laut(300, "#5fc0cc", "#13798f", seed=45)+punggung(143, 372, 60, "#5fa257", 3, 440, 800, 390)+punggung(144, 366, 46, "#7ab55c", 3, 0, 250, 380)+"".join(rumahair(x, y, k, c) for x, y, k, c in ((160, 430, .9, "#a87850"), (300, 440, 1.05, "#c4511f"), (450, 432, .95, "#a87850")))+G(P("M-120 0Q0 20 130-8Q120 18 90 20H-90Q-112 14-120 0z", "#5b2b22")+"".join(P(f"M{x-7} 4L{x-5}-26Q{x}-40 {x+5}-26L{x+7} 4z", "#e4572e" if i % 2 else "#ffc928")+C(x, -42, 8, "#3b2a22")+f'<path d="M{x+4}-22L{x+22} 26" stroke="#3a1f24" stroke-width="4" stroke-linecap="round"/>' for i, x in enumerate((-70, -36, 0, 36, 70))), 540, 530, 1.2)
    return A

def beranda():
    """Pemandangan lebar untuk halaman depan, 1600 x 900."""
    global W, H
    W0, H0 = W, H; W, H = 1600, 900
    s = langit("#f0567a", "#ffd58a", 1090, 330, 74, "#fff3c4")
    s += awan(330, 96, 1.5, "#ffc9a0", .55)+awan(700, 110, 1.2, "#ffc9a0", .5)+awan(1280, 200, 1.5, "#ffe2b4", .6)
    s += gunungapi(640, 560, 900, 270, "#d9637f", "#bd4d78", .05)+gunungapi(1250, 560, 860, 330, "#b84c78", "#93396c", .1, "#ffe9cf")
    s += punggung(2, 560, 60, "#93396c", 11)
    s += laut(545, "#ff9f7c", "#17506f", "#ffeec6", 7, n=70, mid="#b04f7f")
    s += "".join(karst(*k, "#7a3a68", "#5c2a5a", "#e99a80") for k in ((880, 556, 90, 56), (980, 560, 130, 84), (1110, 558, 80, 46), (1460, 570, 180, 120)))
    s += pinisi(940, 700, 1.25)+jukung(1290, 640, .75, "#fff6e6")+jukung(560, 612, .5, "#e4572e")
    s += P("M1600 900V640Q1500 650 1440 720T1250 800T1050 900z", "#174f4a")+P("M1600 900V720Q1500 730 1420 800T1230 900z", "#0f3d3c")
    s += meru(1405, 772, 1.25)+meru(1530, 756, .95, 7)
    s += palem(1250, 850, 250, "#0f3d3c", -50, "#174f4a")+palem(1590, 880, 330, "#0b302f", -70, "#0f3d3c")
    s += "".join(burung(x, y, k, "#7a2a50") for x, y, k in ((1010, 90, 1.1), (1075, 64, .9), (1120, 112, .8)))
    W, H = W0, H0
    return s
def svg(isi, w=800, h=600): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMid slice">{isi}</svg>'

if __name__ == "__main__":
    import os, xml.dom.minidom as m
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "aset", "gambar")
    for k, v in mk().items():
        t = svg(v); m.parseString(t); open(os.path.join(out, k+".svg"), "w").write(t)
    t = svg(beranda(), 1600, 900); m.parseString(t); open(os.path.join(out, "beranda.svg"), "w").write(t)
