#!/usr/bin/env python3
# Merakit seluruh halaman untuk semua bahasa. Jalankan: python3 _build/build.py
# Isi: data.py (Indonesia dan data bersama), bahasa/*.py (teks tiap bahasa)
import os, json, html, datetime, sys, importlib
SINI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, SINI)
sys.dont_write_bytecode = True
import data as D
V = 3  # naikkan bila gaya.css atau situs.js berubah
AKAR = os.path.join(SINI, ".."); SITUS = "https://endonesya.com/"
URUT = ["id", "en", "zh", "ja", "ko", "de", "fr", "nl", "ar"]
BHS = [importlib.import_module("bahasa."+k) for k in URUT if os.path.exists(os.path.join(SINI, "bahasa", k+".py"))]
HREFLANG = {"zh": "zh-Hans"}
e = html.escape
S = {t["slug"]: t for t in D.T}
ID = BHS[0]
peta = json.load(open(os.path.join(SINI, "peta.json")))
K = 1000/47.4
px = lambda t: ((t["lon"]-94.2)*K, (6.8-t["lat"])*K)
LOGO = '<svg viewBox="0 0 34 34" aria-hidden="true"><rect width="34" height="34" rx="9" fill="#f0567a"/><circle cx="21" cy="12" r="6" fill="#ffc928"/><path d="M2 26L12 11q1.500-1.500 3 0L26 26z" fill="#5c2a5a"/><path d="M0 24q8-4 17 0t17 0v1a9 9 0 0 1-9 9H9a9 9 0 0 1-9-9z" fill="#12586f"/></svg>'
PENANDA = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 3h12v18l-6-5-6 5z"/></svg>'
BOLA = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 2.700 4 5.700 4 9s-1 6.300-4 9c-3-2.700-4-5.700-4-9s1-6.300 4-9z"/></svg>'
LBL = {"borobudur":(-9,3,"end"),"prambanan":(-2,17,"middle"),"dieng":(-9,-3,"end"),"karimunjawa":(0,-10,"middle"),"bromo":(2,19,"start"),"ijen":(-4,-9,"end"),"ubud":(-2,24,"end"),"beratan":(-8,-25,"start"),"nusa-penida":(-4,37,"start"),"gili":(4,-10,"start"),"rinjani":(9,5,"start"),"komodo":(2,-11,"end"),"wae-rebo":(5,-10,"start"),"kelimutu":(9,3,"start"),"sumba":(0,18,"middle"),"jakarta":(0,-11,"middle"),"tanjung-puting":(9,4,"start"),"bukit-lawang":(-9,4,"end"),"toba":(9,4,"start"),"bukittinggi":(-9,4,"end"),"sabang":(9,3,"start"),"belitung":(0,-11,"middle"),"raja-ampat":(0,-11,"middle"),"sentani":(-8,-9,"end"),"derawan":(9,4,"start"),"togean":(0,17,"middle"),"toraja":(9,0,"start"),"bunaken":(-6,-10,"middle"),"ternate":(9,4,"start"),"banda":(0,17,"middle"),"wakatobi":(9,4,"start")}
PANJANG = [(10,(3,6),(3,15),["raja-ampat","banda"],0),(6,(5,15),(5,20),["ijen","toba","komodo"],0),(4,(3,25),(3,28),["raja-ampat"],0),(4,(5,6),(5,9),["prambanan","bukittinggi"],1),(4,(8,14),(8,17),["dieng","karimunjawa"],1),(3,(2,5),(2,7),["jakarta"],0),(3,(12,24),(12,26),["bunaken"],0)]
libur = {datetime.date(2027, m, d) for m, a, z, n, j in D.LIBUR for d in range(a, z+1)}
for n, a, z, _, cuti in PANJANG:  # pastikan hitungan benar
    A, Z = datetime.date(2027, *a), datetime.date(2027, *z); hr = [A+datetime.timedelta(i) for i in range((Z-A).days+1)]
    assert len(hr) == n and len([h for h in hr if h.weekday() < 5 and h not in libur]) == cuti
