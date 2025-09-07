#!/usr/bin/env python3
"""
Password Manager CLI
Author: Hewad Rustom

Description:
A simple password manager with master password authentication,
add/search/update/delete credentials, and JSON-based storage.
Passwords are base64 encoded for demo purposes.
"""

import json
import os
import base64
import hashlib
from getpass import getpass

VAULT_FILE = "vault.json"
MASTER_HASH = hashlib.sha256("1234".encode()).hexdigest()  # Default master password = 1234


# ---------------- Utility Functions ----------------
def load_vault():
    if os.path.exists(VAULT_FILE):
        with open(VAULT_FILE, "r") as f:
            return json.load(f)
    return {}


def save_vault(data):
    with open(VAULT_FILE, "w") as f:
        json.dump(data, f, indent=4)


def encode_password(password: str) -> str:
    return base64.b64encode(password.encode()).decode()


def decode_password(encoded: str) -> str:
    return base64.b64decode(encoded.encode()).decode()


# ---------------- Main Functions ----------------
def add_entry(vault):
    site = input("Enter site name: ").lower()
    username = input("Enter username: ")
    password = getpass("Enter password: ")

    vault[site] = {
        "username": username,
        "password": encode_password(password)
    }
    save_vault(vault)
    print(f"✅ Entry for '{site}' saved.")


def search_entry(vault):
    site = input("Enter site to search: ").lower()
    if site in vault:
        print(f"🔎 Found: {site}")
        print(f"Username: {vault[site]['username']}")
        show = input("Show password? (y/n): ").lower()
        if show == "y":
            print(f"Password: {decode_password(vault[site]['password'])}")
    else:
        print("❌ No entry found.")


def update_entry(vault):
    site = input("Enter site to update: ").lower()
    if site in vault:
        username = input(f"Enter new username [{vault[site]['username']}]: ") or vault[site]['username']
        password = getpass("Enter new password (leave blank to keep current): ")
        if password:
            vault[site]['password'] = encode_password(password)
        vault[site]['username'] = username
        save_vault(vault)
        print("✅ Entry updated.")
    else:
        print("❌ No entry found.")


def delete_entry(vault):
    site = input("Enter site to delete: ").lower()
    if site in vault:
        del vault[site]
        save_vault(vault)
        print(f"🗑️ Entry for '{site}' deleted.")
    else:
        print("❌ No entry found.")


def list_entries(vault):
    if not vault:
        print("📂 No entries saved.")
        return
    print("\n--- Saved Entries ---")
    for site, creds in vault.items():
        print(f"{site} -> {creds['username']}")


# ---------------- Main Program ----------------
def main():
    print("🔑 Welcome to the Password Manager CLI")

    # Master password check
    master = getpass("Enter master password: ")
    if hashlib.sha256(master.encode()).hexdigest() != MASTER_HASH:
        print("❌ Wrong master password!")
        return

    vault = load_vault()

    while True:
        print("\n=== MENU ===")
        print("1) Add entry")
        print("2) Search entry")
        print("3) Update entry")
        print("4) Delete entry")
        print("5) List all entries")
        print("0) Exit")

        choice = input("Choose: ")

        if choice == "1":
            add_entry(vault)
        elif choice == "2":
            search_entry(vault)
        elif choice == "3":
            update_entry(vault)
        elif choice == "4":
            delete_entry(vault)
        elif choice == "5":
            list_entries(vault)
        elif choice == "0":
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid option.")


if __name__ == "__main__":
    main()
