import matplotlib.pyplot as plt
import numpy as np

np.random.seed(10)

group_1 = np.random.normal(70, 10, 30)
group_2 = np.random.normal(85, 5, 30)
group_3 = np.random.normal(60, 15, 30)
data_to_plot = [group_1, group_2, group_3]
plt.figure(figsize=(10, 6))

plt.boxplot(data_to_plot, tick_labels=['Група А', 'Група В', 'Група С'], patch_artist=True)
plt.title('Порівняння успішності студентув (Boxplot)', fontsize=16)
plt.xlabel('Групи', fontsize=12)
plt.ylabel('Оцінки (бали)', fontsize=12)

plt.grid(axis='y', linestyle='--', alpha=0.7)

plt.show()
