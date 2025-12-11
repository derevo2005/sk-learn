import matplotlib.pyplot as plt

dates = ['01.05', '02.05', '03.05', '04.05', '05.05', '06.05', '07.05']

temperature = [18, 20, 22, 21, 19, 23, 25]
humidity = [60, 55, 50, 52, 65, 48, 45]

plt.figure(figsize=(10, 6))

plt.plot(dates, humidity, label='Вологість (%)', color='blue', marker='s', linestyle='--')

plt.title('Погода за тиждень', fontsize=16)
plt.xlabel('Дата', fontsize=12)
plt.ylabel('Значення', fontsize=12)

plt.legend()

plt.xticks(rotation=45)

plt.grid(True)

plt.show()

