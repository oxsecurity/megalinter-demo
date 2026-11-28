FROM python:3.13-slim
WORKDIR /app
COPY app/ ./app/
COPY config/ ./config/
USER nobody
CMD ["python", "-m", "app.main"]
