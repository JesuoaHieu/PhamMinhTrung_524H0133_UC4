@echo off
title SaigonBite - Demo UC4: Track & Cancel Order | Pham Minh Trung (524H0133)
echo ================================================================================
echo  SAIGONBITE CLOUD KITCHEN - DEMO DEDICATED TO USE CASE 4
echo  Use Case: UC4 - Track an order & Cancel order (Live GPS, State Machine & Release)
echo  Author: Pham Minh Trung (MSSV: 524H0133) - Team F11 - RAD Sem01_2627
echo ================================================================================
echo.
echo [1/2] Dang mo giao dien Web Frontend UC4 tren trinh duyet...
start index.html
echo.
echo [2/2] Dang chay kiem thu tu dong 3 Post-conditions (T-04, T-05, T-06)...
echo.
python test_uc4.py
echo.
echo Nhan phim bat ky de thoat...
pause >nul
