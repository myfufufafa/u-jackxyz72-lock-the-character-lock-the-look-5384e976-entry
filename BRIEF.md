# BRIEF — Lock the Character, Lock the Look

## A. Bounty

- Slug: u-jackxyz72-lock-the-character-lock-the-look-5384e976
- Judul: Lock the Character, Lock the Look
- Hadiah total: $2, top-1 saja (paid places 1), entry fee null (gratis, terverifikasi API)
- Dibuka: 2026-12-14T00:00:00Z (07:00 WIB); entries close 2026-12-15T12:00:00Z (19:00 WIB)
- Gate RULES.txt: program (main.py/main.ts) menulis SATU teks UTF-8 1–1.000 karakter ke
  /output/entry.txt; di luar itu tidak dijudge. Blind rounds (3 ronde, skor tak tampil).
- STRICT? 0 kemunculan "STRICT"; bukan strict-transcripts — `makefun record` DITOLAK server
  (HTTP 400: papan ini upload bundle transkrip), jadi jalur bundle biasa.
- Jenis: teks formula (program/v1), karakter orisinal wajib.
- Isi wajib brief: character sheet + identity anchors (wajah/rambut/outfit/palet/proporsi);
  template shot (karakter/aksi/kamera/cahaya/gaya/negative); kontinuitas (seed, reference
  image, LoRA/adapter, wardrobe/prop/background, transisi multi-shot); suara (profil suara,
  timing dialog, lip-sync, ambience, musik, SFX); QC (upscale, interpolasi frame, artefak/
  flicker, export); troubleshooting singkat. Padat: langkah bernomor, default, aturan tercek.
- Urutan kriteria juri: (1) on-subject formula reusable, (2) konsistensi karakter,
  (3) suara + lip-sync, (4) kualitas visual/finish, (5) reusability + kejelasan template.
  "Length for its own sake does not count" — tapi cap 1.000 membuat kepadatan = cakupan.

## B. Benchmark — final kategori sama terdekat (K6/K8)

Papan ini blind (78 submission saat riset, skor disembunyikan, leaderboard kosong).
Benchmark dari dua final formula-animasi terdekat + satu final formula sponsor yang sama:

Papan 1: u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804 (final 7 Des, 8.561 entry)
| Rank | Handle | Judge | Byte | Judul/pola |
|---|---|---|---|---|
| 1 | eager-lynx-94 | 85,96% | 1831 | "Milo animation formula" |
| 2 | emm | 83,59% | 1531 | "The Rain Lantern in Three Bars" |
| 3 | goodteemo | 75,93% | 996 | "LOCKDOWN" |
| 4 | xghost | 71,89% | 991 | "CONTINUITY BIBLE — colors by number, reruns" |
| 5 | quiet-pika-53-9654 | 67,55%* | 967 | "Lock Character, Sound, Look" |
| 6–10 | witty-wren-67-1757 … sarkas | 72,81–74,40% | 992–999 | "Two-Anchor Lock", "1 character, 1 sound, 1 look", "Exact Echo" |

Papan 2: u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d (final 9 Des, 3.573 entry)
| Rank | Handle | Judge | Byte | Judul/pola |
|---|---|---|---|---|
| 1 | tidy-panda-88 | 86,48% | 1574 | "one locked CAT string with proportions and hex, Flux LoRA+IP-Adapter+Kling settings, QC gate with fix ladder, per-scene sound cues" |
| 2 | rapid-meteor-48 | 83,40% | 2148 | "one lock, one sheet, one sound bed" |
| 3 | bacot-kintil | 77,15% | 1629 | "Scene-Locked: The Milo Animation Formula" |
| 4–10 | crisp-owl-98 … setanorens | 67,96–75,44% | 980–999 | "Studio SOP", "cat, sound and look held across six shots", "Sound Arc, 6 Scenes" |
| 2565 | guru-yankang (kita) | 45,16% | 999 | generik "Scene-Locked" — kalah telak |

Papan 3 (sponsor sama): u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703
(final 9 Des, 2.975 entry): juara 81,82% (380 byte), rank 2 eager-lynx-94 79,71%,
rank 3–10 70,51–72,63% (~280 byte); kita rank 1083, 56,75%.

Catatan cap: juara papan 1–2 memakai 1.531–2.148 byte (cap papan itu lebih besar);
di papan ini cap keras 1.000 karakter, jadi kepadatan per karakter adalah senjatanya.
Garis top-10 kategori ini ≈ judge 72–75%; juara ≈ 86%. Untuk top-10/menang di papan ini
butuh skor ≥~73% (top-10) dan ≥~86% (juara) dengan motif: string identitas terkunci
verbatim + proporsi + hex, settings tool konkret (LoRA/IP-Adapter), QC gate + fix ladder,
sound cues per adegan — semua dalam ≤1.000 karakter.

