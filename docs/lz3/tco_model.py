"""ЛЗ 3. Модель TCO/ROI MedSim на 3 года. Запуск: python3 tco_model.py
ВСЕ ЦИФРЫ — ДОПУЩЕНИЯ (см. ASSUMPTIONS в BUSINESS-CASE.md). Перед сдачей заменить на данные
с указанием источника и даты (прайс провайдера, открытые данные о зарплатах)."""
YEARS = 3
USERS = 300            # A1 студентов в год
# --- Вариант A: текущий стек (открытое ПО, аренда VPS + платные API по использованию)
dev_hours_y1, dev_hours_next = 600, 200      # A2 часы разработки
rate = 15.0                                   # A3 USD/час (допущение)
vps_month = 30.0                              # A4 USD/мес
tts_month = 22.0                              # A5 USD/мес, синтез речи
ai_month = 10.0                               # A6 USD/мес, AI-диалог
support_hours_year = 120                      # A7 поддержка, ч/год
training_y1 = 300.0                           # A8 обучение персонала, USD
# --- Вариант B: «купить готовое» (лицензия на пользователя)
license_user_year = 25.0                      # B1 USD/польз./год
integration_y1 = 2000.0                       # B2 внедрение и локализация
# --- Эффект
benefit_per_user_year = 20.0                  # E1 USD: ценность одного студента (экономия времени преподавателя
                                              #    на ручных разборах + рост качества подготовки), допущение

def option_a(cost_mult=1.0, eff_mult=1.0):
    cost = 0.0; rows = []
    for y in range(1, YEARS + 1):
        c = (dev_hours_y1 if y == 1 else dev_hours_next) * rate
        c += 12 * (vps_month + tts_month + ai_month)
        c += support_hours_year * rate
        c += training_y1 if y == 1 else 0
        c *= cost_mult
        b = USERS * benefit_per_user_year * eff_mult
        rows.append((y, c, b)); cost += c
    return rows

def option_b():
    rows = []
    for y in range(1, YEARS + 1):
        c = USERS * license_user_year + (integration_y1 if y == 1 else 0)
        rows.append((y, c, USERS * benefit_per_user_year))
    return rows

def summarize(name, rows):
    tc = sum(r[1] for r in rows); tb = sum(r[2] for r in rows)
    roi = (tb - tc) / tc * 100
    cum = 0; payback = None
    for y, c, b in rows:
        cum += b - c
        if payback is None and cum >= 0: payback = y
    print(f"{name:<34} TCO={tc:9.0f}  Выгода={tb:9.0f}  ROI={roi:7.1f}%  Окупаемость(год)={payback}")
    return tc, tb, roi

print("Допущения: см. BUSINESS-CASE.md; валюта USD; горизонт 3 года\n")
print("«Ничего не делать»: TCO=0, выгода=0, ROI=n/a (ручные разборы остаются)")
summarize("A. Текущий стек (open source)", option_a())
summarize("B. Купить готовое", option_b())
print("\nЧувствительность варианта A:")
summarize("  затраты +30 %", option_a(cost_mult=1.3))
summarize("  эффект 50 %", option_a(eff_mult=0.5))
summarize("  затраты +30 % и эффект 50 %", option_a(cost_mult=1.3, eff_mult=0.5))

# Точка безубыточности: какая выгода на студента в год нужна, чтобы ROI варианта A >= 0
tc_a = sum(r[1] for r in option_a())
print(f"\nБезубыточность A: выгода на студента >= {tc_a / (USERS * YEARS):.1f} USD/год при {USERS} студентах/год")
print(f"Безубыточность A: студентов/год >= {tc_a / (benefit_per_user_year * YEARS):.0f} при выгоде {benefit_per_user_year} USD")
