FROM python:3.11-slim
WORKDIR /app
COPY index.html index.html
COPY serve.py serve.py
EXPOSE 8080
CMD ["python3", "/app/serve.py", "8080"]