def tulis(nama, isi):
    p = os.path.join(AKAR, nama); os.makedirs(os.path.dirname(p) or ".", exist_ok=True)
    open(p, "w", encoding="utf-8").write(isi)
def periksa_bahasa(L):
    """Semua bahasa harus punya isi yang sama lengkapnya."""
    for nm in ("U", "J", "F"):
        beda = set(getattr(ID, nm)) ^ set(getattr(L, nm)); assert not beda, (L.KODE, nm, beda)
    assert set(L.T) == set(S), (L.KODE, set(L.T) ^ set(S))
    for s, x in L.T.items():
        y = ID.T[s]; assert len(x) == 10 and [len(x[i]) for i in (3, 4, 7)] == [2, 4, 3] and bool(x[8]) == bool(y[8]) == bool(x[9]), (L.KODE, s)
    assert set(L.RUTE) == set(ID.RUTE) and all(len(L.RUTE[r][2]) == len(ID.RUTE[r][2]) for r in L.RUTE), L.KODE
    assert len(L.ACARA) == len(D.ACARA) and len(L.PANJANG) == len(PANJANG), L.KODE
    assert L is ID or {l[3] for l in D.LIBUR} == set(L.LIBUR), (L.KODE, {l[3] for l in D.LIBUR} ^ set(L.LIBUR))
    assert L is ID or {t["prov"] for t in D.T} == set(L.PROV), (L.KODE, {t["prov"] for t in D.T} ^ set(L.PROV))
    assert len(L.BAGIAN[-1][5]) == 18

