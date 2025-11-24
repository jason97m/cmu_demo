import json, os
from web3 import Web3
from dotenv import load_dotenv
load_dotenv()

w3 = Web3(Web3.HTTPProvider(os.getenv("RPC_URL")))
acct = w3.eth.account.from_key(os.getenv("PRIVATE_KEY"))
chain_id = int(os.getenv("CHAIN_ID", "1337"))

with open("build/compiled.json") as f:
    comp = json.load(f)

def deploy(name):
    contract_data = comp["contracts"][f"{name}.sol"][name]
    abi = contract_data["abi"]
    bytecode = contract_data["evm"]["bytecode"]["object"]
    Contract = w3.eth.contract(abi=abi, bytecode=bytecode)
    nonce = w3.eth.get_transaction_count(acct.address)
    tx = Contract.constructor().build_transaction({
        "from": acct.address, "nonce": nonce, "gas": 6000000, "gasPrice": w3.to_wei('1','gwei'), "chainId": chain_id
    })
    signed = acct.sign_transaction(tx)
    tx_hash = w3.eth.send_raw_transaction(signed.rawTransaction)
    receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    print(f"{name} deployed to {receipt.contractAddress}")
    return receipt.contractAddress, abi

def main():
    token_addr, token_abi = deploy("CMUToken")
    sbt_addr, sbt_abi = deploy("SBTSettlement")
    ar_addr, ar_abi = deploy("AcademicRegistry")
    # Save addresses/abis
    out = {"CMUToken": token_addr, "SBTSettlement": sbt_addr, "AcademicRegistry": ar_addr}
    with open("build/deployed.json","w") as f:
        json.dump(out,f)

if __name__ == "__main__":
    main()
