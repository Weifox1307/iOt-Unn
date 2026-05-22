import requests
import time
import random

# Адрес нашего сервера
SERVER_URL = "http://127.0.0.1:5000/api/update"

def run_emulator():
    print("Эмулятор IoT-устройства запущен...")
    
    while True:
        try:
            # 1. Сбор данных (имитация датчиков)
            temp = round(random.uniform(18.0, 28.0), 1)
            hum = round(random.uniform(30.0, 70.0), 1)
            
            # 2. Отправка данных на сервер
            payload = {"temp": temp, "hum": hum}
            response = requests.post(SERVER_URL, json=payload, timeout=5)
            
            if response.status_code == 200:
                # 3. Управление (получаем команду от сервера)
                command = response.json().get('pump_command')
                print(f"[Датчик] T: {temp}°C, H: {hum}% | [Исполнитель] Насос: {command}")
                
                if command == "ON":
                    pass
            
        except Exception as e:
            print(f"Ошибка связи с сервером: {e}")
        time.sleep(3)

if __name__ == "__main__":
    run_emulator()