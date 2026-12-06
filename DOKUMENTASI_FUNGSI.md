# Dokumentasi Fungsi dan Method

Dokumen ini menjelaskan fungsi pada paket kode Python final. Semua data bawaan hanyalah data simulasi.

## 1. main.py

| Fungsi/opsi | Kegunaan |
|---|---|
| main() | Membaca argumen terminal, lalu memilih mode CLI, pengujian otomatis, atau benchmark. |
| --self-test | Menjalankan seluruh pengujian regresi dan integrasi. |
| --benchmark | Menjalankan benchmark performa. |
| --benchmark-repeats | Menentukan jumlah pengulangan benchmark. |

## 2. models.py

| Kelas/method | Kegunaan |
|---|---|
| Paket | Menyimpan ID, deskripsi, berat, tujuan, dan status paket. |
| Paket.__post_init__() | Merapikan teks dan memvalidasi ID, deskripsi, tujuan, serta berat harus valid. |
| Pelanggan | Menyimpan ID, nama, dan kontak simulasi pelanggan. |
| Pelanggan.__post_init__() | Normalisasi ID, nama, dan kontak. |
| Kurir | Menyimpan ID kurir, nama, dan wilayah tugas. |
| Pengiriman | Menyimpan relasi paket-kurir, tanggal, dan status. |
| Lokasi | Menyimpan ID dan nama wilayah. |
| STATUS_PAKET | Daftar status yang diizinkan untuk perubahan status paket. |

## 3. structures.py

### Linked List

| Method | Kegunaan |
|---|---|
| NodeRiwayat(data) | Membungkus data dan pointer next untuk satu node. |
| LinkedList() | Membuat list kosong dengan head, tail, dan size. |
| insert(data) | Menambah node pada tail; O(1). |
| search(predicate) | Mencari data pertama yang memenuhi kondisi; O(n). |
| delete(predicate) | Menghapus node pertama yang memenuhi kondisi dan memperbaiki pointer; O(n). |
| traversal() | Mengambil seluruh data dari head ke tail; O(n). |
| __len__() | Mengembalikan jumlah node. |

### Stack

| Method | Kegunaan |
|---|---|
| Stack() | Membuat stack kosong. |
| push(data) | Menambah data di puncak; O(1). |
| pop() | Mengambil dan menghapus data teratas; O(1). |
| peek() | Melihat data teratas tanpa menghapusnya; O(1). |
| display() | Menghasilkan isi stack dari top ke bawah; O(n). |
| is_empty() | Mengecek apakah stack kosong. |

### Queue

| Method | Kegunaan |
|---|---|
| Queue() | Membuat antrean kosong dengan pointer front dan rear. |
| enqueue(data) | Menambah data di belakang antrean; O(1). |
| dequeue() | Mengambil dan menghapus data terdepan; O(1). |
| front() | Melihat data terdepan tanpa menghapus. |
| remove(target) | Menghapus target tertentu ketika paket dihapus; O(n). |
| display() | Menghasilkan isi antrean dari depan ke belakang; O(n). |
| is_empty() | Mengecek antrean kosong. |

### Binary Search Tree

| Method | Kegunaan |
|---|---|
| _BSTNode(key,value) | Node BST berisi key, value, anak kiri, dan anak kanan. |
| BinarySearchTree() | Membuat BST kosong. |
| insert(key,value) | Menyisipkan key; jika key sudah ada, value diperbarui. |
| search(key) | Mencari value berdasarkan key. |
| _min_node(node) | Mencari key terkecil pada subtree. |
| _delete(node,key) | Helper rekursif penghapusan node untuk kasus 0, 1, atau 2 anak. |
| delete(key) | Menghapus key dan memperbarui ukuran BST. |
| preorder() | Traversal root-kiri-kanan. |
| inorder() | Traversal kiri-root-kanan; menghasilkan key terurut. |
| postorder() | Traversal kiri-kanan-root. |

### Hash Table

| Method/properti | Kegunaan |
|---|---|
| HashTable(capacity,max_load_factor) | Membuat bucket dan menetapkan ambang load factor. |
| hash_function(key) | Menghitung indeks bucket menggunakan hash polinomial basis 31 modulo kapasitas. |
| load_factor | Mengembalikan rasio jumlah elemen dibagi kapasitas. |
| _insert_without_resize(key,value) | Memasukkan pasangan tanpa memicu resize; dipakai saat rehash. |
| insert(key,value) | Menambah atau memperbarui pasangan; resize jika ambang load factor terlampaui. |
| search(key) | Mencari value pada bucket hasil hash. |
| delete(key) | Menghapus pasangan key dan mengembalikan value. |
| resize(new_capacity) | Memperbesar bucket dan memindahkan ulang seluruh pasangan (rehash). |
| collision_groups() | Mengembalikan bucket yang berisi lebih dari satu pasangan. |
| display() | Menampilkan bucket yang terisi. |

### Graph

