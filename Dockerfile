FROM python:3.11-slim

# System deps for transformers, utfcro, &c.
RUN apt-get update && apt-get install -y \
    gcc \
    git \
 && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Install python dependencies
COPY requirements.txt .
RUN pip install --upgrade pip && pip install --no-cache-dir -r requirements.txt

# Copy your code
COPY app /app/app

# Expose the port uvicorn will run on
EXPOSE 8000

# Start FastAPI with Uvicorn
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]