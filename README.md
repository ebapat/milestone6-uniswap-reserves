# Milestone 06 – Reading a Uniswap V2 Pool

This is my Milestone 06 technical track project. It's a small Python script that reads how much USDC and WETH are in the Uniswap V2 USDC/WETH pool on Ethereum mainnet, then works out the price the pool implies.

It is read-only. It doesn't use a wallet, private key, or gas.

## What it calls

- **Contract:** Uniswap V2 USDC/WETH pair `0xB4e16d0168e52d35CaCD2c6185b44281Ec28C9Dc`
- **Network:** Ethereum mainnet (chain id 1)
- **Functions:** `token0()`, `token1()`, `getReserves()`
- **Source code for these functions:** https://github.com/Uniswap/v2-core/blob/master/contracts/UniswapV2Pair.sol

## How to run it

1. Install Python 3.
2. Install the web3 library:
   ```
   pip install web3
   ```
3. Run the script:
   ```
   python read_reserves.py
   ```

It uses the public RPC `https://ethereum-rpc.publicnode.com` by default. To use a different one, set `RPC_URL` before running it.

## Checks in the script

- It stops if it isn't connected to Ethereum mainnet.
- It stops if the pool's tokens aren't USDC and WETH, which catches a wrong address.

## My output

See `output.png` for a screenshot of my run.
