from bleak import BleakScanner

async def scan_ble_devices(duration=5.0):
    devices = await BleakScanner.discover(timeout=duration, return_adv=True)
    results = []
    for address, (device, adv_data) in devices.items():
        results.append({
            "name": device.name or "Unknown",
            "address": address,
            "rssi": adv_data.rssi
        })
    return results
