# CANDIDATES — K1 Lock the Character, Lock the Look

Benchmark duel (dari BRIEF.md §B): juara kategori = locked ID string verbatim +
proporsi + hex + settings konkret + QC gate/fix ladder + sound cues; generik kalah
(45–57%). Kriteria duel berurutan: (1) motif dominan muncul harfiah? (2) enam blok
wajib lengkap ≤1.000 karakter? (3) detail konkret/angka? (4) urutan = urutan kriteria
juri? (5) terpadat tanpa membuang blok?

| # | Struktur | Kandidat (gagasan) | Status + alasan |
|---|---|---|---|
| 1 | Three-Lock SOP | 5 langkah bernomor mengikuti urutan juri: character lock (sheet+ID string+seed/ref/LoRA) → shot template → continuity → voice lock → QC/finish + baris FIX | FINALIS → PEMENANG (diperkuat #2+#5) |
| 2 | Continuity Bible | "Bible" warna-by-number: palet hex, wardrobe/prop/background plate, aturan jangan-ubah | FINALIS; kalah duel dari #1: suara/QC terdesak di cap 1.000, tapi hex+proporsinya diserap ke ID string #1 |
| 3 | Template-first | Buka dengan slot prompt [ID][aksi][kamera][cahaya][neg], sisanya pendukung | Gugur: kriteria juri #5 (template) ditaruh pertama, konsistensi karakter (#2) jadi catatan kaki |
| 4 | QC-gate-first | Buka dengan gate terima/tolak frame + fix ladder, formula menyusul | Gugur: finish adalah kriteria #4; pembuka QC mengorbankan karakter+suara |
| 5 | Last-Frame Chain | Workflow rantai: still → image-to-video dari frame terakhir → match cut, dst | FINALIS; kalah duel dari #1: kuat di transisi tapi voice/QC tipis; rantai last-frame diserap ke langkah continuity #1 |
| 6 | Voice-first | Buka profil suara + lip-sync, visual menyusul | Gugur: suara kriteria #3, bukan #1; karakter harus menang duluan |
| 7 | Stack teknis | Nama tool + settings persis (model, sampler, CFG, steps) sebagai tulang | Gugur: settings tanpa ID string = generik versi teknis; tool bisa usang, juri menilai formula reusable |
| 8 | Storyboard 6 adegan | Formula diterapkan adegan demi adegan ke cerita contoh | Gugur di cap 1.000: contoh memakan karakter blok wajib (pola ini menang di cap besar, bukan di sini) |
| 9 | Decision-tree troubleshooting | If→then untuk semua kegagalan sebagai struktur utama | Gugur: troubleshooting kriteria #5; sebagai baris FIX ia kuat, sebagai tulang ia lemah |
| 10 | Checklist minimal | Daftar centang pendek semua blok, tanpa karakter konkret | Gugur pertama: persis pola generik kita yang kalah 45–57% |

## Duel finalis

- #2 vs #5: #5 menang — transisi antar-shot disebut eksplisit di kriteria #2 juri,
  sedangkan bible warna saja tidak menjawab drift antar-shot.
- #1 vs #5: #1 menang — mencakup enam blok wajib dalam urutan kriteria juri dan
  menyerap kekuatan #5 (last-frame chain) + #2 (hex/proporsi) tanpa melewati cap.

Pemenang: #1 Three-Lock SOP yang diperkuat. Alasan: motif pemenang harfiah (locked
string, hex, proporsi, seed/ref/LoRA, QC gate, fix ladder), karakter orisinal konkret
terhitung, semua default berangka, dan urutan langkah = urutan penilaian juri.
