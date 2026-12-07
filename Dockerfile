FROM python:3.15-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY app.py .

RUN mkdir -p /app/data

EXPOSE 5000

CMD ["python", "app.py"]