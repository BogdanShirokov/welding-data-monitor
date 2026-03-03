
import csv
import json

def save_to_csv(data, filename="weld_log.csv"):
    """Сохраняет данные в CSV."""
    fieldnames = ["time", "current", "voltage", "temperature", "defect"]
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)
    print(f"CSV сохранен как {filename}")

def load_from_csv(filename="weld_log.csv"):
    """Загружает данные из CSV и конвертирует типы вручную."""
    csv_data = []
    with open(filename, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            row["current"] = int(row["current"])
            row["voltage"] = float(row["voltage"])
            row["temperature"] = int(row["temperature"])
            row["defect"] = int(row["defect"])
            csv_data.append(row)
    return csv_data

def save_to_json(data, filename="weld_log.json"):
    """Сохраняет данные в JSON с отступами."""
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
    print(f"JSON сохранен как {filename}")

def load_from_json(filename="weld_log.json"):
    """Загружает данные из JSON. Типы данных распознаются автоматически."""
    with open(filename, "r", encoding="utf-8") as f:
        data = json.load(f)
    print(f"Данные успешно прочитаны из {filename}")
    return data