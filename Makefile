PYTHON ?= python
PIP ?= $(PYTHON) -m pip
INSPECTOR ?= npx @modelcontextprotocol/inspector

.PHONY: help install test run seed inspector clean

help:
	@echo "Available commands:"
	@echo "  make install    Install Python dependencies"
	@echo "  make test       Run pytest"
	@echo "  make run        Run the MCP server"
	@echo "  make seed       Seed the SQLite database"
	@echo "  make inspector  Run MCP Inspector with this server"
	@echo "  make clean      Remove caches and local SQLite data"

install:
	$(PIP) install -r requirements.txt

test:
	$(PYTHON) -m pytest -q

run:
	$(PYTHON) -m app.main

seed:
	$(PYTHON) -m app.database.seed

inspector:
	$(INSPECTOR) $(PYTHON) -m app.main

clean:
	$(PYTHON) -c "import shutil; [shutil.rmtree(path, ignore_errors=True) for path in ['.pytest_cache', 'data']]"
