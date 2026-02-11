import os
import django
import requests
from bs4 import BeautifulSoup

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'brain_parser.settings')
django.setup()

from products.models import Product


def parse_and_save():
    url = "https://brain.com.ua/ukr/Mobilniy_telefon_Apple_iPhone_16_Pro_Max_256GB_Black_Titanium-p1145443.html"
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }

    print("🚀 Починаю парсинг...")

    try:
        response = requests.get(url, headers=headers, timeout=10)

        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')

            # Шукаємо дані на сторінці
            title = soup.find('h1').text.strip() if soup.find('h1') else "Без назви"
            price_raw = soup.find('span', class_='br-pr-price-value').text if soup.find('span',
                                                                                        class_='br-pr-price-value') else "0"

            # Чистимо ціну від пробілів
            price_clean = ''.join(filter(str.isdigit, price_raw))

            # Зберігаємо в базу
            product, created = Product.objects.get_or_create(
                article="MYNH3RX_A",
                defaults={
                    'title': title,
                    'price': float(price_clean) if price_clean else 0,
                    'color': 'Desert Titanium',
                    'memory': '128GB'
                }
            )

            if created:
                print(f"✅ Успіх! Товар збережено: {title}")
            else:
                print(f"ℹ️ Товар вже є в базі: {title}")

        else:
            print(f"❌ Сайт відповів помилкою: {response.status_code}")

    except Exception as e:
        print(f"❌ Сталася помилка: {e}")


if __name__ == "__main__":
    parse_and_save()
