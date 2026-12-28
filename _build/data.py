# Semua isi situs ada di berkas ini. Ubah di sini, lalu jalankan: python3 _build/build.py
DIPERIKSA = "28 Desember 2026"

WILAYAH = {"sumatra":"Sumatra","jawa":"Jawa","bali-nusra":"Bali dan Nusa Tenggara","kalimantan":"Kalimantan","sulawesi":"Sulawesi","maluku-papua":"Maluku dan Papua"}
JENIS = {"gunung":"Gunung","pantai":"Pantai","selam":"Bawah laut","budaya":"Budaya","satwa":"Satwa liar","danau":"Danau"}
BULAN = ["Januari","Februari","Maret","April","Mei","Juni","Juli","Agustus","September","Oktober","November","Desember"]

def b(a, z):  # rentang bulan, boleh melewati Desember
    return list(range(a, z+1)) if a <= z else list(range(a, 13)) + list(range(1, z+1))

T = []
def tujuan(slug, nama, prov, wil, zona, lat, lon, jenis, bulan, hari, tenaga, inti, cerita, lakukan, capai, kapan, tahu, dekat, periksa=None, sumber=None):
    T.append(dict(slug=slug,nama=nama,prov=prov,wil=wil,zona=zona,lat=lat,lon=lon,jenis=jenis.split(),bulan=bulan,hari=hari,tenaga=tenaga,inti=inti,cerita=cerita,lakukan=lakukan,capai=capai,kapan=kapan,tahu=tahu,dekat=dekat.split(),periksa=periksa,sumber=sumber))

# ---------------------------------------------------------------- SUMATRA
tujuan("sabang","Sabang dan Pulau Weh","Aceh","sumatra","WIB",5.84,95.29,"pantai selam",b(4,9),"3 hari","Santai",
"Ujung barat Indonesia, tempat orang datang untuk Tugu Kilometer Nol lalu tinggal demi airnya.",
["Pulau Weh adalah pulau gunung api kecil di utara Banda Aceh, dan Sabang nama kotanya. Teluknya tenang, hutannya turun sampai ke pantai, dan Pulau Rubiah di seberang Iboih sudah lama menjadi taman laut.",
 "Ritmenya lambat. Pagi untuk snorkel, siang untuk mi Aceh dan kopi, sore untuk mengejar matahari terbenam di titik nol."],
["Snorkel dari Iboih ke Pulau Rubiah","Berfoto di Tugu Kilometer Nol Indonesia","Duduk sore di Pantai Sumur Tiga","Melihat gelembung gas gunung api bawah laut di Pria Laot, bersama pemandu selam"],
"Terbang ke Banda Aceh, lalu ke Pelabuhan Ulee Lheue. Kapal cepat ke Balohan sekitar 45 menit, feri lambat sekitar dua jam. Sewa motor paling praktis di pulau.",
"April sampai September laut cenderung lebih tenang. Di akhir tahun ombak dan hujan lebih sering mengganggu jadwal kapal.",
["Aceh menerapkan syariat Islam: berpakaianlah sopan di luar area renang.","Kegiatan berhenti saat salat Jumat, termasuk sebagian layanan wisata.","Bawa uang tunai secukupnya untuk Iboih dan Gapang."],"bukit-lawang toba")

tujuan("bukit-lawang","Bukit Lawang","Sumatera Utara","sumatra","WIB",3.55,98.13,"satwa",b(5,9),"2–3 hari","Sedang",
"Desa tepi Sungai Bahorok, pintu masuk untuk bertemu orangutan sumatra di hutan Leuser.",
["Bukit Lawang berada di tepi Taman Nasional Gunung Leuser, salah satu rumah terakhir orangutan sumatra. Sebagian orangutan di sekitar desa adalah hasil rehabilitasi atau keturunannya, sehingga peluang melihatnya tinggi.",
 "Setelah trek, cara pulang yang paling digemari adalah menyusuri sungai dengan ban besar yang diikat berjajar."],
["Trek setengah hari sampai dua hari bersama pemandu berlisensi","Pulang dari hutan dengan ban menyusuri Sungai Bahorok","Masuk ke Gua Kelelawar di dekat desa","Melanjutkan ke Tangkahan, sekitar tiga jam berkendara"],
"Dari Bandara Kualanamu atau Medan, sekitar tiga sampai empat jam lewat jalan darat via Binjai.",
"Mei sampai September jalur cenderung lebih kering. Hujan hutan bisa turun kapan saja.",
["Jaga jarak sedikitnya 10 meter dari orangutan dan jangan pernah memberi makan.","Tunda trek bila sedang flu atau batuk: penyakit manusia menular ke orangutan.","Pakai pemandu berlisensi, bukan orang yang menawari di terminal."],"toba sabang")

tujuan("toba","Danau Toba","Sumatera Utara","sumatra","WIB",2.62,98.82,"danau budaya",b(5,9),"3–4 hari","Santai",
"Danau vulkanik terbesar di dunia, dengan pulau seluas kota besar di tengahnya.",
["Letusan mahadahsyat sekitar 74.000 tahun lalu meninggalkan kaldera sepanjang kira-kira 100 kilometer, dan kaldera itu kini terisi air. Udaranya sejuk karena permukaan danau berada di ketinggian sekitar 900 meter.",
 "Di Pulau Samosir, kampung-kampung Batak Toba masih memelihara rumah adat, makam batu, dan tenun ulos. Menginaplah di Tuktuk, lalu berkeliling pulau dengan motor."],
["Mengelilingi Samosir: Tomok, Ambarita, sampai Pangururan","Melihat kursi batu persidangan raja di Huta Siallagan","Naik ke Bukit Holbung menjelang sore","Melihat Air Terjun Sipiso-piso setinggi kira-kira 120 meter"],
"Terbang ke Bandara Silangit, atau naik mobil sekitar empat jam dari Medan ke Parapat. Feri menyeberang dari Ajibata ke Tomok atau Ambarita.",
"Mei sampai September lebih banyak hari cerah. Hujan paling sering turun menjelang akhir tahun.",
["Tanyakan dulu sebelum memotret makam atau upacara keluarga.","Makanan khas Batak banyak yang memakai daging babi; rumah makan halal tersedia di Parapat, Tomok, dan Pangururan.","Cuaca danau cepat berubah. Pakai jaket pelampung di kapal."],"bukit-lawang bukittinggi")

tujuan("bukittinggi","Bukittinggi dan Ngarai Sianok","Sumatera Barat","sumatra","WIB",-0.31,100.37,"budaya gunung",b(5,9),"2–3 hari","Santai",
"Kota sejuk di antara dua gunung, dengan jam menara di pusatnya dan ngarai di belakang rumah.",
["Bukittinggi tumbuh di punggung bukit pada ketinggian sekitar 900 meter. Jam Gadang menjadi titik kumpulnya, dan hanya beberapa langkah dari sana tebing Ngarai Sianok turun ke sungai yang berkelok di dasar lembah.",
 "Ini juga kota makan. Nasi kapau di Pasar Lereng dan kopi sore di tepi ngarai cukup menjadi alasan untuk datang."],
["Berjalan dari Jam Gadang ke Pasar Atas dan Benteng Fort de Kock","Masuk ke Lobang Jepang, lalu memandang Ngarai Sianok dari Taman Panorama","Menyusuri Janjang Koto Gadang ke desa perajin perak","Perjalanan sehari ke Danau Maninjau lewat Kelok 44 atau ke Lembah Harau"],
"Dari Bandara Minangkabau sekitar 80 kilometer lewat darat, kira-kira dua sampai tiga jam. Jalur Lembah Anai rawan macet saat libur.",
"Mei sampai September. Saat libur Idulfitri kota ini sangat ramai karena para perantau pulang.",
["Gunung Marapi di dekat kota masih aktif. Periksa statusnya di MAGMA Indonesia dan jangan mendaki bila dilarang.","Berpakaian sopan ketika masuk ke kampung dan masjid.","Tanyakan harga dan porsi sebelum makan di tempat ramai."],"toba belitung")

