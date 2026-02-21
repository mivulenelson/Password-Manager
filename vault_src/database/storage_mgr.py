import json
import os

class StorageManager:
    def __init__(self, filepath="vault_data.bin"):
        self.filepath = filepath

    def save_vault(self, encrypted_data: dict):
        """Saves the dictionary of encrypted credentials to disk."""
        with open(self.filepath, "w") as f:
            json.dump(encrypted_data, f)

    def load_vault(self) -> dict:
        """Loads the data from disk. Returns an empty dict if file doesn't exist."""
        if not os.path.exists(self.filepath):
            return {}
        try:
            with open(self.filepath, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return {}