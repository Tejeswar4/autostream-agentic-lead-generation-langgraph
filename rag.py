
import json

def retrieve_pricing():
    with open("knowledge_base.json", "r") as f:
        data = json.load(f)

    basic = data["plans"]["basic"]
    pro = data["plans"]["pro"]

    return f"""
Basic Plan:
Price: {basic['price']}
Videos: {basic['videos']}
Resolution: {basic['resolution']}

Pro Plan:
Price: {pro['price']}
Videos: {pro['videos']}
Resolution: {pro['resolution']}
Extras: {pro['extras']}
"""
