"""Self-test otomatis untuk fitur Progres 2."""
from models import Paket
from structures import LinkedList, Stack, Queue, BinarySearchTree, HashTable
from app import SistemDistribusi


def run_tests():
    # Linked List
    ll = LinkedList()
    ll.insert("A")
    ll.insert("B")
    assert ll.traversal() == ["A", "B"]
    assert ll.search(lambda x: x == "B") == "B"
    assert ll.delete(lambda x: x == "A") == "A"
    assert ll.traversal() == ["B"]

    # Stack LIFO
    st = Stack()
    st.push(1); st.push(2)
    assert st.peek() == 2 and st.pop() == 2 and st.pop() == 1
    assert st.pop() is None

    # Queue FIFO
    q = Queue()
    q.enqueue("pertama"); q.enqueue("kedua")
    assert q.front() == "pertama"
    assert q.dequeue() == "pertama"
    assert q.dequeue() == "kedua"
    assert q.dequeue() is None

    # BST insert/search/delete dan traversal
    bst = BinarySearchTree()
    for key in ["M", "C", "T", "A", "E", "R", "Z"]:
        bst.insert(key, key.lower())
    assert bst.search("E") == "e"
    assert bst.inorder() == ["A", "C", "E", "M", "R", "T", "Z"]
    assert bst.preorder() == ["M", "C", "A", "E", "T", "R", "Z"]
    assert bst.postorder() == ["A", "E", "C", "R", "Z", "T", "M"]
    assert bst.delete("M") is True and bst.search("M") is None
    assert bst.delete("X") is False

    # Hash Table: collision chaining, search, delete, resize
    ht = HashTable(capacity=4, max_load_factor=0.5)
    for i in range(20):
        ht.insert(f"K{i}", i)
    assert ht.size == 20 and ht.capacity > 4 and ht.resize_count > 0
    assert ht.search("K7") == 7
    assert ht.delete("K7") == 7 and ht.search("K7") is None

    # Integrasi aplikasi: 100 record, BST, Hash, riwayat, undo, antrean, delete
    app = SistemDistribusi()
    assert len(app.daftar_paket) == 100
    assert len(app.daftar_pelanggan) == 100
    paket = app.cari_paket("PKT000001")
    assert paket is not None
    assert app.ubah_status("PKT000001", "Diproses")
    assert paket.status == "Diproses"
    assert len(app.tampilkan_riwayat("PKT000001")) == 2
    assert app.undo_status("PKT000001") == "Menunggu"
    assert app.antrekan_paket("PKT000002")
    assert app.proses_antrean_berikutnya().id_paket == "PKT000002"
    assert app.cari_pelanggan("PLG0001") is not None
    assert app.hapus_paket("PKT000003")
    assert app.cari_paket("PKT000003") is None

    # Validasi entitas
    try:
        Paket("BAD", "Berat nol", 0, "Tujuan")
    except ValueError:
        pass
    else:
        raise AssertionError("Validasi berat paket gagal.")

    return "LULUS: Linked List, Stack, Queue, BST, Hash Table, integrasi, dan 100 record."


if __name__ == "__main__":
    print(run_tests())
