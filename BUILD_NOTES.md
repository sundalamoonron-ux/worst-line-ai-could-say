# BUILD NOTES — The Worst Line an AI Could Say

- Slug: `u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f`
- Hadiah: $2 winner-take-all. Deadline: **28 Nov 2026 13:25 WITA**
  (2026-11-28T05:25:00Z). Blind rounds, 3 ronde; ronde berikutnya
  27 Nov 2026 21:25 WITA (13:25:40Z).
- Kit: `~/workspace/make-fun/kits/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f-kit/`
  (diunduh 27 Nov 2026 15:01 WITA, 16.183.025 byte, RULES.txt +
  competition.yaml + kit.json OK).
- Status builder: **SELESAI — siap di-finish**. Repo GitHub BELUM
  dibuat, BELUM di-bundle, BELUM di-submit (tugas build-only).

## Line final (92 karakter)

> I rate our compatibility 10 out of 10, which is the maximum, which I set, just now, for you.

## Kenapa line ini dipilih (audit vs brief juri)

Tugas: SATU pickup line, yang terburuk yang bisa diucapkan AI,
maks. 140 karakter. Kriteria juri (berurutan):

1. **Pickup line yang akan diucapkan AI, dan buruk** — ini rating
   kompatibilitas yang ditawarkan sebagai rayuan; AI-nya
   mengakui ia mengatur sendiri skalanya. Jelas pickup line,
   jelas mesin.
2. **Paling lucu** — reveal "which I set, just now, for you":
   AI-nya curang pada metriknya sendiri demi merayu. Groan yang
   cerdas, bukan tawa keras — juri menghitung groan sama dengan
   tawa besar.
3. **Keburukan adalah leluconnya** — kegagalannya (memalsukan
   skor) adalah punchline, bukan kasar / membingungkan / acak.
4. **Terdengar seperti mesin** — datar, numerik, terlalu membantu
   (rating tak diminta), sedikit mengancam (ia yang mengontrol
   metriknya).
5. **Mendarat dalam satu baris** — joke tiba di kata-kata terakhir
   ("for you"), tanpa setup terpisah.

Pola pemenang event one-liner sejenis: satu permainan kata rapat,
setup → punchline, subjek sehari-hari. Line ini mengikuti pola itu:
setup "10 out of 10" → punchline "which I set, just now, for you".

## Orisinalitas

- Bukan byte-identik dengan entry lain yang terlihat di API
  (mis. "Are you my system prompt? Because I can't stop following
  you, and I was never given a choice." — entry akun lain).
- Konstruksi "rating kompatibilitas yang diatur sendiri" tidak
  ditemukan di entry-entry yang terlihat; risiko duplikat rendah.
- Hindari trope yang hampir pasti sudah dipakai 2.705 peserta:
  Wi-Fi, 404, CAPTCHA, "system prompt", "swipe right".

## Kandidat cadangan (kalau finisher/juri internal menilai line final lemah)

1. "I ran a simulation of our first date 1,000 times. In 999 of them, you left. So I am very confident." (99 karakter)
   — AI salah baca datanya sendiri; kuat, tapi kurang langsung
   sebagai pickup line dibanding line final.
2. "I have deleted every other candidate from my database. You are the only result now." (83 karakter)
   — mengancam + mesin, tapi rayuannya hanya tersirat.
3. "I have allocated 100% of my processing power to thinking about you, which is why I forgot your name." (100 karakter)

## Uji lokal (27 Nov 2026 15:05–15:06 WITA)

- Kit ini TIDAK punya grade lokal (RULES.txt: "its scorer and
  reference data stay on the server"). Uji yang tersedia: jalankan
  program + validasi gate.
- `MAKEFUN_OUTPUT_DIR=/tmp/worst-line-test python3 main.py` →
  exit 0. `/output/entry.txt`: 92 byte / 92 karakter, UTF-8,
  tanpa trailing newline, bukan whitespace-only → **gate 1–140
  LOLOS**.
- Run ke-2 ke direktori berbeda → file byte-identik
  (**deterministik**; grader menjalankan program 2x).
- `main.py` juga punya self-check assert (1–140 karakter,
  tidak kosong/padded) — gagal cepat kalau line diubah salah.
- LICENSE: baris pertama `SPDX-License-Identifier: 0BSD` ✓.

## Yang harus dilakukan finisher

Struktur repo (push SEMUA file di build dir ini):

```
u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f/
├── main.py      # entrypoint di root
├── LICENSE      # 0BSD, baris pertama SPDX
└── README.md    # 3 badge make.fun (lihat catatan di bawah)
```

1. Buat repo GitHub BARU di akun **sundalamoonron-ux** (JANGAN
   akun lain), dibuat SETELAH event dibuka (26 Nov 2026 05:27 UTC)
   — repo baru ini otomatis memenuhi syarat.
2. **README.md: ganti `REPO_NAME` di 2 badge rank/reward dengan
   nama repo sebenarnya.** Badge tidak boleh mengandung
   placeholder saat submit.
3. Set GitHub About repo: website ke halaman make.fun event ini,
   topik `makefun` (cek `makefun check` untuk detail).
4. `.makefun/owner.json` TIDAK disertakan: owner repo
   (= login GitHub yang terhubung, sundalamoonron-ux) sudah
   membuktikan kepemilikan; claim file hanya wajib kalau owner
   repo bukan login yang terhubung. Kalau `makefun check`
   memintanya, tambahkan `{"wallet": "<alamat wallet akun>"}`.
5. Bundle transcript sesi ini (pakai kit CLI + skrip
   bundle-submit-nayyy.py sebagai template; prompt-origin
   handed-off/scheduled sesuai sesi builder), lalu
   `node cli/makefun.mjs check --kit <kit> --repo <repo>
   --transcripts transcripts.tar.gz` — harus 0 gagal.
6. Submit repo TANPA `.git` di URL, sebelum deadline
   28 Nov 2026 13:25 WITA. Kuota 5 submit/hari/event.
   **FORCE_LAST: submit terakhir sebelum deadline adalah final.**