def rakit(L):
    U, F = L.U, L.F; dirl = "" if L is ID else L.KODE + "/"
    nm = lambda s: L.T[s][0]
    prov = lambda t: L.PROV.get(t["prov"], t["prov"])
    def hari(x):
        n = str(x).replace(" hari", "")
        if hasattr(L, "hari"): return L.hari(n)
        return F["hari1" if n == "1" else "hari"].format(n=n)
    def ke(x):
        n = x.replace("Hari ", ""); return F["ke" if "–" in n else "ke1"].format(n=n)
    def rentang(bl, B=L.BL):
        g = []; s = set(bl)
        for m in bl:
            if (m-2) % 12+1 not in s:
                a = m
                while a % 12+1 in s: a = a % 12+1
                g.append(B[m-1] if a == m else F["rentang"].format(a=B[m-1], b=B[a-1]))
        return F["dan"].join(g)
    def bulan_rute(x):
        a, z = (D.BULAN.index(i) for i in x.split("–")); return F["rentang"].format(a=L.BULAN[a], b=L.BULAN[z])
    ops = lambda d, semua: f'<option value="">{semua}</option>' + "".join(f'<option value="{k}">{v}</option>' for k, v in d)
    obulan = list(enumerate(L.BULAN, 1))

    def halaman(nama, judul, ket, isi, aktif="", gambar="beranda", ld=None):
        r = "../" * (nama.count("/") + (1 if dirl else 0)); h = "../" * nama.count("/")
        alamat = lambda X: SITUS + ("" if X is ID else X.KODE + "/") + ("" if nama == "index.html" else nama)
        nav = "".join(f'<a href="{h}{u}"{" aria-current=page" if a == aktif else ""}>{U[a]}</a>' for a, u in (("tujuan","index.html#tujuan"),("rute","rute.html"),("kalender","kalender.html"),("panduan","panduan.html")))
        lain = "".join(f'<a href="{r}{"" if X is ID else X.KODE+"/"}{nama}" lang="{HREFLANG.get(X.KODE, X.KODE)}" data-bahasa="{X.KODE}"{" aria-current=true" if X is L else ""}>{X.NAMA}</a>' for X in BHS)
        alt = "".join(f'<link rel="alternate" hreflang="{HREFLANG.get(X.KODE, X.KODE)}" href="{alamat(X)}">' for X in BHS) + f'<link rel="alternate" hreflang="x-default" href="{alamat(BHS[1] if len(BHS) > 1 else ID)}">'
        cari = '<meta name="claude:search" content="Panduan wisata Indonesia dengan 31 tujuan bergambar poster, dalam sembilan bahasa. Pengunjung memilih bulan dan minat, menyaring tujuan di peta, menyimpan pilihan, lalu membaca rute, kalender musim dan libur 2027, serta panduan praktis.">\n' if nama == "index.html" and L is ID else ""
        tulis(dirl + nama, f'''<!DOCTYPE html>
<html lang="{HREFLANG.get(L.KODE, L.KODE)}"{' dir="rtl"' if L.KODE == "ar" else ""}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(judul)}</title>
{cari}<meta name="description" content="{e(ket)}">
<link rel="canonical" href="{alamat(L)}">
{alt}
<meta property="og:type" content="website"><meta property="og:site_name" content="Endonesya"><meta property="og:locale" content="{L.LOKAL}">
<meta property="og:title" content="{e(judul)}"><meta property="og:description" content="{e(ket)}">
<meta property="og:url" content="{alamat(L)}"><meta property="og:image" content="{SITUS}aset/bagikan/{gambar}.jpg"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#12586f">
<link rel="icon" href="{r}aset/ikon.svg" type="image/svg+xml">
<link rel="preload" href="{r}aset/huruf/sansita-800.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}aset/gaya.css?v={V}">
{f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>' if ld else ""}
</head>
<body data-dir="{dirl}">
<a class="lewati" href="#utama">{U["langsung"]}</a>
<header class="atas"><div class="isi"><a class="merek" href="{h}index.html">{LOGO}Endonesya</a><nav aria-label="{U["menu"]}">{nav}</nav><div class="alat"><details class="bahasa"><summary aria-label="{U["bahasa"]}: {L.NAMA}">{BOLA}<span>{L.NAMA}</span></summary><div>{lain}</div></details><a class="simpanan" href="{h}index.html#tersimpan">{U["tersimpan"]} <span class="jml">0</span></a></div></div></header>
<main id="utama">
{isi}
</main>
<footer class="kaki"><div class="isi">
<div><a class="merek" href="{h}index.html">{LOGO}Endonesya</a><p style="margin-top:14px">{U["kaki"]}</p><p class="lain">{lain}</p></div>
<div><h2>{U["jelajahi"]}</h2><ul><li><a href="{h}index.html#peta">{U["k_peta"]}</a></li><li><a href="{h}rute.html">{U["k_rute"]}</a></li><li><a href="{h}kalender.html">{U["k_kal"]}</a></li><li><a href="{h}panduan.html">{U["k_pan"]}</a></li><li><a href="{h}tentang.html">{U["k_ten"]}</a></li></ul></div>
<div><h2>{U["periksa_kaki"]}</h2><ul><li><a href="https://www.bmkg.go.id">{U["l_bmkg"]}</a></li><li><a href="https://magma.esdm.go.id">{U["l_magma"]}</a></li><li><a href="https://www.indonesia.travel">{U["l_wi"]}</a></li></ul></div>
</div></footer>
<script type="application/json" id="teks">{json.dumps(L.J, ensure_ascii=False)}</script>
<script src="{r}aset/situs.js?v={V}"></script>
</body>
</html>
''')

    def musim(t): return f'<div class="musim" role="img" aria-label="{U["musim_baik"]}: {rentang(t["bulan"])}">' + "".join(f'<i{" class=ya" if m in t["bulan"] else ""}></i>' for m in range(1, 13)) + "</div>"
    def kartu(s, h="", r="", saring=False):
        t = S[s]; x = L.T[s]
        teks = " ".join([x[0], ID.T[s][0], BHS[1].T[s][0] if len(BHS) > 1 else "", prov(t), t["prov"], L.WIL[t["wil"]], x[2]] + [L.JENIS[j] for j in t["jenis"]]).lower()
        d = f' data-slug="{s}" data-wil="{t["wil"]}" data-jenis="{" ".join(t["jenis"])}" data-bulan="{" ".join(map(str, t["bulan"]))}" data-teks="{e(teks)}"' if saring else ""
        return f'''<article class="kartu"{d}><button class="simpan" data-simpan="{s}" aria-pressed="false" aria-label="{e(U["simpan"].format(n=x[0]))}">{PENANDA}</button><div class="gbr"><img src="{r}aset/gambar/{s}.svg" alt="" width="800" height="600" loading="lazy"></div><h3><a href="{h}tujuan/{s}.html">{e(x[0])}</a></h3><p class="di">{e(prov(t))}{F["koma"]}{hari(t["hari"])}</p><p class="inti">{e(x[2])}</p>{musim(t)}</article>'''
    r1 = "../" if dirl else ""
    def acara(i):
        a = D.ACARA[i]; w, n, di, k = L.ACARA[i]
        return f'<li data-bulan="{a[0]}"><img src="{r1}aset/gambar/{a[4]}.svg" alt="" width="96" height="96" loading="lazy"><div><span class="w">{e(w)}</span><h3><a href="tujuan/{a[4]}.html">{e(n)}</a></h3><p>{e(di)}{F["titik"]}{e(k)}</p></div></li>'
    semua_acara = "".join(acara(i) for i in range(len(D.ACARA)))
    def kartu_rute(R):
        n, c, _ = L.RUTE[R["id"]]
        return f'<a href="rute.html#{R["id"]}"><div class="jalur">' + "".join(f'<img src="{r1}aset/gambar/{s}.svg" alt="" loading="lazy">' for s, _, _ in R["langkah"]) + f'</div><div class="b"><h3>{n}</h3><p><strong>{hari(R["hari"])}{F["koma"]}{bulan_rute(R["bulan"])}{F["titik"]}</strong>{c}{F["titik"].strip()}</p></div></a>'

    # ---------- beranda
    titik = ""
    for t in D.T:
        x, y = px(t); dx, dy, ra = LBL[t["slug"]]; pj = L.T[t["slug"]]
        titik += f'<g class="titik" data-slug="{t["slug"]}" tabindex="0" role="button" aria-label="{e(pj[0])}" transform="translate({x:.1f} {y:.1f})"><circle class="kena" r="11"/><circle class="t" r="5.2"/><text x="{dx}" y="{dy}" text-anchor="{ra}">{e(pj[1])}</text></g>'
    aw = L.T["raja-ampat"]
    halaman("index.html", U["judul"], U["ket"], f'''
<section class="wajah pita"><img src="{r1}aset/gambar/beranda.svg" alt="{e(U["alt"])}" fetchpriority="high">
<div class="isi"><div><h1>{U["h1"]}</h1><p>{U["sub"]}</p></div>
<form class="pencari" id="pencari"><label for="p-bulan">{U["p_bulan"]}<select id="p-bulan">{ops(obulan, U["semua_bulan1"])}</select></label><label for="p-jenis">{U["p_jenis"]}<select id="p-jenis">{ops(L.JENIS.items(), U["semua_jenis1"])}</select></label><button class="utama" id="p-tombol">{U["lihat"]}</button></form></div></section>
<section class="pita laut" id="peta"><div class="isi"><h2>{U["peta"]}</h2><p class="pengantar">{U["peta_sub"]}</p>
<div class="petawrap" tabindex="0" role="region" aria-label="{U["peta_aria"]}"><div class="peta"><svg viewBox="0 0 1040 390"><image href="{r1}aset/peta.svg" width="1040" height="390"/>{titik}</svg></div></div>
<div class="kartupeta" id="kartupeta" aria-live="polite"><img src="{r1}aset/gambar/raja-ampat.svg" alt=""><div><h3>{aw[0]}</h3><p>{aw[2]}</p></div><a class="tombol" href="tujuan/raja-ampat.html">{U["baca"]}</a></div></div></section>
<section class="pita" id="tujuan"><div class="isi"><h2>{U["semua"]}</h2>
<div class="saring"><label for="cari">{U["cari"]}<input type="search" id="cari" placeholder="{U["cari_ph"]}" autocomplete="off"></label><label for="wilayah">{U["wilayah"]}<select id="wilayah">{ops(L.WIL.items(), U["semua_wil"])}</select></label><label for="jenis">{U["jenis"]}<select id="jenis">{ops(L.JENIS.items(), U["semua_jenis"])}</select></label><label for="bulan">{U["musim_bulan"]}<select id="bulan">{ops(obulan, U["semua_bulan"])}</select></label></div>
<div class="hasil"><span id="jumlah" role="status">{L.J["semua"].format(n=len(D.T))}</span><label class="cek" for="hanya"><input type="checkbox" id="hanya"><span>{U["hanya"]} (<span class="jml">0</span>)</span></label><button class="teks" id="ulang" hidden>{U["hapus"]}</button><a id="kirim" hidden href="#">{U["kirim"]}</a><button class="teks" id="salin" hidden>{U["salin"]}</button></div>
<p class="kosong" id="kosong" hidden></p>
<div class="kisi" id="kisi">{"".join(kartu(t["slug"], "", r1, True) for t in D.T)}</div>
<p class="di" style="margin:26px 0 0;font-size:15px">{U["ruas"]}</p></div></section>
<section class="pita fajar"><div class="isi"><h2>{U["rute_judul"]}</h2><p class="pengantar">{U["rute_sub"]}</p><div class="rute">{"".join(kartu_rute(R) for R in D.RUTE)}</div></div></section>
<section class="pita laut"><div class="isi"><h2>{U["acara_dekat"]}</h2><ul class="acara" id="acara-dekat">{semua_acara}</ul><p style="margin:26px 0 0"><a class="tombol" href="kalender.html">{U["lihat_kal"]}</a></p></div></section>
''', "tujuan", ld={"@context":"https://schema.org","@type":"WebSite","name":"Endonesya","url":SITUS+dirl,"inLanguage":HREFLANG.get(L.KODE, L.KODE)})

    # ---------- halaman tujuan
    r2 = r1 + "../"
    def lanjut(t):
        lain = sorted((x for x in D.T if x is not t and x["slug"] not in t["dekat"]), key=lambda x: (x["lat"]-t["lat"])**2+(x["lon"]-t["lon"])**2)
        return (t["dekat"] + [x["slug"] for x in lain])[:4]
    for t in D.T:
        s = t["slug"]; x, y = px(t); w, h = 300, 176
        nama, _, inti, cerita, lakukan, capai, kapan, tahu, prk, slab = L.T[s]
        vx, vy = min(max(x-w/2, 0), 1040-w), min(max(y-h/2, 0), 390-h)
        cek = f'<aside class="cekdulu"><h2>{U["periksa"]}</h2><p>{e(prk)}</p><p><a href="{slab[1] if isinstance(slab, tuple) else t["sumber"][1]}">{e(slab[0] if isinstance(slab, tuple) else slab)}</a>{F["titik"]}{U["dicatat"]}</p></aside>' if prk else ""
        rt = [R for R in D.RUTE if any(l[0] == s for l in R["langkah"])]
        halaman(f"tujuan/{s}.html", U["t_judul"].format(n=nama), U["t_ket"].format(inti=inti, m=rentang(t["bulan"]), h=hari(t["hari"])), f'''
<div class="sampul"><div class="kepala"><p class="di" style="margin:0 0 6px">{e(prov(t))}{F["koma"]}{L.WIL[t["wil"]]}</p><h1>{e(nama)}</h1>{f'<p class="lokal">{U["lokal"]} <span lang="id">{e(ID.T[s][0])}</span></p>' if U["lokal"] else ""}<p class="pengantar">{e(inti)}</p><button class="tombol" data-simpan="{s}" aria-pressed="false"><span>{U["simpan_t"]}</span></button></div>
<figure><img src="{r2}aset/gambar/{s}.svg" alt="{e(U["ilus"].format(n=nama))}"><figcaption>{U["ilus_ket"]}</figcaption></figure></div>
<div class="pita" style="padding-block:0"><div class="isi"><dl class="fakta"><div><dt>{U["lama"]}</dt><dd>{hari(t["hari"])}</dd></div><div><dt>{U["tenaga"]}</dt><dd>{L.TENAGA[t["tenaga"]]}</dd></div><div><dt>{U["zona"]}</dt><dd>{t["zona"]}{"" if L is ID else {"WIB":" (UTC+7)","WITA":" (UTC+8)","WIT":" (UTC+9)"}[t["zona"]]}</dd></div><div class="lebar"><dt>{U["musim_baik"]}: {rentang(t["bulan"])}</dt><dd style="margin-top:8px">{musim(t)}<div class="hrf" aria-hidden="true">{"".join(f"<span>{b}</span>" for b in L.HURUF)}</div></dd></div></dl>
</div></div>
<div class="pita"><div class="isi dua"><div>
<section>{"".join(f"<p>{e(c)}</p>" for c in cerita)}</section>
<section><h2>{U["lakukan"]}</h2><ul class="lakukan">{"".join(f"<li>{e(l)}</li>" for l in lakukan)}</ul></section>
<section><h2>{U["capai"]}</h2><p>{e(capai)}</p></section>
<section><h2>{U["kapan"]}</h2><p>{e(kapan)}</p></section>
</div><div>{cek}<h2>{U["tahu"]}</h2><ul class="tahu">{"".join(f"<li>{e(k)}</li>" for k in tahu)}</ul>
<div class="lokasi"><svg viewBox="{vx:.0f} {vy:.0f} {w} {h}" role="img" aria-label="{e(U["letak"].format(n=nama))}"><image href="{r2}aset/peta.svg" width="1040" height="390"/><circle cx="{x:.1f}" cy="{y:.1f}" r="13" fill="#e8335f" opacity=".3"/><circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="#e8335f" stroke="#fff" stroke-width="1.6"/></svg><p><a href="https://www.google.com/maps/search/?api=1&amp;query={t["lat"]},{t["lon"]}">{U["gmaps"]}</a></p></div>
{"".join(f'<p style="margin:20px 0 0">' + U["bagian"].format(r=f'<a href="../rute.html#{R["id"]}">{L.RUTE[R["id"]][0]}</a>') + '</p>' for R in rt)}</div></div></div>
<section class="pita fajar"><div class="isi"><h2>{U["lanjut"]}</h2><div class="kisi" style="margin-top:24px">{"".join(kartu(d, "../", r2) for d in lanjut(t))}</div></div></section>
''', "tujuan", s, {"@context":"https://schema.org","@type":"TouristDestination","name":nama,"description":inti,"url":f"{SITUS}{dirl}tujuan/{s}.html","geo":{"@type":"GeoCoordinates","latitude":t["lat"],"longitude":t["lon"]},"containedInPlace":{"@type":"AdministrativeArea","name":prov(t)}})

    # ---------- rute
    def rinci(R):
        n, c, lk = L.RUTE[R["id"]]
        return f'''<section class="rinci" id="{R["id"]}"><header><div><h2>{n}</h2><p>{c}{F["titik"]}{U["r_musim"].format(b=bulan_rute(R["bulan"]))}</p></div><span class="lama">{hari(R["hari"])}</span></header><ol class="langkah">{"".join(f'<li><img src="{r1}aset/gambar/{s}.svg" alt="" loading="lazy" width="800" height="600"><b>{ke(h)}</b><a href="tujuan/{s}.html">{e(nm(s))}</a><p>{e(k)}{F["titik"].strip()}</p></li>' for (s, h, _), k in zip(R["langkah"], lk))}</ol></section>'''
    halaman("rute.html", U["r_judul"], U["r_ket"], f'''
<div class="pita laut"><div class="isi"><h1>{U["r_h1"]}</h1><p class="pengantar">{U["r_sub"]}</p></div></div>
<div class="pita" style="padding-top:0"><div class="isi">{"".join(rinci(R) for R in D.RUTE)}</div></div>''', "rute", "bromo")

    # ---------- kalender
    wd = lambda m, d: L.HARI[datetime.date(2027, m, d).weekday()]
    lib = ""
    for m in range(1, 13):
        it = [l for l in D.LIBUR if l[0] == m]
        if it: lib += f'<div><h3>{L.BULAN[m-1]}</h3><ul>' + "".join(f'<li class="{j}"><b>{F["libur"].format(a=a, h=wd(m, a)) if a == z else F["libur2"].format(a=a, z=z, h=wd(m, a), i=wd(m, z))}</b><span>{e(L.LIBUR.get(n, n))}</span></li>' for _, a, z, n, j in it) + '</ul></div>'
    pj = "".join(f'<li><b class="n">{hari(n)}</b><p><strong>{F["tgl"].format(a=a[1], z=z[1], m=a[0], B=L.BULAN[a[0]-1])}</strong><br>{e(j)}</p><p>{e(k)}{"" if L.KODE in ("zh", "ja") else " "}' + U["coba"].format(t=F["atau"].join(f'<a href="tujuan/{s}.html">{e(nm(s))}</a>' for s in sl)) + '</p></li>' for (n, a, z, sl, _), (j, k) in zip(PANJANG, L.PANJANG))
    mat = ""
    for w, nw in L.WIL.items():
        mat += f'<tr class="wil"><th colspan="13" scope="colgroup">{nw}</th></tr>' + "".join(f'<tr><th scope="row"><a href="tujuan/{t["slug"]}.html">{e(L.T[t["slug"]][1])}</a></th>' + "".join(f'<td class="ya"><span class="lewati">{U["baik"]}</span></td>' if m in t["bulan"] else "<td></td>" for m in range(1, 13)) + "</tr>" for t in D.T if t["wil"] == w)
    halaman("kalender.html", U["c_judul"], U["c_ket"], f'''
<div class="pita laut"><div class="isi"><h1>{U["c_h1"]}</h1><p class="pengantar">{U["c_sub"]}</p><ul class="panjang">{pj}</ul></div></div>
<section class="pita"><div class="isi"><h2>{U["c_musim"]}</h2><p class="pengantar">{U["c_musim_sub"]}</p><div class="gulir" style="margin-top:20px" tabindex="0" role="region" aria-label="{U["c_aria"]}"><table class="matriks"><thead><tr><th></th>{"".join(f'<th scope="col" data-b="{i}">{h+"<span>"+b[len(h):]+"</span>" if b.startswith(h) else "<span>"+b+"</span><i>"+h+"</i>"}</th>' for i, (b, h) in enumerate(zip(L.BL, L.HURUF), 1))}</tr></thead><tbody>{mat}</tbody></table></div></div></section>
<section class="pita fajar"><div class="isi"><h2>{U["c_fest"]}</h2><p class="pengantar">{U["c_fest_sub"]}</p><ul class="acara">{semua_acara}</ul></div></section>
<section class="pita"><div class="isi"><h2>{U["c_libur"]}</h2><p class="pengantar">{U["c_libur_sub"]}</p><div class="bulanan">{lib}</div></div></section>''', "kalender", "beratan")

    # ---------- panduan
    tiga = lambda k, g="": f'<div class="tiga"{g}>' + "".join(f"<div><h3>{a}</h3><p>{b}</p></div>" for a, b in k) + "</div>"
    pan = ""
    for i, bg in enumerate(L.BAGIAN):
        kd = bg[0]
        if kd == "waktu": dl = '<div class="jam">' + "".join(f'<div><b data-zona="Asia/{z}">--.--</b><p>{k}</p></div>' for z, k in zip(("Jakarta", "Makassar", "Jayapura"), bg[3])) + "</div>"
        elif kd == "selamat": dl = '<ul class="nomor">' + "".join(f"<li><b>{n}</b>{k}</li>" for n, k in zip((112, 115, 119, 110), bg[3])) + "</ul>" + tiga(bg[4], ' style="margin-top:44px"')
        elif kd == "bawaan": dl = f'<p class="pengantar">{bg[3]}</p><div class="bawaan" id="daftar-bawaan">' + "".join(f'<label class="cek" for="b{j}"><input type="checkbox" id="b{j}">{b}</label>' for j, b in enumerate(bg[5])) + f'</div><p style="margin-top:22px"><button class="tombol garis" id="kosongkan" type="button">{bg[4]}</button></p>'
        else: dl = tiga(bg[3])
        pan += f'<section class="pita{" fajar" if i % 2 else ""}" id="{kd}"><div class="isi"><h2>{bg[2]}</h2>{dl}</div></section>\n'
    halaman("panduan.html", L.P["judul"], L.P["ket"], f'''
<div class="pita laut"><div class="isi"><h1>{L.P["h1"]}</h1><p class="pengantar">{L.P["sub"]}</p><nav class="lompat" aria-label="{L.P["aria"]}">{"".join(f'<a href="#{b[0]}">{b[1]}</a>' for b in L.BAGIAN)}</nav></div></div>
{pan}''', "panduan", "raja-ampat")

    # ---------- tentang
    Q = L.TENTANG
    pr = lambda x: "<ul>" + "".join(f"<li>{i}</li>" for i in x) + "</ul>" if isinstance(x, list) else f"<p>{x}</p>"
    halaman("tentang.html", Q["judul"], Q["ket"], f'''
<div class="pita laut"><div class="isi"><h1>{Q["judul"]}</h1><p class="pengantar">{Q["sub"]}</p></div></div>
<div class="pita"><div class="isi prosa">{"".join(f"<h2>{h}</h2>" + "".join(pr(x) for x in p) for h, p in Q["isi"])}</div></div>''')

