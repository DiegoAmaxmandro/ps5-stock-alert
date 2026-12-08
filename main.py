
from notifications.telegram import send_telegram_message


def main():
    message = """
🎮 PS5 STOCK ALERT

Hello!

Your PS5 Stock Alert Agent is now connected.

Target: PS5 Slim Disc Edition
Retailer: Currys Ireland
Budget: €800

The monitoring system is being configured.

Stay tuned!
"""

    send_telegram_message(message)


if __name__ == "__main__":
    main()
