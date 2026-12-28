"use strict";
{
const $ = (s, d = document) => d.querySelector(s), $$ = (s, d = document) => [...d.querySelectorAll(s)];
const X = JSON.parse($("#teks").textContent), isi = (t, n) => t.replace("{n}", n), DIR = document.body.dataset.dir;
const KUNCI = "endonesya-simpan", KUNCIBAWA = "endonesya-bawaan";
const baca = k => { try { const a = JSON.parse(localStorage.getItem(k)); return Array.isArray(a) ? a : []; } catch { return []; } };
const tulis = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch {} };
let simpanan = baca(KUNCI);

// ---------- simpan tujuan
function segarkan() {
  $$("[data-simpan]").forEach(b => {
    const ya = simpanan.includes(b.dataset.simpan);
    b.setAttribute("aria-pressed", ya);
    const t = $("span", b); if (t) t.textContent = ya ? X.tersimpan : X.simpan;
  });
  $$(".jml").forEach(e => e.textContent = simpanan.length);
}
document.addEventListener("click", e => {
  const b = e.target.closest("[data-simpan]"); if (!b) return;
  e.preventDefault();
  const s = b.dataset.simpan;
  simpanan = simpanan.includes(s) ? simpanan.filter(x => x !== s) : [...simpanan, s];
  tulis(KUNCI, simpanan); segarkan(); saring();
});

// ---------- saringan beranda
const kisi = $("#kisi"); let daftar = "";
function saring() {
  if (!kisi) return;
  const q = $("#cari").value.trim().toLowerCase(), w = $("#wilayah").value, j = $("#jenis").value, bl = $("#bulan").value, hanya = $("#hanya").checked;
  let n = 0; const nama = [];
  $$(".kartu", kisi).forEach(k => {
    const d = k.dataset;
    const ok = (!q || d.teks.includes(q)) && (!w || d.wil === w) && (!j || d.jenis.split(" ").includes(j)) && (!bl || d.bulan.split(" ").includes(bl)) && (!hanya || simpanan.includes(d.slug));
    k.hidden = !ok; k.style.display = ok ? "" : "none"; if (ok) { n++; nama.push([$("h3", k).textContent, d.slug]); }
    const t = $(`.titik[data-slug="${d.slug}"]`); if (t) t.classList.toggle("redup", !ok);
  });
  $("#jumlah").textContent = n === $$(".kartu", kisi).length ? isi(X.semua, n) : n === 1 ? X.cocok1 : isi(X.cocok, n);
  $("#ulang").hidden = !(q || w || j || bl || hanya);
  $("#kosong").hidden = n > 0;
  $("#kosong").textContent = hanya && !simpanan.length ? X.kosong : X.tidak;
  const wa = $("#kirim"), sl = $("#salin"); wa.hidden = sl.hidden = !(hanya && n);
  daftar = X.rencana + "\n" + nama.map(([a, s]) => `- ${a}: https://endonesya.com/${DIR}tujuan/${s}.html`).join("\n");
  wa.href = "https://wa.me/?text=" + encodeURIComponent(daftar); sl.textContent = X.salin;
}
if (kisi) {
  ["cari", "wilayah", "jenis", "bulan", "hanya"].forEach(i => $("#" + i).addEventListener("input", saring));
  $("#ulang").addEventListener("click", () => { ["cari", "wilayah", "jenis", "bulan"].forEach(i => $("#" + i).value = ""); $("#hanya").checked = false; saring(); });
  $("#salin").addEventListener("click", async e => { try { await navigator.clipboard.writeText(daftar); e.target.textContent = X.disalin; } catch {} });
  const hitung = () => {
    const b = $("#p-bulan").value, j = $("#p-jenis").value;
    const n = $$(".kartu", kisi).filter(k => (!b || k.dataset.bulan.split(" ").includes(b)) && (!j || k.dataset.jenis.split(" ").includes(j))).length;
    $("#p-tombol").textContent = n > 1 ? isi(X.lihat, n) : n ? X.lihat1 : X.nihil;
  };
  $("#p-bulan").addEventListener("input", hitung); $("#p-jenis").addEventListener("input", hitung); hitung();
  $("#pencari").addEventListener("submit", e => {
    e.preventDefault(); $("#bulan").value = $("#p-bulan").value; $("#jenis").value = $("#p-jenis").value;
    $("#cari").value = ""; $("#wilayah").value = ""; $("#hanya").checked = false; saring(); $("#tujuan").scrollIntoView();
  });
  const dariHash = () => { if (location.hash === "#tersimpan") { $("#hanya").checked = true; saring(); $("#tujuan").scrollIntoView(); } };
  addEventListener("hashchange", dariHash);
  $$('a[href$="#tersimpan"]').forEach(a => a.addEventListener("click", () => setTimeout(dariHash)));
  // peta
  const kp = $("#kartupeta");
  const pilih = t => {
    $$(".titik.pilih").forEach(x => x.classList.remove("pilih")); t.classList.add("pilih"); t.parentNode.append(t);
    const k = $(`.kartu[data-slug="${t.dataset.slug}"]`);
    $("img", kp).src = $("img", k).getAttribute("src"); $("h3", kp).textContent = $("h3", k).textContent;
    $("p", kp).textContent = $("p.inti", k).textContent; $("a", kp).href = $("h3 a", k).getAttribute("href");
  };
  $$(".titik").forEach(t => {
    t.addEventListener("click", () => pilih(t));
    t.addEventListener("keydown", e => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); pilih(t); $("a", kp).focus(); } });
  });
  saring(); dariHash();
}

