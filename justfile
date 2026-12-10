# Build the guide and run all checks (run this before publishing).
check: build
    .venv/bin/python check.py

build:
    python3 build.py
    node tools/prerender.mjs

# Compare the build with the frozen v17 reference (the migration gate).
roundtrip: build-monolith-check
    python3 tools/roundtrip.py

# Build without prerender (fast structural iteration).
build-monolith-check:
    python3 build.py

# One-time setup for the render checks.
setup:
    python3 -m venv .venv
    .venv/bin/python -m pip install -r requirements.txt
    npm install
