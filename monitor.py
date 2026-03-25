import psutil
import csv
import datetime
import time
import os

# ── Settings ──────────────────────────────────────
CPU_THRESHOLD = 85
RAM_THRESHOLD = 80
CHECK_INTERVAL = 5
LOG_FILE = "health_log.csv"

# ── Step 1: Read system metrics ───────────────────
def get_metrics():
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent
    net = psutil.net_io_counters()
    net_sent = round(net.bytes_sent / (1024 * 1024), 2)
    net_recv = round(net.bytes_recv / (1024 * 1024), 2)
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    return {
        "timestamp": timestamp,
        "cpu": cpu,
        "ram": ram,
        "disk": disk,
        "net_sent_mb": net_sent,
        "net_recv_mb": net_recv
    }

# ── Step 2: Log metrics to CSV ────────────────────
def log_metrics(metrics):
    file_exists = os.path.exists(LOG_FILE)

    with open(LOG_FILE, mode='a', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=metrics.keys())

        if not file_exists:
            writer.writeheader()

        writer.writerow(metrics)

# ── Step 3: Check thresholds & send Mac alert ─────
def send_alert(title, message):
    os.system(f"osascript -e 'display notification \"{message}\" with title \"{title}\"'")

def check_anomalies(metrics):
    alerts = []

    if metrics["cpu"] > CPU_THRESHOLD:
        alerts.append(f"CPU is at {metrics['cpu']}% — above {CPU_THRESHOLD}% threshold!")

    if metrics["ram"] > RAM_THRESHOLD:
        alerts.append(f"RAM is at {metrics['ram']}% — above {RAM_THRESHOLD}% threshold!")

    for alert in alerts:
        send_alert("System Health Monitor", alert)

    return alerts

# ── Step 4: Print live dashboard ──────────────────
def print_dashboard(metrics, alerts):
    os.system("clear")

    def status_bar(percent):
        filled = int(percent / 5)
        bar = "█" * filled + "░" * (20 - filled)
        return f"[{bar}] {percent}%"

    cpu_flag  = " 🚨 HIGH" if metrics["cpu"] > CPU_THRESHOLD else ""
    ram_flag  = " 🚨 HIGH" if metrics["ram"] > RAM_THRESHOLD else ""
    disk_flag = " ⚠️  HIGH" if metrics["disk"] > 90 else ""

    print("╔══════════════════════════════════════════════════════╗")
    print("║           🖥️  SYSTEM HEALTH MONITOR                  ║")
    print("╠══════════════════════════════════════════════════════╣")
    print(f"║  🕐 Time        : {metrics['timestamp']}          ║")
    print("╠══════════════════════════════════════════════════════╣")
    print(f"║  💻 CPU         : {status_bar(metrics['cpu'])}{cpu_flag:<10}║")
    print(f"║  🧠 RAM         : {status_bar(metrics['ram'])}{ram_flag:<10}║")
    print(f"║  💾 Disk        : {status_bar(metrics['disk'])}{disk_flag:<10}║")
    print("╠══════════════════════════════════════════════════════╣")
    print(f"║  📤 Net Sent    : {metrics['net_sent_mb']} MB{'':<25}║")
    print(f"║  📥 Net Recv    : {metrics['net_recv_mb']} MB{'':<25}║")
    print("╠══════════════════════════════════════════════════════╣")

    if alerts:
        print(f"║  🚨 STATUS      : ALERT SENT                         ║")
    else:
        print(f"║  ✅ STATUS      : All systems normal                  ║")

    print("╚══════════════════════════════════════════════════════╝")
    print(f"\n  Logging to {LOG_FILE} — refreshes every {CHECK_INTERVAL}s")
    print("  Press Ctrl+C to stop.\n")

# ── Main loop ─────────────────────────────────────
print("Starting System Health Monitor...")
time.sleep(1)

try:
    while True:
        metrics = get_metrics()
        log_metrics(metrics)
        alerts = check_anomalies(metrics)
        print_dashboard(metrics, alerts)
        time.sleep(CHECK_INTERVAL)

except KeyboardInterrupt:
    print("\n\n👋 Monitor stopped. Check health_log.csv for your full log.")
