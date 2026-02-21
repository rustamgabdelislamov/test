# Указываем базовый образ
FROM python:3.12

# Устанавливаем рабочую директорию в контейнере
WORKDIR /app

# Устанавливаем зависимости системы
RUN apt-get update && apt-get install -y \
    gcc \
    libpq-dev \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*


# Копируем файл pyproject.toml и poetry.lock, если он есть
COPY pyproject.toml poetry.lock* ./

# Объявляем аргумент сборки (значение придет из docker-compose)
ARG PORT

# Превращаем аргумент в переменную окружения, чтобы она была доступна внутри контейнера
ENV PORT=${PORT}


# Установите Poetry
RUN pip install poetry -i https://pypi.tuna.tsinghua.edu.cn/simple
RUN pip install gunicorn -i https://pypi.tuna.tsinghua.edu.cn/simple
# Проверьте установку
RUN poetry --version
# Устанавливаем зависимости проекта без создания виртуального окружения
RUN poetry config virtualenvs.create false
RUN poetry install --no-root -v
# Копируем остальные файлы проекта в контейнер
COPY . .

# Создаем директорию для медиафайлов
RUN mkdir -p /app/media

# Открываем порт для взаимодействия с приложением
EXPOSE ${PORT}
