🛡️ Password Manager
Password Manager is a professional-grade, locally-hosted password manager built with Python 3 and PySide6. It features industry-standard AES-256 encryption to ensure your credentials never leave your machine in plain text.

🌟 Key Features
Military-Grade Encryption: Uses the cryptography library to implement AES-256 (Fernet) encryption.

Zero-Knowledge Architecture: Credentials are encrypted locally using a key derived from your Master Password (PBKDF2).

Live Database Inspector: A built-in "Matrix-style" terminal view to see the raw encrypted hashes stored in the JSON database.

Full CRUD Support: Add, View (Decrypt), Search, and Delete entries with a single click.

Professional Dark Theme: A high-contrast, security-focused UI designed for readability and focus.

🚀 Quick Start
1. Prerequisites
Ensure you have Python 3.10+ installed.

2. Installation
Navigate to the root directory and set up your environment:

Bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
.\venv\Scripts\activate
# Activate (Mac/Linux)
source venv/bin/activate

# Install requirements
pip install -r requirements.txt
3. Running the App
Bash
python run_vault.py
🔒 Security Specifications
KDF (Key Derivation Function): PBKDF2 with HMAC-SHA256.

Encryption Algorithm: AES-256 in CBC mode.

Data Serialization: Encrypted JSON blobs stored in a .bin file.

UI Protection: Password fields use EchoMode.Password to prevent screen scraping.

🛠️ Usage
Add: Enter a service name (e.g., 'GitHub') and a password. Click Encrypt & Save.

Monitor: Watch the "Database Live View" update with the new encrypted hash.

View: Select a service from the list and click View Decrypted to reveal the password in a secure popup.

Clean: Select an old entry and hit Delete to permanently remove it from the disk.

⚠️ Disclaimer
This tool is for educational use and personal credential management. Always keep a backup of your vault_data.bin file. If you lose your Master Password, the data cannot be recovered due to the nature of AES encryption.
