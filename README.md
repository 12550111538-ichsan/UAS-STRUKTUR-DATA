# Sistem Manajemen Distribusi dan Pengiriman Barang
**Project UAS Struktur Data (PIF251315) — Kelompok 3**

Ketua: MHD Ichsanul Amirulah (12550111538)  
Anggota: Fauzan Djohan Akbar (12550111405)  
Bahasa: Python 3.10+ dengan OOP, antarmuka CLI.

## Status pengerjaan
- **Progres 1:** analisis kebutuhan, rancangan ADT/kelas, pemetaan struktur data, dan prototype awal.
- **Progres 2:** implementasi dan integrasi Array/List, Linked List, Stack, Queue, BST, dan Hash Table.
- **Progres 3:** Graph, BFS/DFS, benchmark menyeluruh, grafik, dan penyempurnaan dokumentasi akhir.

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
| Graph | Direncanakan untuk Progres 3: jaringan lokasi, BFS, DFS |

Hash Table menggunakan separate chaining. Kapasitas awal 8 dan resizing otomatis ketika load factor melewati 0,75. Data yang dimuat otomatis merupakan 100 record simulasi paket dan 100 record simulasi pelanggan; tidak menggunakan data pribadi nyata.

## Catatan akademik
BST biasa memiliki kompleksitas rata-rata O(log n) pada data yang relatif seimbang, tetapi worst-case O(n) ketika pohon skewed. Operasi Hash Table rata-rata O(1) dengan distribusi hash yang baik, dan worst-case O(n) akibat collision. Linked List search/delete berbasis pencarian node adalah O(n), sedangkan insert di tail O(1). Queue dan Stack push/pop/enqueue/dequeue O(1).

Hasil self-test menunjukkan perilaku fungsional, bukan pengukuran benchmark. Pengukuran kinerja 100/1.000/10.000 record dan grafik akan dilengkapi pada Progres 3.
