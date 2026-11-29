"""Integrasi ADT Progres 2 untuk Sistem Manajemen Distribusi."""

from datetime import datetime
from models import Paket, Pelanggan, STATUS_PAKET
from structures import LinkedList, Stack, Queue, BinarySearchTree, HashTable


class SistemDistribusi:
    def __init__(self, seed=True):
        self.daftar_paket = []          # Array/List sebagai katalog utama
        self.paket_bst = BinarySearchTree()
        self.pelanggan_hash = HashTable(capacity=8)
        self.riwayat = {}               # ID paket -> LinkedList
        self.undo_stack = {}            # ID paket -> Stack
        self.antrean = Queue()
        self._paket_dalam_antrean = set()
        self.daftar_pelanggan = []
        if seed:
            self.muat_data_simulasi()

    def muat_data_simulasi(self):
        """Membuat 100 paket dan 100 pelanggan dengan data non-pribadi."""
        for nomor in range(1, 101):
            id_paket = f"PKT{nomor:06d}"
            paket = Paket(
                id_paket=id_paket,
                deskripsi=f"Barang simulasi {nomor:03d}",
                berat=round(0.5 + (nomor % 20) * 0.25, 2),
                tujuan=f"Wilayah {(nomor % 9) + 1}",
                status="Menunggu",
            )
            self.tambah_paket(paket)
            pelanggan = Pelanggan(
                id_pelanggan=f"PLG{nomor:04d}",
                nama=f"Pelanggan Simulasi {nomor:03d}",
                kontak=f"SIMULASI-{nomor:04d}",
            )
            self.daftar_pelanggan.append(pelanggan)
            self.pelanggan_hash.insert(pelanggan.id_pelanggan, pelanggan)

    def tambah_paket(self, paket):
        if self.paket_bst.search(paket.id_paket) is not None:
            return False
        self.daftar_paket.append(paket)
        self.paket_bst.insert(paket.id_paket, paket)
        self.riwayat[paket.id_paket] = LinkedList()
        self.undo_stack[paket.id_paket] = Stack()
        self.riwayat[paket.id_paket].insert({
            "waktu": datetime.now().isoformat(timespec="seconds"),
            "status": paket.status,
            "keterangan": "Paket didaftarkan",
        })
        return True

    def cari_paket(self, id_paket):
        return self.paket_bst.search(str(id_paket).strip().upper())

    def hapus_paket(self, id_paket):
        key = str(id_paket).strip().upper()
        paket = self.paket_bst.search(key)
        if paket is None:
            return False
        self.paket_bst.delete(key)
        self.daftar_paket = [item for item in self.daftar_paket if item.id_paket != key]
        self.riwayat.pop(key, None)
        self.undo_stack.pop(key, None)
        self._paket_dalam_antrean.discard(key)
        return True

    def ubah_status(self, id_paket, status_baru, keterangan="Status diperbarui"):
        key = str(id_paket).strip().upper()
        status = str(status_baru).strip().title()
        paket = self.cari_paket(key)
        if paket is None or status not in STATUS_PAKET:
            return False
        if paket.status == status:
            return False
        self.undo_stack[key].push({
            "status_sebelumnya": paket.status,
            "status_baru": status,
            "waktu": datetime.now().isoformat(timespec="seconds"),
        })
        paket.status = status
        self.riwayat[key].insert({
            "waktu": datetime.now().isoformat(timespec="seconds"),
            "status": status,
            "keterangan": keterangan,
        })
        return True

    def undo_status(self, id_paket):
        key = str(id_paket).strip().upper()
        paket = self.cari_paket(key)
        if paket is None or key not in self.undo_stack:
            return None
        perubahan = self.undo_stack[key].pop()
        if perubahan is None:
            return None
        paket.status = perubahan["status_sebelumnya"]
        self.riwayat[key].insert({
            "waktu": datetime.now().isoformat(timespec="seconds"),
            "status": paket.status,
            "keterangan": "Undo perubahan status",
        })
        return paket.status

    def tampilkan_riwayat(self, id_paket):
        key = str(id_paket).strip().upper()
        daftar = self.riwayat.get(key)
        return [] if daftar is None else daftar.traversal()

    def cari_pelanggan(self, id_pelanggan):
        return self.pelanggan_hash.search(str(id_pelanggan).strip().upper())

    def hapus_pelanggan(self, id_pelanggan):
        key = str(id_pelanggan).strip().upper()
        pelanggan = self.pelanggan_hash.delete(key)
        if pelanggan is None:
            return False
        self.daftar_pelanggan = [p for p in self.daftar_pelanggan if p.id_pelanggan != key]
        return True

    def antrekan_paket(self, id_paket):
        key = str(id_paket).strip().upper()
        if self.cari_paket(key) is None or key in self._paket_dalam_antrean:
            return False
        self.antrean.enqueue(key)
        self._paket_dalam_antrean.add(key)
        return True

    def proses_antrean_berikutnya(self):
        key = self.antrean.dequeue()
        if key is None:
            return None
        self._paket_dalam_antrean.discard(key)
        paket = self.cari_paket(key)
        if paket is not None:
            self.ubah_status(key, "Diproses", "Paket diproses dari antrean")
        return paket

    def ringkasan(self):
        return {
            "jumlah_paket": len(self.daftar_paket),
            "jumlah_pelanggan": len(self.daftar_pelanggan),
            "jumlah_antrean": len(self.antrean.display()),
            "kapasitas_hash": self.pelanggan_hash.capacity,
            "load_factor_hash": self.pelanggan_hash.load_factor,
        }


