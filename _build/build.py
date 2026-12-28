#!/usr/bin/env python3
# Merakit seluruh halaman. Jalankan: python3 _build/build.py
import os, json, html, datetime, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import data as D
V = 1  # naikkan bila gaya.css atau situs.js berubah
AKAR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SITUS = "https://endonesya.com/"
e = html.escape
BL = ["Jan","Feb","Mar","Apr","Mei","Jun","Jul","Agu","Sep","Okt","Nov","Des"]
HARI = ["Senin","Selasa","Rabu","Kamis","Jumat","Sabtu","Minggu"]
T = {t["slug"]: t for t in D.T}
peta = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "peta.json")))
K = 1000/47.4
px = lambda t: ((t["lon"]-94.2)*K, (6.8-t["lat"])*K)
LOGO = '<svg viewBox="0 0 34 34" aria-hidden="true"><rect width="34" height="34" rx="9" fill="#f0567a"/><circle cx="21" cy="12" r="6" fill="#ffc928"/><path d="M2 26L12 11q1.500-1.500 3 0L26 26z" fill="#5c2a5a"/><path d="M0 24q8-4 17 0t17 0v1a9 9 0 0 1-9 9H9a9 9 0 0 1-9-9z" fill="#12586f"/></svg>'
PENANDA = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 3h12v18l-6-5-6 5z"/></svg>'

def tulis(nama, isi):
    p = os.path.join(AKAR, nama); os.makedirs(os.path.dirname(p) or ".", exist_ok=True)
    open(p, "w", encoding="utf-8").write(isi)

def halaman(nama, judul, ket, isi, aktif="", gambar="beranda", ld=None, noindex=False):
    r = "../" if "/" in nama else ""
    if nama == "404.html": r = "/"
    url = SITUS + ("" if nama == "index.html" else nama)
    nav = "".join(f'<a href="{r}{h}"{" aria-current=page" if a == aktif else ""}>{n}</a>' for a, h, n in (("tujuan","index.html#tujuan","Tujuan"),("rute","rute.html","Rute"),("kalender","kalender.html","Kalender"),("panduan","panduan.html","Panduan")))
    tulis(nama, f'''<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(judul)}</title>
{'<meta name="claude:search" content="Panduan wisata Indonesia dengan 31 tujuan bergambar poster. Pengunjung memilih bulan dan minat, menyaring tujuan di peta, menyimpan pilihan, lalu membaca rute, kalender musim dan libur 2027, serta panduan praktis.">' if nama == "index.html" else ""}
<meta name="description" content="{e(ket)}">
{'<meta name="robots" content="noindex">' if noindex else f'<link rel="canonical" href="{url}">'}
<meta property="og:type" content="website"><meta property="og:site_name" content="Endonesya"><meta property="og:locale" content="id_ID">
<meta property="og:title" content="{e(judul)}"><meta property="og:description" content="{e(ket)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{SITUS}aset/bagikan/{gambar}.jpg"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#12586f">
<link rel="icon" href="{r}aset/ikon.svg" type="image/svg+xml">
<link rel="preload" href="{r}aset/huruf/sansita-800.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}aset/gaya.css?v={V}">
{f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>' if ld else ""}
</head>
<body>
<a class="lewati" href="#utama">Langsung ke isi</a>
<header class="atas"><div class="isi"><a class="merek" href="{r}index.html">{LOGO}Endonesya</a><nav aria-label="Menu utama">{nav}<a class="simpanan" href="{r}index.html#tersimpan">Tersimpan <span class="jml">0</span></a></nav></div></header>
<main id="utama">
{isi}
</main>
<footer class="kaki"><div class="isi">
<div><a class="merek" href="{r}index.html">{LOGO}Endonesya</a><p style="margin-top:14px">Panduan wisata Indonesia yang berdiri sendiri, bukan situs pemerintah atau agen perjalanan. Tarif dan aturan terakhir diperiksa {D.DIPERIKSA}; pastikan lagi ke pengelola sebelum berangkat.</p></div>
<div><h2>Jelajahi</h2><ul><li><a href="{r}index.html#peta">Peta tujuan</a></li><li><a href="{r}rute.html">Rute perjalanan</a></li><li><a href="{r}kalender.html">Musim dan libur 2027</a></li><li><a href="{r}panduan.html">Panduan praktis</a></li><li><a href="{r}tentang.html">Tentang situs ini</a></li></ul></div>
<div><h2>Periksa sebelum berangkat</h2><ul><li><a href="https://www.bmkg.go.id">Cuaca dan gempa, BMKG</a></li><li><a href="https://magma.esdm.go.id">Status gunung api, MAGMA Indonesia</a></li><li><a href="https://www.indonesia.travel">Situs resmi Wonderful Indonesia</a></li></ul></div>
</div></footer>
<script src="{r}aset/situs.js?v={V}"></script>
</body>
</html>
''')

