FROM python:3.11-slim as builder

WORKDIR /app

COPY services/irrigation-service/req.txt .
RUN pip install --no-cache-dir --user -r req.txt

FROM python:3.11-slim

WORKDIR /app

COPY --from=builder /root/.local /root/.local
COPY services/irrigation-service/ .
COPY scripts/ /app/scripts/

ENV PATH=/root/.local/bin:$PATH

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8003"]