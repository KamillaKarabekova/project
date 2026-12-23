import csv
import os

def read_city(file_path, city):
    with open(file_path, "r", encoding="utf-8") as f:
        lines = [l for l in f if l.strip()]
    rows = list(csv.reader(lines))
    headers = rows[2]
    clean = [h.split(" (")[0].strip() for h in headers]
    clean[0] = "date"
    out = []
    for line in rows[3:]:
        row = dict(zip(clean, line))
        row["city"] = city
        out.append(row)
    return out

if __name__ == "__main__":
    os.makedirs("data", exist_ok=True)
    all_rows = []
    all_rows += read_city("data/rostov.csv", "Ростов-на-Дону")
    all_rows += read_city("data/sochi.csv", "Сочи")
    all_rows += read_city("data/murmansk.csv", "Мурманск")
    with open("data/source.csv", "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["date", "city", "temperature_mean",
                         "temperature_max", "precipitation", "humidity"])
        for row in all_rows:
            writer.writerow([row["date"], row["city"], row["temperature_2m_mean"],
                             row["temperature_2m_max"], row["precipitation_sum"],
                             row["relative_humidity_2m_mean"]])
    print("Строк в source.csv:", len(all_rows))
