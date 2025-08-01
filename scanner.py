import os
import subprocess
from termcolor import cprint

def get_interface():
    try:
        output = subprocess.check_output("iw dev | awk '$1==\"Interface\"{print $2}'", shell=True)
        return output.decode().strip()
    except:
        return None

def scan_wifi(interface):
    cprint(f"\n[+] Scanning WiFi networks on {interface}...", "cyan")
    scan_result = subprocess.check_output(f"sudo iwlist {interface} scan", shell=True).decode()
    networks = scan_result.split("Cell ")
    
    for net in networks[1:]:
        ssid = get_value(net, 'ESSID:"', '"')
        quality = get_value(net, "Quality=", " ")
        encryption = "WPA/WPA2" if "WPA" in net else "WEP" if "WEP" in net else "Open"
        address = get_value(net, "Address: ", "\n")

        cprint(f"\n📶 SSID: {ssid}", "green")
        print(f"🔒 Security: {encryption}")
        print(f"🆔 BSSID (MAC): {address}")
        print(f"📶 Signal Quality: {quality}")

def get_value(data, start, end):
    try:
        return data.split(start)[1].split(end)[0]
    except:
        return "N/A"

if __name__ == "__main__":
    cprint("=== WiFiSecScanner by Sudais Ahmad Durani ===", "yellow", attrs=["bold"])
    iface = get_interface()
    if iface:
        scan_wifi(iface)
    else:
        cprint("[-] Could not detect wireless interface.", "red")

