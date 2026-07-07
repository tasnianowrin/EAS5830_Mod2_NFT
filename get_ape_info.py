from web3 import Web3
from web3.providers.rpc import HTTPProvider
import requests
import json

bayc_address = "0xBC4CA0EdA7647A8aB7C2061c2E118A18a936f13D"
contract_address = Web3.to_checksum_address(bayc_address)

# You will need the ABI to connect to the contract
# The file 'abi.json' has the ABI for the bored ape contract
# In general, you can get contract ABIs from etherscan
# https://api.etherscan.io/api?module=contract&action=getabi&address=0xBC4CA0EdA7647A8aB7C2061c2E118A18a936f13D
with open('ape_abi.json', 'r') as f:
    abi = json.load(f)

############################
# Connect to an Ethereum node
api_url = "https://mainnet.infura.io/v3/1a793d1e67d1423e99e784ade32133ad"  # YOU WILL NEED TO PROVIDE THE URL OF AN ETHEREUM NODE
provider = HTTPProvider(api_url)
web3 = Web3(provider)


def get_ape_info(ape_id):
    assert isinstance(ape_id, int), f"{ape_id} is not an int"
    assert 0 <= ape_id, f"{ape_id} must be at least 0"
    assert 9999 >= ape_id, f"{ape_id} must be less than 10,000"

    data = {'owner': "", 'image': "", 'eyes': ""}

    # YOUR CODE HERE

    contract = web3.eth.contract(
        address=contract_address,
        abi=abi
    )

    # Use historical block so owner matches assignment tests
    owner = contract.functions.ownerOf(ape_id).call(block_identifier=16000000)

    token_uri = contract.functions.tokenURI(ape_id).call()

    metadata_url = token_uri
    if metadata_url.startswith("ipfs://"):
        metadata_url = metadata_url.replace("ipfs://", "https://ipfs.io/ipfs/")

    metadata = requests.get(metadata_url).json()

    data["owner"] = owner
    data["image"] = metadata["image"]  # keep ipfs:// form

    for attr in metadata["attributes"]:
        if attr["trait_type"] == "Eyes":
            data["eyes"] = attr["value"]
            break
    assert isinstance(data, dict), f'get_ape_info{ape_id} should return a dict'
    assert all([a in data.keys() for a in
                ['owner', 'image', 'eyes']]), f"return value should include the keys 'owner','image' and 'eyes'"
    return data
