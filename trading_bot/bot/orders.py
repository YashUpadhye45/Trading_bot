from binance.exceptions import BinanceAPIException
from bot.logging_config import logger


def place_order(client, symbol, side, order_type, quantity, price=None):

    try:
        logger.info(f"Placing {order_type} order")

        if order_type == "MARKET":

            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=order_type,
                quantity=quantity
            )

        else:
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=str(price),
                timeInForce="GTC"
                )

        logger.info(f"Order Success: {order}")

        return order

    except BinanceAPIException as e:
        logger.error(f"Binance API Error: {e}")
        return None