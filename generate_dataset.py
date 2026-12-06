"""Generator dataset simulasi deterministik."""
import csv
from pathlib import Path

BASE=Path(__file__).resolve().parent/"data"
BASE.mkdir(exist_ok=True)
areas=["Pekanbaru Barat","Pekanbaru Timur","Tampan","Marpoyan","Siak","Kampar","Dumai","Rumbai"]
first=["Alya","Bima","Citra","Daffa","Eka","Fajar","Gita","Hana","Ilham","Jihan","Kirana","Luthfi","Maya","Naufal","Oki","Putri","Rafi","Salsa","Tegar","Umar"]
last=["Pratama","Saputra","Lestari","Wijaya","Permana"]
statuses=["Menunggu","Diproses","Dalam Pengiriman","Terkirim"]
customers=[{"customer_id":f"PLG{i:04d}","name":f"{first[(i-1)%20]} {last[((i-1)//20)%5]} {i:03d}","contact":f"08XX-SIM-{i:04d}"} for i in range(1,101)]
couriers=[{"courier_id":f"KUR{i:03d}","name":f"Kurir Simulasi {i:02d}","service_area":areas[(i-1)%8]} for i in range(1,11)]
locations=[{"location_id":f"LOC{i:02d}","name":name} for i,name in enumerate(["Gudang Pusat"]+areas,start=1)]
packages=[];shipments=[]
for i in range(1,101):
    status=statuses[(i-1)%4];dest=areas[(i-1)%8]
    packages.append({"package_id":f"PKT{i:06d}","description":f"Barang simulasi kategori {(i-1)%5+1}",
      "weight":f"{0.5+((i*7)%35)/10:.1f}","destination":dest,"status":status,"customer_id":f"PLG{i:04d}"})
    shipments.append({"shipment_id":f"SHP{i:06d}","package_id":f"PKT{i:06d}",
      "courier_id":f"KUR{((i-1)%10)+1:03d}","date":f"2026-11-{((i-1)%23)+1:02d}","status":status})
def write_csv(name,rows):
    with (BASE/name).open("w",newline="",encoding="utf-8") as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
def main():
    for name,rows in [("customers.csv",customers),("couriers.csv",couriers),("locations.csv",locations),("packages.csv",packages),("shipments.csv",shipments)]:
        write_csv(name,rows);print(f"{name}: {len(rows)} record")
if __name__=="__main__":main()
