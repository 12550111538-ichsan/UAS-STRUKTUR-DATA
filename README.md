# Sistem Manajemen Distribusi dan Pengiriman Barang — Kelompok 3

Proyek UAS Struktur Data (PIF251315), Python OOP dan CLI.

## Identitas
- Kelompok 3
- Ketua: MHD ICHSANUL AMIRULAH — 12550111538
- Anggota: FAUZAN DJOHAN AKBAR — 12550111405

## Menjalankan
Persyaratan Python 3.10+. Buka terminal di folder yang berisi main.py:
```bash
python main.py
python main.py --self-test
python main.py --benchmark
```
Di Windows dapat menjalankan JALANKAN_PROGRAM.bat.

## Struktur data
- Dynamic Array: katalog paket; append, insert, akses, update, delete, resize.
- Linked List: riwayat perubahan status paket.
- Stack: undo status dengan LIFO; undo dispatch membatalkan shipment yang dibuat.
- Queue: antrean FIFO.
- BST: indeks paket; insert, search, delete, preorder, inorder, postorder, tinggi, keseimbangan, visualisasi ASCII.
- Hash Table: indeks pelanggan dan kurir; separate chaining, collision handling, load factor, resizing.
- Graph: adjacency list, sisi berarah/tidak berarah, berbobot/tidak berbobot, BFS dan DFS.

## Fitur
Dashboard; daftar/tambah/cari/hapus paket; validasi data; perubahan status dan riwayat; undo; antrean dan dispatch; pencarian pelanggan; eksplorasi Graph; traversal/visualisasi BST; daftar kurir dan shipment.

Perubahan status menyinkronkan shipment terkait. Penghapusan paket membersihkan seluruh shipment, riwayat, antrean, dan undo terkait. Dispatch memilih kurir dengan area layanan yang cocok jika tersedia, lalu fallback ke kurir pertama.

## Dataset
Folder data berisi 100 paket, 100 pelanggan, 10 kurir, 100 shipment awal, dan 9 wilayah. Semua data simulasi. Bobot Graph adalah jarak simulasi, bukan jarak jalan aktual.

## Benchmark
Mengukur insert, search, delete pada Array/List, Linked List, BST, dan Hash Table untuk n=100, 1.000, 10.000. Search memakai 300 target acak dengan seed tetap; delete memakai target unik acak. Setup struktur dikecualikan dari waktu operasi. Hasil CSV, metadata, dan grafik disimpan di results/. Hasil bergantung pada perangkat.

## Batasan
BST tidak self-balancing sehingga dapat skewed untuk urutan input tertentu. Pemilihan kurir berbasis area sederhana, belum optimasi rute/beban kerja. Graph belum terhubung ke layanan peta.
