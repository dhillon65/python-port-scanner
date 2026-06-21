# scanner.py

import sys
import time

from utils.port_scanner import scan_ports
from utils.file_handler import save_results


def main():
    if len(sys.argv) != 4:
        print("Usage: python scanner.py <host> <start_port> <end_port>")
        sys.exit(1)

    host = sys.argv[1]

    try:
        start_port = int(sys.argv[2])
        end_port = int(sys.argv[3])
    except ValueError:
        print("Ports must be integers.")
        sys.exit(1)

    print(f"\nScanning {host} from port {start_port} to {end_port}...")
    start_time = time.time()

    open_ports = scan_ports(host, start_port, end_port)

    elapsed_time = round(time.time() - start_time, 2)

    print("\n===== Scan Results =====")

    if open_ports:
        for port, service in open_ports:
            print(f"Port {port:<5} OPEN ({service})")
    else:
        print("No open ports found.")

    print(f"\nScan completed in {elapsed_time} seconds")

    save_results(host, open_ports)


if __name__ == "__main__":
    main()