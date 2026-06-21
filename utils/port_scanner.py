# utils/port_scanner.py

import socket
from concurrent.futures import ThreadPoolExecutor, as_completed


MAX_THREADS = 100


def scan_port(host, port):
    """
    Scan a single TCP port.
    Returns (port, service_name) if open, otherwise None.
    """
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(1)

            result = sock.connect_ex((host, port))

            if result == 0:
                try:
                    service = socket.getservbyport(port)
                except OSError:
                    service = "Unknown Service"

                return port, service

    except Exception:
        pass

    return None


def scan_ports(host, start_port, end_port):
    """
    Scan a range of ports using a thread pool.
    Returns a list of open ports.
    """
    open_ports = []

    with ThreadPoolExecutor(max_workers=MAX_THREADS) as executor:
        futures = {
            executor.submit(scan_port, host, port): port
            for port in range(start_port, end_port + 1)
        }

        for future in as_completed(futures):
            result = future.result()

            if result:
                open_ports.append(result)

    open_ports.sort(key=lambda x: x[0])

    return open_ports