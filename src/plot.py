# Построение 4 графиков по данным погоды (data/source.csv)
import csv
import os
import matplotlib.pyplot as plt

os.makedirs("charts", exist_ok=True)

dates, cities, temps, precips, humidity = [], [], [], [], []
with open("data/source.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        dates.append(row["date"])
        cities.append(row["city"])
        temps.append(float(row["temperature_mean"]))
        precips.append(float(row["precipitation"]))
        humidity.append(float(row["humidity"]))

CITY_LIST = ["Ростов-на-Дону", "Сочи", "Мурманск"]

# 1. Линия: средняя температура по месяцам для каждого города
months = sorted(set(d[:7] for d in dates))
for city in CITY_LIST:
    city_means = []
    for m in months:
        vals = [t for d, c, t in zip(dates, cities, temps)
                if d[:7] == m and c == city]
        city_means.append(sum(vals) / len(vals))
    plt.plot(months, city_means, marker="o", label=city)
plt.title("Средняя температура по месяцам")
plt.xlabel("Месяц")
plt.ylabel("Температура, °C")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/monthly_line.png", dpi=160, bbox_inches="tight")
plt.close()

# 2. Столбцы: средняя температура по городам (ось с нуля)
city_names, city_avgs = [], []
for city in CITY_LIST:
    vals = [t for c, t in zip(cities, temps) if c == city]
    city_names.append(city)
    city_avgs.append(sum(vals) / len(vals))
fig, ax = plt.subplots()
ax.bar(city_names, city_avgs)
ax.set_title("Средняя температура по городам")
ax.set_xlabel("Город")
ax.set_ylabel("Температура, °C")
ax.set_ylim(bottom=0)
fig.savefig("charts/by_city.png", dpi=160, bbox_inches="tight")
plt.close(fig)

# 3. Гистограмма: распределение температуры
fig, ax = plt.subplots()
ax.hist(temps, bins=30)
ax.set_title("Распределение среднесуточной температуры")
ax.set_xlabel("Температура, °C")
ax.set_ylabel("Количество дней")
fig.savefig("charts/histogram.png", dpi=160, bbox_inches="tight")
plt.close(fig)

# 4. Точки: температура против влажности
fig, ax = plt.subplots()
ax.scatter(temps, humidity, s=10, alpha=0.5)
ax.set_title("Температура и влажность")
ax.set_xlabel("Температура, °C")
ax.set_ylabel("Влажность, %")
fig.savefig("charts/scatter.png", dpi=160, bbox_inches="tight")
plt.close(fig)

print("4 графика в charts/")
