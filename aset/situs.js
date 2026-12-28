"use strict";
{
const $ = (s, d = document) => d.querySelector(s), $$ = (s, d = document) => [...d.querySelectorAll(s)];
const KUNCI = "endonesya-simpan", KUNCIBAWA = "endonesya-bawaan";
const baca = k => { try { const a = JSON.parse(localStorage.getItem(k)); return Array.isArray(a) ? a : []; } catch { return []; } };
const tulis = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch {} };
let simpanan = baca(KUNCI);

// ---------- simpan tujuan
function segarkan() {
  $$("[data-simpan]").forEach(b => {
    const ya = simpanan.includes(b.dataset.simpan);
    b.setAttribute("aria-pressed", ya);
    const t = $("span", b); if (t) t.textContent = ya ? "Tersimpan" : "Simpan tujuan";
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
const kisi = $("#kisi");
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
  $("#jumlah").textContent = n === 31 ? "Semua 31 tujuan" : n + " tujuan cocok";
  $("#ulang").hidden = !(q || w || j || bl || hanya);
  $("#kosong").hidden = n > 0;
  $("#kosong").textContent = hanya && !simpanan.length ? "Belum ada tujuan yang disimpan. Ketuk lambang penanda di pojok gambar untuk menyimpannya." : "Tidak ada tujuan yang cocok. Coba longgarkan salah satu saringan.";
  const wa = $("#kirim"); wa.hidden = !(hanya && n);
  wa.href = "https://wa.me/?text=" + encodeURIComponent("Rencana jalan-jalan kita:\n" + nama.map(([a, s]) => `- ${a}: https://endonesya.com/tujuan/${s}.html`).join("\n"));
}
if (kisi) {
  ["cari", "wilayah", "jenis", "bulan", "hanya"].forEach(i => $("#" + i).addEventListener("input", saring));
  $("#ulang").addEventListener("click", () => { ["cari", "wilayah", "jenis", "bulan"].forEach(i => $("#" + i).value = ""); $("#hanya").checked = false; saring(); });
  const hitung = () => {
    const b = $("#p-bulan").value, j = $("#p-jenis").value;
    const n = $$(".kartu", kisi).filter(k => (!b || k.dataset.bulan.split(" ").includes(b)) && (!j || k.dataset.jenis.split(" ").includes(j))).length;
    $("#p-tombol").textContent = n ? `Lihat ${n} tujuan` : "Belum ada yang cocok";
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
  const detak = () => jam.forEach(e => e.textContent = new Date().toLocaleTimeString("id-ID", { hour: "2-digit", minute: "2-digit", timeZone: e.dataset.zona }));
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
}
