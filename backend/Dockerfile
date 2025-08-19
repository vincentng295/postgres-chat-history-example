FROM python:3.11-slim

WORKDIR /app

# Cài dependency
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code
COPY . .

# Expose cổng Flask
EXPOSE 5000

# Run Flask
CMD ["python", "app.py"]
