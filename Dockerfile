FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Run training to ensure model exists in the container (in a real production, you'd pull from a model registry)
RUN python src/data_ingestion/ingest.py && \
    python src/feature_engineering/features.py && \
    python src/model_training/train.py

EXPOSE 5000

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "src.model_inference.app:app"]
