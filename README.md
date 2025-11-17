# README.md
# L1 Block Fingerprint Generator

## Overview
This repository provides a simple tool for generating a **deterministic fingerprint of an L1 Ethereum block**.  
The fingerprint is useful in contexts such as ZK proofs, soundness verification, rollup input generation, and integrity checks used by systems like Aztec, Zama, and other zero-knowledge or cryptographic frameworks.

## Files
1. app.py — the main script.
2. README.md — documentation and usage instructions.

## Installation
1. Install Python 3.10+
2. Install dependencies:
   pip install web3
3. Insert your RPC key into the RPC_URL variable.

## Usage
Run the script:
   python3 app.py  
Or provide a specific block number:
   python3 app.py 18000000

## What the Script Does
The script:
- Connects to an Ethereum RPC provider.
- Fetches a block (latest by default).
- Serializes the block data.
- Computes a SHA-256 fingerprint.
- Outputs a reproducible hash suitable for ZK systems or soundness-related verification flows.

## Expected Output
You will see:
- The block number  
- The computed fingerprint  
- A success message confirming the result

Example:
Block number: 18000000  
Fingerprint: 4f93af...  
Status: success

## Notes
- Fingerprints can be incorporated as public inputs for proving systems.
- For deterministic proofs, consistent RPC providers are recommended.
- Supports any EVM-compatible network by updating the RPC_URL value.
