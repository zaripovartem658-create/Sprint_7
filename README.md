# Sprint_7

Финальный проект 7 спринта. В папке tests лежат проверки API Яндекс Самоката.

Проверяются регистрация и вход курьера, создание заказа с вариантами цвета самоката и получение списка заказов.

Установка зависимостей:

```bash
python -m pip install -r requirements.txt
```

Запуск тестов:

```bash
pytest --alluredir=allure-results
```

Для HTML-отчёта установи Allure Report 3 и выполни команды:

```bash
npm install -g allure
allure generate allure-results --clean
```

Отчёт появится в папке allure-report.

