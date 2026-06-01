import argparse

from bot.orders import place_order
from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity
)


def main():

    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument(
        "--symbol",
        required=True
    )

    parser.add_argument(
        "--side",
        required=True
    )

    parser.add_argument(
        "--type",
        required=True
    )

    parser.add_argument(
        "--quantity",
        required=True
    )

    parser.add_argument(
        "--price"
    )

    args = parser.parse_args()

    try:

        side = validate_side(args.side)

        order_type = validate_order_type(
            args.type
        )

        quantity = validate_quantity(
            args.quantity
        )

        if (
            order_type == "LIMIT"
            and not args.price
        ):
            raise ValueError(
                "Price is required for LIMIT order"
            )

        print("\n===== ORDER REQUEST =====")
        print(f"Symbol   : {args.symbol}")
        print(f"Side     : {side}")
        print(f"Type     : {order_type}")
        print(f"Quantity : {quantity}")

        if args.price:
            print(f"Price    : {args.price}")

        response = place_order(
            args.symbol,
            side,
            order_type,
            quantity,
            args.price
        )

        print("\n===== ORDER RESPONSE =====")

        print(
            f"Order ID     : "
            f"{response.get('orderId')}"
        )

        print(
            f"Status       : "
            f"{response.get('status')}"
        )

        print(
            f"Executed Qty : "
            f"{response.get('executedQty')}"
        )

        print(
            f"Avg Price    : "
            f"{response.get('avgPrice', 'N/A')}"
        )

        print("\nSUCCESS")

    except Exception as e:

        print(
            f"\nFAILED: {e}"
        )


if __name__ == "__main__":
    main()