tujuan("belitung","Belitung","Kepulauan Bangka Belitung","sumatra","WIB",-2.55,107.70,"pantai",b(4,10),"3 hari","Santai",
"Pantai dangkal di sela batu granit sebesar rumah, yang dikenal lewat Laskar Pelangi.",
["Batu granit di pantai utara Belitung lebih tua daripada pulau-pulau gunung api di selatannya. Air di antaranya dangkal dan tenang, cocok untuk keluarga dengan anak.",
 "Dari Tanjung Kelayang, perahu nelayan berkeliling ke pulau-pulau kecil. Yang paling diingat orang adalah Pulau Lengkuas dengan mercusuar dari tahun 1882."],
["Keliling pulau dengan perahu: Lengkuas, Batu Berlayar, Kepayang","Berenang di sela batu Pantai Tanjung Tinggi","Melihat air biru muda di bekas tambang kaolin","Menyeberang ke Belitung Timur untuk Replika SD Muhammadiyah Gantong"],
"Terbang sekitar satu jam dari Jakarta ke Tanjung Pandan. Sewa mobil atau motor karena angkutan umum terbatas.",
"April sampai Oktober. Angin barat pada Desember sampai Februari membuat ombak di sisi utara lebih tinggi.",
["Jangan mencoret atau memanjat batu yang licin.","Kolam kaolin adalah bekas tambang: lihat saja, jangan berenang.","Cicipi mi Belitung dan gangan, sup ikan berkuah kuning."],"jakarta bukittinggi")

# ---------------------------------------------------------------- JAWA
tujuan("jakarta","Kota Tua Jakarta","DKI Jakarta","jawa","WIB",-6.135,106.81,"budaya",b(5,10),"1 hari","Santai",
"Bekas Batavia yang bisa dijelajahi dengan berjalan kaki, dari alun-alun sampai pelabuhan kapal kayu.",
["Lapangan Fatahillah dikelilingi gedung abad ke-18, dan gedung balai kotanya kini menjadi Museum Sejarah Jakarta. Museum Wayang dan Museum Seni Rupa dan Keramik ada di sisi lapangan yang sama.",
 "Teruskan ke utara sampai Pelabuhan Sunda Kelapa untuk melihat kapal pinisi yang masih mengangkut barang, atau ke selatan ke Glodok untuk makan siang di kawasan pecinan."],
["Tiga museum di sekitar Lapangan Fatahillah","Melihat kapal kayu di Sunda Kelapa dan Museum Bahari","Makan di Petak Sembilan dan Gang Gloria, Glodok","Naik MRT ke selatan untuk melihat wajah kota yang lain"],
"Naik KRL sampai Stasiun Jakarta Kota atau Transjakarta sampai halte Kota. Dari Bandara Soekarno-Hatta ada kereta bandara dan bus.",
"Mei sampai Oktober lebih kering. Datanglah pagi pada hari kerja supaya lapangan belum penuh.",
["Museum umumnya tutup setiap Senin.","Siapkan kartu uang elektronik; KRL dan Transjakarta tidak menerima uang tunai di gerbang.","Awasi tas dan ponsel di tempat padat."],"belitung karimunjawa")

tujuan("dieng","Dataran Tinggi Dieng","Jawa Tengah","jawa","WIB",-7.21,109.91,"gunung budaya",b(5,9),"2 hari","Sedang",
"Candi tua, kawah berasap, dan ladang kentang di ketinggian sekitar 2.000 meter.",
["Dieng adalah kaldera besar yang dihuni dan ditanami. Kompleks Candi Arjuna termasuk peninggalan Hindu tertua di Jawa, sementara Kawah Sikidang masih mendidih beberapa kilometer dari sana.",
 "Pada puncak kemarau suhu dini hari bisa turun di bawah nol. Embun membeku di rumput, dan petani menyebutnya embun upas karena merusak tanaman kentang."],
["Matahari terbit dari Bukit Sikunir di Desa Sembungan","Candi Arjuna pagi hari, saat kabut masih rendah","Telaga Warna dan Telaga Pengilon dari Batu Ratapan Angin","Mencicipi manisan carica dan mi ongklok"],
"Dari Yogyakarta atau Semarang sekitar tiga sampai empat jam lewat Wonosobo. Jalan menanjak dan sering berkabut, jadi tibalah sebelum malam.",
"Mei sampai September. Embun beku paling sering muncul pada Juli dan Agustus. Dieng Culture Festival 2026 digelar 28–30 Agustus; tanggal 2027 belum kami temukan.",
["Bawa jaket tebal, penutup kepala, dan sarung tangan untuk dini hari.","Ikuti pagar dan papan larangan di kawah: gas beracun tidak selalu berbau.","Pesan penginapan jauh hari saat festival."],"borobudur prambanan")

tujuan("borobudur","Borobudur","Jawa Tengah","jawa","WIB",-7.608,110.204,"budaya",b(5,9),"1–2 hari","Santai",
"Candi Buddha terbesar di dunia, dengan kisah yang dipahat sepanjang lorongnya.",
["Dibangun pada abad ke-8 sampai ke-9, Borobudur tersusun dari sembilan tingkat dengan 2.672 panel relief dan 504 arca Buddha. Peziarah berjalan searah jarum jam dari kaki candi menuju 72 stupa berlubang di pelataran atas.",
 "Datang untuk candinya, lalu tinggallah semalam di desa sekitarnya. Pagi hari di Punthuk Setumbu dan bengkel gerabah di Klipoh memberi waktu untuk memahami tempat ini."],
["Naik ke struktur candi bersama pemandu sesuai jam pada tiket","Melihat candi muncul dari kabut di Punthuk Setumbu","Mampir ke Candi Mendut dan Candi Pawon yang segaris","Bersepeda atau naik andong keliling desa Wanurejo dan Candirejo"],
"Dari Yogyakarta sekitar 40 kilometer, kira-kira satu sampai satu setengah jam. Bandara Yogyakarta (YIA) terhubung dengan kereta ke kota.",
"Mei sampai September. Perayaan Waisak 2571 BE jatuh pada Kamis, 20 Mei 2027, dan kawasan candi biasanya dipenuhi umat.",
["Kuota naik terbatas; pesan tiket beberapa hari sebelumnya di musim libur.","Alas kaki khusus dipakai di atas struktur agar batu tidak aus.","Jangan duduk di stupa atau menyentuh arca."],"prambanan dieng",
"Tiket naik struktur untuk wisatawan domestik diberitakan Rp150.000 (dewasa) dan Rp100.000 (anak 3–10 tahun). Struktur atas tutup setiap Senin untuk perawatan.",("Portal tiket InJourney Destination","https://ticket.injourneydestination.id"))

