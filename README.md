# endonesya.com

Panduan wisata Indonesia dalam sembilan bahasa: situs statis tanpa langkah build di server. Bahasa Indonesia ada di akar, bahasa lain di `en/`, `zh/`, `ja/`, `ko/`, `de/`, `fr/`, `nl/`, dan `ar/`.

- Ubah isi di `_build/data.py` dan ilustrasi di `_build/gambar.py`.
- Ubah terjemahan di `_build/bahasa/*.py`. Perakit berhenti bila ada bahasa yang isinya tidak lengkap.
- Menambah bahasa: salin `bahasa/en.py`, terjemahkan, lalu tambahkan kodenya di `URUT` pada `build.py`, `TERSESAT` pada `build.py`, dan `TAWAR` pada `aset/situs.js`.
- Rakit ulang: `python3 _build/gambar.py` lalu `python3 _build/build.py`.
- Naikkan `V` di `_build/build.py` bila `aset/gaya.css` atau `aset/situs.js` berubah.
- Berkas `CNAME` mengatur domain di GitHub Pages; jangan dihapus.
