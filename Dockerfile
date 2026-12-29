FROM python:3.11-slim

WORKDIR /code

ENV IN_DOCKER=True
ENV PYTHONUNBUFFERED=1

RUN apt-get update && apt-get install -y \
    wget gnupg ca-certificates \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt playwright

RUN python -m playwright install chromium && python -m playwright install-deps chromium

COPY . .

EXPOSE 10000

CMD ["sh", "-c", "uvicorn app:app --host 0.0.0.0 --port ${PORT:-10000}"]