tujuan("prambanan","Prambanan dan Yogyakarta","DI Yogyakarta","jawa","WIB",-7.752,110.491,"budaya",b(5,9),"3 hari","Santai",
"Candi Hindu tertinggi di Indonesia, setengah jam dari kota yang tidak pernah kehabisan acara.",
["Candi Siwa di tengah kompleks menjulang 47 meter, diapit candi Brahma dan Wisnu. Reliefnya menuturkan Ramayana, cerita yang juga dipentaskan sebagai sendratari di panggung dekat candi.",
 "Yogyakarta sendiri layak diberi dua hari: keraton, Taman Sari, kampung batik, dan angkringan yang ramai sampai larut."],
["Menonton Sendratari Ramayana dengan latar candi","Candi Sewu dan Plaosan yang lebih sepi","Senja di Keraton Ratu Boko","Pagi di Keraton Yogyakarta dan Taman Sari"],
"Bandara YIA terhubung kereta ke Stasiun Tugu. Ke candi, naik KRL jurusan Solo dan turun di Stasiun Brambanan, atau Trans Jogja.",
"Mei sampai September. Panggung terbuka sendratari dipakai pada musim kering.",
["Bahu dan lutut sebaiknya tertutup; kain biasanya dipinjamkan di pintu masuk.","Sepakati tarif becak dan andong sebelum naik.","Gunung Merapi berstatus Siaga menurut laporan awal Desember 2026; patuhi radius bahaya bila ikut tur jip."],"borobudur dieng")

tujuan("karimunjawa","Karimunjawa","Jawa Tengah","jawa","WIB",-5.85,110.42,"pantai selam",b(4,10),"3–4 hari","Santai",
"Gugusan 27 pulau di Laut Jawa, cukup jauh untuk terasa sepi dan cukup dekat untuk libur panjang.",
["Karimunjawa adalah taman nasional laut di utara Jepara. Terumbunya dangkal, jadi pemula pun bisa menikmatinya hanya dengan masker dan snorkel.",
 "Pulau utamanya punya hutan bakau, bukit untuk melihat senja, dan alun-alun yang setiap malam berubah menjadi pasar ikan bakar."],
["Keliling pulau dengan perahu: Menjangan Kecil, Cemara Besar, Gosong","Jalur kayu di hutan bakau Kemujan","Senja di Bukit Love atau Pantai Tanjung Gelam","Makan ikan bakar di alun-alun"],
"Dari Pelabuhan Kartini, Jepara: kapal cepat sekitar dua jam atau feri KMP Siginjai sekitar lima jam. Ada pula penerbangan kecil dari Semarang yang jadwalnya terbatas.",
"April sampai Oktober. Pada Januari 2026 seluruh pelayaran sempat dibatalkan karena gelombang tinggi, jadi sisakan hari cadangan bila datang di musim barat.",
["Jangan menginjak karang dan jangan membeli suvenir dari karang atau penyu.","Bawa uang tunai; mesin ATM sedikit dan bisa kosong.","Pesan kapal pulang sekaligus dengan kapal berangkat."],"jakarta dieng")

tujuan("bromo","Gunung Bromo","Jawa Timur","jawa","WIB",-7.942,112.953,"gunung budaya",b(5,9),"2 hari","Sedang",
"Kawah yang berasap di tengah lautan pasir, dilihat dari bibir kaldera saat matahari naik.",
["Bromo setinggi 2.329 meter bukan gunung tertinggi di sini, tetapi letaknya di tengah kaldera Tengger membuatnya tidak ada duanya. Di belakangnya, Semeru sering mengepulkan asap.",
 "Masyarakat Tengger yang beragama Hindu tinggal di bibir kaldera. Setiap Yadnya Kasada mereka melarung hasil bumi ke kawah sebagai ungkapan syukur."],
["Matahari terbit dari Penanjakan, Bukit Kingkong, atau Seruni Point","Menyeberangi lautan pasir dan menaiki sekitar 250 anak tangga ke bibir kawah","Melihat padang rumput di sisi selatan kaldera","Menginap di Cemoro Lawang supaya tidak terburu-buru"],
"Dari Surabaya atau Malang sekitar tiga sampai empat jam. Pintu masuknya lewat Probolinggo, Pasuruan, Malang, atau Lumajang. Jip disewa terpisah dari tiket.",
"Mei sampai September. Embun beku kadang muncul pada Juli dan Agustus. Yadnya Kasada biasanya jatuh sekitar Mei atau Juni.",
["Suhu dini hari bisa mendekati nol: bawa jaket, sarung tangan, dan masker debu.","Tidak ada penjualan tiket di tempat; pesan dulu secara daring.","Saat Nyepi dan Wulan Kapitu, kawasan ditutup untuk kendaraan atau seluruhnya."],"ijen prambanan",
"Tiket diberitakan Rp54.000 pada hari kerja dan Rp79.000 pada hari libur untuk WNI, belum termasuk jip. Penutupan menjelang Wulan Kapitu diberitakan mulai 6 Januari 2027 sore; pastikan jadwalnya sebelum memesan.",("Situs TN Bromo Tengger Semeru","https://bromotenggersemeru.id"))

tujuan("ijen","Kawah Ijen","Jawa Timur","jawa","WIB",-8.058,114.242,"gunung",b(5,10),"1–2 hari","Berat",
"Danau asam berwarna toska, api biru di malam hari, dan para penambang belerang.",
["Danau kawah Ijen lebarnya hampir satu kilometer dan airnya sangat asam. Di tepinya, gas belerang yang terbakar menyala biru dan hanya tampak saat gelap.",
 "Jalurnya sekitar tiga kilometer dari Paltuding dengan tanjakan yang tajam di awal. Penambang memikul belerang di jalur yang sama, jadi beri mereka jalan lebih dulu."],
["Mendaki dini hari untuk api biru, lalu menunggu terang di bibir kawah","Sarapan di perkebunan kopi sekitar Licin atau Bondowoso","Melanjutkan ke savana Taman Nasional Baluran","Menutup hari di Pantai Pulau Merah"],
"Titik awalnya Paltuding, sekitar satu sampai satu setengah jam dari Banyuwangi. Kota ini punya bandara, stasiun kereta, dan feri dari Gilimanuk, Bali.",
"Mei sampai Oktober. Pada musim hujan jalur licin dan pemandangan sering tertutup kabut.",
["Masker gas perlu dipakai di dekat kawah, bukan sekadar masker kain.","Jangan turun ke dasar kawah bila petugas melarang.","Beri penambang jalan, dan minta izin sebelum memotret."],"bromo beratan",
"Tiket hanya dijual daring dan tidak dapat dikembalikan. Surat keterangan sehat berlaku tiga hari. Gerbang diberitakan buka 02.00–12.00 WIB, dan sepanjang 2026 kawasan tutup pada Jumat pertama tiap bulan untuk pembersihan.",("Ayo ke Taman Nasional","https://ayoketamannasional.kemenhut.go.id"))

# ---------------------------------------------------------------- BALI & NUSA TENGGARA
tujuan("ubud","Ubud","Bali","bali-nusra","WITA",-8.507,115.263,"budaya",b(4,10),"3 hari","Santai",
"Pusat seni Bali di antara sawah, sungai, dan pura yang hampir setiap hari punya upacara.",
["Ubud tumbuh dari desa-desa perajin: Mas untuk patung kayu, Celuk untuk perak, Batuan untuk lukisan. Malam harinya, puri dan pura kampung bergantian mementaskan legong, barong, dan kecak.",
 "Pusat kotanya bisa macet parah. Menginaplah sedikit di luar, lalu berjalan atau bersepeda di pematang sawah pada pagi hari."],
["Berjalan pagi di Bukit Campuhan","Sawah berundak Tegallalang","Menonton tari di Puri Ubud","Perjalanan setengah hari ke Desa Penglipuran di Bangli"],
"Dari Bandara Ngurah Rai sekitar satu setengah jam, lebih lama pada sore hari.",
"April sampai Oktober. Galungan jatuh pada 13 Januari dan 11 Agustus 2027, saat penjor menghiasi jalan desa.",
["Pakai kain dan selendang di pura, dan jangan masuk saat haid atau ketika berkabung sesuai adat setempat.","Pada Nyepi, 8 Maret 2027, seluruh Bali berhenti selama 24 jam, termasuk bandara.","Simpan kacamata dan makanan di hutan monyet."],"beratan nusa-penida")