def _cetak_paket(paket):
    if paket is None:
        print("Data paket tidak ditemukan.")
    else:
        print(f"{paket.id_paket} | {paket.deskripsi} | {paket.berat} kg | {paket.tujuan} | {paket.status}")


def jalankan_cli():
    sistem = SistemDistribusi()
    while True:
        print("\n=== SISTEM DISTRIBUSI BARANG | PROGRES 2 ===")
        print("1. Dashboard")
        print("2. Daftar paket (Array/List)")
        print("3. Tambah paket")
        print("4. Cari paket (BST)")
        print("5. Ubah status + catat riwayat (Linked List/Stack)")
        print("6. Lihat riwayat paket (Linked List)")
        print("7. Undo status terakhir (Stack)")
        print("8. Masukkan paket ke antrean (Queue)")
        print("9. Proses antrean berikutnya (Queue)")
        print("10. Cari pelanggan (Hash Table)")
        print("11. Traversal BST")
        print("12. Hapus paket")
        print("13. Statistik Hash Table")
        print("0. Keluar")
        pilihan = input("Pilih menu: ").strip()

        try:
            if pilihan == "1":
                for nama, nilai in sistem.ringkasan().items():
                    print(f"{nama}: {nilai}")
            elif pilihan == "2":
                for paket in sistem.daftar_paket:
                    _cetak_paket(paket)
            elif pilihan == "3":
                paket = Paket(
                    input("ID paket: ").strip().upper(),
                    input("Deskripsi: ").strip(),
                    float(input("Berat kg: ")),
                    input("Tujuan: ").strip(),
                )
                print("Berhasil ditambahkan." if sistem.tambah_paket(paket) else "ID paket sudah ada.")
            elif pilihan == "4":
                _cetak_paket(sistem.cari_paket(input("ID paket: ")))
            elif pilihan == "5":
                key = input("ID paket: ")
                print("Status: " + ", ".join(STATUS_PAKET))
                status = input("Status baru: ")
                print("Berhasil." if sistem.ubah_status(key, status) else "Gagal. Periksa ID/status atau status tidak berubah.")
            elif pilihan == "6":
                key = input("ID paket: ").strip().upper()
                riwayat = sistem.tampilkan_riwayat(key)
                if not riwayat:
                    print("Paket/riwayat tidak ditemukan.")
                for item in riwayat:
                    print(f"{item['waktu']} | {item['status']} | {item['keterangan']}")
            elif pilihan == "7":
                hasil = sistem.undo_status(input("ID paket: "))
                print(f"Status dipulihkan menjadi: {hasil}" if hasil else "Tidak ada perubahan yang dapat di-undo.")
            elif pilihan == "8":
                ok = sistem.antrekan_paket(input("ID paket: "))
                print("Paket masuk antrean." if ok else "Gagal: paket tidak ada atau sudah mengantre.")
            elif pilihan == "9":
                paket = sistem.proses_antrean_berikutnya()
                _cetak_paket(paket)
            elif pilihan == "10":
                pelanggan = sistem.cari_pelanggan(input("ID pelanggan: "))
                print(f"{pelanggan.id_pelanggan} | {pelanggan.nama} | {pelanggan.kontak}" if pelanggan else "Pelanggan tidak ditemukan.")
            elif pilihan == "11":
                print("Preorder :", sistem.paket_bst.preorder())
                print("Inorder  :", sistem.paket_bst.inorder())
                print("Postorder:", sistem.paket_bst.postorder())
            elif pilihan == "12":
                ok = sistem.hapus_paket(input("ID paket: "))
                print("Paket berhasil dihapus." if ok else "Paket tidak ditemukan.")
            elif pilihan == "13":
                ht = sistem.pelanggan_hash
                print("Kapasitas:", ht.capacity, "| Elemen:", ht.size,
                      "| Load factor:", round(ht.load_factor, 3),
                      "| Resize:", ht.resize_count)
                print("Bucket collision:", ht.collision_groups())
            elif pilihan == "0":
                print("Program selesai.")
                break
            else:
                print("Pilihan menu tidak valid.")
        except ValueError as error:
            print("Input tidak valid:", error)
