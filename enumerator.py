from bleak import BleakClient

async def enumerate_gatt(address):
    services_data = []
    async with BleakClient(address, timeout=10.0) as client:
        for service in client.services:
            svc = {
                "uuid": service.uuid,
                "description": service.description,
                "characteristics": []
            }
            for char in service.characteristics:
                svc["characteristics"].append({
                    "uuid": char.uuid,
                    "properties": char.properties
                })
            services_data.append(svc)
    return services_data
