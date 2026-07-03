import argparse

from bot.orders import place_order
from bot.validators import *

from colorama import Fore, init

init()


parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--quantity", required=True)
parser.add_argument("--price", required=False)

args = parser.parse_args()


try:

    symbol = args.symbol.upper()

    side = validate_side(args.side)

    order_type = validate_type(args.type)

    quantity = validate_quantity(args.quantity)

    price = validate_price(args.price, order_type)

    print(Fore.CYAN)
    print("========== ORDER SUMMARY ==========")
    print(f"Symbol : {symbol}")
    print(f"Side   : {side}")
    print(f"Type   : {order_type}")
    print(f"Qty    : {quantity}")

    if price:
        print(f"Price  : {price}")

    print("===================================")

    response = place_order(
        symbol,
        side,
        order_type,
        quantity,
        price
    )

    print(Fore.GREEN)

    print("\nOrder Successful\n")

    print("Order ID :", response["orderId"])
    print("Status   :", response["status"])
    print("Executed :", response["executedQty"])

    if "avgPrice" in response:
        print("Avg Price:", response["avgPrice"])

except Exception as e:

    print(Fore.RED)
    print("Order Failed")
    print(e)