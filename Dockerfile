FROM python:3.12-slim

WORKDIR /app

COPY website_monitor.py .

CMD ["python", "website_monitor.py"]