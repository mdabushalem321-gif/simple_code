import hashlib
import time

class ZeroTrust:
    def __init__(self):
        self.ledger = {}

    def register(self, device_id, role):
        id_hash = hashlib.sha256(device_id.encode()).hexdigest()
        self.ledger[id_hash] = {"role": role, "status": "TRUSTED"}
        print(f"Registered: {id_hash[:12]}... [{role}]")

    def authenticate(self, device_id):
        id_hash = hashlib.sha256(device_id.encode()).hexdigest()
        
        if id_hash not in self.ledger:
            return "ACCESS DENIED"
        
        if self.ledger[id_hash]["status"] != "TRUSTED":
            return "ACCESS DENIED"
        
        return f"ACCESS GRANTED: {self.ledger[id_hash]['role']}"

zt = ZeroTrust()
zt.register("IOT-001", "Admin")
print(zt.authenticate("IOT-001"))
