"""Aplikasi Kalkulator Sederhana (CLI) - Portofolio Biro Riset dan Teknologi.

Mendukung operasi aritmetika dasar (penjumlahan, pengurangan, perkalian,
pembagian, modulus, perpangkatan, akar kuadrat), riwayat perhitungan,
serta penggunaan hasil sebelumnya ('ans').
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Callable


@dataclass
class HistoryEntry:
    """Menyimpan satu catatan riwayat perhitungan."""

    expression: str
    result: float


def format_number(value: float) -> str:
    """Memformat angka agar bilangan bulat tampil tanpa .0 di belakang koma."""
    if value == 0:
        return "0"
    if float(value).is_integer():
        return str(int(value))
    return f"{value:.6f}".rstrip("0").rstrip(".")


def add(a: float, b: float) -> float:
    """Penjumlahan dua bilangan."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Pengurangan dua bilangan."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Perkalian dua bilangan."""
    return a * b


def divide(a: float, b: float) -> float:
    """Pembagian dua bilangan dengan validasi pembagi nol."""
    if b == 0:
        raise ZeroDivisionError("Tidak dapat membagi bilangan dengan nol (0).")
    return a / b


def modulo(a: float, b: float) -> float:
    """Sisa hasil bagi (modulus) dengan validasi pembagi nol."""
    if b == 0:
        raise ZeroDivisionError("Tidak dapat menghitung modulus dengan nol (0).")
    return a % b


def power(a: float, b: float) -> float:
    """Perpangkatan a^b."""
    return a**b


def square_root(a: float) -> float:
    """Akar kuadrat dari bilangan non-negatif."""
    if a < 0:
        raise ValueError("Tidak dapat menghitung akar kuadrat dari bilangan negatif.")
    return math.sqrt(a)


BINARY_OPERATIONS: dict[str, tuple[str, str, Callable[[float, float], float]]] = {
    "1": ("Penjumlahan", "+", add),
    "2": ("Pengurangan", "-", subtract),
    "3": ("Perkalian", "*", multiply),
    "4": ("Pembagian", "/", divide),
    "5": ("Modulus (Sisa Bagi)", "%", modulo),
    "6": ("Perpangkatan", "^", power),
}


def print_menu() -> None:
    """Menampilkan menu utama kalkulator."""
    print("\n" + "=" * 44)
    print("       KALKULATOR SEDERHANA - RISTEK")
    print("=" * 44)
    print("  [1] Penjumlahan (+)")
    print("  [2] Pengurangan (-)")
    print("  [3] Perkalian (*)")
    print("  [4] Pembagian (/)")
    print("  [5] Modulus / Sisa Bagi (%)")
    print("  [6] Perpangkatan (^)")
    print("  [7] Akar Kuadrat (sqrt)")
    print("  [8] Lihat Riwayat Perhitungan")
    print("  [9] Hapus Riwayat Perhitungan")
    print("  [0] Keluar")
    print("=" * 44)


def read_number(prompt: str, last_result: float | None) -> float:
    """Membaca input angka dari pengguna dengan validasi dan dukungan 'ans'."""
    while True:
        raw = input(prompt).strip().replace(",", ".")
        if raw.lower() == "ans":
            if last_result is not None:
                print(f"    -> Menggunakan hasil sebelumnya: {format_number(last_result)}")
                return last_result
            print("    [!] Belum ada hasil perhitungan sebelumnya.")
            continue

        try:
            return float(raw)
        except ValueError:
            print("    [!] Input tidak valid. Masukkan angka (atau 'ans' untuk hasil terakhir).")


def show_history(history: list[HistoryEntry]) -> None:
    """Menampilkan daftar riwayat perhitungan dalam sesi saat ini."""
    print("\n--- Riwayat Perhitungan ---")
    if not history:
        print("Belum ada riwayat perhitungan.")
        return

    for idx, entry in enumerate(history, start=1):
        print(f"  {idx}. {entry.expression} = {format_number(entry.result)}")


def run_calculator() -> None:
    """Menjalankan loop utama aplikasi kalkulator interaktif."""
    history: list[HistoryEntry] = []
    last_result: float | None = None

    print("Selamat datang di Aplikasi Kalkulator Sederhana!")
    print("Tip: Ketik 'ans' saat memasukkan angka untuk memakai hasil terakhir.")

    while True:
        print_menu()
        choice = input("Pilih menu (0-9): ").strip()

        if choice == "0":
            print("\nTerima kasih telah menggunakan Kalkulator Sederhana. Sampai jumpa!")
            break

        if choice == "8":
            show_history(history)
            continue

        if choice == "9":
            history.clear()
            last_result = None
            print("\n[OK] Riwayat perhitungan berhasil dihapus.")
            continue

        if choice in BINARY_OPERATIONS:
            op_name, symbol, func = BINARY_OPERATIONS[choice]
            print(f"\n--- {op_name} ---")
            num1 = read_number("Masukkan angka pertama : ", last_result)
            num2 = read_number("Masukkan angka kedua   : ", last_result)

            try:
                result = func(num1, num2)
            except (ZeroDivisionError, OverflowError, ValueError) as err:
                print(f"\n[Error] {err}")
                continue

            expression = f"{format_number(num1)} {symbol} {format_number(num2)}"
            history.append(HistoryEntry(expression=expression, result=result))
            last_result = result
            print(f"\nHasil: {expression} = {format_number(result)}")

        elif choice == "7":
            print("\n--- Akar Kuadrat ---")
            num = read_number("Masukkan angka : ", last_result)

            try:
                result = square_root(num)
            except ValueError as err:
                print(f"\n[Error] {err}")
                continue

            expression = f"sqrt({format_number(num)})"
            history.append(HistoryEntry(expression=expression, result=result))
            last_result = result
            print(f"\nHasil: {expression} = {format_number(result)}")

        else:
            print("\n[!] Pilihan tidak valid. Silakan pilih angka 0 sampai 9.")


if __name__ == "__main__":
    try:
        run_calculator()
    except (KeyboardInterrupt, EOFError):
        print("\n\nProgram dihentikan. Sampai jumpa!")
