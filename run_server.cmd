@echo off
setlocal DisableDelayedExpansion
title Academic homepage - Jekyll
pushd "%~dp0" || exit /b 1
if exist "E:\Ruby33-x64\bin\ruby.exe" set "PATH=E:\Ruby33-x64\bin;%PATH%"
where ruby.exe >nul 2>&1
if errorlevel 1 (
    echo Ruby was not found. Install Ruby+Devkit 3.3 x64 from https://rubyinstaller.org/downloads/
    echo Then reopen this launcher.
    goto failed
)

rem Keep Windows platform changes out of the tracked Linux lockfile.
set "BUNDLE_GEMFILE=%CD%\.bundle\windows\Gemfile"
set "BUNDLE_PATH=%CD%\.bundle\gems"
set "BUNDLE_APP_CONFIG=%CD%\.bundle\windows"
set "JEKYLL_ENV=development"
if not exist ".bundle\windows" mkdir ".bundle\windows"
rem Forced polling works without the optional Windows directory monitor.
findstr /V /C:"wdm" Gemfile > "%BUNDLE_GEMFILE%"
if errorlevel 1 goto failed
fc /b Gemfile.lock "%BUNDLE_GEMFILE%.original" >nul 2>&1
if errorlevel 1 (
    copy /y Gemfile.lock "%BUNDLE_GEMFILE%.lock" >nul || goto failed
    copy /y Gemfile.lock "%BUNDLE_GEMFILE%.original" >nul || goto failed
)
echo Checking Jekyll dependencies...
call bundle check >nul 2>&1
if errorlevel 1 (
    echo Installing Windows dependencies. This may take a few minutes on the first run.
    call bundle install --jobs 4 --retry 2
    if errorlevel 1 goto failed
)
echo.
echo Starting Jekyll. Wait for "Server running", then open:
echo.
echo     http://localhost:4000/
echo.
echo Keep this window open. Press Ctrl+C to stop.
call bundle exec jekyll serve --host 127.0.0.1 --port 4000 --livereload --livereload-port 35730 --force_polling
if errorlevel 1 goto failed
popd
exit /b 0

:failed
echo.
echo Preview could not start. See the error above.
popd
pause
exit /b 1
