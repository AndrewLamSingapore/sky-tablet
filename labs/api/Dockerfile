# Learning configuration. Base image tag is mutable; pin a verified digest for releases.
FROM python:3.13-slim
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
COPY labs/evidence/registry.py labs/evidence/graph.py labs/evidence/seed.json /app/labs/evidence/
COPY labs/observatory/model.py labs/observatory/NOTICE /app/labs/observatory/
COPY labs/api/server.py /app/labs/api/
USER 65532:65532
EXPOSE 8765
HEALTHCHECK --interval=30s --timeout=5s CMD ["python3", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8765/health', timeout=3).close()"]
CMD ["python3", "labs/api/server.py", "--container"]
