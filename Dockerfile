FROM python:3.12-slim
ENV PYTHONUNBUFFERED=1 PIP_NO_CACHE_DIR=1
WORKDIR /workspace
RUN pip install cdx-code-booster==1.5.0
ENTRYPOINT ["cdx-code-booster-mcp"]
