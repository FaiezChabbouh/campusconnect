FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=5002

WORKDIR /app

RUN useradd -r -u 10001 -s /usr/sbin/nologin appuser

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .
RUN python init_db.py || true && chown -R appuser:appuser /app

USER appuser

EXPOSE 5002

CMD ["python", "app.py"]
