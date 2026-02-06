import os

BLOCKED_FILE = "blocked_ips.txt"

def block_ip(ip):
    """
    Simulates blocking an IP by adding it to a local 'firewall' list.
    In a real production environment, this would execute a system command
    to update the server's actual firewall (iptables/pf/ufw).
    """
    if not is_blocked(ip):
        with open(BLOCKED_FILE, "a") as f:
            f.write(f"{ip}\n")
        print(f"🛡️ [FIREWALL] IP {ip} added to BLOCK list. Future requests from this IP will be dropped.")
        return True
    return False

def is_blocked(ip):
    """
    Checks if an IP is currently in our simulated block list.
    """
    if not os.path.exists(BLOCKED_FILE):
        return False
    
    with open(BLOCKED_FILE, "r") as f:
        blocked_ips = f.read().splitlines()
        return ip in blocked_ips

def clear_firewall():
    """
    Utility to clear the block list (reset the simulation).
    """
    if os.path.exists(BLOCKED_FILE):
        os.remove(BLOCKED_FILE)
        print("🛡️ [FIREWALL] Block list cleared.")
