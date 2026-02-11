import os
import django
import csv

# 1. Підключаємо налаштування твого Django-проекту
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'brain_parser.settings')
django.setup()

from products.models import Product


def run_export():
    # Назва файлу, який з'явиться в папці
    filename = "result_vydacha.csv"

    # Отримуємо всі товари, які ти зберегла
    products = Product.objects.all()

    if not products:
        print("❌ У базі поки що немає товарів. Запусти спочатку свій парсер!")
        return

    # 2. Створюємо CSV файл
    with open(filename, 'w', newline='', encoding='utf-8-sig') as f:
        writer = csv.writer(f)

        # Записуємо заголовки стовпців
        writer.writerow(['Артикул', 'Назва', 'Ціна', 'Колір', 'Памʼять'])

        # Записуємо кожен товар рядок за рядком
        for p in products:
            writer.writerow([p.article, p.title, p.price, p.color, p.memory])

    print(f"✅ Готово! Файл '{filename}' створено у папці проекту.")


if __name__ == "__main__":
    run_export()
