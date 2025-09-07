# 🔐 Password Manager (Python CLI)

A simple command-line password manager with a master password login,  
add/search/update/delete entries, and secure JSON storage.

---

## 🚀 Features
- Master password authentication (default = **1234**)
- Add new credentials (site, username, password)
- Search credentials by site name
- Update or delete saved entries
- List all saved credentials
- Reveal a single password on demand
- Persistent storage in `vault.json`
- Passwords stored with **Base64 encoding** (demo purpose, can be swapped for real crypto)

---

## 🛠️ How to Run
```bash
python password_manager.py
🔑 Welcome to the Password Manager CLI
Enter master password: ****

=== MENU ===
1) Add entry
2) Search entry
3) Update entry
4) Delete entry
5) List all entries
0) Exit
Choose: 1
Enter site name: github
Enter username: hewad
Enter password: ****
✅ Entry for 'github' saved.