tujuan("beratan","Danau Beratan dan Jatiluwih","Bali","bali-nusra","WITA",-8.275,115.166,"danau budaya",b(4,10),"1–2 hari","Santai",
"Pura di tepi danau pegunungan dan sawah berundak yang diakui UNESCO.",
["Pura Ulun Danu Beratan berdiri di tepi danau pada ketinggian sekitar 1.200 meter dan dipersembahkan bagi Dewi Danu, penjaga air. Dari danau-danau inilah subak, sistem pengairan Bali, mengatur air bagi sawah di bawahnya.",
 "Jatiluwih memperlihatkan hasilnya: sawah berundak luas yang masih ditanami padi lokal. Lanskap subak masuk daftar Warisan Dunia UNESCO sejak 2012."],
["Tiba di pura sebelum pukul 08.00, saat danau masih tenang","Berjalan kaki di jalur sawah Jatiluwih","Kebun Raya Bali di Candikuning","Air Terjun Munduk atau Banyumala di utara"],
"Dari Denpasar atau Ubud sekitar satu setengah sampai dua jam dengan mobil.",
"April sampai Oktober. Siang hari sering berkabut sepanjang tahun, jadi pilih pagi.",
["Bawa jaket tipis; udaranya jauh lebih sejuk daripada pantai.","Tetap di jalur pematang dan jangan menginjak padi.","Area suci di dalam pura hanya untuk yang bersembahyang."],"ubud ijen")

tujuan("nusa-penida","Nusa Penida","Bali","bali-nusra","WITA",-8.73,115.54,"pantai selam",b(4,10),"2–3 hari","Sedang",
"Tebing kapur setinggi ratusan meter di atas laut yang dilewati pari manta.",
["Pulau di tenggara Bali ini kering, berbukit, dan dikelilingi tebing. Kelingking adalah pemandangan yang membuatnya terkenal, tetapi sisi timur dengan Atuh dan Diamond jauh lebih lengang pada pagi hari.",
 "Di bawah air, pari manta datang sepanjang tahun dan ikan mola-mola naik ke perairan yang lebih dangkal ketika air mendingin, sekitar Juli sampai Oktober."],
["Memandang Kelingking dari atas tebing","Pantai Atuh dan Diamond di pagi hari","Snorkel di Crystal Bay atau Gamat Bay","Menyelam bersama operator di Manta Point"],
"Kapal cepat dari Sanur sekitar 45 menit. Jalan di pulau sempit dan berlubang; menyewa mobil dengan sopir lebih aman daripada motor bagi yang belum terbiasa.",
"April sampai Oktober. Ombak di sisi selatan tetap besar pada musim kemarau.",
["Jangan berenang di Pantai Kelingking dan Broken Beach: arusnya kuat dan sudah menelan korban.","Turun ke Kelingking curam dan perlu tenaga untuk naik kembali.","Menginap semalam membuat Anda terhindar dari rombongan harian."],"ubud gili")

tujuan("gili","Tiga Gili dan Lombok","Nusa Tenggara Barat","bali-nusra","WITA",-8.35,116.04,"pantai selam",b(4,10),"4 hari","Santai",
"Tiga pulau pasir tanpa kendaraan bermotor, dan Lombok yang masih lapang di belakangnya.",
["Di Gili Trawangan, Meno, dan Air, orang bergerak dengan sepeda, kaki, atau cidomo. Trawangan paling ramai, Air paling seimbang, Meno paling sunyi. Penyu sering terlihat hanya beberapa puluh meter dari pantai.",
 "Sisakan dua hari untuk Lombok selatan: teluk-teluk di Kuta Mandalika, desa Sasak di Sade, dan tenun di Sukarara."],
["Snorkel bersama penyu di Gili Meno dan Gili Air","Bersepeda mengitari Gili Trawangan","Senja di Bukit Merese","Belajar menenun di Sukarara"],
"Dari Bandara Lombok ke Bangsal sekitar dua jam, lalu perahu umum 15–30 menit. Ada juga kapal cepat langsung dari Bali.",
"April sampai Oktober. Bau Nyale di Lombok selatan diberitakan berlangsung 25–26 Februari 2027.",
["Jangan menyentuh atau mengejar penyu.","Air tawar di gili terbatas, jadi pakailah hemat.","Kenakan baju di luar pantai; penduduk Lombok sebagian besar muslim."],"rinjani nusa-penida")

tujuan("rinjani","Gunung Rinjani","Nusa Tenggara Barat","bali-nusra","WITA",-8.411,116.457,"gunung danau",b(5,10),"3–4 hari","Berat",
"Pendakian berhari-hari ke 3.726 meter, dengan danau kawah di tengah perjalanan.",
["Rinjani adalah gunung api tertinggi kedua di Indonesia setelah Kerinci. Kalderanya menampung Danau Segara Anak dan anak gunung yang masih aktif, Barujari.",
 "Pendakian ke puncak lewat Sembalun panjang dan berpasir di bagian akhir. Bila tidak mengejar puncak, bermalam di Pelawangan Senaru sudah memberi pemandangan danau yang utuh."],
["Bermalam di Pelawangan Sembalun sebelum mendaki ke puncak","Turun ke Danau Segara Anak dan kolam air panas","Melihat Air Terjun Sendang Gile dan Tiu Kelep di Senaru","Menikmati lembah Sembalun dari Bukit Selong tanpa mendaki"],
"Dari Bandara Lombok ke Sembalun atau Senaru sekitar tiga jam. Gunakan pemandu dan porter resmi.",
"Di luar masa tutup, Mei sampai Oktober paling kering.",
["Jangan mendaki tanpa pengalaman, pemandu, dan perlengkapan yang layak; kecelakaan fatal pernah terjadi di jalur puncak.","Suhu malam di pelawangan bisa di bawah 5 derajat.","Bawa turun semua sampah Anda."],"gili komodo",
"Semua jalur pendakian ditutup 1 Januari–31 Maret 2027 untuk pemulihan ekosistem dan karena cuaca. Di luar masa itu, pemesanan lewat aplikasi eRinjani.",("Berita Kompas, 24 Desember 2026","https://regional.kompas.com/read/2026/12/24/203259378/pendakian-gunung-rinjani-akan-ditutup-selama-3-bulan-mulai-1-januari-2027"))

