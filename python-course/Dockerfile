# Dockerfile for Python 3.13 to run the Flask course app
# Requires Docker installed locally to build and run
FROM python:3.13-slim

# Create app directory
WORKDIR /app

COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

COPY . /app

EXPOSE 5000
ENV PORT=5000
ENV HOST=0.0.0.0

CMD ["python", "webapp/app.py"]
