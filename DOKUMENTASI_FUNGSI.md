# Dokumentasi Fungsi dan Method

Dokumen ini memetakan fungsi yang dipakai pada aplikasi agar setiap anggota dapat menjelaskan tanggung jawab, masukan, keluaran, dan struktur data yang disentuh.

## `main.py`

| Fungsi/opsi | Penjelasan |
|---|---|
| `main()` | Membaca argumen program. `--self-test` menjalankan seluruh assert; `--benchmark` menjalankan pengukuran; tanpa argumen membuka CLI. |
| `--benchmark-repeats` | Mengatur banyak pengulangan benchmark dari entry point. |

## `models.py`

| Kelas / method | Penjelasan |
|---|---|
| `Paket` | Data paket: ID, deskripsi, berat, tujuan, status. |
| `Paket.__post_init__()` | Normalisasi teks dan validasi ID/deskripsi/tujuan tidak kosong serta berat positif. |
| `Pelanggan` | Data pelanggan dengan ID, nama, kontak simulasi. |
| `Pelanggan.__post_init__()` | Normalisasi ID, nama, dan kontak menjadi format bersih. |
| `Kurir` | Model data kurir dan wilayah tugas. |
| `Pengiriman` | Model relasi pengiriman, paket, kurir, tanggal, dan status. |
| `Lokasi` | Model identitas dan nama wilayah. |
| `STATUS_PAKET` | Tuple status yang boleh dipakai saat memperbarui status. |

## `structures.py`

### Linked List

| Method | Parameter -> hasil | Fungsi |
|---|---|---|
| `NodeRiwayat(data)` | data -> node | Membungkus data dan pointer `next`. |
| `LinkedList()` | - -> list kosong | Menyimpan `head`, `tail`, dan `size`. |
| `insert(data)` | data -> node | Menambah data di tail; O(1). |
| `search(predicate)` | fungsi kondisi -> data/None | Menelusuri node sampai kondisi terpenuhi; O(n). |
| `delete(predicate)` | fungsi kondisi -> data/None | Menghapus node pertama yang cocok dan memperbaiki pointer; O(n). |
| `traversal()` | - -> list Python | Mengambil semua data dari head ke tail; O(n). |
| `__len__()` | - -> integer | Mengembalikan jumlah node. |

### Stack

| Method | Parameter -> hasil | Fungsi |
|---|---|---|
| `Stack()` | - -> stack kosong | Menyiapkan pointer `top_node` dan ukuran. |
| `push(data)` | data -> None | Menaruh data pada puncak; O(1). |
| `pop()` | - -> data/None | Mengambil dan menghapus puncak; O(1). |
| `peek()` | - -> data/None | Melihat puncak tanpa menghapus; O(1). |
| `display()` | - -> list Python | Menampilkan dari top ke bawah; O(n). |
| `is_empty()` | - -> boolean | Memeriksa kondisi kosong; O(1). |

### Queue

| Method | Parameter -> hasil | Fungsi |
|---|---|---|
| `Queue()` | - -> antrean kosong | Menyiapkan pointer front/rear. |
| `enqueue(data)` | data -> None | Menambah data pada rear; O(1). |
| `dequeue()` | - -> data/None | Menghapus data paling depan; O(1). |
| `front()` | - -> data/None | Melihat data terdepan tanpa menghapus; O(1). |
| `remove(target)` | target -> boolean | Menghapus target tertentu untuk menyinkronkan antrean ketika paket dihapus; O(n). |
| `display()` | - -> list Python | Menghasilkan isi antrean dari depan ke belakang; O(n). |
| `is_empty()` | - -> boolean | Memeriksa antrean kosong; O(1). |

### Binary Search Tree

| Method | Parameter -> hasil | Fungsi |
|---|---|---|
| `_BSTNode(key, value)` | key/value -> node | Node internal dengan anak kiri dan kanan. |
| `BinarySearchTree()` | - -> BST kosong | Menyiapkan root dan size. |
| `insert(key, value)` | key/value -> boolean | Menempatkan key menurut urutan leksikografis; key duplikat memperbarui value. |
| `search(key)` | key -> value/None | Menelusuri kiri/kanan berdasarkan perbandingan key. |
| `_min_node(node)` | node -> node | Mencari node terkecil dalam subtree kanan saat delete dua anak. |
| `_delete(node, key)` | node/key -> node baru, boolean | Helper rekursif untuk kasus tanpa anak, satu anak, atau dua anak. |
| `delete(key)` | key -> boolean | Menghapus key dan menyesuaikan ukuran pohon. |
| `preorder()` | - -> daftar key | Root, kiri, kanan. |
| `inorder()` | - -> daftar key terurut | Kiri, root, kanan. |
| `postorder()` | - -> daftar key | Kiri, kanan, root. |

### Hash Table

| Method / properti | Parameter -> hasil | Fungsi |
|---|---|---|
| `HashTable(capacity, max_load_factor)` | parameter konfigurasi -> tabel | Membuat bucket dan batas load factor. |
| `hash_function(key)` | key -> indeks | Menghitung indeks polinomial basis 31 modulo kapasitas. |
| `load_factor` | - -> float | Rasio `size/capacity`. |
| `_insert_without_resize(key,value)` | pasangan -> boolean | Menyimpan pasangan pada bucket; dipakai juga saat rehash. |
| `insert(key,value)` | pasangan -> boolean | Insert/update lalu resize bila ambang terlampaui. |
| `search(key)` | key -> value/None | Memeriksa pasangan dalam bucket. |
| `delete(key)` | key -> value/None | Menghapus pasangan yang ditemukan. |
| `resize(new_capacity)` | kapasitas baru -> None | Membuat ulang bucket dan memindahkan seluruh pasangan (rehash). |
| `collision_groups()` | - -> daftar bucket | Menampilkan bucket berisi lebih dari satu pasangan. |
| `display()` | - -> dictionary | Mengembalikan bucket yang terisi untuk inspeksi. |

