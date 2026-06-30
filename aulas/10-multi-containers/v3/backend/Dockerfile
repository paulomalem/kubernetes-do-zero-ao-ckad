FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY main.py .

RUN mkdir -p /logs

CMD ["sh", "-c", "uvicorn main:app --host 0.0.0.0 --port 8000 | tee -a /logs/application.log"]