tujuan("komodo","Komodo dan Labuan Bajo","Nusa Tenggara Timur","bali-nusra","WITA",-8.55,119.48,"satwa pantai selam",b(4,11),"3–4 hari","Sedang",
"Bukit savana, pantai merah muda, dan kadal terbesar di bumi, dijelajahi dengan kapal.",
["Komodo hanya hidup liar di beberapa pulau di Nusa Tenggara Timur. Taman nasionalnya masuk daftar Warisan Dunia UNESCO sejak 1991, dan lautnya sama berharganya dengan daratannya.",
 "Kebanyakan orang berangkat dari Labuan Bajo, dengan kapal harian atau menginap dua sampai tiga malam di laut. Padar saat matahari terbit adalah alasan orang rela bangun pukul empat."],
["Mendaki Pulau Padar pada pagi hari","Trek bersama penjaga di Pulau Komodo atau Rinca","Berenang di Pantai Pink dan Taka Makassar","Mencari pari manta di Karang Makassar"],
"Terbang ke Bandara Komodo di Labuan Bajo, langsung dari Jakarta, Bali, atau Surabaya. Kapal berangkat dari pelabuhan di tengah kota.",
"April sampai November. Pada Januari dan Februari pelayaran sering ditunda karena cuaca.",
["Selalu berjalan bersama penjaga taman dan jangan berjongkok di dekat komodo.","Tanyakan kelaikan kapal, jaket pelampung, dan izin berlayar sebelum membayar.","Musim kawin komodo sekitar Juli dan Agustus membuatnya lebih sulit ditemui."],"wae-rebo kelimutu",
"Sejak April 2026 kunjungan dibatasi sekitar 1.000 orang per hari dan wajib dipesan lewat aplikasi SiOra. Tiket WNI diberitakan Rp50.000, atau Rp75.000 pada Minggu dan hari libur.",("Berita Kompas, 28 Maret 2026","https://regional.kompas.com/read/2026/03/28/104321078/mulai-april-wisatawan-komodo-dibatasi-1000-orang-per-hari-ini-alasannya"))

tujuan("wae-rebo","Wae Rebo","Nusa Tenggara Timur","bali-nusra","WITA",-8.769,120.284,"budaya gunung",b(5,10),"2 hari","Berat",
"Tujuh rumah kerucut di cekungan gunung, dicapai dengan dua sampai tiga jam berjalan kaki.",
["Wae Rebo adalah kampung adat Manggarai pada ketinggian sekitar 1.200 meter. Mbaru niang, rumah kerucut beratap ijuk sampai ke tanah, dipugar warga bersama arsitek dan memperoleh penghargaan pelestarian UNESCO Asia-Pasifik pada 2012.",
 "Tamu disambut dengan upacara singkat, lalu makan dan tidur bersama di dalam rumah. Malamnya gelap total, dan langitnya penuh bintang."],
["Mengikuti penyambutan pa'u wae lu'u di rumah utama","Bermalam di mbaru niang","Melihat kampung dari atas saat kabut terangkat","Mencicipi dan membeli kopi langsung dari warga"],
"Dari Labuan Bajo sekitar lima sampai enam jam ke Denge lewat Ruteng atau jalur pesisir, lalu mendaki. Menginaplah di Denge bila tiba sore.",
"Mei sampai Oktober. Penti, syukuran tahun baru adat, biasanya digelar pada November.",
["Mulai mendaki sebelum pukul 16.00 bila menginap, dan sebelum pukul 12.00 bila pulang hari.","Jangan memotret sebelum upacara penyambutan selesai.","Bawa jaket, senter, dan obat pribadi."],"komodo kelimutu",
"Desa sempat ditutup setelah gempa Flores pada Agustus 2026, dan pengelola kini membuka atau menutup kunjungan mengikuti cuaca. Menginap diberitakan mulai Rp325.000 per orang. Hubungi pengelola sebelum berangkat.",("Berita detikBali, Desember 2026","https://www.detik.com/bali/nusra/d-8812308/pengelola-terapkan-skema-buka-tutup-kunjungan-wisata-ke-wae-rebo"))

tujuan("kelimutu","Danau Kelimutu","Nusa Tenggara Timur","bali-nusra","WITA",-8.77,121.82,"gunung danau",b(4,10),"1–2 hari","Santai",
"Tiga danau kawah di satu puncak, dengan warna yang berubah tanpa jadwal.",
["Kelimutu setinggi 1.639 meter punya tiga danau berdampingan yang warnanya bisa berbeda satu sama lain: toska, hijau tua, cokelat, bahkan hampir hitam. Perubahan itu berasal dari gas dan mineral di dalam kawah.",
 "Bagi orang Lio, danau-danau ini tempat berkumpulnya arwah. Setiap Agustus mereka memberi sesaji dalam upacara Pati Ka."],
["Berjalan ke titik pandang dari tempat parkir","Berendam di air panas sekitar Moni","Melihat tenun ikat di desa-desa Lio","Berhenti di Pantai Batu Biru, Penggajawa"],
"Desa terdekat adalah Moni, sekitar satu setengah jam dari Ende dan dua sampai tiga jam dari Maumere. Kedua kota itu punya bandara.",
"April sampai Oktober. Datang pagi sebelum awan naik.",
["Tetap di belakang pagar dan jauhi bibir kawah.","Bawa jaket; anginnya dingin sebelum matahari tinggi.","Periksa status gunung di MAGMA Indonesia."],"wae-rebo sumba",
"Setelah gempa Flores pada Agustus 2026, kawasan dibuka lagi hanya di jalur yang ditentukan. Badan Geologi juga pernah meminta pengunjung menjauhi bibir kawah. Tanyakan jalur dan jam buka terbaru ke Balai TN Kelimutu.",("MAGMA Indonesia","https://magma.esdm.go.id"))

tujuan("sumba","Pulau Sumba","Nusa Tenggara Timur","bali-nusra","WITA",-9.65,119.60,"budaya pantai",b(4,10),"4–5 hari","Sedang",
"Rumah beratap menara, kubur batu besar, kuda, dan pantai yang nyaris kosong.",
["Sumba tidak terbentuk dari gunung api, jadi bentang alamnya berbeda: savana kapur yang bergelombang, hijau di musim hujan dan keemasan di akhir kemarau. Kampung adatnya masih dihuni, dengan kubur batu di halaman.",
 "Sisi barat lebih hijau dan padat kampung, sisi timur lebih kering dan terkenal akan tenun ikatnya. Keduanya terpisah kira-kira empat sampai lima jam berkendara."],
["Kampung Ratenggaro di tepi laut","Berenang di laguna Weekuri","Savana Puru Kambera dan Bukit Wairinding","Melihat pembuatan tenun ikat di sekitar Waingapu"],
"Terbang ke Tambolaka di barat atau Waingapu di timur lewat Bali atau Kupang. Masuk dari satu sisi dan pulang dari sisi lain menghemat waktu.",
"April sampai Oktober. Pasola biasanya berlangsung pada Februari dan Maret, dengan tanggal yang ditentukan para rato menurut nyale dan bulan.",
["Bawa sirih pinang atau sumbangan kecil ketika bertamu ke kampung, dan mintalah izin memotret.","Sumba termasuk daerah malaria; bicarakan pencegahannya dengan dokter.","Hindari perjalanan malam di jalan sepi."],"kelimutu komodo")

# ---------------------------------------------------------------- KALIMANTAN
tujuan("tanjung-puting","Tanjung Puting","Kalimantan Tengah","kalimantan","WIB",-2.85,111.93,"satwa",b(6,9),"3 hari","Santai",
"Tidur di atas klotok, menyusuri sungai hitam, dan melihat orangutan turun dari pohon.",
["Taman nasional seluas sekitar 415.000 hektare ini dijelajahi lewat Sungai Sekonyer. Klotok, kapal kayu dua lantai, menjadi kendaraan, dapur, dan kamar sekaligus.",
 "Camp Leakey didirikan pada 1971 oleh Biruté Galdikas sebagai pusat penelitian orangutan. Di tepi sungai, bekantan melompat antarpohon menjelang sore."],
["Menunggu orangutan di Tanjung Harapan, Pondok Tanggui, dan Camp Leakey","Melihat bekantan pulang ke pohon tidur menjelang senja","Trek malam pendek bersama pemandu","Melihat kunang-kunang dari dek kapal"],
"Terbang ke Pangkalan Bun, lalu sekitar 30 menit ke Pelabuhan Kumai untuk naik klotok.",
"Juni sampai September lebih kering. Pada puncak kemarau, periksa kabar kabut asap.",
["Jangan memberi makan atau menyentuh satwa, dan simpan makanan di dalam kapal.","Jangan berenang: ada buaya di sungai.","Bicarakan pencegahan malaria dengan dokter."],"derawan jakarta")

