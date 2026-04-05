import hashlib
import json
import time

def generate_did(pub_key):
    return f"did:chain:{hashlib.sha256(pub_key.encode()).hexdigest()[:16]}"

def issue_credential(issuer, holder, claim):
    vc = {"sub": holder, "iss": issuer, "iat": int(time.time()), "claim": claim}
    signature = hashlib.sha256(json.dumps(vc).encode()).hexdigest()
    return {"vc": vc, "proof": signature}

def verify_credential(credential, issuer):
    if credential["vc"]["iss"] != issuer:
        return False
    check = hashlib.sha256(json.dumps(credential["vc"]).encode()).hexdigest()
    return check == credential["proof"]

issuer_did = generate_did("ISSUER_KEY")
holder_did = generate_did("HOLDER_KEY")

credential = issue_credential(issuer_did, holder_did, {"degree": "B.Tech"})
print(f"Valid: {verify_credential(credential, issuer_did)}")
