import os
import shutil
import datetime
import hashlib
import json
import logging

# ANSI Colors for professional UI
GREEN = "\033[92m"
BLUE = "\033[94m"
YELLOW = "\033[93m"
RESET = "\033[0m"

# Setup paths
current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(current_dir)
log_dir = os.path.join(project_root, "logs")

if not os.path.exists(log_dir):
    os.makedirs(log_dir)

# Setup logging
logging.basicConfig(
    filename=os.path.join(log_dir, "defender.log"),
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def calculate_sha256(file_path):
    """Calculates SHA-256 hash of a file for integrity verification."""
    sha256_hash = hashlib.sha256()
    with open(file_path, "rb") as f:
        for byte_block in iter(lambda: f.read(4096), b""):
            sha256_hash.update(byte_block)
    return sha256_hash.hexdigest()

def create_secure_backup():
    """Takes a secure snapshot of important_data and stores it in secure_vault with integrity manifest."""
    print(f"{BLUE}[BACKUP SERVICE]{RESET} Starting secure backup process...")
    logging.info("Backup process initiated.")
    
    source_dir = os.path.join(project_root, "important_data")
    vault_dir = os.path.join(project_root, "secure_vault")
    
    if not os.path.exists(source_dir):
        print(f"{YELLOW}[WARNING]{RESET} Source directory {source_dir} not found.")
        logging.warning(f"Source directory {source_dir} not found.")
        return None
        
    if not os.path.exists(vault_dir):
        os.makedirs(vault_dir)

    # 1. Create Integrity Manifest (Hashing)
    print(f"{BLUE}[BACKUP SERVICE]{RESET} Generating SHA-256 integrity manifest...")
    manifest = {}
    for root, _, files in os.walk(source_dir):
        for file in files:
            full_path = os.path.join(root, file)
            rel_path = os.path.relpath(full_path, source_dir)
            manifest[rel_path] = calculate_sha256(full_path)
            
    manifest_path = os.path.join(vault_dir, "integrity_manifest.json")
    with open(manifest_path, "w") as f:
        json.dump(manifest, f, indent=4)
    
    # 2. Create Timestamped Backup
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_filename = f"snapshot_{timestamp}"
    backup_path = os.path.join(vault_dir, backup_filename)
    
    print(f"{BLUE}[BACKUP SERVICE]{RESET} Archiving data to {vault_dir}...")
    shutil.make_archive(backup_path, 'zip', source_dir)
    
    final_backup_path = backup_path + ".zip"
    print(f"{GREEN}[SUCCESS] Backup completed successfully!{RESET}")
    print(f"{BLUE}[INFO]{RESET} Manifest created with {len(manifest)} file hashes.")
    logging.info(f"Backup completed: {final_backup_path} | Files hashed: {len(manifest)}")
    
    return final_backup_path

if __name__ == "__main__":
    create_secure_backup()
