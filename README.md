# ДЗ 6. Статический анализ и CI

Для локального запуска нужны Python 3.12 и Java 21.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-analysis.txt
python -m pytest -q
```

Pytest запускает сервер из `server/` на свободном порту. База и журнал создаются во временной директории.

В GitHub Actions отчёт виден на вкладке Summary. Его также можно скачать как артефакт `static-analysis-report`.

- [Разбор правок](REPORT.md)
- [Вывод до правок](reports/before.md) и [после правок](reports/after.md)
- [Vulture и Bandit по тестам](reports/tests.md)
