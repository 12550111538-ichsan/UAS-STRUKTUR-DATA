"""Titik masuk program Kelompok 3."""
import argparse
from pathlib import Path
from app import run_cli, run_self_test
from benchmark import run_benchmarks

def main():
    parser = argparse.ArgumentParser(description="Sistem Manajemen Distribusi dan Pengiriman Barang")
    parser.add_argument("--self-test", action="store_true", help="jalankan uji fungsional seluruh struktur data")
    parser.add_argument("--benchmark", action="store_true", help="ukur insert, search, delete pada 100, 1.000, 10.000 data")
    args = parser.parse_args()
    if args.self_test:
        print("UJI FUNGSIONAL - SISTEM DISTRIBUSI BARANG")
        print(run_self_test())
    elif args.benchmark:
        print("Menjalankan benchmark; hasil disimpan di results/.")
        run_benchmarks(Path(__file__).resolve().parent)
    else:
        run_cli()

if __name__ == "__main__":
    main()
