# ARRIS: Automated Ransomware Response & Integrity System
## SENG 473 - Information Security Final Project

### 🛡️ Team: TrustGuardians
*   **Mustafa Berkay KARAGÖZ** - 220208010
*   **Şeyma BAYRAM** - 220208045
*   **Kerim TAŞKIN** - 220208927

---

## 📌 Technical Description
**ARRIS (Automated Ransomware Response & Integrity System)** is a sophisticated cybersecurity framework designed to mitigate the impact of ransomware through real-time heuristic monitoring and verified cryptographic restoration. Unlike traditional passive backup systems, ARRIS operates as a proactive **Cyber Security Operations Center (CSOC)** engine that bridges the gap between threat detection and disaster recovery.

The system utilizes an **Event-Driven Architecture (EDA)** powered by the `watchdog` API to monitor file system I/O patterns. Upon detecting anomalous high-frequency file modifications (indicative of symmetric encryption payloads), the **Autonomous Mitigation Engine** triggers an immediate isolation and restoration sequence.

## 🚀 Key Technical Pillars
*   **Cryptographic Integrity (SHA-256 Manifesting)**: Every data snapshot is indexed with a JSON-based hash manifest. This ensures that the recovery process is not just a restoration of data, but a verification of bit-for-bit authenticity against pre-attack states.
*   **Heuristic Detection Logic**: A time-window based alert threshold prevents false positives while ensuring rapid response (sub-second) to multi-threaded encryption attacks.
*   **Automated Forensic Logging**: All system states are recorded in an audit-ready log format, providing full traceability for post-incident reporting.
*   **Autonomous Remediation**: Automatically identifies and removes malicious ransom notes and encrypted file variants before restoring original data.

## 📂 System Architecture
```text
.
├── attacker/
│   └── ransomware.py        # Symmetric encryption payload simulation
├── defender/
│   ├── backup_service.py     # Secure snapshot & SHA-256 manifest generator
│   └── monitor_and_recover.py # Real-time EDA detection & verified recovery engine
├── important_data/           # Protected Data Volume (Target)
├── secure_vault/             # Isolated storage for snapshots & manifests
└── logs/                     # Forensic audit trails
```

## 🛠️ Deployment & Execution

1. **Environmental Setup**:
   ```bash
   pip install cryptography watchdog
   ```

2. **Phase 1: Snapshot Generation**:
   ```bash
   python3 defender/backup_service.py
   ```

3. **Phase 2: CSOC Monitoring**:
   ```bash
   python3 defender/monitor_and_recover.py
   ```

4. **Phase 3: Attack Simulation** (In a secondary terminal):
   ```bash
   python3 attacker/ransomware.py
   ```

---
© 2026 TrustGuardians - All Rights Reserved
