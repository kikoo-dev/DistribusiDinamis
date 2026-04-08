import matplotlib.pyplot as plt
import time
import random

# NRP: 152024101 (Ganjil -> Dynamic Distribution)
def run_simulation():
    tasks = [f"T{i+1}" for i in range(6)]
    # Simulasi beban kerja dinamis (waktu proses acak)
    durations = [random.uniform(1.0, 5.0) for _ in tasks]
    
    # Hitung Waktu Optimal (Target Efisiensi)
    # Asumsi menggunakan 3 worker untuk membagi beban
    total_serial_time = sum(durations)
    optimal_time = (total_serial_time / 3) + 0.5 

    print(f"Executing tasks dynamically...")
    for t, d in zip(tasks, durations):
        print(f"Task {t} finished in {d:.2f}s")
        time.sleep(0.1)

    print(f"\nOptimal Time Target: {optimal_time:.2f}s")

    # Visualisasi Matplotlib
    plt.figure(figsize=(8, 5))
    plt.bar(tasks, durations, color='teal', label='Individual Task Time')
    plt.axhline(y=optimal_time, color='red', linestyle='--', linewidth=2, 
                label=f'Expected Optimal Time ({optimal_time:.2f}s)')
    
    plt.title("Dynamic Distribution Analysis (NRP 152024101)")
    plt.xlabel("Tasks")
    plt.ylabel("Time (seconds)")
    plt.legend()
    plt.grid(axis='y', alpha=0.3)
    plt.show()

if __name__ == "__main__":
    run_simulation()
