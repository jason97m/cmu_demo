import requests, time, random, os
API="http://127.0.0.1:5000/scan"
vendors = ["0x1111111111111111111111111111111111111111", "0x2222222222222222222222222222222222222222"]
skus = ["coffee","sandwich","book","swag"]

for i in range(30):
    v = random.choice(vendors)
    amt = random.randint(100, 2000)  # token amount in smallest unit, match decimals logic you used
    sku = random.choice(skus)
    resp = requests.post(API, json={"vendor": v, "amount": amt, "sku": sku})
    print(resp.json())
    time.sleep(0.5)
