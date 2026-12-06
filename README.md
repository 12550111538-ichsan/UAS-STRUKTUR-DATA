# Sistem Manajemen Distribusi dan Pengiriman Barang
**Project UAS Struktur Data (PIF251315) — Kelompok 3**

Ketua: MHD Ichsanul Amirulah (12550111538)  
Anggota: Fauzan Djohan Akbar (12550111405)  
Bahasa: Python 3.10+ dengan OOP, antarmuka CLI.

## Status pengerjaan
- **Progres 1:** analisis kebutuhan, rancangan ADT/kelas, pemetaan struktur data, dan prototype awal.
- **Progres 2:** implementasi dan integrasi Array/List, Linked List, Stack, Queue, BST, dan Hash Table.
- **Progres 3:** selesai — Graph adjacency list, BFS/DFS, integrasi CLI, pengujian otomatis, benchmark 100/1.000/10.000 data, grafik, dan dokumentasi fungsi.

## Struktur file
- `main.py` — entry point CLI dan opsi self-test.
- `app.py` — integrasi fitur aplikasi distribusi.
- `models.py` — model entitas Paket, Pelanggan, Kurir, Pengiriman, Lokasi.
- `structures.py` — implementasi manual Linked List, Stack, Queue, BST, Hash Table.
- `test_progress2.py` — pengujian otomatis struktur data dan integrasi.
- `JALANKAN_PROGRAM.bat` — shortcut menjalankan program pada Windows.

## Menjalankan aplikasi
Pastikan Python 3.10 atau lebih baru terpasang. Buka terminal pada folder repository, lalu jalankan:

```bash
python main.py
```

Menjalankan pengujian Progres 2:

```bash
python main.py --self-test
```

## Pemetaan struktur data
| Struktur data | Pemanfaatan |
|---|---|
| Array/List | Katalog utama paket dan daftar pelanggan |
| Linked List | Riwayat perubahan status tiap paket |
| Stack | Undo perubahan status terakhir (LIFO) |
| Queue | Antrean paket yang diproses (FIFO) |
| BST | Pencarian, penambahan, penghapusan, dan traversal paket berdasarkan ID |
| Hash Table | Pencarian pelanggan berdasarkan ID, collision chaining, load factor, resizing |
| Graph | Jaringan lokasi menggunakan adjacency list; BFS dan DFS tersedia pada paket kode final |

Hash Table menggunakan separate chaining. Kapasitas awal 8 dan resizing otomatis ketika load factor melewati 0,75. Data yang dimuat otomatis merupakan 100 record simulasi paket dan 100 record simulasi pelanggan; tidak menggunakan data pribadi nyata.

## Catatan akademik
BST biasa memiliki kompleksitas rata-rata O(log n) pada data yang relatif seimbang, tetapi worst-case O(n) ketika pohon skewed. Operasi Hash Table rata-rata O(1) dengan distribusi hash yang baik, dan worst-case O(n) akibat collision. Linked List search/delete berbasis pencarian node adalah O(n), sedangkan insert di tail O(1). Queue dan Stack push/pop/enqueue/dequeue O(1).

Self-test terpadu dan benchmark 100/1.000/10.000 record telah dijalankan. Hasil dan batasan pengukuran dicantumkan pada laporan akhir dan file benchmark_results.csv di dalam paket kode.


## Paket kode final Progres 1-3

Unduh **KODE_PYTHON_UAS_STRUKTUR_DATA_KELOMPOK_3.zip** dari daftar file repository, lalu ekstrak ke satu folder. Arsip berisi source Python final:
- main.py, app.py, models.py, structures.py
- test_progress2.py dan test_progress3.py
- benchmark.py

Dokumentasi rinci seluruh fungsi dan method tersedia di [DOKUMENTASI_FUNGSI.md](DOKUMENTASI_FUNGSI.md). Paket kode menyediakan menu Graph, BFS, dan DFS, pengujian terpadu, serta benchmark.

Perintah benchmark:
```bash
python benchmark.py --sizes 100 1000 10000 --repeats 3 --output-dir results
```

Catatan: angka bobot pada Graph merupakan data simulasi, bukan jarak jalan aktual. BST aplikasi dapat menjadi skewed ketika menerima ID berurutan; kondisi tersebut dijelaskan dalam laporan akhir.
