import json
import os
import pandas as pd
import matplotlib.pyplot as plt

def run_vanguard_siem():
    # Path logic to ensure it finds the logs folder from the analytics directory
    log_path = os.path.join(os.path.dirname(__file__), '..', 'logs', 'vanguard_audit.json')
    
    alerts = []
    try:
        with open(log_path, "r") as f:
            for line in f:
                alerts.append(json.loads(line))
        
        df = pd.DataFrame(alerts)
        if df.empty:
            print("[!] SIEM Pipeline: No security events found in logs.")
            return

        # Data Modeling: Group events by type (EDR vs UEBA)
        event_counts = df['event'].value_counts()

        # Dashboard Visualization (Professional Styling)
        plt.style.use('ggplot')
        ax = event_counts.plot(kind='bar', color=['#1f77b4', '#d62728'])
        plt.title("VANGUARD-Core: Threat Intelligence Dashboard", fontsize=14)
        plt.xlabel("Security Module Alerts", fontsize=12)
        plt.ylabel("Incident Frequency", fontsize=12)
        plt.xticks(rotation=0)
        
        print("[*] SIEM Dashboard generated successfully.")
        plt.tight_layout()
        plt.show()

    except FileNotFoundError:
        print(f"[!] Critical Error: Log pipeline missing at {log_path}")

if __name__ == "__main__":
    run_vanguard_siem()