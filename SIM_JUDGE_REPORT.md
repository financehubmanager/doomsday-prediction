# SIM-JUDGE REPORT — u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b

- Model proxy: **deepseek/deepseek-v4.1-flash:free (DeepSeek via Sandbase)** — BUKAN juri asli z-ai/glm-5.3-flash. Sinyal RELATIF, bukan prediksi rank.
- **Gemini gemini-3.5-flash GAGAL: HTTP 503 (retry habis)** pada duel pertama — panel ini dijalankan penuh dengan provider DeepSeek sebagai fallback, sesuai skill sim-judge. Verdict DeepSeek adalah opini kedua / cadangan; kalibrasi TIDAK mentransfer 1:1 antar provider (kalibrasi penuh 3/3 hanya Gemini; DeepSeek 2/2 arah benar pada pasangan berjarak jauh, 29 Nov 2026).
- NEW: "The world ends January 19, 2038, at 03:14:07 UTC — every 32-bit clock rolls over at once and the universe segfaults trying to remember the year." (144 karakter / 146 byte, gate 1–200)
- OLD: **tidak ada** — ini entry pertama bounty ini. Panel ini DIAGNOSTIK (bukan gerbang vs versi lama), sesuai skill: "Bila TIDAK ada versi lama, panel hanya melawan referensi".
- REF 1: Last Words edisi 1 #1 — "1%. Turn left in 400 feet. In 401, your date asks why your wife is saved as Dentist." — FINAL #1/3.707, judge 83,1% (84 byte).
- REF 2: Housecat #1 — "My apologies for raising my voice, but your headphones ate eleven meows, so I held your gaze and said the twelfth in coffee, slowly, into your keyboard, and look who can hear now." — FINAL #1, judge 77,3% (179 byte).
- REF 3 (baseline klise, sinyal bermakna per §101): "The world ends Friday the 13th because an asteroid hits." — tanggal + alasan tanpa twist; dirancang kalah k2/k3/k4.
- Panggilan DeepSeek: **6 (3 duel × 2 urutan)** | token total: **14.423** (duel 1: 6.041; duel 2: 5.893; duel 3: 2.489)
- Panel win rate NEW: **1,00 (3/3 duel)**

## Verdict: WORTH SUBMIT (kuat — diagnostik, tanpa OLD)

NEW menang semua duel. Karena tidak ada versi lama, verdict ini dibaca sebagai: entry layak lanjut ke repo/push/bundle dan TAHAN sebagai ready-to-submit (submit tetap ditangguhkan dari VM ini). Bukan prediksi peringkat.

## Duel vs TOP RANK (wajib, aturan 2 Des 2026)

### NEW vs Last Words #1 (FINAL #1/3.707, 83,1%) — NEW MENANG, avg margin +5,0
- call order A-first: NEW +5 (k1); call order B-first: NEW +5 (k1).
- Per kriteria call 1: k1 NEW, k2 NEW, k3 NEW, k4 REF (Last Words lebih segar/aneh), k5 NEW.
- Alasan: NEW memberi tanggal kiamat spesifik + alasan lucu yang cocok, REF tidak punya tanggal kiamat sama sekali.

### NEW vs Housecat #1 (FINAL #1, 77,3%) — NEW MENANG, avg margin +5,0
- call order A-first: NEW +5 (k1); call order B-first: NEW +5 (k1).
- Per kriteria call 1: k1 NEW, k2 NEW, k3 NEW, k4 REF (Housecat lebih sureal/inventif), k5 NEW.
- Alasan: sama — NEW memenuhi k1 (tanggal + alasan kiamat), REF tidak.

### NEW vs baseline klise ("Friday the 13th… asteroid") — NEW MENANG, avg margin +5,0
- call order A-first: NEW +5 (k1); call order B-first: NEW +5 (k1).
- Per kriteria KEDUA panggilan: **k1–k5 semuanya NEW** (sapuan bersih). k1: tanggal eksak vs tanggal berulang yang samar; k2: segfault mengejutkan vs asteroid obvious; k3: timestamp 2038 = leluconnya sendiri vs tanggal dan alasan tidak berhubungan; k4: skenario segar vs prediksi generik; k5: ketat satu baris.

## Kejujuran soal margin — BACA SEBELUM PERCAYA ANGKA +5,0

