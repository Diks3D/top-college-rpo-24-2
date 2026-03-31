pip install -U pytest
python -m pytest .\pytest\test_sum.py - Тестирование конкретного файла
python -m pytest .\pytest\ -v - Подробный вывод
python -m pytest .\pytest\ -q - Минимальный вывод
python -m pytest .\pytest\ -m "slow not db" - Выбрать с метками slow и игнорировать с меткой db
python -m pytest .\pytest\ -k "*_filter*" - Выбрать тесты по фильтру
python -m pytest .\pytest\ pytest -x - Остановиться на первом провальном тесте
python -m pytest .\pytest\ –maxfail=2 - Закончить после 2 ошибок