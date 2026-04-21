FROM python:3.9-slim

WORKDIR /app

COPY . .

EXPOSE 8050

CMD ["python","app.py"]