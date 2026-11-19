FROM python:3.12-slim-bookworm

WORKDIR /app
RUN pip install --no-cache-dir flask

COPY app.py /app/app.py
RUN useradd -m appuser && chown -R appuser:appuser /app
USER appuser

EXPOSE 5000
CMD ["python", "app.py"]
