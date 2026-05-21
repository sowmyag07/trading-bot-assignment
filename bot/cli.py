import click
from bot.client import client
from bot.orders import place_order
from bot.validators import validate_order

@click.command()

@click.option("--symbol", required=True)
@click.option("--side", required=True)
@click.option("--order_type", required=True)
@click.option("--quantity", required=True, type=float)
@click.option("--price", required=False, type=float)

def run(
    symbol,
    side,
    order_type,
    quantity,
    price
):

    try:

        validate_order(
            order_type,
            price
        )

        print("\nOrder Summary")

        print(f"""
Symbol: {symbol}
Side: {side}
Type: {order_type}
Quantity: {quantity}
Price: {price}
        """)

        result=place_order(
            client,
            symbol,
            side,
            order_type,
            quantity,
            price
        )

        print("\nSUCCESS")

        print(f"""
Order ID:
{result.get('orderId')}

Status:
{result.get('status')}

Executed Qty:
{result.get('executedQty')}
        """)

    except Exception as e:

        print(f"\nFAILED: {e}")


if __name__=="__main__":
    run()