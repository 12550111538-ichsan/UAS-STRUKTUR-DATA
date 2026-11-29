"""Entry point aplikasi UAS Struktur Data Kelompok 3 - Progres 2."""
import argparse
from app import jalankan_cli
from test_progress2 import run_tests


def main():
    parser = argparse.ArgumentParser(description="Sistem Distribusi Barang - Progres 2")
    parser.add_argument("--self-test", action="store_true", help="jalankan seluruh pengujian struktur data")
    args = parser.parse_args()
    if args.self_test:
        print(run_tests())
    else:
        jalankan_cli()


if __name__ == "__main__":
    main()
