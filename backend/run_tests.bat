@echo off
cd /d "%~dp0"
..\prof_env\Scripts\python -m pytest tests/ -v --cov=app --cov-report=term --cov-report=html:coverage_report %*
