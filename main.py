import matplotlib.pyplot as plt

# Базовые тестовые данные продаж за 3 месяца
months = ["Янв", "Фев", "Мар"]
sales = [120, 145, 180]

# Отрисовка базовой линии
plt.plot(months, sales, marker="o")
plt.title("Продажи (Тест)")
plt.show()
