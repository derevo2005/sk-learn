import matplotlib.pyplot as plt

days = ['Пн', 'Вт', 'Ср', 'Чт', 'Пт', 'Сб', 'Нд']

conversion = [2.1, 2.3, 2.5, 2.2, 3.0, 3.5, 3.8]
retention = [40, 38, 39, 41, 42, 45, 44]
avg_check = [150, 155, 160, 158, 200, 220, 210]
orders_count = [50, 60, 55, 70, 120, 150, 130]

fig, axs = plt.subplots(2, 2, figsize=(12, 8))

fig.suptitle('Ключові метрики продукту за тиждень', fontsize=20)

axs[0, 0].plot(days, conversion, color='green', marker='o')
axs[0, 0].set_title('конверсія (%)')
axs[0, 0].grid(True)

axs[0, 1].plot(days, retention, color='blue', marker='^')
axs[0, 1].set_title('Утримання (Retention) (%)')
axs[0, 1].grid(True)

axs[1, 0].plot(days, avg_check, color='orange', marker='s')
axs[1, 0].set_title('Середній сек (од.)')
axs[1, 0].grid(True)

axs[1, 1].bar(days, orders_count, color='purple', alpha=0.7)
axs[1, 1].set_title('Кількість замовлень (шт)')
axs[1, 1].grid(axis='y')

plt.tight_layout()

plt.show()