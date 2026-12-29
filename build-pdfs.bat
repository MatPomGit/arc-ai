@echo off
setlocal
pushd "%~dp0." || exit /b 1
py -3 -c "import sys; sys.exit(sys.version_info < (3, 10))" >nul 2>nul
if errorlevel 1 goto fallback
py -3 -B scripts\compile_arc_ai_manuscripts.py --update-manuscript-pdfs
set "result=%ERRORLEVEL%"
goto finish

:fallback
python -c "import sys; sys.exit(sys.version_info < (3, 10))" >nul 2>nul
if errorlevel 1 goto missing
python -B scripts\compile_arc_ai_manuscripts.py --update-manuscript-pdfs
set "result=%ERRORLEVEL%"
goto finish

:missing
echo Python 3.10 or later is required. 1>&2
popd
exit /b 2

:finish
popd
exit /b %result%
