FROM python:3.9-slim

WORKDIR /app

# Install system dependencies needed for some python packages
RUN apt-get update && apt-get install -y build-essential && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code
COPY src/ ./src/

# COPY THE DATA FOLDER INTO THE CONTAINER (ADD THIS LINE)
COPY data/ ./data/

# We will mount the DB as a volume in compose/k8s so we don't bake it into the image
ENV DB_PATH="/app/data/db"

EXPOSE 80

CMD ["uvicorn", "src.api.main:app", "--host", "0.0.0.0", "--port", "80"]