FROM python:3.13-slim
RUN apt-get update && apt-get install -y curl
WORKDIR /app
COPY app/ ./app/
COPY config/ ./config/
USER nobody
CMD ["python", "-m", "app.main"]
