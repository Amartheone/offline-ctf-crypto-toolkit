#!/usr/bin/env python3
# CTF Offline Crypto Toolkit - Powered by pycipher

import sys
import time
from pycipher import (
    Caesar,
    Atbash,
    Vigenere,
    Playfair,
    ColTrans,
    Beaufort,
    Autokey,
    Affine,
    Railfence,
)

GREEN = "\033[1;32m"
RESET = "\033[0m"

BANNER = r"""
╔════════════════════════════════════════════════════════════════════════╗
║   ██╗    ██╗███████╗██╗      ██████╗ ██████╗ ███╗   ███╗███████╗       ║
║   ██║    ██║██╔════╝██║     ██╔════╝██╔═══██╗████╗ ████║██╔════╝       ║
║   ██║ █╗ ██║█████╗  ██║     ██║     ██║   ██║██╔████╔██║█████╗         ║
║   ██║███╗██║██╔══╝  ██║     ██║     ██║   ██║██║╚██╔╝██║██╔══╝         ║
║   ╚███╔███╔╝███████╗███████╗╚██████╗╚██████╔╝██║ ╚═╝ ██║███████╗       ║
║    ╚══╝╚══╝ ╚══════╝╚══════╝ ╚═════╝ ╚═════╝ ╚═╝     ╚═╝╚══════╝       ║
╠════════════════════════════════════════════════════════════════════════╣
║  Operator: amartheone  |  Offline CTF Classical Crypto Toolkit         ║
╚════════════════════════════════════════════════════════════════════════╝
"""


def loading_bar(label="Loading ciphers", width=10, duration=3.0):
    step_delay = duration / width
    for i in range(1, width + 1):
        pct = int((i / width) * 100)
        if i < width:
            bar = "=" * (i - 1) + "." + " " * (width - i)
        else:
            bar = "=" * width
        sys.stdout.write(f"\r{GREEN}[{bar}] {pct}%  {label}...{RESET}")
        sys.stdout.flush()
        time.sleep(step_delay)
    print()


def main():
    print(f"{GREEN}{BANNER}{RESET}")
    loading_bar(label="Initializing offline crypto modules", width=10, duration=3.0)

    while True:
        print("\n" + "=" * 40)
        print("🛡️  CYSEC'S OFFLINE CTF CRYPTO TOOL 🛡️")
        print("=" * 40)
        print("1.  Caesar Cipher")
        print("2.  Atbash Cipher (No Key)")
        print("3.  Vigenère Cipher")
        print("4.  Playfair Cipher")
        print("5.  Row/Columnar Transposition")
        print("6.  Beaufort Cipher")
        print("7.  Double Transposition")
        print("8.  Autokey Cipher")
        print("9.  Affine Cipher")
        print("10. Rail Fence Cipher")
        print("0.  Exit")
        print("=" * 40)

        choice = input("Select a Cipher (0-10): ").strip()

        if choice == "0":
            print("Exiting toolkit. Good luck on the CTF!")
            sys.exit()

        if choice not in [str(i) for i in range(1, 11)]:
            print("Invalid choice. Try again.")
            continue

        mode = input("Encrypt (E) or Decrypt (D)?: ").strip().upper()
        if mode not in ["E", "D"]:
            print("Please enter 'E' or 'D'.")
            continue

        text = input("Enter Text: ").upper().replace(" ", "")

        try:
            if choice == "1":
                key = int(input("Enter Shift Key (Number): "))
                cipher = Caesar(key)

            elif choice == "2":
                cipher = Atbash()

            elif choice == "3":
                key = input("Enter Keyword: ").upper()
                cipher = Vigenere(key)

            elif choice == "4":
                key = input("Enter Keyword: ").upper()
                cipher = Playfair(key)

            elif choice == "5":
                key = input("Enter Keyword: ").upper()
                cipher = ColTrans(key)

            elif choice == "6":
                key = input("Enter Keyword: ").upper()
                cipher = Beaufort(key)

            elif choice == "7":
                key1 = input("Enter FIRST Keyword: ").upper()
                key2 = input("Enter SECOND Keyword: ").upper()
                if mode == "E":
                    step1 = ColTrans(key1).encipher(text)
                    print("\n[+] Result:", ColTrans(key2).encipher(step1))
                else:
                    step1 = ColTrans(key2).decipher(text)
                    print("\n[+] Result:", ColTrans(key1).decipher(step1))
                continue

            elif choice == "8":
                key = input("Enter Keyword: ").upper()
                cipher = Autokey(key)

            elif choice == "9":
                print("Affine requires two keys: a and b (e.g., E(x) = (ax + b) mod 26)")
                a = int(input("Enter key 'a' (Must be coprime with 26): "))
                b = int(input("Enter key 'b': "))
                cipher = Affine(a, b)

            elif choice == "10":
                key = int(input("Enter Number of Rails: "))
                cipher = Railfence(key)

            if mode == "E":
                print("\n[+] Result:", cipher.encipher(text))
            else:
                print("\n[+] Result:", cipher.decipher(text))

        except Exception as e:
            print(f"\n[!] Error executing cipher: {e}")
            print("Check your key formats (strings vs numbers) and try again.")


if __name__ == "__main__":
    main()