import time
import hashlib
import random

def pow_consensus(difficulty=4):
    start = time.time()
    nonce = 0
    target = "0" * difficulty
    
    while not hashlib.sha256(str(nonce).encode()).hexdigest().startswith(target):
        nonce += 1
    
    return time.time() - start

def pos_consensus(stakes):
    start = time.time()
    winner = random.choices(list(stakes.keys()), weights=stakes.values())[0]
    time.sleep(0.01)
    return time.time() - start

def pbft_consensus(nodes=10):
    start = time.time()
    time.sleep(0.005 * nodes ** 2)
    return time.time() - start

print(f"PoW: {pow_consensus():.4f}s")
print(f"PoS: {pos_consensus({'A': 100, 'B': 50}):.4f}s")
print(f"PBFT: {pbft_consensus(20):.4f}s")
