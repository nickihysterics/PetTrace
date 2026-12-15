# PetTrace · архитектура

## Компоненты

```mermaid
flowchart LR
    Browser[Браузер] -->|HTTP| Web[Django]
    Web -->|ORM| DB[(PostgreSQL)]
    Web -->|Задания| Queue[(Redis)]
    Queue --> Worker[Celery]
    Worker --> DB
```

Код приложения находится в [src/apps](../src/apps/). Django выбирает представление по [маршруту](reference.md), проверяет доступ и формирует HTML или ответ API. Стили и сценарии лежат в [src/apps/frontend/static/frontend](../src/apps/frontend/static/frontend/). Браузер загружает их напрямую. Отдельная сборка интерфейса не требуется.

## Владельцы и животные

```mermaid
sequenceDiagram
    actor U as Регистратор
    participant W as Django
    participant D as PostgreSQL
    U->>W: Открыть раздел
    alt Доступ разрешён
        W->>D: Выбрать доступные записи
        D-->>W: Данные
        W-->>U: Страница или пустой список
    else Требуется авторизация
        W-->>U: Вход или отказ в доступе
    end
```

## Основные связи

```mermaid
erDiagram
    Owner ||--o{ Visit : requests
    Pet ||--o{ Visit : receives
    Visit ||--o{ VisitEvent : records
```

Структура полей и внешних ключей приведена в [справочнике ORM](reference.md#модель-данных). При изменении модели проверьте миграции, форму ввода и вывод связанных объектов.
