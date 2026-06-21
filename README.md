# Python Port Scanner

A safe and educational TCP port scanner built with Python.

This project scans a target host for open TCP ports within a specified range. It demonstrates networking fundamentals, socket programming, multi-threading, file handling, and command-line automation.

> **Important:** Only scan systems that you own or have explicit permission to test.

---

## Features

* Scan a single host or IP address
* Custom port range scanning
* Multi-threaded scanning for improved performance
* Service name detection
* Save scan results to a file
* Scan duration tracking
* Clean command-line interface

---

## Project Structure

```text
python-port-scanner/
│
├── scanner.py
├── requirements.txt
├── README.md
│
├── results/
│   └── scan_results.txt
│
└── utils/
    ├── __init__.py
    ├── port_scanner.py
    └── file_handler.py
```

---

## Requirements

* Python 3.8 or higher

No external dependencies are required.

---

## Installation

Clone the repository:

```bash
git clone https://github.com/dhillon65/python-port-scanner.git
```

Navigate to the project directory:

```bash
cd python-port-scanner
```

---

## Usage

Run the scanner from the command line:

```bash
python scanner.py <host> <start_port> <end_port>
```

### Example

```bash
python scanner.py 127.0.0.1 1 1000
```

Another example:

```bash
python scanner.py localhost 20 500
```

---

## Example Output

```text
Scanning 127.0.0.1 from port 1 to 1000...

===== Scan Results =====

Port 22    OPEN (ssh)
Port 80    OPEN (http)
Port 443   OPEN (https)

Scan completed in 2.15 seconds

Results saved to: results/scan_results.txt
```

---

## Output File

Results are automatically saved to:

```text
results/scan_results.txt
```

Example report:

```text
==================================================
PORT SCAN REPORT
==================================================
Target Host : 127.0.0.1
Scan Time   : 2026-06-16 14:30:11

Open Ports:
--------------------------------------------------
Port 22    OPEN (ssh)
Port 80    OPEN (http)
Port 443   OPEN (https)

==================================================
```

---

## Skills Demonstrated

### Networking

* TCP/IP fundamentals
* Port scanning concepts
* Socket programming
* Service identification

### Python

* Functions and modules
* Exception handling
* File operations
* Standard library usage

### Concurrency

* ThreadPoolExecutor
* Multi-threaded scanning
* Performance optimization

### Automation

* Command-line interfaces
* Report generation
* Result logging

---

## Future Improvements

* Banner grabbing
* UDP scanning
* CSV export
* JSON export
* Scan progress bar
* Multiple host scanning
* Custom timeout settings
* Colorized terminal output

---

## Educational Purpose

This project was created to learn and demonstrate:

* Networking fundamentals
* Python socket programming
* Multi-threading
* Automation techniques

Use this tool responsibly and only on systems you own or are authorized to test.

---

## License

This project is available under the MIT License.
