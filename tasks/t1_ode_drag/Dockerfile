FROM python:3.12-slim
WORKDIR /work
RUN pip install --no-cache-dir numpy pytest pytest-json-report
ENV PYTHONPATH=/work/solution:/work
CMD ["bash", "-c", "python -m pytest /work/tests -q --json-report --json-report-file=/out/report.json"]
