import os
import sys
import time
import shutil
import glob
import zipfile
import hashlib
import json
import logging
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

# ANSI Colors for professional UI
RED = "\033[91m"
GREEN = "\033[92m"
BLUE = "\033[94m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
BOLD = "\033[1m"
RESET = "\033[0m"

# Configuration
ALERT_THRESHOLD = 2 
TIME_WINDOW = 5 

# Setup logging
current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(current_dir)
log_dir = os.path.join(project_root, "logs")
if not os.path.exists(log_dir):
    os.makedirs(log_dir)

logging.basicConfig(
    filename=os.path.join(log_dir, "defender.log"),
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def calculate_sha256(file_path):
    """Calculates SHA-256 hash of a file for integrity verification."""
    sha256_hash = hashlib.sha256()
    try:
        with open(file_path, "rb") as f:
            for byte_block in iter(lambda: f.read(4096), b""):
                sha256_hash.update(byte_block)
        return sha256_hash.hexdigest()
    except:
        return None

class RansomwareDetector(FileSystemEventHandler):
    def __init__(self, target_dir, vault_dir):
        self.target_dir = target_dir
        self.vault_dir = vault_dir
        self.locked_files = []
        self.recovery_in_progress = False

    def on_created(self, event):
        if self.recovery_in_progress or event.is_directory:
            return
        if event.src_path.endswith(".locked"):
            self.locked_files.append((event.src_path, time.time()))
            self.check_threat()
            
    def on_moved(self, event):
        if self.recovery_in_progress or event.is_directory:
            return
        if event.dest_path.endswith(".locked"):
            self.locked_files.append((event.dest_path, time.time()))
            self.check_threat()

    def check_threat(self):
        current_time = time.time()
        self.locked_files = [(path, t) for path, t in self.locked_files if current_time - t <= TIME_WINDOW]
        
        if len(self.locked_files) >= ALERT_THRESHOLD:
            logging.error(f"Ransomware attack detected! {len(self.locked_files)} files affected.")
            print("\n" + f"{RED}{BOLD}" + "="*60)
            print("ALERT: RANSOMWARE ATTACK DETECTED!")
            print("="*60 + f"{RESET}")
            print(f"{YELLOW}[DETECTION]{RESET} Identified {len(self.locked_files)} suspicious file renames.")
            self.initiate_recovery()

    def initiate_recovery(self):
        self.recovery_in_progress = True
        print(f"\n{BLUE}[DEFENDER]{RESET} Initiating Auto-Recovery Process...")
        
        # 1. Clean
        print(f"{BLUE}[DEFENDER]{RESET} [CLEANUP] Removing malicious files...")
        for root, _, files in os.walk(self.target_dir):
            for file in files:
                if file.endswith(".locked") or file == "README_TO_DECRYPT.txt":
                    file_path = os.path.join(root, file)
                    try:
                        os.remove(file_path)
                    except: pass
                        
        # 2. Find Backup
        list_of_backups = glob.glob(os.path.join(self.vault_dir, "*.zip"))
        if not list_of_backups:
            print(f"{RED}[CRITICAL]{RESET} No backups found in vault!")
            self.recovery_in_progress = False
            return
            
        latest_backup = max(list_of_backups, key=os.path.getctime)
        print(f"{BLUE}[DEFENDER]{RESET} [LOOKUP] Restoring from: {os.path.basename(latest_backup)}")
        
        # 3. Restore
        try:
            with zipfile.ZipFile(latest_backup, 'r') as zip_ref:
                zip_ref.extractall(self.target_dir)
            
            # 4. Integrity Verification
            self.verify_integrity()
            
        except Exception as e:
            print(f"{RED}[ERROR]{RESET} Recovery failed: {e}")
            logging.critical(f"Recovery failed: {e}")
            
        self.locked_files = []
        time.sleep(2) 
        self.recovery_in_progress = False

    def verify_integrity(self):
        print(f"{BLUE}[DEFENDER]{RESET} [INTEGRITY] Running Integrity Verification (SHA-256)...")
        manifest_path = os.path.join(self.vault_dir, "integrity_manifest.json")
        
        if not os.path.exists(manifest_path):
            print(f"{YELLOW}[WARNING]{RESET} Integrity manifest missing. Verification skipped.")
            return

        with open(manifest_path, "r") as f:
            manifest = json.load(f)

        mismatches = 0
        total = len(manifest)
        
        for rel_path, original_hash in manifest.items():
            full_path = os.path.join(self.target_dir, rel_path)
            current_hash = calculate_sha256(full_path)
            if current_hash != original_hash:
                mismatches += 1
        
        if mismatches == 0:
            print(f"{GREEN}{BOLD}[SUCCESS] RECOVERY SUCCESSFUL! System is secure.{RESET}")
            print(f"{GREEN}[VERIFIED]{RESET} All {total} files match the original security manifest.")
            logging.info("Recovery successful. All files verified.")
        else:
            print(f"{RED}[FAILED]{RESET} Integrity check failed for {mismatches} files!")
            logging.error(f"Integrity check failed for {mismatches} files.")

def start_monitoring():
    target_directory = os.path.join(project_root, "important_data")
    vault_directory = os.path.join(project_root, "secure_vault")
    
    print(f"\n{CYAN}{BOLD}--- GUARDIANSHIELD: CYBER SECURITY OPERATIONS CENTER ---{RESET}")
    print(f"{BLUE}[STATUS]{RESET} Active Monitoring: {target_directory}")
    print(f"{BLUE}[STATUS]{RESET} Waiting for threats...")
    
    event_handler = RansomwareDetector(target_directory, vault_directory)
    observer = Observer()
    observer.schedule(event_handler, target_directory, recursive=True)
    observer.start()
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()

if __name__ == "__main__":
    start_monitoring()
