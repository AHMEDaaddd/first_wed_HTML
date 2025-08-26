# Мини-проект: Bootstrap-страницы + простой веб-сервер

## Структура
web_bootstrap_hw/

├─ .gitignore

├─ README.md

├─ server.py

└─ templates/

├─ index.html

├─ catalog.html

├─ category.html

└─ contacts.html


## Как запустить
```bash
python server.py
# открыть в браузере http://127.0.0.1:8000
Любой GET возвращает страницу templates/contacts.html.

POST на /contact принимает данные формы и печатает их в консоль.

Все HTML читаются из файла через open() и отдаются как Content-Type: text/html.

Стили Bootstrap подключены через CDN.

Соответствие критериям
Git: .gitignore включает .idea, venv, __pycache__, env, SQLite.

Сборка страниц по макету: 4 страницы на Bootstrap (структурно соответствуют).

Веб-приложение: простой сервер на http.server, обрабатывает GET, рендерит HTML из файла. Стили отображаются корректно.

Доп. задание: приём POST и печать данных формы в консоль.



---

# 6) Проверочные шаги (чек-лист)

1. Установи Python 3.11+ (подойдёт и 3.10/3.12/3.13).  
2. Создай структуру как выше, вставь файлы.  
3. Запусти `python server.py` → в консоли увидишь URL.  
4. Открой форму «Контакты», отправь — в терминал должны прилететь данные.  
5. Убедись, что страницы выглядят «как на макете»: карточки, заглушки, меню слева, заголовки по центру.  

---

# 7) Git и GitHub: как оформить по критериям (PR из ветки ДЗ → develop)

В корне проекта:

```bash
# Инициализация
git init
git add .
git commit -m "feat: bootstrap pages + simple server (GET->contacts.html, POST handler)"

# Создаём ветки
git branch -M main
git checkout -b develop
git push -u origin develop   # предварительно создай пустой репозиторий на GitHub и подключи origin

# Ветка домашней работы
git checkout -b feature/hw-bootstrap-pages
# (если правки) ...редакции файлов...
git add .
git commit -m "style: tweak cards and contacts form"

# Пуш фичи и создание PR в develop
git push -u origin feature/hw-bootstrap-pages