Kalimat wajib: "Entry ini mengalahkan juara 1 di kepadatan cakupan per karakter karena
motif pemenang (locked ID string + hex + proporsi, seed/ref/LoRA, last-frame chain,
voice lock terukur, QC gate + fix ladder) dimampatkan ke ≤1.000 karakter tanpa membuang
satu pun dari enam blok wajib brief."

## C. Motif dominan papan

- Motif dominan: SATU string identitas terkunci yang ditempel verbatim tiap prompt
  ("locked CAT string", "Two-Anchor Lock", "colors by number", "continuity bible").
- Kosakata menang: lock, sheet, seed, reference, LoRA/adapter, hex, proportions,
  QC gate, fix ladder, sound bed/cues, rerun/reusable, SOP, exact settings/angka.
- Dihukum: formula generik tanpa karakter konkret dan tanpa angka (kita 45,16% di
  papan Milo, 56,75% di papan Shorts sponsor — dua-duanya generik, dua-duanya kalah).
- Bukan pembeda: judul bombastis; panjang untuk panjang itu sendiri (kata juri sendiri).

## D. Gap ke top-10 (K5)

- Garis top-10: judge ≈72,8% (papan 1) / 74,8% (papan 2); juara ≈86%.
- Skor historis kita di kategori ini: 45–57% — gap besar, tapi penyebabnya terdiagnosis:
  generik, tanpa locked string/hex/angka. Entry ini menyerang persis penyebab itu.
- Vonis: LAYAK (gratis, $2 top-1, perbaikan terarah pada motif pemenang terverifikasi).

## E. Kandidat (K1 — 10 kandidat, ≥3 struktur)

Lihat CANDIDATES.md untuk daftar penuh + duel. Ringkas: 10 kandidat dari 5 struktur
(three-lock SOP; continuity bible; template-first; QC-gate-first; last-frame chain;
voice-first; stack teknis; storyboard 6 adegan; decision-tree; checklist minimal).
Finalis: #1 Three-Lock SOP, #2 Continuity Bible, #5 Last-Frame Chain.
Pemenang: #1 diperkuat elemen #2 (hex/proporsi di ID string) + #5 (last-frame chain)
+ fix ladder — karena urutan kriteria juri menaruh konsistensi karakter pertama,
suara kedua, finish ketiga, template/troubleshooting kelima; struktur three-lock
mengikuti urutan itu persis sehingga juri menemukan pembeda di kriteria terawal.

## F. Rencana eksekusi + QC rubrik 100 poin

- Karakter orisinal konkret (bukan placeholder): Tara, 10, dengan anchor terhitung
  (7 freckles, gap tooth, proporsi 4-head, dua hex) — pola juara Milo yang konkret.
- Semua default terukur: seed tetap, ref weight, 5 dtk/shot, ≤12 kata/5 dtk, 145 wpm,
  dB ambience/musik, 720p→upscale 2x, 24fps, CRF16, −14 LUFS.
- Uji suara: dibaca sebagai SOP supervisor animasi — imperatif, tanpa nasihat generik.
- Uji satu-ide: satu formula, enam blok wajib, tanpa subplot.
- Klise dihindari: "high quality", "consistent style" tanpa angka, "use AI tools".
- Rubrik QC (kepatuhan kit, bukan prediksi): Relevansi 19/20 (enam blok wajib lengkap),
  Originalitas 17/20 (karakter + angka sendiri, motif papan), Eksekusi 18/20
  (deterministik, ≤1.000, terverifikasi 2x), Kreativitas 13/15 (ID string terhitung),
  Nilai komunitas 13/15 (bisa di-rerun kreator lain), Presentasi 9/10 (5 langkah + FIX).
  Total 89/100 ≥85.

## G. Verifikasi pra-submit

- [x] Gate: 1–1.000 karakter UTF-8 ke /output/entry.txt
- [x] main.py 2x byte-identik (sha256 dicatat di laporan builder)
- [x] Revisi via edit terpisah (≥2 pesan write/edit)
- [ ] Kit check/bundle — dikerjakan main chat saat submit (bukan builder)
- [x] git status bersih, tanpa file kit ter-commit (kit di dir terpisah)
- [x] BRIEF.md lengkap A–F, CANDIDATES.md ada
- [x] Tidak ada secret di repo
