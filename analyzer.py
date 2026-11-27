SENSITIVE_SERVICES = {
    "0000180a-0000-1000-8000-00805f9b34fb": "Device Information (Firmware/Hardware metadata)",
    "0000180f-0000-1000-8000-00805f9b34fb": "Battery Service",
}

def analyze_services(services_data):
    findings = []
    for svc in services_data:
        svc_uuid = svc["uuid"].lower()
        if svc_uuid in SENSITIVE_SERVICES:
            findings.append({
                "severity": "INFO",
                "uuid": svc["uuid"],
                "issue": f"Exposed {SENSITIVE_SERVICES[svc_uuid]}",
                "remediation": "Restrict access to non-essential metadata if not required."
            })

        for char in svc["characteristics"]:
            props = char["properties"]
            if "write-without-response" in props or "write" in props:
                findings.append({
                    "severity": "MEDIUM",
                    "uuid": char["uuid"],
                    "issue": f"Writable characteristic ({', '.join(props)}) accessible without pairing.",
                    "remediation": "Enforce LE Secure Connections with authentication before allowing writes."
                })
    return findings
