from web3 import Web3
import json, os
from dotenv import load_dotenv
load_dotenv()
w3 = Web3(Web3.HTTPProvider(os.getenv("RPC_URL")))
acct = w3.eth.account.from_key(os.getenv("PRIVATE_KEY"))

with open("build/compiled.json") as f:
    compiled = json.load(f)
with open("build/deployed.json") as f:
    deployed = json.load(f)
sbt_abi = compiled["contracts"]["SBTSettlement.sol"]["SBTSettlement"]["abi"]
sbt_addr = deployed["SBTSettlement"]
sbt = w3.eth.contract(address=sbt_addr, abi=sbt_abi)

def run_payouts(vendors):
    for v in vendors:
        # Only call payVendor if balance > 0; can use contract call vendorBalances
        balance = sbt.functions.vendorBalances(v).call()
        if balance > 0:
            tx = sbt.functions.payVendor(v).build_transaction({"from": acct.address, "nonce": w3.eth.get_transaction_count(acct.address)})
            signed = acct.sign_transaction(tx)
            h = w3.eth.send_raw_transaction(signed.rawTransaction)
            print("Paid", v, h.hex())

if __name__ == "__main__":
    vendors = ["0x1111...","0x2222..."]
    run_payouts(vendors)
