from bot.client import get_client
from bot.logging_config import logger


client = get_client()


def place_order(symbol, side, order_type, quantity, price=None):
    try:

        logger.info(
            f"Request -> Symbol:{symbol}, Side:{side}, Type:{order_type}, Qty:{quantity}, Price:{price}"
        )

        if order_type == "MARKET":

            response = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )

        else:

            response = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

        logger.info(response)

        return response

    except Exception as e:

        logger.error(str(e))

        raise