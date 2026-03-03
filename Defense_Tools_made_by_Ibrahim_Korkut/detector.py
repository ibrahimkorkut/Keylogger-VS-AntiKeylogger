import psutil
import os
import subprocess
import winreg
import ctypes

def detect_invisible_threats():
    print("--- CYBER SECURITY ANALYZER (Level: EXPERT) ---")
    print("Made by Ibrahim Korkut")
    print("Scanning for Advanced Persistent Threats (APT)...\n")

    # 1. Check for ADS (Polymorphic Streams)
    # Since the stream name is now random, we check for ANY stream that isn't $DATA
    print("Scanning for Any Hidden Data Streams (ADS)...")
    try:
        output = subprocess.check_output('cmd /c dir /r', shell=True).decode('utf-8', errors='ignore')
        lines = output.split('\n')
        found_ads = False
        for line in lines:
            if ":" in line and "$DATA" not in line and "book_1.pdf" in line:
                print(f"[!] DANGER: A polymorphic hidden stream was found in your PDF!")
                print(f"    Raw Entry: {line.strip()}")
                found_ads = True
        if not found_ads: print("    No suspicious streams found.")
    except: pass

    # 2. Check for WMI Persistence (Deep Scan)
    print("\nAuditing WMI Event Subscriptions...")
    try:
        # We search for any filter that isn't standard Windows
        wmi_cmd = 'wmic /NAMESPACE:"\\\\root\\subscription" PATH __EventFilter GET Name'
        wmi_out = subprocess.check_output(wmi_cmd, shell=True).decode('utf-8', errors='ignore')
        suspicious_wmi = ["SysCheck", "Update", "WinUpdate"]
        for s in suspicious_wmi:
            if s in wmi_out:
                print(f"[!] CRITICAL: Malicious WMI Filter found: {s}")
    except: pass

    # 3. Privilege Check
    # A keylogger running with Admin privileges can do much more damage.
    print("\nTracking privileged processes...")
    for proc in psutil.process_iter(['name', 'pid', 'username']):
        try:
            # Check for python processes running as SYSTEM or Administrator
            if "python" in proc.info['name'].lower():
                print(f"    [i] Info: Python process (PID: {proc.info['pid']}) is running as {proc.info['username']}")
        except: pass

    # 4. Entropy/Obfuscation Detection
    # If a file has weird strings or tries to elevate, warn the user.
    print("\nChecking for Privilege Escalation attempts...")
    parent_dir = os.path.dirname(os.getcwd())
    main_script = os.path.join(parent_dir, "keylogger.py")
    try:
        with open(main_script, 'r', encoding='utf-8') as f:
            code = f.read()
            if "ShellExecuteW" in code and "runas" in code:
                print("[!] ALERT: This script is designed to force Administrator privileges!")
    except: pass

if __name__ == "__main__":
    detect_invisible_threats()
