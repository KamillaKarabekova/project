import csv

def read_source(file_path="data/source.csv"):
    """Читает подготовленный CSV-файл и возвращает список словарей."""
    rows = []
    with open(file_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)
    return rows

if __name__ == "__main__":
    data = read_source()
    print("Прочитано строк:", len(data))

