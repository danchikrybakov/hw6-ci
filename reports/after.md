# Статический анализ и тесты после правок

Локальный прогон команд из workflow с Python 3.12 и Java 21. Пути к окружению сокращены, служебные метки времени убраны.

## Black

Команда `python -m black --check --diff src tests vulture_whitelist.py`

````text
All done! ✨ 🍰 ✨
17 files would be left unchanged.

````

Код возврата `0`.

## Flake8

Команда `python -m flake8 src --extend-ignore=CCR001`

````text

````

Код возврата `0`.

## Когнитивная сложность

Команда `python -m flake8 src --select=CCR001 --max-cognitive-complexity=7`

````text

````

Код возврата `0`.

## Pyrefly

Команда `pyrefly check --config pyrefly.toml --python-interpreter-path python`

````text
 INFO Checking project configured at `pyrefly.toml`
 INFO 0 errors

````

Код возврата `0`.

## Vulture

Команда `python -m vulture src vulture_whitelist.py`

````text

````

Код возврата `0`.

## Bandit

Команда `python -m bandit -r src`

````text
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.0

Test results:
	No issues identified.

Code scanned:
	Total lines of code: 429
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 0

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
Files skipped (0):

````

Код возврата `0`.

## Pytest

Команда `python -m pytest -q`

````text
........................................................................ [100%]
72 passed in 5.83s

````

Код возврата `0`.
