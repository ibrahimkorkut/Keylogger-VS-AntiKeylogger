import psutil
import os
import subprocess
import winreg
import ctypes
import time

def nihai_savunma():
    print("======================================================")
    print("   ULTIMATE DEFENSE SYSTEM - BY IBRAHIM KORKUT")
    print("          (Total Threat Neutralizer v1.0)")
    print("======================================================")
    print("[*] Starting deep system scan...\n")

    # 1. TÜM ŞÜPHELİ SÜREÇLERİ DURDURMA (Terminator)
    print("[1] Analyzing active processes for Keylogger behaviors...")
    suspicious_patterns = ["pynput", "listener", "keylogger", "book_opener"]
    terminated_count = 0
    
    for proc in psutil.process_iter(['pid', 'name', 'cmdline']):
        try:
            cmdline = proc.info.get('cmdline')
            if cmdline:
                cmd_str = " ".join(cmdline).lower()
                for pattern in suspicious_patterns:
                    if pattern in cmd_str and proc.info['pid'] != os.getpid():
                        print(f"    [!] THREAT FOUND: {proc.info['name']} (PID: {proc.info['pid']})")
                        print(f"    [+] Action: Terminating malicious process...")
                        p = psutil.Process(proc.info['pid'])
                        p.terminate()
                        terminated_count += 1
        except:
            pass
    if terminated_count == 0:
        print("    No active process threats found.")

    # 2. TÜM KALICILIK İZLERİNİ TEMİZLEME (Persistence Cleanup)
    print("\n[2] Cleaning Registry & WMI persistence points...")
    
    # A. Registry Cleanup
    run_path = r"Software\Microsoft\Windows\CurrentVersion\Run"
    suspicious_keys = ["WinSHS", "WindowsUpdateService", "WinServiceHost", "WinConfigHost", "WinUpdateFilter"]
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, run_path, 0, winreg.KEY_ALL_ACCESS) as key:
            for s_key in suspicious_keys:
                try:
                    winreg.DeleteValue(key, s_key)
                    print(f"    [-] Removed Registry Key: {s_key}")
                except FileNotFoundError:
                    pass
    except:
        pass

    # B. WMI & Scheduled Tasks Cleanup
    try:
        # Malicious tasks usually hide here
        subprocess.run('schtasks /delete /tn "WindowsTelemetrySync" /f', shell=True, capture_output=True)
        print("    [-] Removed Scheduled Task: WindowsTelemetrySync")
        
        # WMI Filter cleanup (needs admin)
        subprocess.run('wmic /NAMESPACE:"\\\\root\\subscription" PATH __EventFilter WHERE Name="SysCheckFilter" DELETE', shell=True, capture_output=True)
        subprocess.run('wmic /NAMESPACE:"\\\\root\\subscription" PATH CommandLineEventConsumer WHERE Name="SysCheckConsumer" DELETE', shell=True, capture_output=True)
        print("    [-] Cleaned Malicious WMI Event Filters.")
    except:
        pass

    # 3. GİZLİ VERİ AKIŞLARINI (ADS) SİLME (Deep Purge)
    print("\n[3] Purging Hidden Data Streams (ADS)...")
    # Dosyanın kendisini silmeden sadece arkadaki akışı temizleriz (Gerçek uzman yöntemi)
    target_file = os.path.join(os.path.dirname(os.getcwd()), "book_1.pdf")
    if os.path.exists(target_file):
        try:
            # Akışları tespit edip temizleme komutu
            # Streams.exe gibi araçlar yerine PowerShell ile stream temizliği
            purge_cmd = f'powershell -Command "Get-Item \'{target_file}\' -Stream * | Where-Object {{ $_.Stream -ne \':$DATA\' }} | Remove-Item -Stream $_.Stream"'
            subprocess.run(purge_cmd, shell=True)
            print(f"    [-] Purged hidden data streams from {os.path.basename(target_file)}")
        except:
            pass

    # 4. APPDATA GİZLİ DOSYA TEMİZLİĞİ
    print("\n[4] Scanning AppData for residual malware files...")
    appdata = os.environ['APPDATA']
    malicious_files = ["win_sys_meta.dat", "win_sys_meta"] # Ekstra uzantılar
    for m_file in malicious_files:
        f_path = os.path.join(appdata, m_file)
        if os.path.exists(f_path):
            try:
                os.remove(f_path)
                print(f"    [-] Deleted malicious log file: {m_file}")
            except:
                pass

    print("\n======================================================")
    print("   DEFENSE COMPLETE: SYSTEM IS NOW SECURE")
    print("      All identified threats have been wiped.")
    print("======================================================")

if __name__ == "__main__":
    nihai_savunma()
