import requests
from gpiozero import Button
from signal import pause

BOT_TOKEN = "8770130825:AAEfTvvOm93qtxw0Evc4i-53KvduJJw8W1c"
CHAT_ID = "8164060663"


def send_telegram_message():
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    data = {
        "chat_id": CHAT_ID,
        "text": "Someone pressed the alert button!"
    }

    response = requests.post(url, json=data)
    if response.status_code == 200:
        print("Alert successfully sent to Telegram!")
    else:
        print("Connection error")


button = Button(2)


button.when_pressed = send_telegram_message

print("System is running... Press the physical button to send an alert.")
pause()
