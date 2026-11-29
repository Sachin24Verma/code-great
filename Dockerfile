FROM gcc:14-bookworm AS builder
WORKDIR /src
COPY planner.cpp .
RUN g++ -std=c++17 -O2 -Wall -Wextra planner.cpp -o planner

FROM python:3.12-slim-bookworm
WORKDIR /app
COPY --from=builder /src/planner ./planner
COPY server.py index.html ./
RUN useradd --system --uid 10001 appuser
USER appuser
ENV PORT=8080 PYTHONUNBUFFERED=1
EXPOSE 8080
CMD ["python", "server.py"]
