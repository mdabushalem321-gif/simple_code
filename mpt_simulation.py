import hashlib

def hash_data(data):
    return hashlib.sha256(data.encode()).hexdigest()

class MPTNode:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.hash = hash_data(f"{key}{value}")

node1 = MPTNode("a711", "Balance: 100")
node2 = MPTNode("a77d", "Balance: 250")
root_hash = hash_data(node1.hash + node2.hash)

print(f"Original Root: {root_hash}")

node1.value = "Balance: 9999"
node1.hash = hash_data(f"{node1.key}{node1.value}")
new_root = hash_data(node1.hash + node2.hash)

print(f"New Root: {new_root}")

if root_hash != new_root:
    print("TAMPER DETECTED")
