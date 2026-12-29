import os
import numpy as np
from load_data import read_source

def mean(values):
    return sum(values) / len(values)

def mean_by_city(rows):
    result = {}
    for row in rows:
        city = row["city"]
        result.setdefault(city, []).append(float(row["temperature_mean"]))
    return {city: mean(vals) for city, vals in result.items()}

def mean_by_month(rows, city):
    result = {}
    for row in rows:
        if row["city"] != city:
            continue
        month = row["date"][:7]
        result.setdefault(month, []).append(float(row["temperature_mean"]))
    return {m: mean(vals) for m, vals in sorted(result.items())}

def count_rainy_days(rows):
    count = 0
    for row in rows:
        if float(row["precipitation"]) > 0:
            count += 1
    return count

def mean_temp_amplitude(rows):
    diffs = [float(r["temperature_max"]) - float(r["temperature_mean"]) for r in rows]
    return mean(diffs)

if __name__ == "__main__":
    rows = read_source("data/source.csv")

    city_means = mean_by_city(rows)
    warmest = max(city_means, key=city_means.get)
    months_rostov = mean_by_month(rows, "Ростов-на-Дону")
    warmest_month = max(months_rostov, key=months_rostov.get)
    diff = city_means["Сочи"] - city_means["Мурманск"]
    rainy = count_rainy_days(rows)
    avg_amp = mean_temp_amplitude(rows)

    lines = []
    lines.append("Строк в файле: " + str(len(rows)))
    lines.append("Средняя температура за год (все города): "
                 + str(round(mean([float(r["temperature_mean"]) for r in rows]), 1)) + " °C")
    for city, t in city_means.items():
        lines.append(f"Средняя температура в {city}: {round(t, 1)} °C")
    lines.append(f"Самый тёплый город: {warmest} ({round(city_means[warmest], 1)} °C)")
    lines.append("Средняя температура по месяцам в Ростове-на-Дону:")
    for m, t in months_rostov.items():
        lines.append(f"  {m}: {round(t, 1)} °C")
    lines.append(f"Самый тёплый месяц в Ростове-на-Дону: {warmest_month} ({round(months_rostov[warmest_month], 1)} °C)")
    lines.append(f"Сочи теплее Мурманска на {round(diff, 1)} °C (средняя за год)")
    lines.append(f"Дней с осадками за год (все города): {rainy} из {len(rows)}")
    lines.append(f"Средний суточный перепад (макс. минус средняя температура): {round(avg_amp, 1)} °C")

    lines.append("")
    lines.append("NumPy:")
    temps = np.array([float(r["temperature_mean"]) for r in rows])
    lines.append("Размер массива температур: " + str(temps.shape))
    lines.append("Средняя температура: " + str(round(temps.mean(), 2)) + " °C")
    lines.append("Максимальная температура: " + str(round(temps.max(), 2)) + " °C")
    above = temps[temps > temps.mean()]
    lines.append("Значений выше среднего: " + str(len(above)))
    table = np.array([[float(r["temperature_mean"]), float(r["precipitation"])] for r in rows])
    lines.append("Таблица (температура, осадки), форма: " + str(table.shape))
    lines.append("Первые 3 строки, 2 столбца:")
    for row_values in table[:3, :2]:
        lines.append("  " + str(row_values))

    os.makedirs("results", exist_ok=True)
    with open("results/answers.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    for line in lines:
        print(line)
    print("Сохранено в results/answers.txt")

