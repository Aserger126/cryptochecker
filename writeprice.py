import asyncio
import logging
import requests
from datetime import datetime
from config import CHANNEL_ID, API_KEY, url

symbols = ["BTC", "ETH", "TON"]

headers = {
    "X-CMC_PRO_API_KEY": API_KEY,
    "Accept": "application/json"
}
btc_emodji = "<tg-emoji emoji-id=\"5465465383035083768\">💰</tg-emoji>"
eth_emodji = "<tg-emoji emoji-id=\"5458702441631456730\">💰</tg-emoji>"
ton_emodji = "<tg-emoji emoji-id=\"5197515039296200279\">💰</tg-emoji>"

async def send_price_updates(bot):
    while True:
        try:
            params = {
                "symbol": ",".join(symbols),
                "convert": "USD"
            }

            response = requests.get(url, headers=headers, params=params)
            data = response.json()

            if response.status_code != 200:
                error_msg = data.get("status", {}).get("error_message", "Неизвестная ошибка")
                logging.error(f"Ошибка API: {error_msg}")
                await asyncio.sleep(300)
                continue

            prices_text = ""

            response_conv = requests.get("https://fxapi.app/api/usd/rub.json")
            data_rub = response_conv.json()

            rub_rate = data_rub["rate"]

            for crypto_data in data["data"]:

                symbol = crypto_data["symbol"]

                if symbol not in symbols:
                    continue

                symbol = crypto_data["symbol"]
                name = crypto_data["name"]
                price = crypto_data["quote"]["USD"]["price"]
                price2 = price * rub_rate
                change = crypto_data["quote"]["USD"]["percent_change_24h"]

                if symbol == "BTC":
                    emodji = '<tg-emoji emoji-id="5465465383035083768">💰</tg-emoji>'
                elif symbol == "ETH":
                    emodji = '<tg-emoji emoji-id="5458702441631456730">💰</tg-emoji>'
                elif symbol == "TON":
                    emodji = '<tg-emoji emoji-id="5197515039296200279">💰</tg-emoji>'

                prices_text += (
                    f"{emodji} {name} ({symbol})\n"
                    f"USD ${price:,.2f}\n"
                    f"RUB ₽{price2:,.2f}\n"
                    f"📊 {change:.2f}%\n\n"
                )

            current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            message = (
                f"🪙 Курс криптовалют\n\n"
                f"{prices_text}"
                f"🕐 {current_time}"
            )

            await bot.send_message(chat_id=CHANNEL_ID, text=message, parse_mode="HTML")

            logging.info(f"Сообщение отправлено в {current_time}")

        except Exception as e:
            logging.error(f"Ошибка отправки сообщения: {e}")

        await asyncio.sleep(300)  # 5 минут