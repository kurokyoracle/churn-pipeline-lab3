FROM python:3.10-slim AS builder
WORKDIR /build
COPY requirements.txt .
RUN pip install --no-cache-dir --user -r requirements.txt

FROM python:3.10-slim AS runtime
WORKDIR /app
COPY --from=builder /root/.local /root/.local
ENV PATH=/root/.local/bin:$PATH
COPY src/ ./src/
COPY models/ ./models/ 2>/dev/null || true
RUN useradd -m appuser && chown -R appuser:appuser /app
USER appuser
CMD ["python", "-c", "print('Pipeline Ready')"]
