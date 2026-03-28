Тестовое задание Опросы UGC.

Функционал:
- Реализован CRUD для опросов(Survey) и вопросов(Question) для них. Функцианал доступен только администраторам
- Получение следующего вопроса для пользователя с проверкой пройденных ответов(Answer)
- REST API с DRF
- Написаны тесты для Api, с использованием pytest и factory_boy.
- Работает через Docker и PostgreSQL

Требования:
- Docker ≥ 23.x
- Docker Compose ≥ 2.x
- (Опционально) Python 3.13 и pip для локальной разработки вне Docker

Быстрый запуск через Docker:
- Склонировать репозиторий git clone https://github.com/xsox/surveys.git
- cd surveys
- docker compose build
- docker compose up

Локальная разработка без Docker:
- python -m venv venv
- source venv/bin/activate
- pip install -r requirements.txt
- настроить локально БД PostgreSQL 
- миграции python manage.py migrate
- python manage.py runserver

Важно:
- Добавлена вторая data migration в которой уже создан superuser с username-"author", password-"password123"
