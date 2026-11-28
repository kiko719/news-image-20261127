# Self-score — Mode ④ (10 Prompt Nemesis), news-image-20261127 v2

Penilaian jujur atas gambar `entry.png` v2 (SHA256
`af2e46b13d616eee3e013137841bd3618bd725f31583f5d14ebe5c5747f0b991`,
1024×1024, 202.187 bytes) dan program `main.py`, diadaptasi dari pola v2
news 26 (97/100) dan v6 news 24 (96/100). Dinilai dari render utuh +
audit visual, bukan dari niat. v1 tetap utuh di `../news27-entry/`.

## Total: 97 / 100 (naik dari v1 95/100)

### Akurasi — 25 / 25 (+1 dari v1)
- 28 cerita, semua bertanggal Jumat 27 Nov 2026 (UTC); 7 region
  (Middle East 8, Europe 6, E. Asia & Pacific 5, N. America 3,
  S. Asia 2, Africa 2, Global 2); tiap cerita bernomor, berstatus
  (CONFIRMED/REPORTED/CLAIM), bersumber.
- Verifikasi 28 Nov ~10:30 WIB sebelum build v1 menyelesaikan 4 angka
  konflik riset: Karachi 8 tewas (bukan 7, AP/AFP 27 Nov, ~10 hilang,
  1 selamat setelah 54 jam); Brent ~$97 (intraday $96–98, settle
  Kamis $96,57 — bukan $98); anggaran pertahanan Rusia $609 miliar
  adalah TOTAL 2027–2029 (2027 saja $208,8 miliar), Duma 24 Nov;
  klaim Korea Utara hentikan bantuan ke Rusia dilaporkan 26 Nov oleh
  HUR Ukraina dan belum terverifikasi independen (Reuters).
- Dua jebakan tanggal itu DICUT dari hitungan (bukan dicetak sebagai
  27 Nov) dan masuk DATE CHECK. Klaim Iran soal 2 tanker + klaim
  Houthi soal Taiz dilabel CLAIM; cerita satu sumber berlabel (1 src).
- (+1 vs v1) Brief #23 sekarang eksplisit "Storm follow-up: 900k+
  lost power; Macy's Sat." — tindak lanjut badai 26 Nov, bukan
  kejadian 27 Nov. Teks muat penuh tanpa terpotong (terlihat di render).
- Sisa catatan: riset tetap dari ringkasan pencarian, bukan pembacaan
  primer penuh tiap artikel; itu dicatat di riset, bukan minus baru.

### Kepraktisan — 24 / 25
- Deterministik: 2 run `main.py` → SHA256 identik
  (`af2e46b1…`). Tanpa network, tanpa file eksternal, hanya Pillow +
  font sistem. PNG 202.187 byte (≤1 MiB), 1024×1024.
- `main.py` di root folder, menulis `./entry.png` dan `/output/entry.png`.
- (−1) Paket submit (repo GitHub / bundle transkrip) belum dibuat —
  v2 DITAHAN, bukan disubmit. Submit hanya setelah nemesis bilang lanjut.

### Keunikan — 23 / 25
- Hero spesifik 27 Nov dan BERBEDA dari news 26 (KTT UE gagal /
  Bill 21 Kanada / Cloud One diretas, bukan Kuwait/Hormuz/Riyadh);
  judul submission menyebut 3 headline spesifik 27 Nov; 3 adegan hero
  baru digambar dari nol (bendera UE, timbangan pengadilan, cloud +
  petir merah — yang terakhir disederhanakan di v2).
- (−1) Layout sengaja meniru struktur v6/rank-1 hampir 1:1 demi kejelasan.
- (−1) Format masih mengikuti template frontpage pemenang 20–23 Nov.

### Kemudahan pemahaman — 25 / 25 (+1 dari v1)
- Hierarki: tanggal raksasa → 3 hero → grid → peta → brief → DATE CHECK.
- SEMUA teks isi minimal 10 px; audit visual: 0 headline/deck hero/grid
  melebihi 2 baris; 0 brief terpotong; DATE CHECK 3 baris muat penuh.
- Peta: pin 1–13 berdiameter 20 px, jarak pusat minimum 32,0 px
  (pasangan terdekat 1–8); semua pin terpisah dan terbaca tanpa zoom;
  pin yang digeser memakai leader line ke titik sebenarnya.
- (+1 vs v1) Dua cacat v1 sudah diperbaiki dan terlihat di render:
  hero Cloud One kini satu awan besar + satu petir merah besar saja
  (rak server v1 yang terbaca seperti bangku gelap sudah dihapus);
  chip stat grid kini duduk di ruang kosong kanan bawah — ikon mini
  ke-10 kartu (roket, trofi, dokumen, perisai, timbangan, segitiga
  peringatan, seismograf, chart) terlihat utuh, tidak lagi tertutup chip.
- Sisa nit: teks "BILL 21" di hero 2 masih menempel alas timbangan —
  terbaca, bukan cacat baru, dibiarkan.

## Yang belum terverifikasi (jangan diklaim)
- Detail kompetisi news 27 LIVE terakhir dicek 28 Nov 08:34 WIB:
  news-image-20261127, deadline 2026-11-29T00:00:00Z (Minggu 29 Nov
  07:00 WIB), hadiah $100, juara 1 $20, fee $0, submissionCount 10.012,
  kuota hari ini 10 tersisa, can_submit true. Cek ulang live sebelum
  submit — kuota dan submission count bisa berubah.
- Skor juri / peringkat: belum ada. Self-score bukan janji menang.

## Judul submission yang disarankan
"Friday 27 November 2026 — EU Summit Fails on €45bn Loan, Canada Keeps
Bill 21, US Air Force Cloud Hacked: 28 Dated Stories, 7 Regions, UTC
Timeline & Date-Check Audit"

## Status
- v2 SIAP DIREVIEW, BELUM DISUBMIT. Tidak ada submission ID.
  v2 menggantikan v1 sebagai kandidat review (pola news 26: v1 94 → v2 97).
- Menunggu nemesis: lanjut submit, atau poles lagi. Sisa minus hanya
  paket submit (−1 kepraktisan, hilang saat submit lolos checks) dan
  template yang meniru rank-1 (−2 keunikan, disengaja demi kejelasan).
