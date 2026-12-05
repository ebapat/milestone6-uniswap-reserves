# Milestone 06 - Technical Track
# Reads the reserves of the Uniswap V2 USDC/WETH pool on Ethereum mainnet.
# Read-only: no wallet, no private key, no gas.
#
# Setup:  pip install web3
# Run:    python read_reserves.py
# (Optional) use your own RPC:  RPC_URL=https://your-rpc-url python read_reserves.py

import os
from datetime import datetime, timezone
from web3 import Web3

RPC_URL = os.environ.get("RPC_URL", "https://ethereum-rpc.publicnode.com")

# Uniswap V2 USDC/WETH pair on Ethereum mainnet
PAIR_ADDRESS = "0xB4e16d0168e52d35CaCD2c6185b44281Ec28C9Dc"
USDC_ADDRESS = "0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48"
WETH_ADDRESS = "0xC02aaA39b223FE8D0A0e5C4F27eAD9083C756Cc2"

# Only the 3 functions I need from the pair contract
PAIR_ABI = [
    {"name": "getReserves", "type": "function", "stateMutability": "view", "inputs": [],
     "outputs": [{"name": "_reserve0", "type": "uint112"},
                 {"name": "_reserve1", "type": "uint112"},
                 {"name": "_blockTimestampLast", "type": "uint32"}]},
    {"name": "token0", "type": "function", "stateMutability": "view", "inputs": [],
     "outputs": [{"name": "", "type": "address"}]},
    {"name": "token1", "type": "function", "stateMutability": "view", "inputs": [],
     "outputs": [{"name": "", "type": "address"}]},
]

w3 = Web3(Web3.HTTPProvider(RPC_URL))

# Check 1: make sure we actually connected to an Ethereum mainnet node
if not w3.is_connected():
    raise SystemExit(f"Could not connect to {RPC_URL}")
if w3.eth.chain_id != 1:
    raise SystemExit(f"Wrong network: chain id {w3.eth.chain_id}, expected 1 (Ethereum mainnet)")

pair = w3.eth.contract(address=PAIR_ADDRESS, abi=PAIR_ABI)

# Pin every call to one block so all the numbers come from the same moment
block = w3.eth.block_number

token0 = pair.functions.token0().call(block_identifier=block)
token1 = pair.functions.token1().call(block_identifier=block)

# Check 2: make sure this really is the USDC/WETH pool and the token order is what I expect
if token0.lower() != USDC_ADDRESS.lower() or token1.lower() != WETH_ADDRESS.lower():
    raise SystemExit(f"Unexpected tokens: token0={token0}, token1={token1}")

reserve0, reserve1, last_update = pair.functions.getReserves().call(block_identifier=block)

# USDC has 6 decimals, WETH has 18
usdc = reserve0 / 10**6
weth = reserve1 / 10**18
price = usdc / weth  # USDC per 1 WETH implied by the pool

now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
last = datetime.fromtimestamp(last_update, timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

print(f"Observed at:     {now}")
print(f"Network:         Ethereum mainnet (chain id 1)")
print(f"Block:           {block}")
print(f"Pair contract:   {PAIR_ADDRESS}")
print(f"token0 (USDC):   {token0}")
print(f"token1 (WETH):   {token1}")
print(f"Raw reserves:    {reserve0} / {reserve1}")
print(f"USDC in pool:    {usdc:,.2f}")
print(f"WETH in pool:    {weth:,.4f}")
print(f"Implied price:   {price:,.2f} USDC per WETH")
print(f"Reserves last updated: {last}")
