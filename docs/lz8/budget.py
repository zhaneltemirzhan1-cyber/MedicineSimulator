"""ЛЗ 8. Бюджет на 12 месяцев, юнит-экономика, сравнение размещения за 3 года.
ВСЕ ЦЕНЫ — ДОПУЩЕНИЯ (⚠ заменить данными официальных калькуляторов с датой и ссылкой)."""
USD_PER_HOUR = 15.0
lines = {  # статья: (помесячно или разово, сумма, тип)
 "Разработка (200 ч/год после запуска)": ("year", 200 * USD_PER_HOUR),
 "Поддержка (120 ч/год)": ("year", 120 * USD_PER_HOUR),
 "Хостинг VPS": ("month", 30.0),
 "Синтез речи": ("month", 22.0),
 "AI-диалог (API)": ("month", 10.0),
 "Домен и сертификаты": ("year", 15.0),
 "Резерв 10 %": ("reserve", 0.10),
}
total = sum(v if t == "year" else 12 * v for _, (t, v) in lines.items() if t in ("year", "month"))
reserve = total * lines["Резерв 10 %"][1]
grand = total + reserve
print("Бюджет 12 месяцев (USD):")
for k, (t, v) in lines.items():
    if t == "reserve": print(f"  {k:<42}{reserve:10.2f}")
    else: print(f"  {k:<42}{(v if t=='year' else 12*v):10.2f}")
print(f"  {'ИТОГО':<42}{grand:10.2f}")
fixed_month = grand / 12
var_per_user_month = 0.05   # допущение: переменная стоимость API на активного студента
for users in (50, 100, 200, 300, 500):
    c = fixed_month / users + var_per_user_month
    print(f"  Стоимость на пользователя/мес при {users:>3} польз.: {c:6.2f}")
price_user_month = 1.00     # допущение: цена, которую готов платить вуз за студента/мес
be = fixed_month / (price_user_month - var_per_user_month)
print(f"Юнит-экономика сходится при ≥ {be:.0f} платящих пользователях (цена {price_user_month} USD/мес)")
print("\nРазмещение за 3 года (USD, допущения):")
opts = {
 "Публичное облако (VM + managed DB + трафик)": 36 * (45 + 25 + 5),
 "Собственная инфраструктура (сервер + электричество + админ)": 1200 + 36 * 20 + 3 * 150 * USD_PER_HOUR / 10,
 "Открытый стек на арендованном VPS": 36 * 30 + 36 * 5,
}
for k, v in opts.items(): print(f"  {k:<62}{v:9.0f}")
