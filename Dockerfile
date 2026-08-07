FROM python:3.12-slim

RUN apt-get update \
    && apt-get install -y --no-install-recommends python3-tk \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY pyproject.toml uv.lock ./
COPY asciiart ./asciiart

RUN pip install --no-cache-dir .

RUN python -c "from PIL import Image; Image.new('RGB', (40, 40), (120, 200, 50)).save('/app/sample.png')"

ENTRYPOINT ["python", "-m", "asciiart.cli"]
CMD ["/app/sample.png"]
