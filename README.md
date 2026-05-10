## Запуск с помощью Docker
(_У вас должен быть установлен и запущен Docker_)
1. В корневой папке проекта выполните команду для сборки и запуска контейнера:
```commandline
docker compose up --build -d
```
2. Откройте браузер и перейдите по адресу: http://localhost:5000
3. Чтобы остановить работу приложения, выполните команду:
```commandline
docker compose down
```
## Локальный запуск
1. В корневой папке проекта создайте и активируйте виртуальное окружение:
```commandline
python -m venv venv
source venv/bin/activate  # Для Linux/macOS
venv\Scripts\activate     # Для Windows
```
2. Установите зависимости:
```commandline
pip install -r requirements.txt
```
3. Запустите приложение:
```commandline
python -m app.run
```
4. Откройте браузер и перейдите по адресу: http://localhost:5000
