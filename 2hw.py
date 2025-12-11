import matplotlib.pyplot as plt
import numpy as np

np.random.seed(42)  
ages = np.random.normal(loc=35, scale=15, size=100).astype(int)
ages = np.clip(ages, 0, 100)

mean_age = np.mean(ages)

plt.figure(figsize=(10, 6))

plt.hist(ages, bins=15, color='skyblue', edgecolor='black', alpha=0.7)

plt.axvline(mean_age, color='red', linestyle='dashed', linewidth=2, label=f'Середнє: {mean_age:.1f}')

plt.title('Розподіл вікових груп (100 осіб)', fontsize=16)
plt.xlabel('Вік', fontsize=12)
plt.ylabel('Кількість осіб', fontsize=12)

plt.legend()

plt.grid(axis='y', alpha=0.5)

plt.show()