tujuan("derawan","Kepulauan Derawan","Kalimantan Timur","kalimantan","WITA",2.28,118.25,"selam pantai satwa",b(4,10),"4 hari","Santai",
"Penyu di depan penginapan dan danau berisi ubur-ubur yang tidak menyengat.",
["Empat pulau menjadi alasan orang datang ke sini: Derawan untuk penyu, Kakaban untuk danau ubur-ubur, Sangalaki untuk pari manta, dan Maratua untuk pantai panjang serta selam tebing.",
 "Danau Kakaban terkurung dari laut sejak lama, dan ubur-ubur di dalamnya hampir kehilangan sengatnya. Berenang di sana mudah, tetapi ekosistemnya rapuh."],
["Berenang perlahan di Danau Kakaban tanpa sirip","Snorkel bersama penyu di Derawan","Mencari pari manta di Sangalaki","Bermalam di Maratua"],
"Terbang ke Berau, lalu mobil sekitar dua sampai tiga jam ke Tanjung Batu dan perahu cepat ke pulau. Maratua juga punya bandara kecil.",
"April sampai Oktober umumnya lebih tenang. Danau Kakaban kadang ditutup untuk pemulihan, jadi tanyakan dulu.",
["Bilas tabir surya sebelum masuk Danau Kakaban; bahan kimianya merusak ubur-ubur.","Jangan membeli telur penyu.","Jangan menyalakan lampu ke arah penyu yang bertelur."],"tanjung-puting togean")

# ---------------------------------------------------------------- SULAWESI
tujuan("toraja","Tana Toraja","Sulawesi Selatan","sulawesi","WITA",-2.97,119.90,"budaya gunung",b(6,9),"3–4 hari","Sedang",
"Rumah beratap lengkung, kubur di tebing, dan upacara yang menyatukan seluruh kerabat.",
["Tongkonan, rumah adat Toraja, selalu berderet menghadap utara dengan lumbung padi di seberangnya. Kematian di sini dirayakan panjang: Rambu Solo bisa berlangsung berhari-hari, setelah keluarga menabung bertahun-tahun.",
 "Pusat wisatanya Rantepao di Toraja Utara. Dari sana, jalan menanjak ke Batutumonga membuka pemandangan sawah dan awan."],
["Kampung Kete Kesu dan kubur gantungnya","Tau-tau di tebing Lemo dan gua makam Londa","Berjalan kaki di antara sawah Batutumonga","Minum kopi Toraja di tempat asalnya"],
"Dari Makassar, bus malam sekitar delapan sampai sepuluh jam ke Rantepao. Ada juga penerbangan ke Bandara Toraja di Mengkendek, dengan jadwal terbatas.",
"Juni sampai September. Rambu Solo paling sering digelar pada musim libur Juli dan Agustus, serta sekitar Desember.",
["Datang ke Rambu Solo bersama pemandu, berpakaian gelap, dan membawa sumbangan kecil seperti gula atau kopi.","Penyembelihan kerbau adalah bagian dari upacara; pertimbangkan bila membawa anak.","Jangan menyentuh tulang, tau-tau, atau peti."],"togean wakatobi")

tujuan("bunaken","Bunaken dan Manado","Sulawesi Utara","sulawesi","WITA",1.62,124.76,"selam pantai",b(4,10),"3 hari","Santai",
"Tebing karang yang jatuh ke laut dalam, hanya sepelemparan dari pantai.",
["Taman Nasional Bunaken berdiri pada 1991 dan mencakup lima pulau. Karangnya dimulai di air dangkal, lalu terjun tegak puluhan meter. Penyelam maupun perenang snorkel sama-sama bisa menikmatinya.",
 "Manado menjadi pangkalannya. Tambahkan satu hari ke dataran tinggi Minahasa untuk Danau Linow dan pasar Tomohon, atau ke Tangkoko untuk mencari tarsius."],
["Menyelam atau snorkel di Lekuan dan Fukui","Melihat penyu di tebing karang","Danau Linow yang berubah warna di Tomohon","Tarsius senja hari di Tangkoko"],
"Terbang ke Manado, lalu kapal dari pelabuhan kota sekitar 45 menit sampai satu jam.",
"April sampai Oktober. Angin barat pada Desember sampai Februari membuat penyeberangan lebih berombak.",
["Arus bisa kuat; snorkel dengan pemandu dan pelampung.","Bawa pulang sampah plastik Anda.","Masakan Minahasa sangat pedas, dan sebagian tidak halal. Tanyakan dulu."],"ternate togean")

tujuan("togean","Kepulauan Togean","Sulawesi Tengah","sulawesi","WITA",-0.40,121.95,"selam pantai",b(4,10),"5 hari","Sedang",
"Teluk tenang di garis khatulistiwa, jauh dari sinyal dan dekat dengan terumbu.",
["Togean berada di dalam Teluk Tomini yang terlindung, sehingga lautnya sering datar seperti danau. Terumbu tepi, terumbu penghalang, dan atol bisa ditemukan dalam satu gugusan.",
 "Penginapannya kebanyakan pondok kayu dengan listrik terbatas dan makan bersama. Beberapa kampung Bajo dibangun di atas air dan dihubungkan jembatan panjang."],
["Snorkel di depan pondok di Kadidiri atau Malenge","Mengunjungi kampung Bajo di Pulau Papan","Danau ubur-ubur Mariona","Menyelam di sekitar Pulau Una-Una"],
"Lewat Ampana dengan kapal umum atau perahu cepat ke Wakai, atau feri malam dari Gorontalo. Jadwal tidak setiap hari.",
"April sampai Oktober. Sediakan hari cadangan karena jadwal kapal sering berubah.",
["Tidak ada ATM yang bisa diandalkan; bawa uang tunai cukup.","Bawa obat pribadi dan antinyamuk. Fasilitas kesehatan terbatas.","Beri tahu keluarga bahwa Anda akan sulit dihubungi."],"bunaken toraja")

tujuan("wakatobi","Wakatobi","Sulawesi Tenggara","sulawesi","WITA",-5.45,123.75,"selam budaya",b(4,11),"4–5 hari","Sedang",
"Namanya singkatan empat pulau, dan isinya sebagian besar terumbu karang.",
["Wakatobi berasal dari Wangi-Wangi, Kaledupa, Tomia, dan Binongko. Taman nasionalnya luas, dan terumbunya termasuk yang paling beragam di Segitiga Terumbu Karang.",
 "Di darat, suku Bajo tinggal di Sampela, kampung di atas laut dekat Kaledupa. Binongko dikenal sebagai pulau pandai besi."],
["Menyelam di Tomia dan Hoga","Berjalan di jembatan kampung Bajo Sampela","Senja di Puncak Kahianga, Tomia","Melihat pandai besi di Binongko"],
"Terbang ke Bandara Matahora di Wangi-Wangi lewat Kendari atau Makassar, lalu kapal antarpulau.",
"April sampai November, dengan laut paling tenang di awal dan akhir masa itu. Angin timur bisa kencang pada Juli dan Agustus.",
["Tanyakan jadwal kapal antarpulau sehari sebelumnya.","Penyelaman mandiri tidak disarankan; pakai operator setempat.","Hormati warga Bajo: minta izin sebelum memotret rumah dan anak."],"toraja banda")

