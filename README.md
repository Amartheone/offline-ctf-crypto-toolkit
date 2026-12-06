# Offline CTF Classical Crypto Toolkit (`master_crypto.py`)

An interactive command-line classical cryptography toolkit built in Python with [`pycipher`](https://github.com/jameslyons/pycipher) for offline Capture The Flag (CTF) challenges and cryptography practice.

## Overview

`master_crypto.py` provides an interactive terminal menu for encrypting and decrypting text across ten classical cipher workflows without requiring an internet connection during challenge solving. On launch, it displays a `WELCOME` banner with operator details and an animated initialization progress bar before entering the main cipher loop.

## Supported Options

1. **Caesar Cipher** — Shift cipher using an integer shift key
2. **Atbash Cipher** — Substitution cipher requiring no key
3. **Vigenère Cipher** — Polyalphabetic cipher using a keyword
4. **Playfair Cipher** — Digraph substitution cipher using a keyword
5. **Row/Columnar Transposition** — Columnar transposition using a keyword
6. **Beaufort Cipher** — Polyalphabetic cipher using a keyword
7. **Double Transposition** — Two-stage columnar transposition using two sequential keywords
8. **Autokey Cipher** — Keystream cipher seeded with a keyword
9. **Affine Cipher** — Modular linear cipher using integer keys `a` (coprime with `26`) and `b`
10. **Rail Fence Cipher** — Zig-zag rail transposition using a rail count
0. **Exit** — Exits the interactive session cleanly

## Terminal Walkthrough

### Startup Banner & Module Initialization
Shows the `WELCOME` header, operator tagline, and animated progress bar as the toolkit initializes[cite: 16].

![Startup Banner and Loading Bar](img1.png)

### Cipher Execution & Clean Exit
Shows `100%` initialization, the main cipher selection menu, a sample Caesar cipher encryption (`Anony` with shift `2` producing `CPQPA`), re-display of the menu, and exiting via option `0`[cite: 17].

![Cipher Menu, Caesar Encryption Example, and Exit](img2.png)

## Setup & Usage

### Prerequisites
- Python 3.13+
- `pycipher` library

### Installation

```bash
git clone <your-repository-url>
cd ctf_crypto
python3.13 -m venv crypto_env
source crypto_env/bin/activate
pip install pycipher