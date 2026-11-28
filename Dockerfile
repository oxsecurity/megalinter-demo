FROM python:3.13-slim
WORKDIR /app
COPY app/ ./app/
COPY config/ ./config/
USER 65534
CMD ["python", "-m", "app.main"]
