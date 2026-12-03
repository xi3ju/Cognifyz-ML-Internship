# Cognifyz ML Internship — reproducible environment (TRACEN Topic 7: Docker).
# Run Jupyter inside the container; the notebooks and Dataset.csv are baked in.
#   docker build -t cognifyz .
#   docker run -p 8888:8888 cognifyz
# Jupyter prints an access token in the container logs on first start.
FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    MPLBACKEND=Agg

WORKDIR /app

COPY requirements.txt requirements-dev.txt ./
RUN pip install --no-cache-dir -r requirements.txt -r requirements-dev.txt

COPY Dataset.csv data_utils.py ./
COPY Task_1_Restaurant_Ratings.ipynb Task_3_Cuisine_Classification.ipynb Task_4_Location_Analysis.ipynb ./
COPY tests/ ./tests/

RUN useradd -m appuser && chown -R appuser:appuser /app
USER appuser

EXPOSE 8888

CMD ["jupyter", "notebook", "--ip=0.0.0.0", "--port=8888", "--no-browser"]
