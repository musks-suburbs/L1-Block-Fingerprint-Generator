# app.py
from web3 import Web3
import hashlib
import json
import time
import sys

RPC_URL = "https://mainnet.infura.io/v3/your_api_key"

def get_block_data(block_number):
    w3 = Web3(Web3.HTTPProvider(RPC_URL))
    if not w3.is_connected():
        print("❌ Failed to connect to RPC")
        sys.exit(1)

    block = w3.eth.get_block(block_number, full_transactions=True)
    return block

def compute_block_fingerprint(block):
    block_str = json.dumps(block, default=str).encode()
    return hashlib.sha256(block_str).hexdigest()

if __name__ == "__main__":
    print("🔍 Generating L1 block fingerprint for ZK soundness input...")
    time.sleep(0.2)

    block_number = "latest"
    if len(sys.argv) > 1:
        block_number = int(sys.argv[1])

    print("Fetching block:", block_number)
    block = get_block_data(block_number)

    fingerprint = compute_block_fingerprint(block)

    print("Block number:", block.number)
    print("Fingerprint:", fingerprint)
    print("✅ Block fingerprint generated. Suitable for ZK rollup inputs or soundness checks.")
