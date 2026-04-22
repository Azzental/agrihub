# AgriHub – Система мониторинга сельского хозяйства

Микросервисная платформа для планирования садоводческих и аграрных работ на основе погодных данных.

## Архитектура

### Сервисы

- **api-gateway** – точка входа, роутинг, JWT аутентификация
- **users-service** – управление пользователями (фермерами)
- **integrations-service** – интеграция с OpenWeather API, получение и хранение погодных данных
- **irrigation-service** – расчёт потребности в поливе с учётом типа культуры, почвы и эвапотранспирации
- **fieldwork-service** – 14-дневный прогноз и архив погоды, рекомендации по полевым работам
- **fertilization-service** – планирование графика внесения удобрений

### Event-Driven Communication

Сервисы обмениваются событиями (Event-Driven Architecture) через RabbitMQ (FastStream):

| Событие                  | Издатель            | Подписчики                          |
|--------------------------|---------------------|-------------------------------------|
| `user.created`           | users-service       | irrigation, fieldwork, fertilization|
| `user.deleted`           | users-service       | irrigation, fieldwork, fertilization|
| `weather.updated`        | integrations-service| irrigation, fieldwork, fertilization|
| `irrigation.plan.created`| irrigation-service  | (может использоваться для аналитики)|
| `fieldwork.task.created` | fieldwork-service   |                                     |
| `fertilization.plan.created`| fertilization-service|                                  |

Доступные эндпоинты

    API Gateway: http://localhost:8000

    Swagger UI: http://localhost:8000/docs

    RabbitMQ Management: http://localhost:15672 (admin/admin123)


Порты сервисов
Сервис	Порт
API Gateway	8000
Users Service	8001
Integrations Service	8002
Irrigation Service	8003
Fieldwork Service	8004
Fertilization Service	8005
PostgreSQL	5432
RabbitMQ	5672 (AMQP), 15672 (Management)


## Технологии

- **Python 3.11+**
- **FastAPI**
- **FastStream**
- **RabbitMQ**
- **PostgreSQL**
- **SQLAlchemy**
- **Alembic**
- **Docker + docker-compose**
- **pytest + asyncio + coverage**

## Запуск

### 1. Настройка окружения

```bash
cp .env.example .env
# Отредактируйте .env, добавьте OPENWEATHER_API_KEY
OPENWEATHER_API_KEY=your_openweather_api_key_here
```

### 2. Подъём сервисов
```bash
docker-compose up
# Если требуется остановить соответственно
docker compose down
```

### 3. Тесты
Желательно установить и запустить виртуальное окружение
```bash
python -m pip install venv
python -m venv virtualenv
cd virtualenv

# On Windows
./virtualenv/Scripts/activate

# On Linux
./virtualenv/bin/activate
```

Прогонка полного покрытия
```bash
pytest --cov=services --cov=shared --cov-report=term-missing --cov-report=html
```
Выборочный запуск
```bash
python -m pytest test_your_file
```
