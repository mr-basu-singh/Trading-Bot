from bot.client import client
from bot.logging_config import logger
from binance.exceptions import BinanceAPIException


def place_order(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: str = None
):
    """
    Place a Binance Futures Testnet order.

    Args:
        symbol (str): Trading pair (e.g. BTCUSDT)
        side (str): BUY or SELL
        order_type (str): MARKET or LIMIT
        quantity (float): Order quantity
        price (str, optional): Required for LIMIT orders

    Returns:
        dict: Order details from Binance
    """

    try:
        logger.info(
            f"Order Request | "
            f"Symbol={symbol}, "
            f"Side={side}, "
            f"Type={order_type}, "
            f"Quantity={quantity}, "
            f"Price={price}"
        )

        # MARKET ORDER
        if order_type == "MARKET":

            response = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )

        # LIMIT ORDER
        elif order_type == "LIMIT":

            response = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

        else:
            raise ValueError(
                f"Unsupported order type: {order_type}"
            )

        logger.info(
            f"Initial Binance Response: {response}"
        )

        # Get updated order details
        order_id = response["orderId"]

        order_details = client.futures_get_order(
            symbol=symbol,
            orderId=order_id
        )

        logger.info(
            f"Final Order Details: {order_details}"
        )

        return order_details

    except BinanceAPIException as e:

        logger.error(
            f"Binance API Error: {e}"
        )

        raise

    except ValueError as e:

        logger.error(
            f"Validation Error: {e}"
        )

        raise

    except Exception as e:

        logger.error(
            f"Unexpected Error: {e}"
        )

        raise