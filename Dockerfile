FROM python:3.11-slim

WORKDIR /app

COPY model/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY model/main.py .

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]
