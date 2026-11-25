FROM python:3.12-slim
WORKDIR /app
COPY inventroy/ ./inventory/
COPY data/ ./data/
CMD ["python", "-m", "inventory", "data/stock.csv"]
