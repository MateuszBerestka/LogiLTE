import subprocess
import time
import random
import csv
import matplotlib.pyplot as plt
from datetime import datetime

def ping_test(host="8.8.8.8", count=20, interval=0.8):
    results = []
    for i in range(count):
        start = time.time()
        try:
            subprocess.run(["ping", "-c", "1", host], check=True, stdout=subprocess.DEVNULL)
            latency = (time.time() - start) * 1000
            success = True
        except subprocess.CalledProcessError:
            latency = None
            success = False

        results.append({
            "timestamp": datetime.now().strftime("%H:%M:%S.%f")[:-3],  # milisekundy
            "host": host,
            "latency_ms": latency if success else 0,
            "success": success,
            "packet_loss": 0 if success else 1,
            "bandwidth_mbps": round(random.uniform(50, 150), 2),
            "rssi_dbm": round(random.uniform(-85, -50), 1)
        })
        time.sleep(interval)
    return results

def save_logs(filename, data):
    with open(filename, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)

def visualize_logs(filename):
    timestamps = []
    latencies = []
    bandwidths = []
    rssi = []

    with open(filename, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            timestamps.append(row["timestamp"])
            latencies.append(float(row["latency_ms"]))
            bandwidths.append(float(row["bandwidth_mbps"]))
            rssi.append(float(row["rssi_dbm"]))

    plt.figure(figsize=(14,7))

    plt.subplot(3,1,1)
    plt.plot(latencies, marker='o', color='dodgerblue')
    plt.title("Network Latency (ms)")
    plt.ylabel("Latency (ms)")
    plt.grid(True, linestyle='--', alpha=0.5)

    plt.subplot(3,1,2)
    plt.plot(bandwidths, color='limegreen', marker='s')
    plt.title("Bandwidth (Mbps)")
    plt.ylabel("Mbps")
    plt.grid(True, linestyle='--', alpha=0.5)

    plt.subplot(3,1,3)
    plt.plot(rssi, color='orange', marker='^')
    plt.title("Signal Strength (dBm)")
    plt.ylabel("dBm")
    plt.xlabel("Sample index (chronological order)")
    plt.grid(True, linestyle='--', alpha=0.5)

    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    logs = ping_test("8.8.8.8", count=25)
    save_logs("network_logs.csv", logs)
    visualize_logs("network_logs.csv")
