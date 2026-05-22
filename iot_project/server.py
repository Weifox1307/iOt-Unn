from flask import Flask, render_template, request, jsonify, redirect, url_for

app = Flask(__name__)

# 1. КОНЦЕПЦИЯ (MODEL): Состояние системы
iot_system_state = {
    "temperature": 22.0,
    "humidity": 50.0,
    "pump_status": "OFF",  # Наше электромеханическое устройство (насос)
}

# --- ВЗАИМОДЕЙСТВИЕ С ПОЛЬЗОВАТЕЛЕМ (MVC: View & Controller) ---

@app.route('/')
def index():
    """Отображение интерфейса (VIEW)"""
    return render_template('index.html', data=iot_system_state)

@app.route('/control', methods=['POST'])
def control_device():
    """Управление устройством (CONTROLLER)"""
    # Логика переключения: инвертируем статус
    if iot_system_state['pump_status'] == "OFF":
        iot_system_state['pump_status'] = "ON"
    else:
        iot_system_state['pump_status'] = "OFF"
    
    return redirect(url_for('index'))


# --- ИНФОРМАЦИОННАЯ СИСТЕМА ---

@app.route('/api/update', methods=['POST'])
def update_sensor_data():
    """Реализация сбора данных от эмуляторов устройств"""
    data = request.json
    
    # Обновляем состояние
    if data:
        iot_system_state['temperature'] = data.get('temp', iot_system_state['temperature'])
        iot_system_state['humidity'] = data.get('hum', iot_system_state['humidity'])
    
    # ОТВЕТ СИСТЕМЫ:
    # Отправляем устройству текущую команду для насоса.
    # Так устройство узнает, нужно ли ему физически включиться.
    return jsonify({
        "status": "success",
        "pump_command": iot_system_state['pump_status']
    })

if __name__ == '__main__':
    # Запуск сервера
    app.run(debug=True, port=5000)
