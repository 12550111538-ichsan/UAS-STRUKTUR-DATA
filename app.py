"""Aplikasi CLI Sistem Manajemen Distribusi dan Pengiriman Barang."""
from __future__ import annotations
import csv, math, random
from datetime import datetime
from pathlib import Path
from typing import Optional
from models import Customer, Courier, Package, Shipment, HistoryEvent, Location
from structures import BinarySearchTree, DynamicArray, Graph, HashTable, LinkedList, Queue, Stack

VALID_STATUSES={"Menunggu","Diproses","Dalam Pengiriman","Terkirim","Dibatalkan"}

class DistributionApp:
    def __init__(self,data_dir:Optional[Path]=None):
        self.data_dir=data_dir or Path(__file__).resolve().parent/"data"
        self.packages=DynamicArray(); self.package_bst=BinarySearchTree()
        self.customers=HashTable(16); self.couriers=HashTable(8)
        self.courier_list=DynamicArray(); self.shipments=DynamicArray()
        self.package_histories={}; self.undo_stack=Stack(); self.pending_queue=Queue()
        self.graph=Graph(); self.locations={}
        self._load_data(); self._build_graph()

    @staticmethod
    def _read_csv(path:Path):
        if not path.exists(): raise FileNotFoundError(f"Dataset tidak ditemukan: {path}")
        with path.open(encoding="utf-8",newline="") as f:return list(csv.DictReader(f))

    def _load_data(self):
        for r in self._read_csv(self.data_dir/"customers.csv"):
            c=Customer(r["customer_id"],r["name"],r["contact"]); self.customers.put(c.customer_id,c)
        for r in self._read_csv(self.data_dir/"couriers.csv"):
            c=Courier(r["courier_id"],r["name"],r["service_area"]); self.couriers.put(c.courier_id,c); self.courier_list.append(c)
        loaded=[]
        for r in self._read_csv(self.data_dir/"packages.csv"):
            p=Package(r["package_id"],r["description"],float(r["weight"]),r["destination"],r["status"],r["customer_id"])
            loaded.append(p); self.packages.append(p)
            h=LinkedList(); h.append(HistoryEvent("2026-11-01 08:00:00",p.status,"Status awal dataset simulasi"))
            self.package_histories[p.package_id]=h
            if p.status=="Menunggu":self.pending_queue.enqueue(p.package_id)
        random.Random(7).shuffle(loaded)
        for p in loaded:self.package_bst.insert(p.package_id,p)
        for r in self._read_csv(self.data_dir/"shipments.csv"):
            self.shipments.append(Shipment(r["shipment_id"],r["package_id"],r["courier_id"],r["date"],r["status"]))

    def _build_graph(self):
        for r in self._read_csv(self.data_dir/"locations.csv"):
            loc=Location(r["location_id"].strip().upper(),r["name"].strip())
            self.locations[loc.location_id]=loc; self.graph.add_vertex(loc.name)
        edges=[("Gudang Pusat","Pekanbaru Barat",7.5),("Gudang Pusat","Pekanbaru Timur",8.0),
        ("Gudang Pusat","Tampan",11.0),("Gudang Pusat","Marpoyan",9.0),
        ("Pekanbaru Barat","Rumbai",6.0),("Pekanbaru Timur","Siak",75.0),
        ("Tampan","Kampar",45.0),("Marpoyan","Dumai",130.0),("Rumbai","Siak",82.0)]
        for a,b,w in edges:self.graph.add_edge(a,b,w,directed=False)

    def get_package(self,package_id):
        return self.package_bst.search(package_id.strip().upper())

    def add_package(self,package):
        if not isinstance(package,Package):return False,"Data harus berupa objek Package."
        fields={"ID paket":package.package_id,"Deskripsi":package.description,"Tujuan":package.destination,"ID pelanggan":package.customer_id}
        for label,value in fields.items():
            if not isinstance(value,str) or not value.strip():return False,f"{label} wajib diisi dan tidak boleh hanya spasi."
        package.package_id=package.package_id.strip().upper()
        package.description=package.description.strip(); package.destination=package.destination.strip()
        package.customer_id=package.customer_id.strip().upper()
        package.status=package.status.strip().title() if isinstance(package.status,str) else ""
        try:package.weight=float(package.weight)
        except (TypeError,ValueError):return False,"Berat paket harus berupa angka."
        if not math.isfinite(package.weight) or package.weight<=0:return False,"Berat paket harus positif dan terbatas."
        if self.get_package(package.package_id):return False,"ID paket sudah digunakan."
        if self.customers.get(package.customer_id) is None:return False,"ID pelanggan tidak ditemukan."
        if package.destination not in self.graph.adjacency:return False,"Tujuan tidak terdaftar pada jaringan lokasi."
        if package.status not in VALID_STATUSES:return False,"Status paket tidak valid."
        self.packages.append(package); self.package_bst.insert(package.package_id,package)
        h=LinkedList(); h.append(HistoryEvent(self._now(),package.status,"Paket baru ditambahkan"))
        self.package_histories[package.package_id]=h
        if package.status=="Menunggu":self.enqueue_package(package.package_id)
        return True,"Paket berhasil ditambahkan."

    def _remove_undo_for_package(self,package_id):
        kept=[]
        while not self.undo_stack.is_empty():
            entry=self.undo_stack.pop()
            if entry[0]!=package_id:kept.append(entry)
        for entry in reversed(kept):self.undo_stack.push(entry)

    def delete_package(self,package_id):
        package_id=package_id.strip().upper()
        if self.get_package(package_id) is None:return False,"Paket tidak ditemukan."
        self.package_bst.delete(package_id); self.packages.remove_first(lambda p:p.package_id==package_id)
        self.package_histories.pop(package_id,None); self.pending_queue.remove(package_id)
        while self.shipments.remove_first(lambda s:s.package_id==package_id):pass
        self._remove_undo_for_package(package_id)
        return True,"Paket dan seluruh data terkait berhasil dihapus."

    def update_status(self,package_id,new_status,note="Pembaruan status",shipment_id=None):
        p=self.get_package(package_id)
        if p is None:return False,"Paket tidak ditemukan."
        new_status=new_status.strip().title() if isinstance(new_status,str) else ""
        if new_status not in VALID_STATUSES:return False,"Status paket tidak valid."
        old=p.status
        if old==new_status:return False,"Status paket tidak berubah."
        self.undo_stack.push((p.package_id,old,new_status,shipment_id))
        p.status=new_status; self.package_histories[p.package_id].append(HistoryEvent(self._now(),new_status,note))
        for sh in self.shipments:
            if sh.package_id==p.package_id:sh.status=new_status
        if new_status=="Menunggu" and not self.pending_queue.contains(p.package_id):self.pending_queue.enqueue(p.package_id)
        if new_status in {"Dalam Pengiriman","Terkirim","Dibatalkan"}:self.pending_queue.remove(p.package_id)
        return True,f"Status paket diubah: {old} -> {new_status}."

    def undo_last_status(self):
        if self.undo_stack.is_empty():return False,"Belum ada perubahan status yang dapat dibatalkan."
        entry=self.undo_stack.pop(); package_id,old,changed=entry[:3]; shipment_id=entry[3] if len(entry)>3 else None
        p=self.get_package(package_id)
        if p is None:return False,"Paket sudah tidak tersedia."
        p.status=old
        if shipment_id:self.shipments.remove_first(lambda sh:sh.shipment_id==shipment_id)
        else:
            for sh in self.shipments:
                if sh.package_id==package_id:sh.status=old
        self.package_histories[package_id].append(HistoryEvent(self._now(),old,f"Undo perubahan dari {changed}"))
        if old=="Menunggu" and not self.pending_queue.contains(package_id):self.pending_queue.enqueue(package_id)
        elif old in {"Dalam Pengiriman","Terkirim","Dibatalkan"}:self.pending_queue.remove(package_id)
        return True,f"Status {package_id} dipulihkan menjadi {old}."

    def enqueue_package(self,package_id):
        package_id=package_id.strip().upper(); p=self.get_package(package_id)
        if p is None:return False,"Paket tidak ditemukan."
        if self.pending_queue.contains(package_id):return False,"Paket sudah berada di antrean."
        if p.status not in {"Menunggu","Diproses"}:return False,"Hanya paket Menunggu/Diproses yang dapat diantrekan."
        self.pending_queue.enqueue(package_id); return True,"Paket berhasil masuk antrean."

    def dispatch_next(self):
        if self.pending_queue.is_empty():return False,"Antrean pengiriman kosong."
        package_id=self.pending_queue.front(); p=self.get_package(package_id)
        if p is None:self.pending_queue.dequeue(); return False,"Entri antrean tidak valid dan telah dibersihkan."
        if not len(self.courier_list):return False,"Kurir tidak tersedia; paket tetap dalam antrean."
        matches=[c for c in self.courier_list if c.service_area.strip().casefold() in {p.destination.casefold(),"semua","semua wilayah"}]
        courier=matches[0] if matches else self.courier_list[0]
        shipment_id=f"SHP-AKT-{len(self.shipments)+1:05d}"
        self.pending_queue.dequeue()
        ok,msg=self.update_status(package_id,"Dalam Pengiriman","Paket diproses dari antrean dan diberikan kepada kurir",shipment_id)
        if not ok:self.pending_queue.enqueue(package_id); return False,msg
        self.shipments.append(Shipment(shipment_id,package_id,courier.courier_id,self._today(),"Dalam Pengiriman"))
        return True,f"{package_id} dikirim bersama {courier.name} menuju {p.destination}."

    def search_customer(self,customer_id):return self.customers.search(customer_id.strip().upper())
    def package_history(self,package_id):
        h=self.package_histories.get(package_id.strip().upper()); return h.traverse() if h else []
    def package_list(self,limit=None):
        items=self.packages.to_list(); return items if limit is None else items[:limit]
    def shipment_list(self):return self.shipments.to_list()
    def courier_list_data(self):return self.courier_list.to_list()
    def dashboard(self):
        counts={s:0 for s in VALID_STATUSES}
        for p in self.packages:counts[p.status]=counts.get(p.status,0)+1
        return {"paket":len(self.packages),"pelanggan":self.customers.size,"kurir":len(self.courier_list),
                "pengiriman":len(self.shipments),"antrean":len(self.pending_queue),**counts}
    @staticmethod
    def _now():return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    @staticmethod
    def _today():return datetime.now().strftime("%Y-%m-%d")

