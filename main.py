from generate import generate_data
from file_io import save_to_csv, save_to_json, load_from_csv
from plot import plot_welding

def main():
    print("--- Запуск системы сбора данных ---")
    
    # 1. Генерируем данные
    raw_data = generate_data(15)
    
    # 2. Сохраняем в файлы
    save_to_csv(raw_data)
    save_to_json(raw_data)
    
    # 3. Загружаем обратно (для проверки)
    loaded_data = load_from_csv()
    
    # 4. Строим график
    plot_welding(loaded_data)

if __name__ == "__main__":
    main()  