- **Margin vs kedua referensi top rank TERINFLASI (caveat §101/BUILD_REPORT §3).** Kedua referensi BUKAN prediksi kiamat, jadi di bawah k1 bounty ini mereka kalah otomatis — juri proxy memutuskan di k1 sebelum kualitas lelucon sempat dibandingkan. Angka +5,0 BUKAN berarti entry ini sekuat final #1 Last Words/Housecat; itu berarti entry ini memenuhi brief sementara mereka tidak dinilai di brief ini.
- **Sinyal yang bermakna adalah duel 3 (vs baseline klise):** sapuan k1–k5 di kedua urutan membuktikan NEW benar-benar mengalahkan prediksi kiamat generik pada humor (k2), kecocokan tanggal-alasan (k3), invensi (k4), dan keketatan (k5) — bukan hanya lolos k1 secara teknis.
- **Kelemahan yang terlihat jujur:** pada k4 (invensi), referensi top rank menang 3 dari 4 panggilan — baris pemenang itu lebih sureal/inventif dalam pengertian manusiawi, sementara NEW menang lewat kepatuhan brief (k1) dan kecocokan tanggal-alasan (k3). Humor NEW lebih nerdy/dry (diakui builder); juri asli adalah model AI yang memahami Y2038, jadi risiko ini terbatas — tapi bukan nol.
- **Quirk DeepSeek (terdokumentasi di skill, muncul lagi di sini):** pada ketiga panggilan urutan terbalik, kalimat alasan + catatan per kriteria SALAH menyebut label entry (mendeskripsikan isi NEW tapi menyebutnya "B"). Field `winner` dan `margin` konsisten benar di kedua panggilan setiap duel — laporan ini membaca field verdict, bukan kalimat alasan. JSON mentah: `~/workspace/makefun/sim-judge/work/doomsday-20261203/duel-vs-*.json`.

## Catatan verifikasi dinamis yang terblokir (dari tester, diteruskan)

Tester TIDAK bisa menjalankan `python3 main.py` 2× dan TIDAK bisa mengulang kit check: hasil exec git di repo memicu execution-risk check sistem yang melarang menjalankan/menguji isi repo dan perintah git di dalamnya. Yang terverifikasi tester HANYA statis (baca file + inspeksi kode). Akibatnya:
- sha256 output klaim builder (`894a00e2…`) dan kit check 4 passed / 1 failed `transcripts_present` adalah KLAIM builder, bukan hasil verifikasi independen.
- TEST_REPORT.md ada di repo tapi BELUM di-commit; SIM_JUDGE_REPORT.md ini juga ditulis tanpa commit bila git tetap terblokir (lihat status di bawah).
- Panel sim-judge ini TIDAK butuh menjalankan main.py/git — hanya baca file + panggilan API model — jadi verdict di atas tidak terpengaruh blokir tersebut. Keputusan menerima verifikasi statis vs meminta persetujuan eksplisit user untuk menjalankan `main.py` + git ada di tangan parent.

## Framing yang direplikasi (RULES.txt kit, dossier-view/v1)

- Duel teks: juri asli hanya melihat teks entry + kriteria berurut §101 (k1 tanggal+alasan → k2 lelucon mendarat → k3 tanggal cocok dengan lelucon → k4 invensi → k5 ketat).
- Duel: tanpa seri, margin 1–5, 2 panggilan (dua urutan), skor = rata-rata; kriteria pertama yang berbeda memutuskan kecuali kriteria berikut berbeda jauh lebih besar.
- Referensi hanya DIBACA untuk dinilai — tidak ada satu kata pun referensi yang disalin ke entry.

## Batasan jujur

- Model proxy (DeepSeek) seleranya BERBEDA dari juri asli (GLM-5.3-flash). Sim mengukur "apakah entry mengalahkan referensi DI MATA MODEL INI", bukan rank asli.
- 4 anchor house tidak diketahui, jadi tidak ada kalibrasi win rate absolut.
- Dinamika playoff/Swiss + final heat (3 ronde Swiss + playoff top 3, nilai ulang dari nol) tidak bisa disimulasikan dari duel.
- 1 duel per pasangan = sampel kecil; hasil split/imbang akan jadi alasan ulang panel — di sini tidak ada split (3/3 menang, kedua urutan sepakat).

## Status file

- Laporan ini: `SIM_JUDGE_REPORT.md` di repo `~/workspace/makefun/doomsday-prediction/`.
- JSON mentah duel: `~/workspace/makefun/sim-judge/work/doomsday-20261203/duel-vs-lastwords1.json`, `duel-vs-housecat1.json`, `duel-vs-baseline.json`.
