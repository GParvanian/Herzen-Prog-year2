def GetMoney(*names: tuple[str, ...]) -> dict[str, float|int|str] | list[dict]:
    import requests
    url = "https://www.cbr-xml-daily.ru/daily_json.js"
    data = requests.get(url).json()
    keys = ["Наименование валюты", "Номинал", "Значение"]
    currency = []
    for name in names:
        if name in data["Valute"]:
            currency.append({str (keys[0]): data["Valute"][name]["Name"],
                             str (keys[1]): data["Valute"][name]["Nominal"],
                             str (keys[2]): data["Valute"][name]["Value"]})
    return currency

print(GetMoney("KZT", "USD", "EUR"))