# Multi-stage Dockerfile for ghcr.io/kreier/monitor and kreier/monitor (ADR 0005)
FROM python:3.12-slim AS builder

ENV PIP_NO_CACHE_DIR=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /build
COPY pyproject.toml LICENSE README.md ./
COPY src ./src

RUN pip install --prefix=/install .


FROM python:3.12-slim AS runtime

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    MONITOR_DATA_DIR=/data \
    MONITOR_HOST=0.0.0.0 \
    MONITOR_PORT=8080

RUN groupadd --system monitor && useradd --system --gid monitor --home-dir /app monitor \
    && mkdir -p /app /data \
    && chown -R monitor:monitor /app /data

COPY --from=builder /install /usr/local
WORKDIR /app

VOLUME ["/data"]
EXPOSE 8080

USER monitor

HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
    CMD python3 -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8080/health')" || exit 1

CMD ["uvicorn", "monitor.main:app", "--host", "0.0.0.0", "--port", "8080"]