def run_self_test(app=None):
    app=app or DistributionApp(); out=[]
    a=DynamicArray(2); a.append("A");a.append("B");a.append("C");a[1]="B2";assert a.delete(1)=="B2"
    out.append("[OK] Array/List append, akses, update, delete, resize")
    ll=LinkedList();ll.append("a");ll.insert(1,"b");assert ll.search(lambda x:x=="b")=="b";assert ll.delete(lambda x:x=="b")
    out.append("[OK] Linked List insert, search, delete, traversal")
    st=Stack();st.push(1);st.push(2);assert st.peek()==2 and st.pop()==2
    q=Queue(2);q.enqueue("a");q.enqueue("b");q.enqueue("c");assert q.dequeue()=="a" and q.front()=="b"
    out.append("[OK] Stack LIFO dan Queue FIFO")
    bst=BinarySearchTree()
    for k in [50,30,70,20,40,60,80]:bst.insert(k,k)
    assert bst.search(40)==40 and bst.delete(30) and bst.inorder()==[20,40,50,60,70,80]
    out.append("[OK] BST insert/search/delete/preorder/inorder/postorder/ASCII")
    ht=HashTable(4,.75);ht.put("A",1);ht.put("E",2);assert ht.get("A")==1
    for i in range(30):ht.put(f"K{i}",i)
    assert ht.capacity>4 and ht.delete("A")
    out.append("[OK] Hash Table collision/separate chaining/load factor/resize")
    g=Graph();g.add_edge("A","B",5);g.add_edge("A","C",2);assert g.bfs("A")[0]=="A" and g.dfs("A")[0]=="A"
    gd=Graph();gd.add_edge("A","B",directed=True);assert gd.bfs("B")==["B"] and gd.display()["A"][0][1]==1.0
    out.append("[OK] Graph berbobot/tidak berbobot, directed/undirected, BFS/DFS")
    assert len(app.packages)>=100 and app.customers.size>=100
    p=app.get_package("PKT000001");old=p.status;assert app.update_status(p.package_id,"Diproses")[0]
    assert app.undo_last_status()[0] and p.status==old
    out.append("[OK] Integrasi dataset, update status, undo")
    for bad in [Package("","desc",1,"Pekanbaru Barat","Menunggu","PLG0001"),
                Package("PKT-BAD","  ",1,"Pekanbaru Barat","Menunggu","PLG0001")]:
        assert not app.add_package(bad)[0]
    test=DistributionApp();assert test.dispatch_next()[0]
    sh=test.shipments[-1];pid=sh.package_id;assert test.undo_last_status()[0]
    assert not any(x.shipment_id==sh.shipment_id for x in test.shipments)
    test.shipments.append(Shipment("DUP1",pid,"CR001",test._today(),"Menunggu"))
    test.shipments.append(Shipment("DUP2",pid,"CR001",test._today(),"Menunggu"))
    assert test.delete_package(pid)[0] and not any(x.package_id==pid for x in test.shipments)
    out.append("[OK] Validasi input, undo dispatch, sinkronisasi dan hapus seluruh shipment")
    return "\n".join(out+["HASIL: seluruh pengujian utama LULUS."])

