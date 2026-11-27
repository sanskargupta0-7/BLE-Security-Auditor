import json
from datetime import datetime
from rich.console import Console
from rich.table import Table

console = Console()

def display_devices(devices):
    table = Table(title="Discovered BLE Devices")
    table.add_column("ID", style="cyan", justify="right")
    table.add_column("Device Name", style="green")
    table.add_column("MAC Address", style="magenta")
    table.add_column("RSSI (dBm)", justify="right")

    for idx, dev in enumerate(devices):
        table.add_row(str(idx), dev["name"], dev["address"], str(dev["rssi"]))
    console.print(table)

def display_and_save_report(target, services, findings):
    table = Table(title=f"Audit Findings: {target['name']}")
    table.add_column("Severity", style="bold")
    table.add_column("UUID", style="cyan")
    table.add_column("Issue Detected")

    for f in findings:
        color = "yellow" if f["severity"] == "MEDIUM" else "blue"
        table.add_row(f"[{color}]{f['severity']}[/{color}]", f["uuid"], f["issue"])
    console.print(table)

    report = {
        "target": target,
        "timestamp": datetime.now().isoformat(),
        "services": services,
        "findings": findings
    }
    filename = f"ble_audit_{target['address'].replace(':', '')}.json"
    with open(filename, "w") as f:
        json.dump(report, f, indent=4)
    console.print(f"\n[bold green][+][/bold green] Report saved to [underline]{filename}[/underline]")