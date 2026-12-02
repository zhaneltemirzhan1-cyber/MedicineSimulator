"""ЛЗ 12. Стоимость эксплуатации AI-функции на бумаге + точка, где self-hosted дешевле API.
ТАРИФЫ — ДОПУЩЕНИЯ: ⚠ заменить официальным прайсом выбранной модели с датой и ссылкой.
Токены: заменить оценки замером tiktoken/transformers на eval-наборе."""
req_per_month = 3000          # допущение: 300 студентов × 10 классификаций
tok_in, tok_out = 120, 10     # допущение: промпт+жалоба / ответ (⚠ измерить токенайзером)
price_in, price_out = 0.15, 0.60   # USD за 1 млн токенов — ДОПУЩЕНИЕ, не официальный тариф
gpu_server_month = 150.0      # допущение: аренда GPU-сервера
def api_cost(req): return req * (tok_in * price_in + tok_out * price_out) / 1e6
for mult in (1, 10):
    print(f"API, {req_per_month*mult:>6} запросов/мес: {api_cost(req_per_month*mult):8.2f} USD/мес")
cost_per_req = api_cost(1)
print(f"Self-hosted GPU: {gpu_server_month:.0f} USD/мес; точка равенства: {gpu_server_month/cost_per_req:,.0f} запросов/мес")
print(f"Текущая нагрузка составляет {100*req_per_month/(gpu_server_month/cost_per_req):.3f} % от точки равенства")
