FROM python:3.14.7-slim

WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    MPLCONFIGDIR=/tmp/matplotlib
COPY requirements.lock.txt .
RUN python -m venv .venv && .venv/bin/pip install --no-cache-dir -r requirements.lock.txt
COPY food_log ./food_log
CMD ["/app/.venv/bin/python", "-m", "food_log"]