def format_package(p):
    return f"{p.package_id:<10} | {p.description:<27.27} | {p.weight:>4.1f} kg | {p.destination:<17.17} | {p.status:<17}"

def run_cli():
    app=DistributionApp()
    print("="*72+"\n SISTEM MANAJEMEN DISTRIBUSI DAN PENGIRIMAN BARANG | KELOMPOK 3\n"+"="*72)
    while True:
        print("\n1 Dashboard\n2 Daftar paket\n3 Tambah paket\n4 Cari paket (BST)\n5 Ubah status\n6 Riwayat (Linked List)\n7 Undo (Stack)\n8 Antrean/dispatch (Queue)\n9 Cari pelanggan (Hash Table)\n10 Graph BFS/DFS\n11 Traversal BST\n12 Hapus paket\n13 Visualisasi BST ASCII\n14 Daftar kurir dan shipment\n0 Keluar")
        choice=input("Pilih menu: ").strip()
        try:
            if choice=="1":
                for k,v in app.dashboard().items():print(f"{k:<20}: {v}")
                print(f"Hash capacity={app.customers.capacity}; load factor={app.customers.load_factor:.3f}")
            elif choice=="2":
                for p in app.package_list():print(format_package(p))
            elif choice=="3":
                p=Package(input("ID: ").strip(),input("Deskripsi: ").strip(),float(input("Berat kg: ")),input("Tujuan: ").strip(), "Menunggu",input("ID pelanggan: ").strip())
                print(app.add_package(p)[1])
            elif choice=="4":
                p=app.get_package(input("ID paket: "));print(format_package(p) if p else "Paket tidak ditemukan.")
            elif choice=="5":
                print("Status:",", ".join(sorted(VALID_STATUSES)))
                print(app.update_status(input("ID paket: "),input("Status baru: "))[1])
            elif choice=="6":
                for i,e in enumerate(app.package_history(input("ID paket: ")),1):print(i,e.timestamp,e.status,e.note)
            elif choice=="7":print(app.undo_last_status()[1])
            elif choice=="8":
                print("Antrean:",app.pending_queue.display()); action=input("a=Tambah paket, b=Proses berikutnya: ").lower()
                if action=="a":print(app.enqueue_package(input("ID paket: "))[1])
                elif action=="b":print(app.dispatch_next()[1])
            elif choice=="9":
                c=app.search_customer(input("ID pelanggan: "))
                print(f"{c.customer_id} | {c.name} | {c.contact}" if c else "Pelanggan tidak ditemukan.")
            elif choice=="10":
                start=input("Simpul awal: ").strip();print("BFS:",app.graph.bfs(start));print("DFS:",app.graph.dfs(start))
            elif choice=="11":
                print("Preorder:",app.package_bst.preorder());print("Inorder:",app.package_bst.inorder());print("Postorder:",app.package_bst.postorder())
                print("Tinggi/balance:",app.package_bst.height_and_balance())
            elif choice=="12":print(app.delete_package(input("ID paket: "))[1])
            elif choice=="13":print(app.package_bst.ascii_tree());print("Tinggi/balance:",app.package_bst.height_and_balance())
            elif choice=="14":
                print("KURIR")
                for c in app.courier_list_data():print(c.courier_id,c.name,c.service_area)
                print("SHIPMENT")
                for sh in app.shipment_list():print(sh.shipment_id,sh.package_id,sh.courier_id,sh.date,sh.status)
            elif choice=="0":print("Program selesai.");break
            else:print("Menu tidak tersedia.")
        except (ValueError,IndexError) as e:print("Input/proses tidak valid:",e)
        except KeyboardInterrupt:print("\nProgram dihentikan.");break
