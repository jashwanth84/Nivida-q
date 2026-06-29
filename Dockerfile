FROM python:3.12-slim

# build-essential gives us g++ to compile the pybind11 extension
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Compile the C++ extension (base64_module.cpp -> fastb64*.so)
RUN python setup.py build_ext --inplace

# Shell form so $PORT is expanded at container start (Render sets this env var)
CMD gunicorn --bind 0.0.0.0:$PORT app:app
