## Пулы стейкинга с NFT Boost

Проект демонстрирует модель стейкинга с:

- Базовым APR пула
- Множителем по редкости NFT (boost)
- Штрафом за ранний выход (penalty)

Реализация на Python/FastAPI, с in-memory хранилищем для простоты.

### Основные возможности

- Создание пулов стейкинга с базовым APR, минимальным сроком и картой множителей по редкости NFT
- Стейкинг средств с указанием редкости NFT
- Просмотр предварительного расчёта наград (preview)
- Клейм наград без выхода из позиции
- Выход с применением штрафа при раннем завершении (до `min_lock_days`)

### Модель начисления

- Награды начисляются линейно по времени: `rewards = amount * apr_effective * (days/365)`
- `apr_effective = base_apr * rarity_multiplier`
- Штраф за ранний выход применяется к сумме начисленных, но не заклеймленных наград, если `elapsed_days < min_lock_days`:
  `penalized_rewards = unclaimed_rewards * (1 - early_exit_penalty)`

### Структура каталогов

```
app/
  api/
    __init__.py
    routes.py
  core/
    __init__.py
    config.py
    time.py
  domain/
    __init__.py
    models.py
  repositories/
    __init__.py
    memory.py
  schemas/
    __init__.py
    pool.py
    stake.py
  services/
    __init__.py
    staking_service.py
  utils/
    __init__.py
    ids.py
main.py
scripts/
  seed.py
tests/
  unit/
    test_staking.py
```

### Быстрый старт

1. Установка зависимостей

```bash
pip install -r requirements.txt
```

2. Запуск API

```bash
uvicorn app.main:app --reload
```

3. Наполнение примерами

```bash
python scripts/seed.py
```

### Примеры запросов (FastAPI docs)

После запуска откройте `http://localhost:8000/docs`.

### Примечания по экономике

- APR указывается как десятичная дробь, например `0.12` = 12% годовых
- Множители редкости также десятичные, например `1.0` (обычный), `1.5` (редкий), `2.0` (легендарный)
- Штраф за ранний выход `early_exit_penalty` — доля удержания из ещё не заклеймленных наград (например `0.5` удержит 50%)


