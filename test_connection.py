from bot.client import client

try:
    account = client.futures_account()
    print("CONNECTED")
    print(account)

except Exception as e:
    print("ERROR:")
    print(e)