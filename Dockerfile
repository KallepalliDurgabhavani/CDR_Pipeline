FROM python:3.10-slim

RUN apt-get update && \
    apt-get install -y default-jdk curl bc && \
    pip install pyspark

WORKDIR /app
COPY . /app

RUN chmod +x data/generate_records.sh
RUN chmod +x run_pipeline.sh