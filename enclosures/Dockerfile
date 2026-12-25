# Everything make_enclosures.py needs.
FROM python:3.12-slim
RUN apt-get update -qq && apt-get install -y -qq libgl1 libglib2.0-0 libxrender1 libxext6 && rm -rf /var/lib/apt/lists/*
RUN pip install --no-cache-dir cadquery==2.8.0
WORKDIR /work
ENTRYPOINT ["python", "make_enclosures.py"]
