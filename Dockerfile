FROM python:13

WORKDIR /app

COPY main.py .

RUN pip install -r requirements.txt
COPY main.py .
EXPOSE 8080

CMD ["python", "main:app", "--host", "0.0.0.0", "--port", "8000"]