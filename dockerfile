FROM python:3.12-slim-bullseye

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /app


RUN apt-get update \
    && apt-get install -y \
    gcc \
    libpq-dev \
    curl \
    netcat-traditional \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*


COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY backend/ .


RUN adduser --disabled-password --gecos '' appuser \
    && chown -R appuser:appuser /app
USER appuser


EXPOSE 8000

CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]