FROM python:3.13-slim
LABEL org.opencontainers.image.source="https://github.com/ramykaabi20/tp-devsecops-supplychain"
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt && useradd -u 10001 -r -s /usr/sbin/nologin appuser
COPY app/ .
USER 10001
EXPOSE 8080
CMD ["gunicorn", "-b", "0.0.0.0:8080", "--workers", "2", "--worker-tmp-dir", "/tmp", "app:app"]
