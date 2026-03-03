# Advanced Cybersecurity Simulation Kit
**Developer:** Ibrahim Korkut

This repository contains a modular Python-based cybersecurity toolkit developed for **educational purposes and security awareness**. It includes an advanced keylogger, a detection tool, and a defense mechanism to demonstrate how persistent threats operate and how to mitigate them.

## ⚠️ DISCLAIMER

**IMPORTANT: FOR EDUCATIONAL AND ETHICAL TESTING PURPOSES ONLY.**

This project is intended for security researchers, students, and professionals to understand the mechanics of information gathering and persistence techniques used by malicious software. 

- **Legal Use Only:** You may only use this software on systems you own or have explicit, written permission to test.
- **No Liability:** The developer (Ibrahim Korkut) assumes NO responsibility for any misuse, damage, or legal consequences caused by this software.
- **Ethical Guidelines:** Do not use this toolkit for any illegal activities or to infringe upon the privacy of others. 
- **Professional Responsibility:** Using such tools requires a high level of ethical responsibility. By downloading or using this code, you agree to these terms.

## Projects Included

### 1. Advanced Keylogger (`keylogger.py`)
A sophisticated Python script demonstrating modern malware techniques:
*   **Active Window Tracking:** Captures keystrokes along with the title of the application where they were typed.
*   **Polymorphic Features:** Uses dynamic XOR encryption for settings and library calls.
*   **Stealth Persistence:** Implements WMI (Windows Management Instrumentation) Event Filters to remain active after reboots.
*   **ADS Integration:** Hidden data storage using NTFS Alternate Data Streams (logs and screenshots are stored behind legitimate-looking files).
*   **Automated Exfiltration:** Periodically sends captured data via encrypted SMTP (Email) and takes periodic screenshots.
*   **Auto-dependency Management:** Automatically checks and installs required libraries (pynput, Pillow).

### 2. Security Analyzer / Detector (`detector.py`)
A defensive tool designed to hunt for the presence of the keylogger or similar threats:
*   Scans for suspicious NTFS Alternate Data Streams.
*   Audits WMI Event Subscriptions for non-standard persistence points.
*   Monitors privileged Python processes.
*   Performs static analysis to detect privilege escalation attempts.

### 3. Ultimate Defense System (`ultimate_defense.py`)
A neutralized tool to sanitize the system:
*   Terminates suspicious processes based on behavioral patterns.
*   Cleans malicious Registry keys and WMI filters.
*   Purges Alternate Data Streams from specified files.
*   Removes residual malware logs from AppData.

## Requirements
*   Python 3.x
*   Windows OS (for full feature demonstration)
*   Administrator Privileges (for persistence and deep tracking features)

## Installation & Setup
1. Clone the repository.
2. For the Keylogger, ensure you have configured your SMTP settings in the encoded fields (`E_RECV`, `E_PASS`).
3. Run `keylogger.py` as Administrator.

## License
Provided under the MIT License for educational use. See the disclaimer above.
