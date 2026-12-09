FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    LAB_DATA_DIR=/lab-data

WORKDIR /app

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt \
    && groupadd -g 10001 labgroup \
    && useradd -u 10001 -g labgroup -m labuser \
    && mkdir -p /lab-data \
    && chown labuser:labgroup /lab-data

COPY src ./src

USER labuser
ENTRYPOINT ["python", "-m", "src.simulador"]
CMD ["status"]
