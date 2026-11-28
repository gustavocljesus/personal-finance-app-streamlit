FROM python:3.11-slim

COPY --from=ghcr.io/astral-sh/uv:0.11.14 /uv /bin/uv

WORKDIR /app

COPY pyproject.toml uv.lock ./

RUN uv sync --frozen --no-dev

COPY app ./app

COPY .streamlit ./.streamlit

ENV PYTHONPATH=/app

EXPOSE 8501 

CMD ["uv", "run", "streamlit", "run", "app/main.py", "--server.address=0.0.0.0"]