def rentang(bl):
    if len(bl) == 12: return "Sepanjang tahun"
    g = []; s = set(bl)
    for m in bl:
        if (m-2) % 12+1 not in s:
            a = m
            while a % 12+1 in s: a = a % 12+1
            g.append(BL[m-1] if a == m else f"{BL[m-1]}–{BL[a-1]}")
    return " dan ".join(g)
def musim(t): return f'<div class="musim" role="img" aria-label="Musim baik: {rentang(t["bulan"])}">' + "".join(f'<i{" class=ya" if m in t["bulan"] else ""}></i>' for m in range(1, 13)) + "</div>"
def kartu(s, r="", saring=False):
    t = T[s]
    d = f' data-slug="{s}" data-wil="{t["wil"]}" data-jenis="{" ".join(t["jenis"])}" data-bulan="{" ".join(map(str, t["bulan"]))}" data-teks="{e((t["nama"]+" "+t["prov"]+" "+D.WILAYAH[t["wil"]]+" "+t["inti"]+" "+" ".join(D.JENIS[j] for j in t["jenis"])).lower())}"' if saring else ""
    return f'''<article class="kartu"{d}><button class="simpan" data-simpan="{s}" aria-pressed="false" aria-label="Simpan {e(t["nama"])}" title="Simpan">{PENANDA}</button><div class="gbr"><img src="{r}aset/gambar/{s}.svg" alt="" width="800" height="600" loading="lazy"></div><h3><a href="{r}tujuan/{s}.html">{e(t["nama"])}</a></h3><p class="di">{e(t["prov"])}, {t["hari"]}</p><p class="inti">{e(t["inti"])}</p>{musim(t)}</article>'''
def acara(a, r=""):
    b, w, n, di, s, k, pasti = a
    return f'<li data-bulan="{b}"><img src="{r}aset/gambar/{s}.svg" alt="" width="96" height="96" loading="lazy"><div><span class="w">{e(w)}</span><h3><a href="{r}tujuan/{s}.html">{e(n)}</a></h3><p>{e(di)}. {e(k)}</p></div></li>'
ops = lambda d, semua: f'<option value="">{semua}</option>' + "".join(f'<option value="{k}">{v}</option>' for k, v in d)
obulan = list(enumerate(D.BULAN, 1))

