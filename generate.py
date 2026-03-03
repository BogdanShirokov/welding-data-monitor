import random
from datetime import datetime, timedelta

def generate_data(count=10):
    """Генерирует список словарей с данными датчиков."""
    data = []
    start_time = datetime.now()
    
    for i in range(count):
        timestamp = (start_time + timedelta(minutes=i)).strftime("%Y-%m-%d %H:%M")
        row = {
            "time": timestamp,
            "current": random.randint(150, 250),      # Ток в Амперах
            "voltage": round(random.uniform(25, 35), 1), # Напряжение
            "temperature": random.randint(800, 1100), # Температура
            "defect": random.choice([0, 0, 0, 1])      # 1 - есть дефект, 0 - нет
        }
        data.append(row)
    return data