import hashlib

class Block:
    def __init__(self, data, prev_hash):
        self.data = data
        self.prev_hash = prev_hash
        self.hash = self.calc_hash()

    def calc_hash(self):
        return hashlib.sha256(f"{self.data}{self.prev_hash}".encode()).hexdigest()

block = Block("Alice:1000.00", "0")
print(f"Original: {block.hash}")

block.data = "Alice:5000.00"
new_hash = block.calc_hash()
print(f"Modified: {new_hash}")

if new_hash != block.hash:
    print("INTEGRITY VIOLATION DETECTED")
