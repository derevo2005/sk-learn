import matplotlib.pyplot as plt

months = ['Січень', 'Лютий', 'Березень', 'Квітень', 'Травень', 'Червень', 
          'Липень', 'Серпень', 'Вересень', 'Жовтень', 'Листопад', 'Грудень']

plan_sales = [100, 110, 120, 125, 130, 140, 145, 150, 160, 170, 180, 190]
fact_sales = [105, 108, 125, 120, 135, 138, 150, 155, 158, 175, 178, 195]

plt.figure(figsize=(12, 6))

plt.plot(months, plan_sales, label='План', color='blue', linestyle='--', marker='o')

plt.plot(months, fact_sales, label='Факт', color='green', linewidth=2, marker='o')

plt.title('Порівняння планових та фактичних продажів', fontsize=16)
plt.xlabel('Місяць', fontsize=12)
plt.ylabel('Продажі', fontsize=12)

plt.legend()

plt.grid(True, linestyle=':', alpha=0.6)

plt.show()