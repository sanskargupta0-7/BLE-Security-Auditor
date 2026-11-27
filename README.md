# BLE Security Auditor

A modular Python CLI tool for auditing Bluetooth Low Energy (BLE) devices. It performs passive device discovery, enumerates GATT Services and Characteristics, flags common security misconfigurations (such as unauthenticated writable characteristics and exposed metadata), and exports structured JSON audit reports.

## Features

- **Passive BLE Discovery:** Scans nearby BLE advertisements and displays device names, MAC addresses, and RSSI (signal strength).
- **GATT Enumeration:** Connects to a selected target and maps all exposed Services, Characteristics, and property flags (`read`, `write`, `write-without-response`, `notify`).
- **Automated Risk Analysis:** Flags potentially risky configurations—such as writable characteristics accessible without pairing and exposed Device Information services—with actionable remediation guidance.
- **Structured Reporting:** Renders color-coded terminal tables via `rich` and exports full audit results to timestamped JSON files.
- **Modular Architecture:** Separated into independent scanner, enumerator, analyzer, and reporter modules for easy extension.

## Project Structure

```text
ble-security-auditor/
├── main.py          # CLI entry point and workflow controller
├── scanner.py       # BLE advertisement discovery & RSSI capture
├── enumerator.py    # GATT service and characteristic mapping
├── analyzer.py      # Security baseline checks & severity rating
├── reporter.py      # Terminal UI tables and JSON report export
└── modules/         # Directory for custom auditing plugins
