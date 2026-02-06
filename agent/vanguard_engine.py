import os
import time
import hashlib
import psutil
import json
from datetime import datetime

class VanguardEngine:
    def __init__(self, watch_dir="./secure_assets"):
        # Fix: Use 'logs' relative to project root
        self.watch_dir = watch_dir
        self.log_path = "logs/vanguard_audit.json"
        self.registry = {}
        
        # Ensure directories exist
        os.makedirs(self.watch_dir, exist_ok=True)
        os.makedirs("logs", exist_ok=True)

    def get_hash(self, path):
        """Detection algorithm for file integrity."""
        hasher = hashlib.sha256()
        try:
            with open(path, 'rb') as f:
                for chunk in iter(lambda: f.read(4096), b""):
                    hasher.update(chunk)
            return hasher.hexdigest()
        except: return None

    def log_alert(self, event, metadata):
        """Data pipeline for SIEM ingestion."""
        alert = {
            "timestamp": datetime.now().isoformat(),
            "event": event,
            "details": metadata
        }
        with open(self.log_path, "a") as f:
            f.write(json.dumps(alert) + "\n")

    def start(self):
        print(f"[*] VANGUARD-Core Engine Active...")
        print(f"[*] Monitoring: {os.path.abspath(self.watch_dir)}")
        print("[*] Press Ctrl+C to stop the agent.")
        
        try:
            while True:
                # 1. Check for File Integrity (EDR/DLP Module)
                for root, _, files in os.walk(self.watch_dir):
                    for name in files:
                        path = os.path.join(root, name)
                        curr_hash = self.get_hash(path)
                        if path not in self.registry:
                            self.registry[path] = curr_hash
                        elif self.registry[path] != curr_hash:
                            print(f"[!] ALERT: File Tampering detected in {name}")
                            self.log_alert("FILE_TAMPERING", {"path": path})
                            self.registry[path] = curr_hash
                
                # 2. Check for Process Spikes (UEBA Module)
                for proc in psutil.process_iter(['pid', 'name', 'cpu_percent']):
                    if proc.info['cpu_percent'] > 90.0:
                        self.log_alert("SUSPICIOUS_RESOURCE_USAGE", proc.info)
                
                time.sleep(2) # Efficient polling
        except KeyboardInterrupt:
            print("\n[!] Shutting down VANGUARD Agent...")

if __name__ == "__main__":
    agent = VanguardEngine()
    agent.start()