from pathlib import Path
from src.config.settings import settings
from src.services.storage_service import storage_service

if __name__ == "__main__":
    # This ensures storage directories and index file exist.
    print(f"Storage directory: {settings.storage_dir}")
    record = storage_service.get_document("test")
    print("Storage initialized.")

