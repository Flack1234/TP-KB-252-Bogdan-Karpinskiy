import requests

currencies = ["EUR", "USD", "PLN"]
cur = input("Введіть валюту (EUR, USD, PLN): ").strip().upper()

if cur not in currencies:
    print("Підтримуються тільки EUR, USD або PLN")
else:
    try:
        amount = float(input("Введіть суму: "))
        url = f"https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange?valcode={cur}&json"
        r = requests.get(url, timeout=10)
        data = r.json()
        rate = data[0]["rate"]
        print(f"Курс НБУ {cur}: {rate} грн")
        print(f"Сума в гривнях: {round(amount * rate, 2)} UAH")
    except Exception as e:
        print("Помилка:", e)
