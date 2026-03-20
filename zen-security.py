import hashlib
import requests
import re
import sys

# --- KONFIGURASI WARNA (ANSI) ---
RED = "\033[1;31m"
WHITE = "\033[1;37m"
GREEN = "\033[1;32m"
YELLOW = "\033[1;33m"
CYAN = "\033[1;36m"
RESET = "\033[0m"
BOLD = "\033[1m"

# --- ASCII LOGO ---
ASCII_LOGO = f"""{RED}
@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
@@@@@@@@@@@@@*%@@@@@@@@@@@@@@@@@@@@
@@@@@@@@@@@@@=--+@@@@@@@@@@@@@@@@@@
@@@@@@@@@@@@@=---#@@%@@@@@@@@@@@@@@
@@@@@@@@@@@@@=---#@@+--*@@@@@@@@@@@
@@@@@@@@@@@@@=---#@@+-----+@@@@@@@@
@@@@@@@@@@@@@=---#@@@*=------=%@@@@
@@@@@@@@@@@@@=----=%@@@@%=-----#@@+
@@@@@@@@@@@@@%=------=#@@@@=---#@@+
@@@@@@@@@@@@@@@@@+------#@@=---#@@+
@@@@@@@@@@@@@+#@@@@@=---#@@=---#@@+
@@@@@@@@@@@@@+--=%@@+---#@@+---#@@+
@@@@@@@@@@@@@+---#@@+---#@@+---#@@+
@@@@@@@@@@@@@+---#@@+---#@@+---#@@+
@@@@@@@@@@@@@+---#@@+---#@@@@*=#@@+
@@@@@@@@@@@@@+---#@@+----=+%@@@@@@@
@@@@@@@@@@@@@+---#@@@#=-----=+#@@@@
@@@@@@@@@@@@@+----=#@@@@#+=-===#@@+
@@@@@@@@@@@@@%+------=*@@@@+===#@@+
@@@@@@@@@@@@@@@@@*=----=#@@+===#@@+
@@@@@@@@@@@@@@@@@@@@#===#@@+===#@@+
@@@@@@@@@@@@@@@@@@@@@@@#%@@+===#@@+
@@@@@@@@@@@@@@@@@@@@@@@@@@@*===#@@+
@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@+#@@+
@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@{RESET}"""

def header():
    print(ASCII_LOGO)
    print(f"{RED}🛡 ZEN SECURITY TOOL 🛡{RESET}")
    print(f"{WHITE}───────────────────────{RESET}")
    print(f"{WHITE}Version : {CYAN}1.0.0{RESET}")
    print(f"{WHITE}Creator : {RED}Zen{RESET}")
    print(f"{WHITE}Mode    : {YELLOW}Security Analyzer (Termux){RESET}")
    print(f"{WHITE}───────────────────────{RESET}\n")

def check_strength(password):
    score = 0
    checks = {
        "length": len(password) >= 10,
        "upper": bool(re.search(r"[A-Z]", password)),
        "digit": bool(re.search(r"\d", password)),
        "symbol": bool(re.search(r"[!@#$%^&*(),.?\":{{}}|<>]", password))
    }
    score = sum(checks.values()) + (1 if bool(re.search(r"[a-z]", password)) else 0)
    
    print(f"{CYAN}[🧠] 1. Password Strength Checker{RESET}")
    print(f"{WHITE}[🔑] Password: {'*' * len(password)}{RESET}\n")
    print(f"{WHITE}[📊] Strength Score: {score}/5{RESET}")
    
    if score == 5:
        print(f"{GREEN}[🟢] Status: STRONG PASSWORD{RESET}\n")
    elif score >= 3:
        print(f"{YELLOW}[🟡] Status: MEDIUM PASSWORD{RESET}\n")
    else:
        print(f"{RED}[🔴] Status: WEAK PASSWORD{RESET}\n")

    print(f"{WHITE}[📌] Detail:{RESET}")
    print(f"[{GREEN if checks['length'] else RED}{'✔' if checks['length'] else '❌'}{RESET}] Panjang cukup")
    print(f"[{GREEN if checks['upper'] else RED}{'✔' if checks['upper'] else '❌'}{RESET}] Ada huruf besar")
    print(f"[{GREEN if checks['digit'] else RED}{'✔' if checks['digit'] else '❌'}{RESET}] Ada angka")
    print(f"[{GREEN if checks['symbol'] else RED}{'✔' if checks['symbol'] else '❌'}{RESET}] Ada simbol")

    if score < 5:
        print(f"\n{CYAN}[💡] Saran:{RESET}")
        if not checks['length']: print("- Tambahkan panjang karakter")
        if not checks['symbol']: print("- Tambahkan karakter unik")
        print("- Hindari pola mudah ditebak")
    
    if score <= 2:
        print(f"\n{RED}[🚨] Risiko:{RESET}\n- Mudah di-hack\n- Rentan brute force")

def check_leak(password):
    print(f"\n{CYAN}[🧪] 2. Password Leak Checker{RESET}")
    print(f"{WHITE}[🔍] Checking password in breach database...{RESET}\n")
    
    sha1_pw = hashlib.sha1(password.encode('utf-8')).hexdigest().upper()
    prefix, suffix = sha1_pw[:5], sha1_pw[5:]
    
    try:
        res = requests.get(f"https://api.pwnedpasswords.com/range/{prefix}", timeout=10)
        hashes = (line.split(':') for line in res.text.splitlines())
        for h, count in hashes:
            if h == suffix:
                print(f"{RED}[🔴] RESULT: COMPROMISED{RESET}\n")
                print(f"{RED}[⚠️] Password ditemukan di kebocoran data:{RESET}")
                print(f"{WHITE}[📊] Terbaca: {int(count):,} kali{RESET}\n")
                print(f"{RED}[🚨] Risiko:{RESET}\n- Akun bisa diambil alih")
                print(f"\n{YELLOW}[💥] Tindakan:{RESET}\n- Ganti password SEGERA\n- Aktifkan 2FA")
                return
        
        print(f"{GREEN}[🟢] RESULT: SAFE{RESET}")
        print(f"{GREEN}[✅] Password TIDAK ditemukan dalam database kebocoran{RESET}")
    except:
        print(f"{RED}[❌] Gagal menghubungkan ke server API{RESET}")

if __name__ == "__main__":
    header()
    try:
        user_pass = input(f"{BOLD}{WHITE}Masukkan Password: {RESET}")
        print(f"{WHITE}───────────────────────{RESET}")
        check_strength(user_pass)
        check_leak(user_pass)
        print(f"\n{WHITE}───────────────────────{RESET}")
        print(f"{RED}Stay Safe, Zen.{RESET}")
    except KeyboardInterrupt:
        print(f"\n{RED}Exiting...{RESET}")
        sys.exit()