| Method | Kegunaan |
|---|---|
| Graph(directed,weighted) | Membuat graph dan menentukan apakah sisi berarah dan apakah bobot dipakai. |
| add_vertex(vertex) | Menambahkan simpul jika belum tersedia. |
| add_edge(source,target,weight) | Menambahkan sisi; pada graph tak berarah sisi balik juga ditambahkan. |
| get_neighbors(vertex) | Mengambil tetangga beserta bobot bila graph berbobot. |
| bfs(start) | Breadth-First Search menggunakan queue; O(V+E) pada simpul yang terjangkau. |
| dfs(start) | Depth-First Search iteratif menggunakan stack; O(V+E) pada simpul yang terjangkau. |
| edges() | Mengambil daftar sisi, tanpa duplikasi arah balik pada graph tak berarah. |
| display() | Mengembalikan representasi adjacency list untuk ditampilkan. |

## 4. app.py — SistemDistribusi

| Method | Kegunaan |
|---|---|
| __init__(seed=True) | Membuat semua ADT, indeks paket/pelanggan, antrean, dan graph lokasi. |
| _buat_graph_lokasi_simulasi() | Membuat sembilan wilayah dan sisi berbobot simulasi. Bobot bukan jarak jalan aktual. |
| muat_data_simulasi() | Membuat 100 paket dan 100 pelanggan simulasi. |
| tambah_paket(paket) | Menambahkan paket ke Array/List dan BST serta membuat riwayat dan stack undo. |
| akses_paket(index) | Mengakses paket lewat indeks Array/List. |
| perbarui_paket(id_paket,...) | Memperbarui atribut yang diizinkan setelah validasi; ID tidak diganti. |
| cari_paket(id_paket) | Mencari paket menggunakan BST. |
| hapus_paket(id_paket) | Menghapus paket dari katalog, BST, riwayat, undo, dan antrean. |
| ubah_status(id_paket,status_baru,keterangan) | Menyimpan status lama ke Stack, memperbarui Paket, dan mencatat riwayat ke Linked List. |
| undo_status(id_paket) | Memulihkan status sebelumnya dengan pop Stack dan mencatat tindakan undo. |
| tampilkan_riwayat(id_paket) | Mengambil seluruh riwayat status melalui traversal Linked List. |
| cari_pelanggan(id_pelanggan) | Mencari pelanggan menggunakan Hash Table. |
| hapus_pelanggan(id_pelanggan) | Menghapus pelanggan dari Hash Table dan list pelanggan. |
| antrekan_paket(id_paket) | Memasukkan ID paket yang valid ke Queue dan mencegah duplikasi antrean. |
| proses_antrean_berikutnya() | Dequeue paket berikutnya dan mengubah statusnya menjadi Diproses. |
| telusuri_lokasi_bfs(simpul_awal) | Menjalankan BFS pada jaringan lokasi. |
| telusuri_lokasi_dfs(simpul_awal) | Menjalankan DFS pada jaringan lokasi. |
| ringkasan() | Menghasilkan statistik paket, pelanggan, antrean, graph, kapasitas, dan load factor hash. |
| _cetak_paket(paket) | Helper untuk mencetak detail paket. |
| jalankan_cli() | Menampilkan menu, menerima input, memanggil fungsi layanan, dan menampilkan hasil. |

## 5. Pengujian

| Fungsi | Kegunaan |
|---|---|
| test_progress2.run_tests() | Menguji Array/List, Linked List, Stack, Queue, BST, Hash Table, validasi model, dan integrasi Progres 2. |
| test_progress3.run_tests() | Menjalankan regresi Progres 2 lalu menguji Graph, variasi arah/bobot, BFS, DFS, dan integrasi Progres 3. |

## 6. Benchmark

| Fungsi | Kegunaan |
|---|---|
| build_keys(n,seed) | Membuat sekumpulan key dan mengacak urutannya secara reproducible. |
| timed(callable_fn) | Mengukur waktu eksekusi menggunakan time.perf_counter(). |
| build_structures(keys) | Menyiapkan struktur BST dan Hash Table untuk pengujian. |
| run_one_size(n,repeats) | Mengukur batch insert/search/delete untuk ukuran data tertentu. |
| write_csv(rows,path) | Menulis hasil benchmark ke CSV. |
| create_charts(rows,output_dir) | Membuat grafik untuk insert, search, dan delete. |
| main(argv) | Memproses parameter benchmark dan menjalankan seluruh pengukuran. |

## Cara menjalankan

1. Pasang Python 3.10 atau lebih baru.
2. Jalankan aplikasi dengan: python main.py
3. Jalankan seluruh test dengan: python main.py --self-test
4. Jalankan benchmark dengan: python benchmark.py --sizes 100 1000 10000 --repeats 3 --output-dir results

Catatan: kompleksitas dan angka benchmark harus dibaca bersama kondisi inputnya. BST aplikasi pada ID berurutan dapat menjadi skewed; benchmark BST memakai key acak dengan seed tetap. Waktu benchmark dapat berbeda antarperangkat.
