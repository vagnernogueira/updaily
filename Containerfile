FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app/src

WORKDIR /app

RUN addgroup --system updaily \
    && adduser --system --ingroup updaily updaily

COPY requirements.txt ./
RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt

COPY . .

RUN mkdir -p /app/data/outputs \
    && chown -R updaily:updaily /app

USER updaily

VOLUME ["/app/data"]

CMD ["python", "src/app.py"]
