# sim_timer.py
import time
import getpass

CORRECT = "7355608"  # kode untuk simulasi

def countdown(seconds):
    for remaining in range(seconds, 0, -1):
        mins, secs = divmod(remaining, 60)
        print(f"\rWaktu tersisa: {mins:02d}:{secs:02d}", end="", flush=True)
        time.sleep(1)
    print("\nWaktu habis! Simulasi gagal.")

def main():
    seconds = 40
    print("Simulasi countdown dimulai. Masukkan kode untuk menonaktifkan.")
    # jalankan countdown di thread lain lebih ideal; ini contoh sederhana:
    try:
        for _ in range(seconds):
            # tampilkan waktu dan cek input singkat
            print("\rWaktu tersisa:", end=" ")
            mins, secs = divmod(seconds, 60)
            print(f"{mins:02d}:{secs:02d}", end="", flush=True)
            time.sleep(1)
            seconds -= 1
        print("\nDuarrrrrrrrr.")
    except KeyboardInterrupt:
        # pengguna bisa tekan Ctrl+C lalu masukkan kode (alternatif)
        code = getpass.getpass("\nMasukkan kode untuk menonaktifkan: ")
        if code == CORRECT:
            print("Berhasil menonaktifkan.")
        else:
            print("Kode salah.")


if __name__ == "__main__":
    main()
