import matplotlib.pyplot as plt

hours = list(range(24))

load = [
    5, 4, 3, 3, 5, 10, 25, 45, 60, 75, 80, 85,
    90, 88, 85, 80, 75, 70, 65, 55, 40, 30, 15, 10
]

plt.figure(figsize=(12, 6))

plt.plot(hours, load, color='darkorange', linewidth=2, label='НавантаженняCPU')

plt.fill_between(hours, load, color='orange', alpha=0.3)

plt.title('Добове навантаження сервера', fontsize=16)
plt.xlabel('Година доби (0-23)', fontsize=12)
plt.ylabel('Завантаження (%)', fontsize=12)

plt.ylim(0, 100)
plt.xticks(hours)

plt.grid(True, linestyle='--', alpha=0.6)
plt.legend()

plt.show()