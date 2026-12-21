# TeamFinder

На TeamFinder можно найти участников по навыкам, опубликовать свой проект или присоединиться к чужому. Реализован вариант 2 с навыками пользователей и фильтрацией.

## Локальный запуск

Понадобятся Python 3.12 и Docker с Docker Compose. Django запускается локально, PostgreSQL 16 работает в контейнере. Все команды выполняйте из корня репозитория.

### 1. Установите зависимости

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

В Windows для создания окружения используйте `py -3.12 -m venv .venv`, для активации в PowerShell — `.venv\Scripts\Activate.ps1`.

### 2. Настройте окружение

Если файла `.env` ещё нет, скопируйте пример и сгенерируйте ключ.

```bash
cp .env_example .env
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Запишите результат в `DJANGO_SECRET_KEY` в файле `.env`. Для локальной проверки оставьте `DJANGO_DEBUG=True`.

Django подключается к PostgreSQL по адресу `localhost:5436`. Внутри контейнера PostgreSQL слушает порт `5432`. Если порт `5436` занят, укажите другой свободный порт в `POSTGRES_PORT` в файле `.env` и слева от двоеточия в строке `5436:5432` в `docker-compose.yml`.

### 3. Запустите базу и примените миграции

```bash
docker compose up -d db
docker compose exec db pg_isready -U team_finder -d team_finder
```

Когда PostgreSQL ответит `accepting connections`, выполните миграции.

```bash
python manage.py migrate
```

### 4. Загрузите демоданные и запустите сайт

Для проверки на пустой базе загрузите [фикстуру](projects/fixtures/demo.json). В ней фиксированные идентификаторы, поэтому загрузка в заполненную базу может перезаписать записи с такими же ID.

```bash
python manage.py loaddata demo
python manage.py runserver
```

Откройте [список проектов](http://localhost:8000/), [список участников](http://localhost:8000/users/list/) или [страницу входа](http://localhost:8000/users/login/).

Пароль для всех трёх демонстрационных аккаунтов — `TeamFinder-demo-42`.

| Пользователь | Email | Навыки | Личный проект |
| --- | --- | --- | --- |
| Ann Smith | ann@example.com | python | Тихий маршрут |
| Bob Jones | bob@example.com | c++, c | Сокобан в терминале |
| Carl Brown | carl@example.com | python, c | Домашняя метеостанция |

В проекте «Велопарковки» Ann — автор, Bob — второй участник. Под аккаунтом Carl можно проверить вступление в этот проект и выход из него. По фильтру [c++](http://localhost:8000/users/list/?skill=c%2B%2B) в списке останется только Bob.

Для доступа к [панели администратора](http://localhost:8000/admin/) создайте отдельную учётную запись в активированном окружении командой `python manage.py createsuperuser`.

Остановите сервер сочетанием Ctrl+C, затем выполните `docker compose down`. Данные PostgreSQL сохранятся в томе `postgres_data`.

## Примечания

- Главная страница перенаправляет на `/projects/list/`. Этот путь используют шаблоны варианта 2.
- После регистрации открывается страница входа, как указано в чек-листе. Телефон обязателен при редактировании профиля, так как форма регистрации его не запрашивает.
- У пользователя может быть несколько навыков, а один навык может встречаться у разных пользователей. Поэтому поле `User.skills` использует `ManyToManyField`. Названия навыков уникальны без учёта регистра.
- При регистрации аватар создаётся в `User.save()`. Команда `loaddata` пропускает этот метод, поэтому аватары для фикстуры уже лежат в `media/demo/`.
