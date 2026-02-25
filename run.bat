@echo off
REM Resume Relevance Evaluator - Startup Script

echo.
echo ============================================
echo   AI Resume Relevance Evaluator
echo ============================================
echo.

REM Check if virtual environment exists
if not exist ".venv" (
    echo Creating virtual environment...
    python -m venv .venv
    echo Virtual environment created!
)

REM Activate virtual environment
echo Activating virtual environment...
call .venv\Scripts\activate.bat

REM Check if streamlit is installed
echo Checking dependencies...
pip show streamlit >nul 2>&1
if %errorlevel% neq 0 (
    echo Installing Streamlit...
    pip install streamlit==1.28.1
)

REM Run the application
echo.
echo ============================================
echo Starting Resume Relevance Evaluator...
echo Opening browser at http://localhost:8501
echo ============================================
echo.
echo Press Ctrl+C to stop the application
echo.

streamlit run app.py

pause
