# AidWise — Community Relief Planner

Educational prototype for allocating a limited relief budget across supply packages. A user enters costs and priority scores, and a C++17 0/1 knapsack algorithm selects the optimal combination. Each package may be selected at most once. Ties prefer lower spending. This is deterministic optimization, not generative AI or machine learning.

## Stack
- C++17: dynamic programming engine, O(n × budget) time and memory.
- Python 3 standard library: HTTP adapter, validation and JSON responses.
- HTML/CSS/JavaScript: responsive browser interface.
- Docker: reproducible Cloud Run build.

## Run locally (Windows PowerShell, with g++ and Python 3 installed)
```powershell
g++ -std=c++17 -O2 planner.cpp -o planner.exe
python server.py
```
Open http://localhost:8080. Press Ctrl+C to stop. If `python` is not recognized, try `py -3 server.py`.

## Linux/macOS
```sh
g++ -std=c++17 -O2 planner.cpp -o planner
python3 server.py
```

## Docker (optional)
```sh
docker build -t aidwise .
docker run --rm -p 8080:8080 aidwise
```

## Tests
Compile the engine first as shown above, then run `python test_planner.py` (or `python3 test_planner.py`).

## Cloud Run
Upload the source files (not the ZIP or compiled executable) to the root of a public GitHub repository. Open Google Cloud Console > Cloud Run, create a service using a connected GitHub repository and Cloud Build, select branch `main` and Dockerfile `/Dockerfile`, allow public access, then deploy. Copy the generated service URL and test it in a private browser window. Billing and necessary APIs must be enabled; charges are possible. See https://docs.cloud.google.com/run/docs/quickstarts/deploy-continuously.

## Limitations
Budget is an integer 1–20000; up to 40 packages; priority 1–100. Priorities are supplied by the user, not verified by the system. No database, accounts, external AI API or real-time emergency data. Do not use it for critical emergency dispatch. Review and adapt the project to the hackathon rules and disclose AI assistance where required.