# ---------------------------------------------------------------- MALUKU & PAPUA
tujuan("ternate","Ternate dan Tidore","Maluku Utara","maluku-papua","WIT",0.80,127.33,"gunung budaya",b(4,10),"3 hari","Sedang",
"Dua gunung api yang muncul dari laut, tempat cengkih pernah mengubah peta dunia.",
["Ternate pada dasarnya adalah Gunung Gamalama setinggi 1.715 meter yang dikelilingi kota. Cengkih dari pulau kecil ini mendatangkan Portugis, Spanyol, dan Belanda, dan benteng-benteng mereka masih berdiri.",
 "Pemandangan ke Pulau Maitara dan Tidore pernah tercetak pada uang kertas seribu rupiah. Datanglah ke Fitu untuk mencocokkannya."],
["Benteng Tolukko dan Benteng Oranje","Keraton Kesultanan Ternate","Danau Tolire di kaki Gamalama","Menyeberang ke Tidore untuk kampung-kampung di lereng Kie Matubu"],
"Terbang ke Bandara Sultan Babullah dari Jakarta, Makassar, atau Manado. Perahu cepat ke Tidore hanya beberapa menit dari Bastiong.",
"April sampai Oktober menjadi pilihan aman; pola hujannya berbeda dari Jawa, jadi periksa prakiraan BMKG.",
["Gamalama masih aktif. Periksa status sebelum mendaki.","Berpakaian sopan di keraton dan masjid sultan.","Cicipi gohu ikan dan kopi rempah."],"bunaken raja-ampat")

tujuan("banda","Banda Neira","Maluku","maluku-papua","WIT",-4.525,129.90,"budaya selam",[3,4,5,9,10,11],"5 hari","Sedang",
"Pulau pala di tengah laut dalam, dengan benteng, rumah pengasingan, dan gunung api di seberangnya.",
["Berabad-abad pala hanya tumbuh di sini, dan demi pala Belanda menukar klaimnya atas Manhattan dengan Pulau Run lewat Perjanjian Breda 1667. Bung Hatta dan Sjahrir diasingkan ke Banda Neira pada 1936, dan rumah mereka masih bisa dikunjungi.",
 "Di bawah air, karang tumbuh kembali dengan cepat di atas aliran lava letusan 1988 Gunung Api Banda. Pulau Hatta dan Ai punya tebing karang tepat di depan pantai."],
["Senja di Benteng Belgica","Rumah pengasingan Hatta dan Sjahrir","Berjalan di kebun pala Lonthoir di bawah pohon kenari","Snorkel di aliran lava dan Pulau Hatta"],
"Dari Ambon: kapal Pelni belasan jam, kapal cepat sekitar lima jam pada hari tertentu, atau pesawat perintis dengan kursi sangat sedikit.",
"Maret sampai Mei dan September sampai November. Ombak tinggi pada Juli dan Agustus sering menghentikan kapal cepat.",
["Beri jeda beberapa hari sebelum penerbangan pulang; kapal bisa batal.","Bawa uang tunai dari Ambon.","Jangan memetik pala tanpa izin pemilik kebun."],"ternate wakatobi")

tujuan("raja-ampat","Raja Ampat","Papua Barat Daya","maluku-papua","WIT",-0.45,130.65,"selam pantai satwa",b(10,4),"5–7 hari","Sedang",
"Ribuan pulau karst di laut dangkal yang menjadi salah satu pusat kehidupan laut dunia.",
["Nama Raja Ampat merujuk pada empat pulau besarnya: Waigeo, Batanta, Salawati, dan Misool. Di sela keempatnya tersebar pulau-pulau batu kapur yang tertutup hutan, dan di bawahnya ratusan jenis karang.",
 "Penginapan milik warga di Kri, Gam, dan Arborek membuat perjalanan lebih terjangkau dan uangnya tinggal di kampung. Pagi buta, cenderawasih menari di hutan Waigeo."],
["Menaiki tangga ke pemandangan Piaynemo","Snorkel di dermaga Arborek atau Yenbuba","Melihat cenderawasih merah sebelum matahari terbit","Berlayar ke Wayag atau Misool bila waktunya cukup"],
"Terbang ke Sorong, lalu feri sekitar dua jam ke Waisai. Dari sana, perahu penginapan menjemput menurut perjanjian.",
"Oktober sampai April. Angin selatan pada Juli sampai September membuat laut berombak dan banyak kapal selam pindah.",
["Biaya terbesar adalah bahan bakar perahu; cari teman seperjalanan untuk berbagi.","Daerah malaria: bicarakan pencegahannya dengan dokter.","Jangan menyentuh karang, dan tolak suvenir dari satwa."],"ternate sentani",
"Sejak 1 Januari 2026 tarif masuk untuk wisatawan domestik diberitakan Rp300.000 per kunjungan. Beberapa lokasi populer memungut biaya tambahan.",("Berita IDN Times 2026","https://www.idntimes.com/travel/destination/tarif-masuk-terbaru-raja-ampat-2026-00-p3rq2-wtl63r"))

tujuan("sentani","Danau Sentani","Papua","maluku-papua","WIT",-2.61,140.56,"danau budaya",b(5,10),"2–3 hari","Santai",
"Danau berpulau-pulau di kaki Pegunungan Cycloop, dengan kampung di atas air.",
["Sentani adalah danau terluas di Papua, sekitar 104 kilometer persegi, dengan 21 pulau kecil. Rumah-rumah kampung berdiri di atas tiang, dan perahu menjadi kendaraan sehari-hari.",
 "Pulau Asei dikenal akan lukisan di atas kulit kayu. Di dekat Jayapura, Bukit Tungku Wiri menawarkan pemandangan perbukitan hijau ke arah danau."],
["Naik perahu ke Pulau Asei dan bertemu pelukis kulit kayu","Memandang danau dari Bukit Tungku Wiri","Mencicipi papeda dan ikan kuah kuning","Situs Megalitik Tutari di Doyo Lama"],
"Bandara Sentani berada di tepi danau. Kota Jayapura sekitar satu jam berkendara.",
"Mei sampai Oktober cenderung lebih kering. Festival Danau Sentani biasanya digelar sekitar Juni; tanyakan jadwalnya ke dinas pariwisata.",
["Pantau kabar keamanan dan ikuti anjuran warga serta penginapan sebelum bepergian ke luar kota.","Minta izin dan berikan imbalan wajar bila memotret warga.","Daerah malaria: bicarakan pencegahannya dengan dokter."],"raja-ampat banda")

