import argparse

from bot.client import client
from bot.orders import place_order
from bot.validators import validate_side, validate_order_type

print("===== Binance Futures Trading Bot =====")
parser = argparse.ArgumentParser()

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--quantity", required=True, type=float)
parser.add_argument("--price", type=float)

args = parser.parse_args()

try:
    side = validate_side(args.side)
    order_type = validate_order_type(args.type)

    if order_type == "LIMIT" and not args.price:
        raise ValueError("Price required for LIMIT order")

    print("\nOrder Summary")
    print("----------------------")
    print(f"Symbol: {args.symbol}")
    print(f"Side: {side}")
    print(f"Type: {order_type}")
    print(f"Quantity: {args.quantity}")

    if args.price:
        print(f"Price: {args.price}")

    order = place_order(
        client,
        args.symbol,
        side,
        order_type,
        args.quantity,
        args.price
    )

    if order:
        print("\nOrder Placed Successfully")
        print("----------------------")
        print(f"Order ID: {order['orderId']}")
        print(f"Status: {order['status']}")
        print(f"Executed Qty: {order['executedQty']}")

    else:
        print("Order Failed")

except Exception as e:
    print(f"Error: {e}")