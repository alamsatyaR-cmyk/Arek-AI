import json
import os
import time
from datetime import datetime
import threading

TASK_FILE = "tasks.json"
REMINDER_TIME = "11:09"

#kode warna
class Color:
    CYAN = "\033[96m"
    GREEN = "\033[92m"
    RED = "\033[91m"
    YELLOW = "\033[93m"
    BRIGHT_BLUE = "\033[94m"
    RESET = "\033[0m"

def opening_screen():
    os.system("cls" if os.name == "nt" else "clear")
    print(Color.CYAN + """
===========================================================
  _____   __  __    ___    _____    ___    _       ___
 / ____| |  \/  |  / _ \  / ____|  / _ \  | |     / _ |
| (___   | \  / | / / \ \| (___   / / \ \ | |    / / \ |
 \___ \  | |\/| | | |_| | \___ \  | |_| | | |    | |_| |
 ____) | | |  | | | | | | ____) | | | | | | |___ | | | |
|_____/  |_|  |_| |_| |_| |_____/ |_| |_| |_____||_| |_|


                TO-DO LIST REMINDER
               
===========================================================
""" + Color.RESET)
    print("Program manajemen tugas + pengingat harian tugas.")
    print("Tekan ENTER untuk mulai...")
    input()

def load_tasks():
    if not os.path.exists(TASK_FILE):
        return []
    try:
        with open(TASK_FILE, "r") as f:
            return json.load(f)
    except:
        return []

def save_tasks(tasks):
    with open(TASK_FILE, "w") as f:
        json.dump(tasks, f, indent=4)


stop_flag = False

def reminder_loop():
    global stop_flag
    last_date = ""

    print(Color.YELLOW + "\n[Reminder Aktif] Program bisa diminimize." + Color.RESET)

    while not stop_flag:
        now = datetime.now()
        current_time = now.strftime("%H:%M")
        current_date = now.strftime("%Y-%m-%d")

        if current_time == REMINDER_TIME and current_date != last_date:
            tasks = load_tasks()

            print(Color.GREEN + "\n=======================================")
            print("        JANGAN LUPA TUGASMUU YAA        ")
            print("                       ")
            print("=======================================" + Color.RESET)

            if not tasks:
                print(Color.RED + "Tidak ada tugas hari ini." + Color.RESET)
            else:
                for t in tasks:
                    print("• " + t)

            print(Color.GREEN + "==============================\n" + Color.RESET)

            last_date = current_date

        time.sleep(30)

def start_reminder():
    thread = threading.Thread(target=reminder_loop, daemon=True)
    thread.start()

def show_menu():
    print(Color.BRIGHT_BLUE + """
===================== MENU UTAMA =====================
""" + Color.RESET)
    print(f"{Color.GREEN}1. ➕ Tambah Tugas{Color.RESET}")
    print(f"{Color.CYAN}2. 📄 Lihat Tugas{Color.RESET}")
    print(f"{Color.RED}3. ❌ Hapus Tugas{Color.RESET}")
    print(f"{Color.YELLOW}4. 🚪 Keluar{Color.RESET}")
    print(Color.BRIGHT_BLUE + """
======================================================
""" + Color.RESET)


def menu():
    global stop_flag

    opening_screen()
    start_reminder()

    while True:
        show_menu()
        pilihan = input("Pilih menu (1-4): ")

        if pilihan == "1":
            t = input("Masukkan tugas: ")
            tasks = load_tasks()
            tasks.append(t)
            save_tasks(tasks)
            print(Color.GREEN + "Tugas ditambahkan!" + Color.RESET)

        elif pilihan == "2":
            tasks = load_tasks()
            if not tasks:
                print(Color.RED + "Tidak ada tugas." + Color.RESET)
            else:
                print(Color.YELLOW + "\nDaftar Tugas:" + Color.RESET)
                for i, t in enumerate(tasks, 1):
                    print(f"{i}. {t}")

        elif pilihan == "3":
            tasks = load_tasks()
            if not tasks:
                print(Color.RED + "Tidak ada tugas untuk dihapus." + Color.RESET)
                continue

            print(Color.YELLOW + "\nTugas Yang Ada:" + Color.RESET)
            for i, t in enumerate(tasks, 1):
                print(f"{i}. {t}")

            try:
                h = int(input("Nomor tugas yang dihapus: "))
                tasks.pop(h-1)
                save_tasks(tasks)
                print(Color.RED + "Tugas berhasil dihapus." + Color.RESET)
            except:
                print(Color.RED + "Input tidak valid." + Color.RESET)

        elif pilihan == "4":
            stop_flag = True
            print(Color.GREEN + "Keluar dari program..." + Color.RESET)
            break

        else:
            print(Color.RED + "Pilihan tidak valid!" + Color.RESET)

menu()