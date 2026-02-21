import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from vault_src.gui.dashboard import Dashboard
from vault_src.security.hasher import derive_key
from vault_src.security.encryptor import VaultEncryptor
from vault_src.database.storage_mgr import StorageManager # Import the manager

class SecureVaultApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("SecureVault Pro")
        self.setFixedSize(450, 600)

        # 1. Setup Security
        # In a real app, you would use a real master password and unique salt
        salt = b'constant_salt_for_demo' 
        key = derive_key("master123", salt)
        
        # 2. Setup Storage (The fix for your AttributeError)
        self.storage_manager = StorageManager()
        
        # 3. Setup GUI with both the encryptor and the storage object
        self.dashboard = Dashboard(VaultEncryptor(key), self.storage_manager)
        self.setCentralWidget(self.dashboard)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = SecureVaultApp()
    window.show()
    sys.exit(app.exec())