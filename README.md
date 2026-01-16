# Тестовое задание: API чатов и сообщений

Данный проект написан в рамках тестового задания для компании [**hitalent**](https://hh.ru/employer/11599905)

## Стек

-   Django==6.0.1
-   DRF==3.16.1

## По ТЗ

Валидация данных реализована с помощью сериализации (_rest_framework.serializers_) и ограничений на уровне моделей

Каскадное удаление также реализуется механизмами ORM (_on_delete=models.CASCADE_)

Реализованно 10 тестов (_backend/chat_api/test.py_)

Миграции на уровне ORM создаются автоматически при изменении структуры в _models.py_. Для примера создал новую сущность, не связанную с заданием и соответствующую ей миграцию.

## Запуск

### Локально (вручную)

1. Установить PostgresQL
2. Создать базу
3. Установить зависимости

```bash
pip install -r requirements.txt
```

4. Создать переменные окружения **.env** по аналогии с **.env.example**
5. Перейти в дерикторию **backend**
6. Фиксация миграций для БД

```bash
pip manage.py makemigrations
```

7. Применение миграций

```bash
pip manage.py migrate
```

8. Запуск сервера

```bash
pip manage.py runserver
```

### Docker

-   Создать переменные окружения **.env** по аналогии с **.env.example**
-   Сформировать образ и контейнер docker

```bash
docker-compose up -d
```

## Тесты

### Локально

```bash
python manage.py test
```

### Docker

```bash
docker-compose exec web python manage.py test
```
