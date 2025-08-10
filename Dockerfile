FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends build-essential && rm -rf /var/lib/apt/lists/*

COPY . /app

RUN pip install --upgrade pip setuptools wheel \
 && pip install -e .[api,datasette] \
 && pip cache purge

EXPOSE 8000

CMD ["uvicorn", "openstatistics.ui.web_app:app", "--host", "0.0.0.0", "--port", "8000"]