### Graph

| Method | Parameter -> hasil | Fungsi |
|---|---|---|
| `Graph(directed, weighted)` | dua boolean -> graph | Menentukan apakah sisi berarah dan apakah bobot disimpan. |
| `add_vertex(vertex)` | nama simpul -> boolean | Menambahkan simpul baru jika belum ada. |
| `add_edge(source,target,weight)` | simpul asal/tujuan/bobot -> None | Menambah sisi; graph tak berarah otomatis membuat sisi balik. |
| `get_neighbors(vertex)` | simpul -> list pasangan | Mengembalikan tetangga dan bobot. |
| `bfs(start)` | simpul awal -> urutan simpul | Breadth-First Search dengan antrean; O(V+E). |
| `dfs(start)` | simpul awal -> urutan simpul | Depth-First Search iteratif dengan stack; O(V+E). |
| `edges()` | - -> daftar sisi | Mengembalikan sisi, tanpa duplikasi pada graph tak berarah. |
| `display()` | - -> adjacency list salinan | Menampilkan struktur adjacency list. |

## `app.py` - Kelas `SistemDistribusi`

| Method | Fungsi dan keterkaitan struktur data |
|---|---|
| `__init__(seed=True)` | Membuat list katalog, BST paket, Hash Table pelanggan, dictionary riwayat/undo, Queue, set anti-duplikasi, dan Graph. `seed=True` memuat data simulasi. |
| `_buat_graph_lokasi_simulasi()` | Membuat 9 simpul dan 11 sisi berbobot simulasi; graph utama tidak berarah. |
| `muat_data_simulasi()` | Membuat 100 Paket dan 100 Pelanggan palsu; memasukkannya ke struktur indeks yang sesuai. |
| `tambah_paket(paket)` | Menambahkan Paket ke Array/List dan BST; menyiapkan Linked List riwayat dan Stack undo. |
| `akses_paket(index)` | Mengakses paket pada indeks list. Indeks yang salah memunculkan `IndexError`. |
| `perbarui_paket(id_paket, ...)` | Memperbarui deskripsi, berat, atau tujuan setelah validasi. ID tidak berubah agar indeks BST tetap konsisten. |
| `cari_paket(id_paket)` | Mencari paket lewat BST. |
| `hapus_paket(id_paket)` | Menghapus paket dari list/BST/riwayat/undo dan antrean. |
| `ubah_status(id_paket,status_baru,keterangan)` | Menyimpan status lama ke Stack, memperbarui model Paket, lalu menambah catatan ke Linked List. |
| `undo_status(id_paket)` | Pop perubahan terakhir dan pulihkan status sebelumnya; catatan undo ditambahkan ke riwayat. |
| `tampilkan_riwayat(id_paket)` | Mengambil riwayat Linked List sebagai list untuk ditampilkan. |
| `cari_pelanggan(id_pelanggan)` | Mencari pelanggan melalui Hash Table. |
| `hapus_pelanggan(id_pelanggan)` | Menghapus pelanggan dari Hash Table dan list katalog pelanggan. |
| `antrekan_paket(id_paket)` | Enqueue ID jika paket ada dan belum mengantre. |
| `proses_antrean_berikutnya()` | Dequeue ID, hapus penanda antre, lalu ubah status menjadi Diproses. |
| `telusuri_lokasi_bfs(simpul_awal)` | Memanggil BFS pada Graph lokasi. |
| `telusuri_lokasi_dfs(simpul_awal)` | Memanggil DFS pada Graph lokasi. |
| `ringkasan()` | Menghitung jumlah paket/pelanggan/antrean/lokasi/sisi dan statistik Hash Table. |
| `_cetak_paket(paket)` | Helper presentasi data paket di terminal. |
| `jalankan_cli()` | Loop menu interaktif, membaca input, memanggil method layanan, dan menampilkan pesan. |

## Pengujian dan benchmark

- `test_progress2.run_tests()` menguji operasi Linked List, Stack, Queue, BST, Hash Table, validasi Paket, dan integrasi 100 record.
- `test_progress3.run_tests()` memanggil uji Progres 2 lalu menguji BFS/DFS, graph berarah/tidak berarah, bobot, simpul tak ditemukan, serta integrasi Graph dan Array/List.
- `benchmark.build_keys(n, seed)` membuat key dan mengacaknya secara tetap.
- `benchmark.timed(callable_fn)` mengukur waktu fungsi dengan `time.perf_counter()`.
- `benchmark.build_structures(keys)` membangun BST dan Hash Table untuk kondisi awal search/delete.
- `benchmark.run_one_size(n,repeats)` mengukur tiga operasi pada tiga struktur.
- `benchmark.write_csv(rows,path)` menyimpan hasil pengukuran ke CSV.
- `benchmark.create_charts(rows,output_dir)` membuat grafik insert/search/delete.
- `benchmark.main(argv)` memproses argumen command line dan menjalankan benchmark.

Lihat docstring pada source code untuk keterangan tambahan. Hasil waktu bergantung pada perangkat, versi Python, beban sistem, dan sampel input.
