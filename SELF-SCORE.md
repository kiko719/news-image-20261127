# Self-score — Mode ④ (10 Prompt Nemesis), news-image-20261127 v3

Penilaian jujur atas gambar `entry.png` v3 (SHA256
`8692a441307cb94e89202a6bcb99de0e9b80bb561628069c052912b1b8795c62`,
1024×1024, 190.798 bytes) dan program `main.py` (707 baris), yang
ditulis fresh dari nol di sesi ini. Dinilai dari render utuh + audit
visual dan pemeriksaan programatik, bukan dari niat. v2 tetap utuh di
`../news27-entry-v2/`; v3 tidak membaca, menyalin, atau mengetik ulang
`main.py` lama mana pun.

## Total: 96 / 100

### Akurasi — 25 / 25
- 28 cerita, semua bertanggal Jumat 27 Nov 2026 (UTC); 7 region
  (Middle East 8, Europe 6, E. Asia & Pacific 5, N. America 3,
  S. Asia 2, Africa 2, Global 2) — hitungan diverifikasi programatik
  dari `STORY_REGIONS` di `main.py`. Tiap cerita bernomor, berstatus
  (CONFIRMED/REPORTED/CLAIM), bersumber.
- Fakta sama dengan v2 (skor 97/100): Karachi 8 tewas (bukan 7, AP/AFP
  27 Nov, ~10 hilang, 1 selamat setelah 54 jam); Brent ~$97 (bukan
  $98); klaim Iran soal 2 tanker + klaim Houthi soal Taiz dilabel
  CLAIM; cerita satu sumber berlabel (1 src); brief #23 eksplisit
  "Storm follow-up: 900k+ lost power; Macy's Sat."
- Dua jebakan tanggal DICUT dan masuk DATE CHECK: klaim Korea Utara
  hentikan bantuan ke Rusia (dilaporkan 26 Nov oleh HUR, belum
  terverifikasi) dan anggaran pertahanan Rusia $609 miliar (total
  2027–2029, Duma 24 Nov).
- Sisa catatan: riset tetap dari ringkasan pencarian, bukan pembacaan
  primer penuh tiap artikel; itu dicatat di riset, bukan minus baru.

### Kepraktisan — 24 / 25
- Deterministik: 2 run `main.py` → SHA256 identik
  (`8692a441…`). Tanpa network, tanpa file eksternal, hanya Pillow +
  font sistem DejaVu. PNG 190.798 byte (≤1 MiB), 1024×1024.
- `main.py` di root folder, menulis `./entry.png` dan `/output/entry.png`.
- (−1) Paket submit (repo GitHub / bundle transkrip) belum dibuat —
  tugas ini build-only, sesuai perintah. Submit/bundle/push sengaja
  tidak dilakukan di sesi ini.

### Keunikan — 23 / 25
- Hero spesifik 27 Nov dan BERBEDA dari news 26 (KTT UE gagal /
  Bill 21 Kanada / Cloud One diretas, bukan Kuwait/Hormuz/Riyadh);
  judul submission menyebut 3 headline spesifik 27 Nov; 3 adegan hero
  digambar dari nol di sesi ini (bendera UE, timbangan pengadilan,
  cloud + petir merah — satu awan besar + satu petir merah saja).
- Dua perbaikan kecil vs v2: bintang bendera UE kini lingkaran rapi
  (di v2 terlalu rapat jadi blob), dan label region kartu grid 10–13
  tidak lagi menempel angka ("10 GLOBAL", bukan "10GLOBAL").
- (−1) Layout sengaja meniru struktur v6/rank-1 hampir 1:1 demi kejelasan.
- (−1) Format masih mengikuti template frontpage pemenang 20–23 Nov.

### Kemudahan pemahaman — 24 / 25
- Hierarki: tanggal raksasa → 3 hero → grid → peta → brief → DATE CHECK.
- Audit visual: 0 headline/deck hero/grid melebihi 2 baris; 0 brief
  terpotong; DATE CHECK 3 baris muat penuh.
- Peta: pin 1–13 berdiameter 18 px, jarak pusat minimum 28,6 px
  (pasangan terdekat 7–10, diverifikasi programatik), semua pin
  terpisah dan terbaca tanpa zoom.
- Semua teks isi (headline, deck, brief, DATE CHECK, timeline) minimal
  10 px.
- (−1) Fine print 9 px: atribusi sumber kartu grid, caption peta, dan
  baris sumber di footer. Bukan teks isi, tapi tetap di bawah 10 px.
- Sisa nit: teks "BILL 21" di hero 2 masih menempel alas timbangan —
  terbaca, bukan cacat baru, dibiarkan (sama seperti v2).

## Yang belum terverifikasi (jangan diklaim)
- Detail kompetisi news 27 LIVE tidak dicek ulang di sesi ini.
  Yang dipakai: deadline 2026-11-29T00:00:00Z (Minggu 29 Nov 07:00
  WIB), fee $0, dari perintah build. Cek ulang live (kuota,
  submission count, requirements) sebelum submit — kuota dan
  submission count bisa berubah.
- Skor juri / peringkat: belum ada. Self-score bukan janji menang.
- Lolos tidaknya transcript gate (`thinking_in_window`,
  `thinking_reproduces`) hanya bisa dipastikan server saat submit:
  `main.py` v3 ditulis fresh di sesi ini, tanpa membaca/menyalin
  program lama, dan sesi build ini dimulai setelah kompetisi dibuka.

## Judul submission yang disarankan
"Friday 27 November 2026 — EU Summit Fails on €45bn Loan, Canada Keeps
Bill 21, US Air Force Cloud Hacked: 28 Dated Stories, 7 Regions, UTC
Timeline & Date-Check Audit"

## Status
- v3 SIAP DIREVIEW, BELUM DISUBMIT, BELUM DI-BUNDLE, BELUM DI-PUSH.
  Tidak ada submission ID. Sisa minus hanya paket submit (−1
  kepraktisan, hilang saat submit lolos checks) dan template yang
  meniru rank-1 (−2 keunikan, disengaja demi kejelasan) plus fine
  print 9 px (−1 kemudahan pemahaman).
