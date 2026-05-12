# GuardianShield: Automated Ransomware Response System
## SENG 473 - Information Security Final Project

### 🛡️ Team: TrustGuardians
*   **Mustafa Berkay KARAGÖZ** - 220208010
*   **Şeyma BAYRAM** - 220208045
*   **Kerim TAŞKIN** - 220208927

---

## 📌 Project Overview
**GuardianShield** is a proactive defense mechanism against ransomware attacks. It features a dual-component architecture consisting of a **Simulated Ransomware (Attacker)** and an **Automated Response System (Defender)**.

The core objective is to detect encryption-based threats in real-time and restore data integrity using secure backups verified by SHA-256 hashing, eliminating the need to pay any ransom.

## 🚀 Key Features
*   **Real-time Threat Detection**: Uses `watchdog` to monitor file system events and identify rapid unauthorized encryption.
*   **Automated Recovery**: Instantly removes malicious files and restores data from a secure vault.
*   **Integrity Verification**: Employs SHA-256 hashing to verify that restored data is bit-for-bit identical to the original.
*   **Audit Logging**: Detailed security event logging for forensic analysis.
*   **Professional UI**: Enhanced terminal interface for security operation visibility.

## 📂 Project Structure
```text
.
├── attacker/
│   └── ransomware.py        # Controlled encryption simulation
├── defender/
│   ├── backup_service.py     # Secure backup & hash generation
│   └── monitor_and_recover.py # Real-time detection & verified recovery
├── important_data/           # Target directory containing critical business data
├── secure_vault/             # Protected storage for backups and manifests
└── logs/                     # Audit logs for security events
```

## 🛠️ Installation & Usage

1. **Install dependencies**:
   ```bash
   pip install cryptography watchdog
   ```

2. **Run Secure Backup**:
   ```bash
   python3 defender/backup_service.py
   ```

3. **Start Monitoring**:
   ```bash
   python3 defender/monitor_and_recover.py
   ```

4. **Simulate Attack** (in a separate terminal):
   ```bash
   python3 attacker/ransomware.py
   ```

---
© 2026 TrustGuardians - All Rights Reserved
