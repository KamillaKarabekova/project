import csv

def read_weather(file_path, city):
    rows = []
    with open(file_path, "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        all_lines = list(reader)
    all_lines = [l for l in all_lines if l]
    headers = all_lines[2]
    clean_headers = [h.split(" (")[0].strip() for h in headers]
    clean_headers[0] = "date"
    for line in all_lines[3:]:
        if not line:
            continue
        row = dict(zip(clean_headers, line))
        row["city"] = city
        rows.append(row)
    return rows

if __name__ == "__main__":
    data = read_weather("data/rostov.csv", "Ростов-на-Дону")
    print("Прочитано строк:", len(data))
