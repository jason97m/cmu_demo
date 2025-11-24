from solcx import compile_standard, install_solc
import json, os
install_solc("0.8.17")

with open("./contracts/CMUToken.sol",'r') as f:
    token_src = f.read()
with open("./contracts/SBTSettlement.sol",'r') as f:
    sbt_src = f.read()
with open("./contracts/AcademicRegistry.sol",'r') as f:
    ar_src = f.read()

sources = {
  "CMUToken.sol": {"content": token_src},
  "SBTSettlement.sol": {"content": sbt_src},
  "AcademicRegistry.sol": {"content": ar_src},
}

compiled = compile_standard({
  "language": "Solidity",
  "sources": sources,
  "settings": {"outputSelection": {"*": {"*": ["abi","metadata","evm.bytecode"]}}}
}, solc_version="0.8.17")

os.makedirs("build", exist_ok=True)
with open("build/compiled.json", "w") as f:
    json.dump(compiled, f)
print("Compiled -> build/compiled.json")
