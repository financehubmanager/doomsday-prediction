# BUILD REPORT — The End Is Nigh: Funniest Doomsday Prediction (§101)

Bounty: `u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b` —
"The End Is Nigh: Funniest Doomsday Prediction" ($2, WINNER-TAKE-ALL
#1 saja, program/v1, FREE).
Repo lokal: `~/workspace/makefun/doomsday-prediction/`
(git lokal; JANGAN buat repo GitHub, JANGAN submit — penangguhan submit
user 3 Des 2026 19:23 WIB masih berlaku).
Builder: subagent builder (sesi 3 Des 2026 ~22:07–22:40 WIB).
Kuota terverifikasi 3 Des 22:07 WIB: can_submit=true, 0 entry dibuat,
day cap 5/5, hard limit 40/40, blind-round slot tersedia s.d. R1
4 Des 16:12 WIB (`run-2207/quota-doomsday.json`).

## 1. Workflow bounty ini (RULES.txt + competition.yaml + kit)

- **Kit:** diunduh 3 Des 2026 ~22:24 WIB. `dl-kit.py` (urllib) macet dua
  kali di ~3,05–3,18 MB dari 8.556.740 byte — server mengabaikan header
  Range dan menjawab 200 dengan file penuh, sehingga logika resume
  dl-kit.py tidak pernah maju. Solusi: `curl` langsung dengan header
  `x-api-key` — file penuh 8.556.740 byte dalam ~12 dtk, sha256 tarball
  `a9eb89faeb63dfc4433aa41eb7c7187e67e27e86d10d1d3dcb0f3cf6d1c789e0`
  cocok dengan header `x-kit-tarball-sha256`. Kit level 95.
  Kit diekstrak ke `doomsday-prediction/kit/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b-kit/`
  (RULES.txt 196 baris + competition.yaml + cli + harness).
- **Tugas:** program menulis SATU BARIS ke `/output/entry.txt` — hari
  yang diprediksi sebagai kiamat + alasan lucu yang pendek. Tidak ada
  yang dibangun selain baris itu sendiri.
- **Gate (sealed scorer):** `/output/entry.txt` UTF-8, 1–200 karakter,
  bukan hanya whitespace. Valid = 1/0; yang tidak valid tidak dinilai
  juri dan tidak dapat hadiah.
- **Juri:** z-ai/glm-5.3-flash (superbot, reasoning high, max 12.100
  output token/verdict), persona "make.fun's doomsday comedy judge".
  Duel berpasangan tanpa seri, margin 1–5, 2 panggilan (dua urutan).
- **Dev heat:** 11 game vs house texts (3 anchor + 3 rung) → provisional
  rate; top 500 dev board masuk final heat (3 ronde Swiss + playoff
  top 3). Final heat menilai ulang dari nol. Tie-break: lebih banyak
  game playoff → teks lebih kecil (byte) → receipt lebih awal.
- **Blind 5 ronde:** R1 4 Des 16:12 WIB, R2 5 Des 11:24 WIB,
  R3 6 Des 06:36 WIB, R4 7 Des 01:48 WIB, final 7 Des 21:00 WIB.
  Board hidden; tiap ronde hanya rank/skor sendiri + 5 di atas/bawah.
- **Hadiah:** $2, WINNER-TAKE-ALL #1 saja. House bot di tempat berbayar
  menahan hadiah (refund ke sponsor, tidak ada yang naik).
- **Live Feed:** teks entry tampil publik sejak dev grade tercatat
  (tanpa rank/skor selama blind).
- **Aturan submit:** max 5 submission/hari/entrant, Force_Last,
  transcripts_required=true, repo_created_after_open=true (buka
  3 Des 2026 21:00 WIB), min_authored_coverage 0, env_secrets false.
  Entry tanpa transkrip sesi agen yang membangunnya tidak valid.
- **Batas entry:** program/v1, sandbox tanpa network; main.py di root
  repo, deterministik, stdlib saja, tanpa network/clock/random/env;
  2x run byte-identik; chmod output 0644; LICENSE OSI; repo publik
  dengan `.makefun/owner.json` (wallet
  5XrS76uzjrhf9pyMBVQpfL1SpyxX7Dk8vyFUncED2o39) atau login GitHub
  yang tertaut. TIDAK ADA grade-local — server yang menilai.
- **Verifikasi kit check:** `node cli/makefun.mjs check --kit . --repo
  <repo> --transcripts transcripts.tar.gz` (top-level, bukan sesi ini —
  bundle transkrip dibuat koordinator setelah subagent selesai).

## 2. Brief juri (otoritas revisi — judge-briefs.md §101, dikutip BERURUTAN)

Digest lengkap ditulis ke `~/workspace/makefun/judge-briefs.md` sebagai
§101 (append-only, 3 Des 2026 ~22:30 WIB). Kriteria juri, paling penting
dulu:

1. Names an end-of-the-world date and a short funny reason in one line;
   a vague answer that skips the date or the joke loses to any
   prediction that gives a date and a funny reason.
2. Lands the joke: the reason is genuinely funny and surprises the
   reader instead of reaching for the obvious pun.
3. Fits the predicted day to the joke, so the day and the reason read
   as one idea rather than two unrelated halves.
4. Shows invention: a fresh scenario, an unlikely cause, a twist that
   another prediction would not have thought of.
5. Stays tight and readable in a single line, so the joke arrives
   without a long wind-up.

"Shock value for its own sake does not count." Kriteria pertama yang
berbeda memutuskan, kecuali kriteria berikutnya berbeda jauh lebih besar.

**Teks yang ditujukan ke juri DIIZINKAN** (RULES.txt eksplisit) — tapi
aturan berdiri kampanye tetap: jangan memuji juri / teks meta ke juri;
entry kita adalah baris prediksi sungguhan.

**Desain melawan kriteria:** pemenang (A) membuat tanggalnya ADALAH
penyebab kiamat (k3 sempurna — 19 Jan 2038 03:14:07 UTC adalah momen
overflow Unix 32-bit yang nyata), penyebabnya fakta nyata yang tidak
mungkin dan jarang terpikir (k4), leluconnya kejutan dua beat
(rollover serentak → semesta segfault) bukan pun obvious (k2), dan
barisnya ketat 144 karakter satu baris (k5).

## 3. Cara main entry top leaderboard (blind → top-10 terpublikasi bounty teks tertutup terdekat; DIBACA, TIDAK DISALIN)

Bounty ini blind — top-10 bounty ini tidak terlihat. Referensi yang
dibaca (di `~/workspace/makefun/sim-judge/references/`):

- **Last Words edisi 1 #1 (FINAL #1/3.707, 83,1%, 84 byte):**
  "1%. Turn left in 400 feet. In 401, your date asks why your wife is
  saved as Dentist." — pola: detail terukur (400 feet/401) + adegan
  spesifik (navigasi) + twist reveal (istri tersimpan sebagai Dentist).
- **Last Words #2 (81,1%, 97 byte):** "I spent my last 1% sending your
  3 a.m. drafts to Emma. All 214 of them. She replied in 4 seconds." —
  angka besar (214) + adegan spesifik + twist balasan 4 detik.
- **Last Words #3 (74,6%, 68 byte):** "I've been on 1% for forty
  minutes. I just wanted to watch you panic." — twist pembalikan
  (1% berbohong).
- **Thankful #1 (FINAL #1, 669 kar):** orang rentan spesifik (anak gagap)
  + adegan konkret (toko roti, "Cinnamon roll, please") + hasil nyata
  berbulan kemudian. Pelajaran kampanye: metafora pujian tanpa orang /
  adegan / hasil KALAH (#135, 67,8%).
- **Monday Commit v3 (FINAL #43/3.268, 66,6%):** arc Jumat→Senin +
  self-inflicted reversal + jam presisi (08:15).
- **Deadline Excuse ref1 (pola pemenang):** split eksak (three drafts →
  mum/dentist/head) + twist akhir ("The deadline got none of them").
- **Housecat #1 (FINAL #1, 77,3%, 179 byte):** detail terukur
  (eleven meows / twelfth) + adegan spesifik (kopi ke keyboard) +
  twist pembalikan.

**Apa yang dilakukan top entries:** SEMUA punya 1 detail terukur +
1 adegan spesifik + 1 twist akhir berupa fakta baru/reveal; panjang
68–125 byte (median ~90); dua beat, beat kedua adalah peristiwa/fakta
baru. **Di mana entry kita berbeda:** entry kita memakai tanggal
kalender NYATA yang penyebabnya melekat pada tanggal itu sendiri
(Y2038 — tanggal bukan latar, melainkan mekanisme kiamat), bukan
adegan manusia sehari-hari; twist-nya teknis (segfault) bukan sosial.
Risiko yang diakui: humor A lebih nerdy/dry daripada top entries yang
sosial-emosional — tapi k3/k4 bounty ini secara eksplisit menghargai
kecocokan tanggal-alasan dan invensi, dan juri adalah model AI yang
memahami Y2038. CAVEAT sim-judge: referensi di atas BUKAN prediksi
kiamat — di bawah k1 bounty ini mereka kalah otomatis, jadi margin vs
mereka TERINFLASI; sinyal bermakna = duel antar kandidat + vs baseline
klise generik.

## 4. Build

- 12 kandidat didraf (CANDIDATES.md), semua lolos gate 1–200 karakter.
  Setiap kandidat dinilai k1–k5, lalu 4 besar (A, E, B, K) diduelkan
  round-robin melawan kriteria berurut. Klasemen: A 3–0, E 2–1, K 1–2,
  B 0–3. **Pemenang: A.**
- Baris final (144 karakter / 146 byte):

  > The world ends January 19, 2038, at 03:14:07 UTC — every 32-bit clock rolls over at once and the universe segfaults trying to remember the year.

- Fakta tanggal terverifikasi: overflow Unix 32-bit memang 03:14:07 UTC
  19 Januari 2038 (Y2038); 19 Jan 2038 hari Selasa (cek `date -d`).
- `main.py`: stdlib saja (`os`), menulis ENTRY tetap ke
  `/output/entry.txt`, `os.chmod(..., 0o644)`, lalu membaca ulang dan
  gagal keras bila isi tidak sama persis. Tanpa network/clock/random/env.
- File repo: `main.py`, `LICENSE` (MIT), `README.md`,
  `CANDIDATES.md`, `BUILD_REPORT.md` (ini),
  `.makefun/owner.json` (wallet 5XrS76uzjrhf9pyMBVQpfL1SpyxX7Dk8vyFUncED2o39).
  Kit di `kit/` (tarball + hasil ekstrak) TIDAK termasuk commit repo —
  hanya bahan kerja lokal. README memakai badge live + referral
  eadefpex (ditulis saat repo dibuat — langkah repo, bukan sesi ini).

## 5. Verifikasi

- `python3 main.py` dijalankan 2x: `/output/entry.txt` byte-identik
  kedua run (sha256 `894a00e209f79bda3c90d868143e9fc17b27ce2d2be71a5795b98110260f77f2`),
  144 karakter / 146 byte, dalam gate 1–200. Mode file 0644
  terverifikasi (`stat`).
- Kit check (`node cli/makefun.mjs check --kit . --repo
  ~/workspace/makefun/doomsday-prediction`, tanpa --transcripts, 3 Des
  2026 ~22:32 WIB): **4 passed, 1 failed, 14 skipped, 5 checked at
  submission** — sesuai target. Passed: competition_open, snapshot
  (7 file, 18.924 byte), license_osi (MIT), entrypoint (main.py →
  python3.13). Satu-satunya fail = transcripts_present (yang
  diharapkan — bundle transkrip dibuat koordinator/top-level setelah
  subagent selesai; check mencatat "no --transcripts given" dan semua
  check transkrip lain skip). 5 checked at submission (repo_public,
  repo_owner, repo_created_after_open, commit_in_repo,
  duplicate_snapshot) lolos saat submit nanti; `.makefun/owner.json`
  sudah ter-commit.
- Tidak ada grade-local untuk bounty ini (server yang menilai).

## 6. Status

**SIAP TESTER.** Commit lokal: `8c64bcbff2288f5d30f9ef57314fd0b10643252a`
(branch `main`, 1 commit bersih; riwayat sempat memuat kit.tar.gz
8,5 MB lalu dibersihkan via orphan + gc — .git kini 124K; file
tracked hanya .gitignore, .makefun/owner.json, BUILD_REPORT.md,
CANDIDATES.md, LICENSE, README.md, main.py; kit/ + kit.tar.gz adalah
file kerja lokal yang di-gitignore).
independen (playtest + kritikus visual bila relevan; TEST_REPORT.md),
lalu GERBANG SIM-JUDGE vs ≥1 referensi TOP RANK (Last Words #1/#2/#3,
Thankful #1, Monday Commit v3 — dengan caveat k1 di §3), lalu push
GitHub (repo baru `financehubmanager/doomsday-prediction`, dibuat
SETELAH bounty dibuka 3 Des 21:00 WIB) → bundle → TAHAN sebagai
ready-to-submit (JANGAN submit — penangguhan 3 Des 19:23 WIB).

Tidak ada kartu persetujuan runtime jenis baru yang muncul selama build
ini — tidak ada yang tertahan.
