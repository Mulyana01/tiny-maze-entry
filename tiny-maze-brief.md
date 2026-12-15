# BRIEF — Tiny Maze Shortest Path (make.fun bounty)

Ditulis oleh Milo (sesi autopilot harian, run 15 Des 2026 07:18 WIB) berdasarkan ATURAN AUTOPILOT user 30 Nov 2026: langsung ikut bounty coding/game gratis tanpa konfirmasi, kecuali syarat khusus; bounty berbayar dilewati otomatis. File ini commit PERTAMA repo (lineage). CATATAN: bounty ini dinilai dari ukuran terkompresi SELURUH repo, jadi file brief ini DIHAPUS dari tree pada commit final (riwayat commit pertama tetap ada) dan README badge TIDAK dipasang (memasangnya menghancurkan skor; pola sama seperti Tiny LIS yang lolos semua checks).

## Bounty
- "Tiny Maze Shortest Path: Fewest Python Bytes Wins" — pot $2,00, 3 terkecil ($1,00 / $0,60 / $0,40). Sponsor `bryanphan`.
- Slug: `u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d` — https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d
- Terbit 13 Des 2026 02:04 UTC. Deadline **17 Des 2026 01:00 UTC (08:00 WIB)**. Fee: TIDAK ADA (quota entry_fee null, can_submit=true, cap 5/hari, entries_made=0). 27.943 submission saat brief ditulis.
- `main.py` Python stdlib, file I/O /input/<id>.in → /output/<id>.out.
- Input: integer T; tiap maze: R C lalu R baris C karakter ('.' open, '#' wall, 'S' start, 'E' exit). Output T baris: langkah terpendek 4-arah S→E, atau -1 bila tak terjangkau.
- Skor: lulus semua hidden test persis; terkecil menang, ukuran = compressed size semua file repo + nama file.

## Solver — "Tiny Maze"
- BFS dari S di atas grid yang diratakan jadi satu string (indeks = r*C+c), tetangga ±1 dan ±C dengan cek batas kolom; jarak disimpan di dict/list; berhenti saat E tercapai.
- Golf agresif tapi tetap benar: baca file sekaligus, parse token dengan split, iterasi case dengan indeks berjalan. Setiap byte dihitung: LICENSE sependek yang lolos check lisensi OSI (SPDX MIT), .makefun/owner.json wajib untuk claim.
- Validasi: contoh publik (5 / -1) persis; fuzz vs BFS referensi ≥500 maze acak (termasuk tak terjangkau, S bersebelahan E, grid 1 baris/kolom); grade-local kit.

## Pipeline
- Repo BARU Mulyana01/tiny-maze-entry; commit 1 = brief ini; commit final menghapus brief.
- About: homepage URL bounty + topic makefun sebelum submit.
- Bundle agent teratas `--mcp none --provider meta --effort default --muse-usage <JSONL> --redact …`; submit kit CLI `--keypair … --bundle …`.
- Setelah submit: Dashboard + log harian + lapor CEO. Tanpa biaya apa pun; kalau API menyatakan ada fee, BERHENTI dan lapor.
