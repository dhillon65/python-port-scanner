# utils/file_handler.py

import os
from datetime import datetime


RESULTS_DIR = "results"
RESULTS_FILE = "scan_results.txt"


def save_results(host, open_ports):
    """
    Save scan results to a text file.
    """

    os.makedirs(RESULTS_DIR, exist_ok=True)

    file_path = os.path.join(RESULTS_DIR, RESULTS_FILE)

    with open(file_path, "w", encoding="utf-8") as file:
        file.write("=" * 50 + "\n")
        file.write("PORT SCAN REPORT\n")
        file.write("=" * 50 + "\n")

        file.write(f"Target Host : {host}\n")
        file.write(
            f"Scan Time   : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
        )

        if open_ports:
            file.write("Open Ports:\n")
            file.write("-" * 50 + "\n")

            for port, service in open_ports:
                file.write(f"Port {port:<5} OPEN ({service})\n")
        else:
            file.write("No open ports found.\n")

        file.write("\n" + "=" * 50 + "\n")

    print(f"\nResults saved to: {file_path}")