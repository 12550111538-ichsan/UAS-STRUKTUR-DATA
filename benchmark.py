"""Benchmark insert, search, delete untuk empat struktur data."""
import csv, json, platform, random, statistics, sys, time
from pathlib import Path
from structures import BinarySearchTree, DynamicArray, HashTable, LinkedList

SIZES=(100,1000,10000)
STRUCTURES=("Array/List","Linked List","BST","Hash Table")

def build_structure(name,n,seed=2026):
    values=list(range(n))
    if name=="BST":random.Random(seed).shuffle(values)
    if name=="Array/List":
        ds=DynamicArray()
        for x in values:ds.append(x)
    elif name=="Linked List":
        ds=LinkedList()
        for x in values:ds.append(x)
    elif name=="BST":
        ds=BinarySearchTree()
        for x in values:ds.insert(x,x)
    elif name=="Hash Table":
        ds=HashTable(16)
        for x in values:ds.put(x,x)
    else:raise ValueError(name)
    return ds

def measure_one(name,operation,n,repeats=5):
    samples=[]; rng=random.Random(9000+n)
    if operation=="Insert":batch=100;targets=[]
    elif operation=="Search":batch=300;targets=[rng.randrange(n) for _ in range(batch)]
    else:batch=min(50,max(10,n//4));targets=rng.sample(range(n),batch)
    for rep in range(repeats):
        ds=build_structure(name,n,2026+rep);start=time.perf_counter()
        if operation=="Insert":
            for offset in range(batch):
                value=n+offset+rep*batch
                if name in ("Array/List","Linked List"):ds.append(value)
                elif name=="BST":ds.insert(value,value)
                else:ds.put(value,value)
        elif operation=="Search":
            for target in targets:
                if name=="Array/List":ds.find_index(lambda item,key=target:item==key)
                elif name=="Linked List":ds.search(lambda item,key=target:item==key)
                else:ds.search(target)
        else:
            for target in targets:
                if name=="Array/List":ds.remove_first(lambda item,key=target:item==key)
                elif name=="Linked List":ds.delete(lambda item,key=target:item==key)
                else:ds.delete(target)
        samples.append((time.perf_counter()-start)/batch)
    return statistics.mean(samples)

def run_benchmarks(project_dir):
    rows=[]
    for n in SIZES:
        for operation in ("Insert","Search","Delete"):
            for name in STRUCTURES:
                rows.append({"operation":operation,"structure":name,"n":n,
                             "seconds_per_operation":measure_one(name,operation,n)})
    out=Path(project_dir)/"results";out.mkdir(exist_ok=True)
    with (out/"benchmark_results.csv").open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    metadata={"python":sys.version.split()[0],"platform":platform.platform(),"sizes":list(SIZES),
      "repeats":5,"search":"300 random targets with fixed seed","delete":"unique random targets with fixed seed",
      "insert":"100 appends for arrays/lists; 100 inserts for BST/hash","setup_excluded":True}
    (out/"benchmark_environment.json").write_text(json.dumps(metadata,indent=2),encoding="utf-8")
    try:
        import matplotlib.pyplot as plt
        for op in ("Insert","Search","Delete"):
            fig,ax=plt.subplots(figsize=(7.5,4.5))
            for name in STRUCTURES:
                part=[r for r in rows if r["operation"]==op and r["structure"]==name]
                ax.plot([r["n"] for r in part],[r["seconds_per_operation"] for r in part],marker="o",label=name)
            ax.set(title=f"Perbandingan Waktu {op}",xlabel="Jumlah elemen (n)",ylabel="Detik per operasi")
            ax.set_xscale("log");ax.set_yscale("log");ax.grid(True,which="both",linestyle="--",linewidth=.5);ax.legend()
            fig.tight_layout();fig.savefig(out/f"benchmark_{op.lower()}.png",dpi=180);plt.close(fig)
    except ImportError:
        print("Matplotlib tidak tersedia; CSV tetap dihasilkan, grafik dilewati.")
    print("Benchmark selesai. Hasil:",out/"benchmark_results.csv")
    for r in rows:print(r["n"],r["operation"],r["structure"],f'{r["seconds_per_operation"]:.9f}')
    return rows
