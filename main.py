from monitor import follow
from detector import detect_sqli, detect_xss, detect_traversal
from parser import parse_line
from reporter import save_to_csv
from firewall import block_ip, is_blocked

def main_loop():
    """
    Main monitoring loop.
    1. Initialize the Log Monitor.
    2. Initialize the Threat Detector/Firewall.
    3. Loop through new log lines.
    4. Guard: Drop logs from already blocked IPs.
    5. Check for new threats.
    6. Action: Block IP and report if threat found.
    """
    print("Starting LogScan IPS - Active Log Monitoring & Firewall...")
    
    log_file_path = "access.log"
    
    try:
        with open(log_file_path, "r") as f:
            print(f"Monitoring {log_file_path} for new entries...")
            for line in follow(f):
                log_dict = parse_line(line)
                
                if log_dict:
                    client_ip = log_dict.get('ip')
                    
                    # 🛡️ Step 1: Check if this IP is already blocked
                    if is_blocked(client_ip):
                        print(f"🔇 [FIREWALL] Dropped request from BLOCKED IP: {client_ip}")
                        continue

                    # 🔍 Step 2: Analyze for new threats
                    threats = []
                    if detect_sqli(log_dict):
                        threats.append("SQLI")
                    if detect_xss(log_dict):
                        threats.append("XSS")
                    if detect_traversal(log_dict):
                        threats.append("TRAVERSAL")
                        
                    # ⚡ Step 3: Take Action
                    if threats:
                        print(f"🚨 THREAT DETECTED: {', '.join(threats)} from IP: {client_ip}")
                        print(f"   Request: {log_dict.get('request')}")
                        
                        # Save the report
                        save_to_csv(log_dict, threats)
                        
                        # 🚫 BLOCK the IP in the firewall
                        block_ip(client_ip)
                    else:
                        # Optional: Log safe traffic
                        # print(f"✅ Safe: {client_ip}")
                        pass
                        
    except FileNotFoundError:
        print(f"Error: {log_file_path} not found. Please ensure the file exists.")
    except KeyboardInterrupt:
        print("\nStopping Sentinel Log Monitor...")

if __name__ == "__main__":
    main_loop()