for L in BHS: periksa_bahasa(L)
for L in BHS: rakit(L)

# ---------- berkas bersama
tulis("aset/peta.svg", f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1040 390"><path fill="#1f6c83" d="{peta["tetangga"]}"/><path fill="#ffe3b0" d="{peta["indonesia"]}"/></svg>')
tulis("aset/ikon.svg", LOGO.replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" '))
TERSESAT = {"id":("Halaman ini tidak ada","Kembali ke beranda"),"en":("This page does not exist","Back to the home page"),"zh":("找不到这个页面","返回首页"),"ja":("ページが見つかりません","トップページへ"),"ko":("페이지를 찾을 수 없습니다","첫 화면으로"),"de":("Diese Seite gibt es nicht","Zur Startseite"),"fr":("Cette page n’existe pas","Retour à l’accueil"),"nl":("Deze pagina bestaat niet","Naar de startpagina"),"ar":("هذه الصفحة غير موجودة","العودة إلى الصفحة الرئيسية")}
tulis("404.html", f'''<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Halaman tidak ditemukan</title><meta name="robots" content="noindex"><link rel="icon" href="/aset/ikon.svg" type="image/svg+xml"><link rel="stylesheet" href="/aset/gaya.css?v={V}"></head>
<body><main class="pita laut" style="min-height:100vh;display:grid;align-content:center"><div class="isi" style="width:100%"><a class="merek" href="/">{LOGO}Endonesya</a><ul class="tersesat">{"".join(f'<li lang="{HREFLANG.get(X.KODE, X.KODE)}"{' dir="rtl"' if X.KODE == "ar" else ""}><h1>{TERSESAT[X.KODE][0]}</h1><a class="tombol" href="/{"" if X is ID else X.KODE+"/"}index.html">{TERSESAT[X.KODE][1]}</a></li>' for X in BHS)}</ul></div></main></body></html>
''')
hal = ["", "rute.html", "kalender.html", "panduan.html", "tentang.html"] + [f"tujuan/{s}.html" for s in S]
jl = lambda X: "" if X is ID else X.KODE + "/"
tulis("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "".join(f"<url><loc>{SITUS}{jl(X)}{h}</loc>" + "".join(f'<xhtml:link rel="alternate" hreflang="{HREFLANG.get(Y.KODE, Y.KODE)}" href="{SITUS}{jl(Y)}{h}"/>' for Y in BHS) + "</url>\n" for h in hal for X in BHS) + "</urlset>\n")
tulis("robots.txt", f"User-agent: *\nDisallow: /_build/\nSitemap: {SITUS}sitemap.xml\n")
print("Selesai:", len(BHS), "bahasa,", len(hal)*len(BHS)+1, "halaman")
