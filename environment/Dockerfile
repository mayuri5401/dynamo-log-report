FROM python:3.12-slim@sha256:adc231e58af40e54c25bba507f2e6f5b5d6af36a31fc47afe24b56bffef5b6a8

WORKDIR /app

# Only the log file — solution is never copied into the agent image
COPY access.log /app/access.log

# Bake test dependencies so test.sh needs no runtime installs
RUN pip install pytest pytest-json-report --no-cache-dir
