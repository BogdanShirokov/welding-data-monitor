import matplotlib.pyplot as plt

def plot_welding(data):
    """Строит графики и отмечает точки с дефектами."""
    times = [row["time"].split()[-1] for row in data]
    currents = [row["current"] for row in data]
    voltages = [row["voltage"] for row in data]
    
    # Отделяем точки, где был дефект (defect == 1) 
    defect_times = [times[i] for i in range(len(data)) if data[i]["defect"] == 1]
    defect_currents = [currents[i] for i in range(len(data)) if data[i]["defect"] == 1]

    plt.figure(figsize=(10, 6))
    
    # Линии тока и напряжения
    plt.plot(times, currents, label="Ток (A)", color="blue", marker="o", markersize=4)
    plt.plot(times, voltages, label="Напряжение (V)", color="orange", marker="s", markersize=4)
    
    # Отмечаем дефекты красными крестиками 
    if defect_times:
        plt.scatter(defect_times, defect_currents, color="red", s=100, label="ДЕФЕКТ", zorder=5, marker="x")

    plt.title("Параметры сварки и фиксация дефектов")
    plt.xlabel("Время")
    plt.ylabel("Значение")
    plt.legend()
    plt.grid(True)
    
    # Сохраняем график в PNG до вызова show 
    plt.savefig("welding_plot.png")
    print("График сохранен в welding_plot.png ")
    plt.show()