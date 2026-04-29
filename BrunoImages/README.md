# FastAPI Project - Контрольная работа №4

## Описание

Проект реализует REST API на FastAPI с поддержкой:
- Миграций базы данных (Alembic)
- Пользовательских исключений
- Валидации данных (Pydantic)
- Асинхронного тестирования (pytest + Faker)

## Скриншоты тестирования API (Bruno)

### Работа с продуктами

**Создание товара**
![Создание товара](CreateProduct.png)

**Получение всех продуктов**
![Получить все продукты](GetAllProducts.png)

**Получение продукта по ID**
![Получить продукт по ID](GetProductByID.png)

**Обновление описания**
![Обновить описание](UpdateDescription.png)

**Продукт не найден**
![Продукт не найден](ProductNotFound.png)

### Работа с пользователями

**Создать пользователя**
![Создать пользователя](CreateUser.png)

**Получить пользователя по ID**
![Получить пользователя по ID](GetUserByID.png)

**Удаление пользователя по ID**
![Удалить пользователя по ID](BrunoImages/DeleteUser.png)

**Пользователь не найден**
![Пользователь не найден](UserNotFound.png)

### Пользовательские исключения

**Ошибка - короткое имя (CustomExceptionA)**
![Ошибка короткое имя](ErrorShortName.png)

**Ошибка - admin (CustomExceptionB)**
![Ошибка admin](Erroradmin.png)

### Валидация данных

**Регистрация (успех)**
![Регистрация успех](RegisterSuccess.png)

**Ошибка валидации (возраст)**
![Ошибка валидации Возраст](RegisterWithErrorValidation.png)

**Ошибка валидации (Email)**
![Ошибка валидации Email](RegistrationWithAnEmailError.png)

## Запуск проекта

```bash
# Установка зависимостей
pip install -r requirements.txt

# Применение миграций
alembic upgrade head

# Запуск сервера
uvicorn app.main:app --reload