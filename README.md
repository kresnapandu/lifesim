# LifeSim Indonesia

Simulasi hidup delapan orang dengan kecerdasan sama dari keluarga yang sama, tapi berbeda jurusan, dari umur 18 (2027) sampai 40 (2049). Ekonomi dan pasar kerja memakai data nyata Indonesia (lihat `research/`). Keputusan dibuat setahun sekali oleh subagent Claude, sedangkan **kekayaan dihitung harian** oleh engine Python.

- `RULES.md`: aturan main lengkap. Setiap angka diberi label [DATA] atau [ASUMSI].
- `AGENT_BRIEF.md`: brief yang dikirim ke setiap subagent.
- `engine/`: simulator (Python 3, tanpa dependensi).
  - `params.py`, `careers.py`: semua angka.
  - `economy.py`: rezim dan jalur harga harian.
  - `finance.py`: pajak, utang, dan likuiditas.
  - `market.py`: pasar kerja bersama.
  - `sim.py`: giliran tahunan dan loop harian.
  - `report.py`: laporan untuk agent.
  - `bot.py`: agent heuristik untuk pengujian.
  - `summary.py`: ringkasan dan grafik.
  - `persona.py`: tombol kepribadian bot (porsi saham, biaya hidup, menikah, dst.).
  - `mc2.py`, `mc2_report.py`: Monte Carlo dunia × kepribadian acak.
  - `mc_player.py`, `mc_player_report.py`: klon kepribadian tiap agent, diuji di banyak dunia.
  - `mc_jitter.py`: klon agent dengan keputusan digeser sedikit (variasi) × banyak dunia.
  - `mc_bulanan.py`: mengulang mc_jitter persis, sambil mencatat kekayaan akhir tiap bulan, lalu merata-ratakannya per jurusan (CSV).
  - `whatif.py`: bagaimana-kalau per keputusan agent (batal/tunda), undian direkam per jenis kejadian supaya hoki tidak bergeser.
- `tools/`: `replay.py` (putar ulang run dengan keputusan tercatat), `turn.sh`, `make_memory.py`, `fix_partners.py`.

## Perintah

```powershell
python -m engine new runs/run1 --seed 42      # dunia baru + laporan 2027 di runs/run1/reports/2027/
python -m engine step runs/run1               # 1 tahun: baca runs/run1/decisions/<tahun>/*.json, simulasi harian
python -m engine step runs/run1 --bot-missing # sama, tapi orang yang tidak punya keputusan diisi bot
python -m engine summary runs/run1            # summary.md + kekayaan_harian.html
python -m engine bot runs/bot1 --seed 42      # 22 tahun penuh dengan bot (cek engine, tanpa LLM)
python -m engine montecarlo --seeds 60        # sebaran kekayaan umur 40 per jurusan, kebijakan bot
python -m engine compare runs/run1 --seeds 60  # pembanding bot (seed sama + 60 seed) di kekayaan_harian.html
python -m engine mc2 --worlds 60 --personas 30  # Monte Carlo dua lapis: dunia × kepribadian acak → runs/mc2/laporan.md
python -m engine mc2 --report-only --compare-run runs/run1,runs/run2  # tulis ulang laporan; bagian 4+ = agent tiap run
python -m engine.mc_player --worlds 200         # klon agent run1/run2 di 200 dunia → runs/mc_player/laporan.md
python -m engine.mc_jitter --variants 50 --worlds 200  # 50 variasi keputusan per klon × 200 dunia (±2,5 jam, bisa dilanjutkan)
python -m engine.mc_bulanan                           # kekayaan per bulan per jurusan, rata-rata 30.000 hidup (±3 jam) → runs/mc_bulanan/
python -m engine.whatif                          # bagaimana-kalau: nilai tiap keputusan besar agent → runs/whatif/laporan.md
python tools/replay.py runs/run1 runs/replay_run1  # putar ulang run1 dengan aturan/parameter sekarang, keputusan sama
python tools/compare_runs.py                    # laporan perbandingan semua run agent → runs/banding_run.md
bash tools/turn.sh runs/run1                    # jalankan satu tahun kalau 8 keputusan sudah lengkap
```

## Protokol run dengan subagent (satu subagent = satu orang)

1. `python -m engine new runs/<run>`
2. **Tahun 2027:** pengatur membuat 8 subagent. Masing-masing diberi brief dari `AGENT_BRIEF.md` (dengan nama, id, dan jurusannya) dan diminta membaca `reports/2027/<id>.md`, lalu menulis `decisions/2027/<id>.json`.
3. Setelah 8 file keputusan lengkap, jalankan `python -m engine step runs/<run>`.
4. **Tahun berikutnya:** pengatur melanjutkan subagent yang sama lewat SendMessage ("laporan <tahun> sudah ada di …"). Subagent membawa ingatan percakapannya sendiri.
5. Ulangi sampai 22 tahun. Setiap ±8 tahun, kalau konteks subagent terlalu panjang, subagent baru dibuat dan diberi brief + jurnal pribadinya (`state.json → people.<id>.journal`) sebagai "ingatan".
6. `summary.md` dan `kekayaan_harian.html` dibuat otomatis setelah tahun terakhir.

Perkiraan biaya: 8 × 22 = 176 giliran subagent per run. Satu run menghasilkan satu *cerita*. Untuk memisahkan efek jurusan dan keputusan dari hoki, pakai `mc2`, `engine.mc_player`, dan `engine.mc_jitter`. Folder `runs/mc_*/` di-ignore git kecuali `laporan.md`, `config.json`, dan file setelan (di-add dengan `git add -f`).