# ---------- peta
tulis("aset/peta.svg", f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1040 390"><path fill="#1f6c83" d="{peta["tetangga"]}"/><path fill="#ffe3b0" d="{peta["indonesia"]}"/></svg>')
tulis("aset/ikon.svg", LOGO.replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" '))
# letak tulisan agar tidak bertumpuk: (geser x, geser y, rata)
LBL = {"borobudur":(-9,3,"end"),"prambanan":(-2,17,"middle"),"dieng":(-9,-3,"end"),"karimunjawa":(0,-10,"middle"),"bromo":(2,19,"start"),"ijen":(-4,-9,"end"),"ubud":(-2,24,"end"),"beratan":(-8,-25,"start"),"nusa-penida":(-4,37,"start"),"gili":(4,-10,"start"),"rinjani":(9,5,"start"),"komodo":(2,-11,"end"),"wae-rebo":(5,-10,"start"),"kelimutu":(9,3,"start"),"sumba":(0,18,"middle"),"jakarta":(0,-11,"middle"),"tanjung-puting":(9,4,"start"),"bukit-lawang":(-9,4,"end"),"toba":(9,4,"start"),"bukittinggi":(-9,4,"end"),"sabang":(9,3,"start"),"belitung":(0,-11,"middle"),"raja-ampat":(0,-11,"middle"),"sentani":(-8,-9,"end"),"derawan":(9,4,"start"),"togean":(0,17,"middle"),"toraja":(9,0,"start"),"bunaken":(-6,-10,"middle"),"ternate":(9,4,"start"),"banda":(0,17,"middle"),"wakatobi":(9,4,"start")}
PENDEK = {"sabang":"Sabang","toba":"Toba","bukittinggi":"Bukittinggi","jakarta":"Kota Tua","dieng":"Dieng","prambanan":"Prambanan","bromo":"Bromo","ijen":"Ijen","beratan":"Beratan","gili":"Gili","rinjani":"Rinjani","komodo":"Komodo","kelimutu":"Kelimutu","sumba":"Sumba","derawan":"Derawan","toraja":"Toraja","bunaken":"Bunaken","togean":"Togean","ternate":"Ternate","sentani":"Sentani"}
titik = ""
for t in D.T:
    x, y = px(t); dx, dy, ra = LBL[t["slug"]]
    titik += f'<g class="titik" data-slug="{t["slug"]}" tabindex="0" role="button" aria-label="{e(t["nama"])}" transform="translate({x:.1f} {y:.1f})"><circle class="kena" r="11"/><circle class="t" r="5.2"/><text x="{dx}" y="{dy}" text-anchor="{ra}">{e(PENDEK.get(t["slug"], t["nama"]))}</text></g>'

# ---------- beranda
awal = T["raja-ampat"]
def kartu_rute(R, r=""):
    return f'<a href="{r}rute.html#{R["id"]}"><div class="jalur">' + "".join(f'<img src="{r}aset/gambar/{s}.svg" alt="" loading="lazy">' for s, _, _ in R["langkah"]) + f'</div><div class="b"><h3>{R["nama"]}</h3><p><strong>{R["hari"]} hari, {R["bulan"]}.</strong> {R["cocok"]}.</p></div></a>'
halaman("index.html", "Endonesya: panduan wisata Indonesia", "31 tujuan wisata Indonesia dari Sabang sampai Sentani: kapan datang, cara ke sana, rute, serta kalender libur dan festival 2027.", f'''
<section class="wajah pita"><img src="aset/gambar/beranda.svg" alt="Ilustrasi kapal pinisi berlayar melewati gunung api saat fajar, dengan meru dan pohon kelapa di tepi pantai" fetchpriority="high">
<div class="isi"><div><h1>Mau ke mana di Indonesia?</h1><p>31 tempat dari Sabang sampai Sentani, lengkap dengan musim, jalan ke sana, dan hal yang perlu Anda tahu.</p></div>
<form class="pencari" id="pencari"><label for="p-bulan">Berangkat bulan<select id="p-bulan">{ops(obulan, "Bulan apa saja")}</select></label><label for="p-jenis">Ingin melihat<select id="p-jenis">{ops(D.JENIS.items(), "Apa saja")}</select></label><button class="utama" id="p-tombol">Lihat tujuan</button></form></div></section>
<section class="pita laut" id="peta"><div class="isi"><h2>Pilih dari peta</h2><p class="pengantar">Ketuk sebuah titik untuk mengenal tempatnya.</p>
<div class="petawrap" tabindex="0" role="region" aria-label="Peta tujuan, dapat digeser"><div class="peta"><svg viewBox="0 0 1040 390" aria-label="Peta Indonesia dengan 31 tujuan"><image href="aset/peta.svg" width="1040" height="390"/>{titik}</svg></div></div>
<div class="kartupeta" id="kartupeta" aria-live="polite"><img src="aset/gambar/raja-ampat.svg" alt=""><div><h3>{awal["nama"]}</h3><p>{awal["inti"]}</p></div><a class="tombol" href="tujuan/raja-ampat.html">Baca panduannya</a></div></div></section>
<section class="pita" id="tujuan"><div class="isi"><h2>Semua tujuan</h2>
<div class="saring"><label for="cari">Cari<input type="search" id="cari" placeholder="Nama tempat atau provinsi" autocomplete="off"></label><label for="wilayah">Wilayah<select id="wilayah">{ops(D.WILAYAH.items(), "Semua wilayah")}</select></label><label for="jenis">Jenis<select id="jenis">{ops(D.JENIS.items(), "Semua jenis")}</select></label><label for="bulan">Musim baik di bulan<select id="bulan">{ops(obulan, "Semua bulan")}</select></label></div>
<div class="hasil"><span id="jumlah" role="status">Semua 31 tujuan</span><label class="cek" for="hanya"><input type="checkbox" id="hanya"><span>Hanya yang tersimpan (<span class="jml">0</span>)</span></label><button class="teks" id="ulang" hidden>Hapus saringan</button><a id="kirim" hidden href="#">Kirim daftar lewat WhatsApp</a></div>
<p class="kosong" id="kosong" hidden></p>
<div class="kisi" id="kisi">{"".join(kartu(t["slug"], saring=True) for t in D.T)}</div>
<p class="di" style="margin:26px 0 0;font-size:15px">Dua belas ruas di bawah tiap tujuan mewakili Januari sampai Desember. Ruas merah menandai musim yang baik.</p></div></section>
<section class="pita fajar"><div class="isi"><h2>Rute yang sudah disusun</h2><p class="pengantar">Urutannya mengikuti arah jalan dan jadwal kapal, bukan sekadar daftar tempat.</p><div class="rute">{"".join(kartu_rute(R) for R in D.RUTE)}</div></div></section>
<section class="pita laut"><div class="isi"><h2>Acara berikutnya</h2><ul class="acara" id="acara-dekat">{"".join(acara(a) for a in D.ACARA)}</ul><p style="margin:26px 0 0"><a class="tombol" href="kalender.html">Lihat kalender 2027</a></p></div></section>
''', "tujuan", ld={"@context":"https://schema.org","@type":"WebSite","name":"Endonesya","url":SITUS,"inLanguage":"id"})

# ---------- foto (berkas _build/foto.json: slug -> alt, pencipta, lisensi, tautan)
_fp = os.path.join(os.path.dirname(os.path.abspath(__file__)), "foto.json")
FOTO = json.load(open(_fp, encoding="utf-8")) if os.path.exists(_fp) else {}
def foto(s):
    if s not in FOTO: return ""
    p = FOTO[s]; lis = f'<a href="{e(p["licurl"])}">{e(p["lic"])}</a>' if p["licurl"] else e(p["lic"])
    return f'<figure class="foto"><img src="../aset/foto/{s}.jpg" alt="{e(p["alt"])}" width="{p["w"]}" height="{p["h"]}" loading="lazy"><figcaption>{e(p["alt"])}. Foto: {e(p["artist"])}, <a href="{e(p["page"])}">Wikimedia Commons</a>, {lis}, diperkecil.</figcaption></figure>'
# ---------- halaman tujuan
def lanjut(t):
    lain = sorted((x for x in D.T if x is not t and x["slug"] not in t["dekat"]), key=lambda x: (x["lat"]-t["lat"])**2+(x["lon"]-t["lon"])**2)
    return (t["dekat"] + [x["slug"] for x in lain])[:4]
for t in D.T:
    s = t["slug"]; x, y = px(t); w, h = 300, 176
    vx, vy = min(max(x-w/2, 0), 1040-w), min(max(y-h/2, 0), 390-h)
    cek = f'<aside class="cekdulu"><h2>Periksa dulu</h2><p>{e(t["periksa"])}</p><p><a href="{t["sumber"][1]}">{e(t["sumber"][0])}</a>. Dicatat {D.DIPERIKSA}.</p></aside>' if t["periksa"] else ""
    rt = [R for R in D.RUTE if any(l[0] == s for l in R["langkah"])]
    halaman(f"tujuan/{s}.html", f'{t["nama"]}: kapan datang dan cara ke sana', f'{t["inti"]} Musim baik {rentang(t["bulan"])}, waktu ideal {t["hari"]}.', f'''
<div class="sampul"><div class="kepala"><p class="di" style="margin:0 0 6px">{e(t["prov"])}, {D.WILAYAH[t["wil"]]}</p><h1>{e(t["nama"])}</h1><p class="pengantar">{e(t["inti"])}</p><button class="tombol" data-simpan="{s}" aria-pressed="false"><span>Simpan tujuan</span></button></div>
<figure><img src="../aset/gambar/{s}.svg" alt="Ilustrasi {e(t["nama"])}"><figcaption>Ilustrasi, bukan foto</figcaption></figure></div>
<div class="pita" style="padding-block:0"><div class="isi"><dl class="fakta"><div><dt>Lama kunjungan</dt><dd>{t["hari"]}</dd></div><div><dt>Tenaga</dt><dd>{t["tenaga"]}</dd></div><div><dt>Zona waktu</dt><dd>{t["zona"]}</dd></div><div class="lebar"><dt>Musim baik: {rentang(t["bulan"])}</dt><dd style="margin-top:8px">{musim(t)}<div class="hrf" aria-hidden="true">{"".join(f"<span>{b[0]}</span>" for b in BL)}</div></dd></div></dl>
</div></div>
<div class="pita"><div class="isi dua"><div>
{foto(s)}<section>{"".join(f"<p>{e(c)}</p>" for c in t["cerita"])}</section>
<section><h2>Yang bisa dilakukan</h2><ul class="lakukan">{"".join(f"<li>{e(l)}</li>" for l in t["lakukan"])}</ul></section>
<section><h2>Cara ke sana</h2><p>{e(t["capai"])}</p></section>
<section><h2>Kapan datang</h2><p>{e(t["kapan"])}</p></section>
</div><div>{cek}<h2>Perlu diketahui</h2><ul class="tahu">{"".join(f"<li>{e(k)}</li>" for k in t["tahu"])}</ul>
<div class="lokasi"><svg viewBox="{vx:.0f} {vy:.0f} {w} {h}" role="img" aria-label="Letak {e(t["nama"])} di peta"><image href="../aset/peta.svg" width="1040" height="390"/><circle cx="{x:.1f}" cy="{y:.1f}" r="13" fill="#e8335f" opacity=".3"/><circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="#e8335f" stroke="#fff" stroke-width="1.6"/></svg><p><a href="https://www.google.com/maps/search/?api=1&amp;query={t["lat"]},{t["lon"]}">Buka di Google Maps</a></p></div>
{"".join(f'<p style="margin:20px 0 0">Bagian dari rute <a href="../rute.html#{R["id"]}">{R["nama"]}</a>.</p>' for R in rt)}</div></div></div>
<section class="pita fajar"><div class="isi"><h2>Lanjutkan ke</h2><div class="kisi" style="margin-top:24px">{"".join(kartu(d, "../") for d in lanjut(t))}</div></div></section>
''', "tujuan", s, {"@context":"https://schema.org","@type":"TouristDestination","name":t["nama"],"description":t["inti"],"url":f"{SITUS}tujuan/{s}.html","geo":{"@type":"GeoCoordinates","latitude":t["lat"],"longitude":t["lon"]},"containedInPlace":{"@type":"AdministrativeArea","name":t["prov"]}})

# ---------- rute
halaman("rute.html", "Rute wisata Indonesia 6 sampai 11 hari", "Enam rute perjalanan di Jawa, Flores, Bali dan Lombok, Sumatra Utara, Sulawesi, dan jalur rempah Maluku, disusun hari demi hari.", f'''
<div class="pita laut"><div class="isi"><h1>Rute perjalanan</h1><p class="pengantar">Enam rute untuk satu cuti panjang. Hitungan harinya belum termasuk penerbangan dari kota Anda, dan setiap rute sebaiknya diberi satu hari cadangan.</p></div></div>
<div class="pita" style="padding-top:0"><div class="isi">{"".join(f"""<section class="rinci" id="{R["id"]}"><header><div><h2>{R["nama"]}</h2><p>{R["cocok"]}. Musim terbaik {R["bulan"]}.</p></div><span class="lama">{R["hari"]} hari</span></header><ol class="langkah">{"".join(f'<li><img src="aset/gambar/{s}.svg" alt="" loading="lazy" width="800" height="600"><b>{h}</b><a href="tujuan/{s}.html">{e(T[s]["nama"])}</a><p>{e(k)}.</p></li>' for s, h, k in R["langkah"])}</ol></section>""" for R in D.RUTE)}</div></div>''', "rute", "bromo")

# ---------- kalender
def tgl(m, a, z=None):
    d = datetime.date(2027, m, a); return HARI[d.weekday()]
lib = ""
for m in range(1, 13):
    it = [l for l in D.LIBUR if l[0] == m]
    if it: lib += f'<div><h3>{D.BULAN[m-1]}</h3><ul>' + "".join(f'<li class="{j}"><b>{a if a == z else f"{a}–{z}"} {tgl(mm, a)[:3]}{"" if a == z else "–"+tgl(mm, z)[:3]}</b><span>{e(n)}</span></li>' for mm, a, z, n, j in it) + '</ul></div>'
# (hari, tanggal, cara, saran)
PANJANG = [
 (10,(3,6),(3,15),"Nyepi dan Idulfitri bertemu","Bali berhenti total pada 8 Maret, dan arus mudik memadati Jawa dan Sumatra.",["raja-ampat","banda"]),
 (6,(5,15),(5,20),"Iduladha sampai Waisak","Awal kemarau, saat gunung dan laut sama-sama enak didatangi.",["ijen","toba","komodo"]),
 (4,(3,25),(3,28),"Wafat Yesus Kristus sampai Paskah","Laut di timur masih tenang.",["raja-ampat"]),
 (4,(5,6),(5,9),"Kenaikan Yesus Kristus, dengan cuti Jumat","Pas untuk satu kota dan sekitarnya.",["prambanan","bukittinggi"]),
 (4,(8,14),(8,17),"Hari Kemerdekaan, dengan cuti Senin","Puncak kemarau: udara gunung paling jernih, malam paling dingin.",["dieng","karimunjawa"]),
 (3,(2,5),(2,7),"Imlek","Masih musim hujan. Pilih kota yang tetap menyenangkan saat hujan.",["jakarta"]),
 (3,(12,24),(12,26),"Natal","Musim ramai di mana-mana; pesan kamar dan tiket sejak Oktober.",["bunaken"]),
]
libur = {datetime.date(2027, m, d) for m, a, z, n, j in D.LIBUR for d in range(a, z+1)}
for n, a, z, jd, _, _ in PANJANG:  # pastikan hitungan benar
    A, Z = datetime.date(2027, *a), datetime.date(2027, *z); hr = [A+datetime.timedelta(i) for i in range((Z-A).days+1)]
    kerja = [h for h in hr if h.weekday() < 5 and h not in libur]
    assert len(hr) == n and len(kerja) == (1 if "cuti Jumat" in jd or "cuti Senin" in jd else 0), (jd, kerja)
def rg(a, z): return f"{a[1]}–{z[1]} {D.BULAN[a[0]-1]}"
pj = "".join(f'<li><b class="n">{n} hari</b><p><strong>{rg(a, z)}</strong><br>{e(j)}</p><p>{e(k)} Coba {" atau ".join(f"""<a href="tujuan/{s}.html">{e(T[s]["nama"])}</a>""" for s in sl)}.</p></li>' for n, a, z, j, k, sl in PANJANG)
mat = ""
for w, nw in D.WILAYAH.items():
    mat += f'<tr class="wil"><th colspan="13" scope="colgroup">{nw}</th></tr>' + "".join(f'<tr><th scope="row"><a href="tujuan/{t["slug"]}.html">{e(PENDEK.get(t["slug"], t["nama"]))}</a></th>' + "".join(f'<td class="ya"><span class="lewati">Baik</span></td>' if m in t["bulan"] else "<td></td>" for m in range(1, 13)) + "</tr>" for t in D.T if t["wil"] == w)
halaman("kalender.html", "Kalender wisata 2027: libur, festival, dan musim", "Hari libur nasional dan cuti bersama 2027, libur panjang, festival daerah, dan bulan terbaik untuk 31 tujuan wisata Indonesia.", f'''
<div class="pita laut"><div class="isi"><h1>Kalender wisata 2027</h1><p class="pengantar">Ada satu libur sepuluh hari pada Maret dan satu libur enam hari pada Mei. Sisanya tinggal dicocokkan dengan musim.</p><ul class="panjang">{pj}</ul></div></div>
<section class="pita"><div class="isi"><h2>Musim baik tiap tujuan</h2><p class="pengantar">Kotak merah berarti cuaca dan laut biasanya mendukung. Cuaca tiap tahun berbeda, jadi tetap periksa prakiraan BMKG.</p><div class="gulir" style="margin-top:20px" tabindex="0" role="region" aria-label="Tabel musim, dapat digeser"><table class="matriks"><thead><tr><th></th>{"".join(f'<th scope="col" data-b="{i}">{b[0]}<span>{b[1:]}</span></th>' for i, b in enumerate(BL, 1))}</tr></thead><tbody>{mat}</tbody></table></div></div></section>
<section class="pita fajar"><div class="isi"><h2>Festival dan upacara</h2><p class="pengantar">Sebagian tanggal ditentukan tetua adat atau baru diumumkan panitia menjelang acara. Yang belum pasti kami tulis dengan “sekitar”.</p><ul class="acara">{"".join(acara(a) for a in D.ACARA)}</ul></div></section>
<section class="pita"><div class="isi"><h2>Hari libur nasional dan cuti bersama</h2><p class="pengantar">Ada 18 hari libur nasional dan 8 hari cuti bersama menurut SKB Tiga Menteri tertanggal 15 September 2026, seperti dimuat <a href="https://www.cnbcindonesia.com/lifestyle/20261224102927-33-796995/daftar-libur-nasional-dan-cuti-bersama-tahun-2027-catat-tanggalnya">media nasional</a>.</p><div class="bulanan">{lib}</div></div></section>''', "kalender", "beratan")

# ---------- panduan
BAWA = ["KTP atau paspor","Uang tunai pecahan kecil","Kartu uang elektronik","Obat pribadi dan resepnya","Oralit dan obat diare","Antinyamuk","Tabir surya ramah karang","Botol minum isi ulang","Jas hujan ringan","Jaket untuk dataran tinggi","Kain atau sarung untuk pura dan masjid","Sepatu yang tidak licin","Senter kepala","Pengisi daya dan bank daya","Kantong kedap air","Masker dan snorkel sendiri","Kantong untuk membawa pulang sampah","Salinan tiket dan nomor penginapan"]
halaman("panduan.html", "Panduan praktis wisata Indonesia", "Memilih musim, transportasi, tiga zona waktu, uang, keselamatan, sopan santun, dan daftar bawaan untuk berwisata di Indonesia.", f'''
<div class="pita laut"><div class="isi"><h1>Panduan praktis</h1><p class="pengantar">Hal-hal yang berlaku hampir di semua tujuan, supaya tidak perlu dicari satu per satu.</p><nav class="lompat" aria-label="Bagian">{"".join(f'<a href="#{i}">{n}</a>' for i, n in (("musim","Musim"),("jalan","Transportasi"),("waktu","Zona waktu"),("uang","Uang"),("selamat","Keselamatan"),("santun","Sopan santun"),("bawaan","Daftar bawaan")))}</nav></div></div>
<section class="pita" id="musim"><div class="isi"><h2>Kemarau di Jawa bukan kemarau di Maluku</h2><div class="tiga"><div><h3>Jawa, Bali, Nusa Tenggara</h3><p>Kering kira-kira April sampai Oktober. Gunung paling enak didaki dan laut paling jernih pada masa ini. Juli dan Agustus juga paling ramai.</p></div><div><h3>Sumatra dan Kalimantan</h3><p>Hujan lebih merata sepanjang tahun. Pertengahan tahun cenderung lebih kering, tetapi kabut asap bisa muncul pada puncak kemarau.</p></div><div><h3>Maluku dan Papua Barat Daya</h3><p>Polanya bisa berkebalikan. Pertengahan tahun justru berangin dan berombak, sedangkan Raja Ampat paling tenang sekitar Oktober sampai April.</p></div></div></div></section>
<section class="pita fajar" id="jalan"><div class="isi"><h2>Berpindah antarpulau</h2><div class="tiga"><div><h3>Pesawat</h3><p>Jakarta, Surabaya, Denpasar, dan Makassar adalah simpul utamanya. Untuk Indonesia timur, hampir semua jalur lewat Makassar. Beri jeda sedikitnya tiga jam bila tiketnya terpisah.</p></div><div><h3>Kereta</h3><p>Cara paling nyaman melintasi Jawa. Tiket dijual di aplikasi Access by KAI, dan tiket libur panjang cepat habis.</p></div><div><h3>Kapal Pelni</h3><p>Murah dan menjangkau pulau yang jarang didatangi pesawat. Jadwalnya beberapa kali sebulan, jadi rencana harus mengikuti kapal, bukan sebaliknya.</p></div><div><h3>Feri dan kapal cepat</h3><p>Tiket feri ASDP di lintasan utama dibeli lewat Ferizy sebelum tiba di pelabuhan. Kapal cepat bisa batal karena ombak, terutama Desember sampai Februari.</p></div><div><h3>Sepeda motor</h3><p>Wajib SIM C dan helm. Periksa rem dan foto kondisi motor sebelum membawanya pergi. Asuransi perjalanan sering menolak klaim tanpa SIM.</p></div><div><h3>Mobil dengan sopir</h3><p>Sering lebih murah daripada dugaan bila dibagi tiga atau empat orang. Tanyakan apakah harga sudah termasuk bensin, parkir, dan makan sopir.</p></div></div></div></section>
<section class="pita" id="waktu"><div class="isi"><h2>Jam berapa di sana sekarang</h2><div class="jam"><div><b data-zona="Asia/Jakarta">--.--</b><p>WIB: Sumatra, Jawa, Kalimantan Barat dan Tengah</p></div><div><b data-zona="Asia/Makassar">--.--</b><p>WITA: Bali, Nusa Tenggara, Sulawesi, Kalimantan lainnya</p></div><div><b data-zona="Asia/Jayapura">--.--</b><p>WIT: Maluku dan Papua</p></div></div></div></section>
<section class="pita fajar" id="uang"><div class="isi"><h2>Uang</h2><div class="tiga"><div><h3>Tunai masih perlu</h3><p>QRIS diterima luas di kota, tetapi pulau kecil dan desa sering hanya menerima tunai. Ambil uang di kota terakhir sebelum menyeberang.</p></div><div><h3>Harga hari libur</h3><p>Taman nasional membedakan tarif hari kerja dan hari libur, juga tarif WNI dan WNA. Beberapa daerah menambah retribusi sendiri.</p></div><div><h3>Beli dari yang punya tempat</h3><p>Pemandu setempat, warung, dan penginapan warga membuat uang Anda tinggal di desa yang Anda datangi.</p></div></div></div></section>
<section class="pita" id="selamat"><div class="isi"><h2>Nomor darurat</h2><ul class="nomor"><li><b>112</b>Panggilan darurat umum, di daerah yang sudah melayaninya</li><li><b>115</b>Basarnas, untuk pencarian dan pertolongan</li><li><b>119</b>Ambulans dan gawat darurat medis</li><li><b>110</b>Polisi</li></ul>
<div class="tiga" style="margin-top:44px"><div><h3>Di laut</h3><p>Pastikan ada jaket pelampung untuk setiap orang. Batalkan bila nakhoda ragu. Jangan berenang di pantai berombak besar yang tidak dijaga.</p></div><div><h3>Di gunung</h3><p>Periksa status di MAGMA Indonesia pada hari keberangkatan. Radius bahaya berlaku juga bagi yang hanya ingin berfoto.</p></div><div><h3>Gempa dan tsunami</h3><p>Bila gempa terasa kuat atau lama di pesisir, segera naik ke tempat tinggi tanpa menunggu sirene. Pasang aplikasi Info BMKG.</p></div><div><h3>Malaria dan demam berdarah</h3><p>Papua, sebagian Nusa Tenggara Timur, Maluku, dan Kalimantan memerlukan kewaspadaan malaria. Temui dokter beberapa minggu sebelum berangkat.</p></div><div><h3>Satwa</h3><p>Monyet, anjing, dan kelelawar bisa membawa rabies. Bila tergigit, cuci luka dengan sabun dan air mengalir 15 menit, lalu segera ke fasilitas kesehatan.</p></div><div><h3>Sinyal</h3><p>Unduh peta luring dan kabari keluarga sebelum masuk ke pulau atau gunung. Operator yang kuat di kota belum tentu hidup di sana.</p></div></div></div></section>
<section class="pita fajar" id="santun"><div class="isi"><h2>Sopan santun</h2><div class="tiga"><div><h3>Bertamu ke kampung adat</h3><p>Lapor dan ikuti penyambutan lebih dulu. Lepas alas kaki bila tuan rumah melakukannya. Minta izin sebelum memotret orang, makam, atau upacara.</p></div><div><h3>Rumah ibadah</h3><p>Tutup bahu dan lutut, bicara pelan, dan jangan berjalan di depan orang yang sedang beribadah.</p></div><div><h3>Alam</h3><p>Jangan menyentuh karang, memberi makan satwa, atau mengambil pasir dan kerang. Bawa turun semua sampah.</p></div><div><h3>Drone</h3><p>Banyak taman nasional, candi, dan kampung mewajibkan izin. Tanyakan kepada pengelola sebelum menerbangkannya.</p></div></div></div></section>
<section class="pita" id="bawaan"><div class="isi"><h2>Daftar bawaan</h2><p class="pengantar">Centang sambil berkemas. Tandanya tersimpan di peramban ini saja.</p><div class="bawaan">{"".join(f'<label class="cek" for="b{i}"><input type="checkbox" id="b{i}">{b}</label>' for i, b in enumerate(BAWA))}</div><p style="margin-top:22px"><button class="tombol garis" id="kosongkan" type="button">Kosongkan semua tanda</button></p></div></section>'''.replace('<div class="bawaan">','<div class="bawaan" id="daftar-bawaan">'), "panduan", "raja-ampat")

# ---------- tentang & 404
halaman("tentang.html", "Tentang Endonesya", "Bagaimana panduan wisata Endonesya disusun, dari mana datanya, dan apa saja batasnya.", f'''
<div class="pita laut"><div class="isi"><h1>Tentang Endonesya</h1><p class="pengantar">Panduan wisata Indonesia dalam bahasa Indonesia, tanpa iklan paket dan tanpa ulasan bayaran.</p></div></div>
<div class="pita"><div class="isi prosa" style="padding-top:0">
<h2 style="margin-top:0">Yang ada di sini</h2><p>Situs ini memuat {len(D.T)} tujuan, {len(D.RUTE)} rute, dan kalender 2027. Pilihannya tidak lengkap. Kami mendahulukan tempat yang bisa didatangi sendiri, mewakili semua wilayah, dan cukup kami ketahui untuk ditulis dengan jujur.</p>
<h2>Dari mana datanya</h2><p>Tarif, kuota, dan penutupan dikumpulkan dari pemberitaan dan laman pengelola yang bisa dibaca pada {D.DIPERIKSA}. Hal yang mudah berubah ditaruh di kotak kuning “Periksa dulu” beserta tautannya. Waktu tempuh adalah perkiraan dalam keadaan lancar.</p>
<h2>Batasnya</h2><ul><li>Kami tidak menjual tiket dan tidak menerima pemesanan.</li><li>Musim baik adalah kebiasaan bertahun-tahun, bukan ramalan.</li><li>Untuk keselamatan, keputusan petugas, nakhoda, dan BMKG selalu lebih benar daripada halaman ini.</li></ul>
<h2>Gambar</h2><p>{"Gambar bergaya poster adalah ilustrasi yang dibuat untuk situs ini; bentuk dan letak benda di dalamnya disederhanakan. Foto di halaman tujuan berasal dari Wikimedia Commons, dengan nama pencipta dan lisensinya di bawah tiap foto." if FOTO else "Semua gambar adalah ilustrasi yang dibuat untuk situs ini, bukan foto. Bentuk dan letak benda di dalamnya disederhanakan."} Garis pantai pada peta berasal dari data publik Natural Earth; pulau yang sangat kecil tidak tergambar.</p>
<h2>Privasi</h2><p>Tidak ada pelacak dan tidak ada pendaftaran. Daftar tujuan tersimpan dan daftar bawaan hanya dicatat di peramban Anda.</p></div></div>''', "", "beranda")
halaman("404.html", "Halaman tidak ditemukan", "Halaman yang Anda cari tidak ada di Endonesya.", '''
<div class="pita laut"><div class="isi" style="min-height:46vh;display:grid;align-content:center;justify-items:start;gap:18px"><h1>Anda sedikit tersesat</h1><p class="pengantar" style="margin:0">Halaman ini tidak ada, atau alamatnya berubah.</p><a class="tombol" href="/index.html#peta">Kembali ke peta</a></div></div>''', noindex=True)

hal = ["", "rute.html", "kalender.html", "panduan.html", "tentang.html"] + [f"tujuan/{s}.html" for s in T]
tulis("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{SITUS}{h}</loc></url>\n" for h in hal) + "</urlset>\n")
tulis("robots.txt", f"User-agent: *\nDisallow: /_build/\nSitemap: {SITUS}sitemap.xml\n")
tulis(".htaccess", '''ErrorDocument 404 /404.html
Options -Indexes
<IfModule mod_rewrite.c>
RewriteEngine On
RewriteRule ^_build(/|$) - [F,L]
RewriteCond %{HTTP_HOST} ^www\\.endonesya\\.com$ [NC]
RewriteRule ^ https://endonesya.com%{REQUEST_URI} [R=301,L]
RewriteCond %{HTTPS} !=on
RewriteCond %{HTTP:X-Forwarded-Proto} !=https
RewriteRule ^ https://endonesya.com%{REQUEST_URI} [R=301,L]
</IfModule>
<IfModule mod_deflate.c>
AddOutputFilterByType DEFLATE text/html text/css application/javascript text/javascript image/svg+xml application/xml
</IfModule>
<IfModule mod_expires.c>
ExpiresActive On
ExpiresByType image/svg+xml "access plus 7 days"
ExpiresByType image/jpeg "access plus 30 days"
ExpiresByType font/woff2 "access plus 1 year"
ExpiresByType text/css "access plus 1 year"
ExpiresByType application/javascript "access plus 1 year"
ExpiresByType text/javascript "access plus 1 year"
</IfModule>
AddType font/woff2 .woff2
AddType image/svg+xml .svg
''')
print("Selesai:", len(hal)+1, "halaman")
