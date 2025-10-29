import time
import requests
from config import TOKEN, WEATHER_API_KEY

TG_BOT_BASE_URL = f"https://api.telegram.org/bot{TOKEN}"
WEATHER_URL = "http://api.weatherapi.com/v1"


def get_last_update(offset=None):
    url = f"{TG_BOT_BASE_URL}/getUpdates"
    params = {'timeout': 30, 'offset': offset}

    try:
        response = requests.get(url, params=params, timeout=10)
        data = response.json()
        if 'result' in data and len(data['result']) > 0:
            return data['result'][-1]
    except Exception as e:
        print("get_last_update xatosi:", e)
    return None


def send_message(chat_id, text):
    url = f"{TG_BOT_BASE_URL}/sendMessage"
    payload = {'chat_id': chat_id, 'text': text}
    try:
        requests.get(url, params=payload, timeout=10)
    except Exception as e:
        print("Xatolik:", e)


def get_current_weather(city):
    url = f"{WEATHER_URL}/current.json"
    params = {
        'key': WEATHER_API_KEY,
        'q': city,
    }

    try:
        response = requests.get(url, params=params)
        if response.status_code != 200:
            return None

        data = response.json()
        if 'current' not in data:
            return None


        # temp_c haqiqiy harorat ekan
        # feelslike_c kutilayotgan
        temp = data['current']['temp_c']
        return f"Hozir {city.title()}da havo harorati {temp}°C ga teng."
    except Exception as e:
        print("Ob-havo olishda xatolik:", e)
        return None


def main():
    print("Bot ishga tushdi.")
    update_id = None

    while True:
        try:
            last_update = get_last_update(update_id)
            if last_update:
                update_id = last_update['update_id'] + 1

                message = last_update.get('message')
                if not message:
                    continue

                chat_id = message['chat']['id']
                text = message.get('text', '').strip()

                if text == '/start':
                    send_message(
                        chat_id,
                        "Assalomu alaykum! Shahar nomini kiriting (masalan: Toshkent)."
                    )
                else:
                    weather = get_current_weather(text)
                    if weather:
                        send_message(chat_id, weather)
                    else:
                        send_message(chat_id, "Kechirasiz, bu shahar topilmadi.")
        except Exception as e:
            print("Xatolik:", e)

        time.sleep(2)


main()
