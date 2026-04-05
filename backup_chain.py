import hashlib
import time

class Block:
    def __init__(self, index, data, prev_hash):
        self.index = index
        self.data = data
        self.prev_hash = prev_hash
        self.hash = self.calc_hash()

    def calc_hash(self):
        return hashlib.sha256(
            f"{self.index}{self.data}{self.prev_hash}".encode()
        ).hexdigest()

class BackupChain:
    def __init__(self):
        self.chain = [Block(0, "Genesis", "0")]

    def add_file(self, filename):
        with open(filename, "rb") as f:
            file_hash = hashlib.sha256(f.read()).hexdigest()
        
        block = Block(len(self.chain), {"file": filename, "hash": file_hash}, self.chain[-1].hash)
        self.chain.append(block)
        print(f"Added: {filename} - {file_hash}")
