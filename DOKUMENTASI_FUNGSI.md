# Dokumentasi Fungsi dan Method

## main.py
- main(): membaca argumen dan menjalankan CLI, self-test, atau benchmark.
- --self-test: menjalankan tes struktur data dan integrasi.
- --benchmark: mengukur insert, search, delete pada beberapa ukuran data.

## models.py
- Package: data ID, deskripsi, berat, tujuan, status, pelanggan.
- Customer: data pelanggan.
- Courier: data kurir dan area layanan.
- Shipment: catatan pengiriman paket oleh kurir.
- Location: ID dan nama wilayah.
- HistoryEvent: waktu, status, catatan riwayat.

## app.py — DistributionApp
- __init__(data_dir): inisialisasi ADT dan memuat CSV.
- _read_csv(path): membaca dataset.
- _load_data(): memuat pelanggan, kurir, paket, riwayat, antrean, BST, shipment.
- _build_graph(): memuat simpul lokasi dan sisi berbobot.
- get_package(id): mencari paket melalui BST.
- add_package(package): validasi field wajib, berat, pelanggan, tujuan, status; menyimpan ke Array/BST.
- delete_package(id): menghapus paket dan seluruh shipment/riwayat/antrean/undo terkait.
- _remove_undo_for_package(id): menyaring stack undo sambil mempertahankan urutan LIFO.
- update_status(id,status,note,shipment_id): mengubah status, menyimpan undo, riwayat, sinkronisasi shipment dan antrean.
- undo_last_status(): memulihkan status; undo dispatch juga menghapus shipment yang dibuat.
- enqueue_package(id): menambahkan paket valid ke Queue tanpa duplikasi.
- dispatch_next(): proses FIFO, pilih kurir sesuai area jika tersedia, ubah status, buat shipment.
- search_customer(id): mencari pelanggan di Hash Table.
- package_history(id): mengambil riwayat Linked List.
- package_list(limit): mengambil katalog paket.
- shipment_list(): mengambil catatan shipment aktif.
- courier_list_data(): mengambil daftar kurir.
- dashboard(): menghitung jumlah data dan status.
- _now(), _today(): menghasilkan waktu/tanggal.
- run_self_test(): menguji struktur data dan integrasi.
- format_package(package): memformat detail paket.
- run_cli(): menjalankan menu interaktif.

## structures.py
### DynamicArray
- __init__(capacity), __len__, __iter__, __getitem__, __setitem__: inisialisasi, ukuran, iterasi, akses dan update.
- _resize(capacity): mengubah kapasitas.
- append(value), insert(index,value), delete(index): tambah dan hapus.
- find_index(predicate), remove_first(predicate), update_first(predicate,value): cari/hapus/ubah berdasarkan kondisi.
- to_list(): menyalin elemen aktif.

### LinkedList
- LinkedListNode(value): node berisi nilai dan pointer next.
- append, prepend, insert: penyisipan node.
- search(predicate), delete(predicate), traverse(): pencarian, penghapusan, traversal.

### Stack
- StackNode(value,next_node): node stack.
- push, pop, peek: operasi LIFO.
- is_empty, display, __len__: pemeriksaan dan tampilan.

### Queue
- enqueue, dequeue, front: operasi FIFO.
- contains, remove: cek/hapus elemen.
- display, is_empty, __len__: tampilan/status.
- _resize: memperbesar buffer antrean.

### BinarySearchTree
- BSTNode(key,value): node pohon.
- insert, search, delete: operasi BST.
- _min_node, _delete: helper penghapusan.
- inorder, preorder, postorder: traversal.
- height_and_balance: tinggi dan keseimbangan lokal.
- ascii_tree: visualisasi teks.

### HashTable
- HashNode(key,value,next_node): node separate chaining.
- hash_index: menghitung bucket.
- put, get, search, delete: operasi hash.
- _insert_no_resize, _resize: helper insert dan rehash.
- load_factor: rasio ukuran terhadap kapasitas.
- get_node, bucket_keys: akses node dan isi bucket.

### Graph
- add_vertex: menambahkan simpul.
- add_edge(source,destination,weight,directed): menambahkan sisi.
- vertices: daftar simpul.
- bfs(start): Breadth-First Search menggunakan Queue.
- dfs(start): Depth-First Search menggunakan Stack.
- display: adjacency list.

## benchmark.py
- build_structure(name,n,seed): membuat struktur berisi n elemen.
- measure_one(name,operation,n,repeats): mengukur rata-rata waktu operasi.
- run_benchmarks(project_dir): menguji ukuran dan operasi, menyimpan CSV/metadata/grafik.

## generate_dataset.py
- main(): membuat CSV data simulasi.
