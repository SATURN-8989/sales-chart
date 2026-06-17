import csv
import argparse
import matplotlib.pyplot as plt

def main():
    # Настройка аргументов командной строки (CLI)
    parser = argparse.ArgumentParser(description="Построение графика продаж")
    parser.add_argument("--kind", choices=["line", "bar"], default="line", help="Тип графика: line или bar")
    parser.add_argument("--output", default="sales_chart.png", help="Имя файла для сохранения графика")
    args = parser.parse_args()

    months = []
    sales = []

    # Чтение данных из CSV
    with open("data/sales.csv", "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            months.append(row["month"])
            sales.append(int(row["sales"]))

    # Создание графика в зависимости от выбора пользователя
    plt.figure(figsize=(10, 6))
    
    if args.kind == "line":
        plt.plot(months, sales, marker="o", color="green", linewidth=2, label="Продажи")
    elif args.kind == "bar":
        plt.bar(months, sales, color="skyblue", label="Продажи")

    plt.title("Годовой отчет по продажам")
    plt.xlabel("Месяцы")
    plt.ylabel("Объем продаж (шт)")
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.legend()

    # Сохранение графика в файл PNG
    plt.savefig(args.output, dpi=300, bbox_inches="tight")
    print(f"[Успех] График успешно сохранен в файл: {args.output}")

if __name__ == "__main__":
    main()
