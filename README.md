# Практика Python

Домашние работы по Python. В каждой ветке есть решение, ход выполнения и команды запуска. В работах 1–3 выполнены 14 упражнений упрощённого варианта, работы 4 и 5 посвящены классам и наследованию.

| Работа | Тема | Ветка |
| --- | --- | --- |
| 1 | Условия, циклы и строки | [homework-01-usloviya-i-cikly](https://github.com/ashermahonin/machine-learning-practice/tree/homework-01-usloviya-i-cikly) |
| 2 | Списки и словари | [homework-02-kollekcii](https://github.com/ashermahonin/machine-learning-practice/tree/homework-02-kollekcii) |
| 3 | Функции и аргументы | [homework-03-funkcii](https://github.com/ashermahonin/machine-learning-practice/tree/homework-03-funkcii) |
| 4 | Классы медиафайлов и хранилищ | [homework-04-mediafaily](https://github.com/ashermahonin/machine-learning-practice/tree/homework-04-mediafaily) |
| 5 | Транспорт и наследование | [homework-05-transport](https://github.com/ashermahonin/machine-learning-practice/tree/homework-05-transport) |

## Как открыть работу

```bash
git clone git@github.com:ashermahonin/machine-learning-practice.git
cd machine-learning-practice
git switch homework-01-usloviya-i-cikly
```

Для другой работы укажи её ветку. В каждой ветке README содержит ход выполнения, примеры и команды запуска. Проверка запускается командой `python3 proverka.py`.

Для примеров и проверок нужен Python 3.10 или новее. В работе 4 для подключения к реальному S3 понадобится клиент `boto3`.