// ---------- acara terdekat dan bulan berjalan
const kini = new Date(), bln = kini.getFullYear() === 2027 ? kini.getMonth() + 1 : kini.getFullYear() < 2027 ? 1 : 13;
const ac = $("#acara-dekat");
if (ac) {
  const semua = $$("li", ac), nanti = semua.filter(l => +l.dataset.bulan >= bln).slice(0, 4);
  const tampil = nanti.length ? nanti : semua.slice(0, 4);
  semua.forEach(l => { l.style.display = tampil.includes(l) ? "" : "none"; });
}
$$(`.matriks thead th[data-b="${kini.getMonth() + 1}"]`).forEach(t => t.classList.add("kini"));

// ---------- jam tiga zona
const jam = $$("[data-zona]");
if (jam.length) {
  const detak = () => jam.forEach(e => e.textContent = new Date().toLocaleTimeString(document.documentElement.lang === "id" ? "id-ID" : "en-GB", { hour: "2-digit", minute: "2-digit", timeZone: e.dataset.zona }));
  detak(); setInterval(detak, 5000);
}

// ---------- daftar bawaan
const bw = $("#daftar-bawaan");
if (bw) {
  let ada = baca(KUNCIBAWA);
  $$("input", bw).forEach(i => {
    i.checked = ada.includes(i.id);
    i.addEventListener("change", () => { ada = $$("input:checked", bw).map(x => x.id); tulis(KUNCIBAWA, ada); });
  });
  $("#kosongkan").addEventListener("click", () => { $$("input", bw).forEach(i => i.checked = false); tulis(KUNCIBAWA, []); });
}
segarkan();

// ---------- bahasa: tutup menu, ingat pilihan, tawarkan bahasa peramban
const menu = $(".bahasa"), KB = "endonesya-bahasa", ambil = () => { try { return localStorage.getItem(KB); } catch { return "x"; } }, ingat = v => { try { localStorage.setItem(KB, v); } catch {} };
document.addEventListener("click", e => {
  const a = e.target.closest("[data-bahasa]"); if (a) { ingat(a.dataset.bahasa); if (location.hash) a.hash = location.hash; }
  if (menu.open && !menu.contains(e.target)) menu.open = false;
});
document.addEventListener("keydown", e => { if (e.key === "Escape" && menu.open) { menu.open = false; $("summary", menu).focus(); } });
const TAWAR = { id: "Baca halaman ini dalam bahasa Indonesia", en: "Read this page in English", zh: "阅读本页的简体中文版", ja: "このページを日本語で読む", ko: "이 페이지를 한국어로 읽기", de: "Diese Seite auf Deutsch lesen", fr: "Lire cette page en français", nl: "Lees deze pagina in het Nederlands", ar: "اقرأ هذه الصفحة بالعربية" };
const sini = document.documentElement.lang.slice(0, 2), mau = (navigator.languages || [navigator.language || ""]).map(l => l.slice(0, 2).toLowerCase()).find(l => TAWAR[l]);
const tuju = mau && mau !== sini && !ambil() && $(`.bahasa [data-bahasa="${mau}"]`);
if (tuju) {
  const d = document.createElement("div"); d.className = "saran"; d.lang = mau;
  const a = document.createElement("a"); a.href = tuju.href; a.dataset.bahasa = mau; a.textContent = TAWAR[mau];
  const b = document.createElement("button"); b.type = "button"; b.textContent = "×"; b.setAttribute("aria-label", "×"); b.onclick = () => { ingat(sini); d.remove(); };
  d.append(a, b); $(".atas").before(d);
}
}
