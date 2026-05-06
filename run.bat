@echo off
title Social Downloader Bot - S7_BI
echo [1/2] Checking and installing requirements...
pip install -r requirements.txt
echo [2/2] Starting the bot...
python bot.py
pause
