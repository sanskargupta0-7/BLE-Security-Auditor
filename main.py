import asyncio
from rich.console import Console
from scanner import scan_ble_devices
from enumerator import enumerate_gatt
from analyzer import analyze_services
from reporter import display_devices, display_and_save_report

console = Console()

async def main():
    console.print("[bold cyan]BLE Security Auditor v1.0[/bold cyan]\n")
    console.print("[*] Scanning for nearby BLE devices (5s)...")
    
    devices = await scan_ble_devices(duration=5.0)
    if not devices:
        console.print("[red][-] No BLE devices found. Ensure Bluetooth is turned on.[/red]")
        return

    display_devices(devices)
    
    try:
        choice = int(input("\nSelect target ID to audit (use your own test device): "))
        target = devices[choice]
    except (ValueError, IndexError):
        console.print("[red][-] Invalid selection.[/red]")
        return

    console.print(f"\n[*] Enumerating GATT services on [bold]{target['name']}[/bold]...")
    try:
        services = await enumerate_gatt(target["address"])
        findings = analyze_services(services)
        display_and_save_report(target, services, findings)
    except Exception as e:
        console.print(f"[red][-] Connection failed: {e}[/red]")

if __name__ == "__main__":
    asyncio.run(main())