# ---------------------------------------------------------------- RUTE
RUTE = [
 dict(id="jawa-candi-kawah",nama="Candi dan kawah Jawa",hari=8,cocok="Perjalanan pertama, tanpa banyak pindah pesawat",bulan="Mei–September",langkah=[
  ("prambanan","Hari 1–2","Yogyakarta, keraton, dan Sendratari Ramayana di Prambanan"),
  ("borobudur","Hari 3","Menginap di desa sekitar Borobudur, naik candi pada pagi hari"),
  ("dieng","Hari 4","Ke Dieng lewat Wonosobo, matahari terbit di Sikunir esoknya"),
  ("bromo","Hari 5–6","Kereta dari Yogyakarta ke Probolinggo atau Malang, lalu Bromo"),
  ("ijen","Hari 7–8","Kereta ke Banyuwangi, mendaki Ijen dini hari, pulang dari Banyuwangi")]),
 dict(id="flores-darat",nama="Flores dari barat ke timur",hari=8,cocok="Yang tahan jalan berkelok dan bangun pagi",bulan="April–Oktober",langkah=[
  ("komodo","Hari 1–3","Labuan Bajo dan dua malam di kapal: Padar, Komodo, Pantai Pink"),
  ("wae-rebo","Hari 4–5","Ke Denge, mendaki, dan bermalam di mbaru niang"),
  ("kelimutu","Hari 6–8","Lewat Ruteng, Bajawa, dan Ende, lalu Kelimutu. Pulang dari Ende atau Maumere")]),
 dict(id="bali-lombok",nama="Bali tengah ke Gili",hari=8,cocok="Pasangan dan keluarga",bulan="April–Oktober",langkah=[
  ("ubud","Hari 1–2","Ubud, sawah, dan pertunjukan tari"),
  ("beratan","Hari 3","Pura Ulun Danu pada pagi hari, lalu Jatiluwih"),
  ("nusa-penida","Hari 4–5","Kapal dari Sanur, menginap semalam di Penida"),
  ("gili","Hari 6–8","Kapal cepat ke Gili Air atau Meno, pulang lewat Lombok")]),
 dict(id="sumatra-utara",nama="Orangutan dan Toba",hari=6,cocok="Penyuka hutan dan udara sejuk",bulan="Mei–September",langkah=[
  ("bukit-lawang","Hari 1–3","Dari Medan ke Bukit Lawang, trek satu sampai dua hari"),
  ("toba","Hari 4–6","Lewat Berastagi dan Sipiso-piso ke Samosir, pulang dari Silangit")]),
 dict(id="sulawesi",nama="Toraja sampai Togean",hari=11,cocok="Yang punya waktu dan tidak dikejar jadwal",bulan="Juni–September",langkah=[
  ("toraja","Hari 1–4","Bus malam dari Makassar, tiga hari berkeliling Rantepao"),
  ("togean","Hari 5–9","Jalan darat lewat Poso dan Ampana, lalu kapal ke Togean"),
  ("bunaken","Hari 10–11","Feri ke Gorontalo, jalan darat atau terbang ke Manado")]),
 dict(id="jalur-rempah",nama="Jalur rempah",hari=10,cocok="Pencinta sejarah yang berani menunggu kapal",bulan="September–November",langkah=[
  ("ternate","Hari 1–3","Benteng, keraton, dan kebun cengkih di Ternate dan Tidore"),
  ("banda","Hari 4–10","Terbang ke Ambon, kapal ke Banda Neira, dengan dua hari cadangan")]),
]

# ---------------------------------------------------------------- KALENDER 2027
# (bulan, hari awal, hari akhir, nama, jenis) jenis: libur | cuti | acara
LIBUR = [
 (1,1,1,"Tahun Baru 2027 Masehi","libur"),(1,5,5,"Isra Mikraj 1448 H","libur"),
 (2,5,5,"Cuti bersama Imlek","cuti"),(2,6,6,"Tahun Baru Imlek 2578","libur"),
 (3,8,8,"Nyepi, Tahun Baru Saka 1949","libur"),(3,9,9,"Cuti bersama Idulfitri","cuti"),(3,10,11,"Idulfitri 1448 H","libur"),(3,12,12,"Cuti bersama Idulfitri","cuti"),(3,15,15,"Cuti bersama Idulfitri","cuti"),
 (3,25,25,"Cuti bersama Wafat Yesus Kristus","cuti"),(3,26,26,"Wafat Yesus Kristus","libur"),(3,28,28,"Paskah","libur"),
 (5,1,1,"Hari Buruh Internasional","libur"),(5,6,6,"Kenaikan Yesus Kristus","libur"),(5,17,17,"Iduladha 1448 H","libur"),(5,18,19,"Cuti bersama Iduladha dan Waisak","cuti"),(5,20,20,"Waisak 2571 BE","libur"),
 (6,1,1,"Hari Lahir Pancasila","libur"),(6,6,6,"1 Muharam 1449 H","libur"),
 (8,15,15,"Maulid Nabi Muhammad saw.","libur"),(8,17,17,"Hari Kemerdekaan RI","libur"),
 (12,24,24,"Cuti bersama Natal","cuti"),(12,25,25,"Natal","libur"),(12,26,26,"Isra Mikraj 1449 H","libur"),
]
# acara: (urutan bulan, waktu, nama, tempat, slug tujuan, keterangan, pasti?)
ACARA = [
 (1,"13 Januari dan 11 Agustus","Galungan","Bali","ubud","Penjor menghiasi jalan desa. Kuningan menyusul sepuluh hari kemudian.",True),
 (2,"25–26 Februari","Bau Nyale","Lombok selatan","gili","Orang turun ke pantai sebelum fajar untuk menangkap nyale, cacing laut.",True),
 (2,"Februari–Maret","Pasola","Sumba bagian barat","sumba","Dua kubu berkuda saling melempar lembing kayu. Tanggalnya ditentukan para rato.",False),
 (3,"7 Maret, malam Nyepi","Pawai ogoh-ogoh","Bali","ubud","Patung raksasa diarak keliling desa. Esoknya seluruh pulau sunyi.",True),
 (5,"20 Mei","Waisak","Borobudur","borobudur","Prosesi umat Buddha dari Candi Mendut ke Borobudur.",True),
 (5,"Sekitar Mei–Juni","Yadnya Kasada","Bromo","bromo","Masyarakat Tengger melarung hasil bumi ke kawah.",False),
 (6,"Sekitar Juni","Festival Danau Sentani","Jayapura","sentani","Tari di atas perahu dan kerajinan kampung-kampung danau.",False),
 (7,"Juli–Agustus","Musim Rambu Solo","Toraja","toraja","Upacara kematian besar keluarga Toraja, banyak digelar saat kerabat libur.",False),
 (8,"Sekitar Agustus","Dieng Culture Festival","Dieng","dieng","Ruwatan rambut gimbal dan musik di udara dingin. Edisi 2026 jatuh pada 28–30 Agustus.",False),
 (8,"Agustus","Pati Ka","Kelimutu","kelimutu","Orang Lio memberi sesaji bagi arwah leluhur di dekat danau.",False),
 (11,"Sekitar November","Penti","Wae Rebo","wae-rebo","Syukuran panen dan tahun baru adat Manggarai.",False),
 (11,"Sekitar November","Banda Neira Festival","Banda Neira","banda","Parade perahu dan pertunjukan adat. Edisi 2026 jatuh pada 12–14 November.",False),
]

# Kunci urut untuk terjemahan (bahasa/*.py memakai zip dengan urutan ini)
KUNCI_LIBUR = list(dict.fromkeys(l[3] for l in LIBUR))
KUNCI_PROV = ["Aceh","Sumatera Utara","Sumatera Barat","Kepulauan Bangka Belitung","DKI Jakarta","Jawa Tengah","DI Yogyakarta","Jawa Timur","Bali","Nusa Tenggara Barat","Nusa Tenggara Timur","Kalimantan Tengah","Kalimantan Timur","Sulawesi Selatan","Sulawesi Utara","Sulawesi Tengah","Sulawesi Tenggara","Maluku Utara","Maluku","Papua Barat Daya","Papua"]
