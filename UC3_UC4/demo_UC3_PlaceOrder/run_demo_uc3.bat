@echo off
title SaigonBite - Demo UC3: Place an Order | Pham Minh Trung (524H0133)
echo ================================================================================
echo  SAIGONBITE CLOUD KITCHEN - DEMO DEDICATED TO USE CASE 3
echo  Use Case: UC3 - Place an order (Dat mon da thuong hieu, 30 ve & Auto-Reroute)
echo  Author: Pham Minh Trung (MSSV: 524H0133) - Team F11 - RAD Sem01_2627
echo ================================================================================
echo.
echo [1/2] Dang mo giao dien Web Frontend UC3 tren trinh duyet...
start index.html
echo.
echo [2/2] Dang chay kiem thu tu dong 3 Post-conditions (T-01, T-02, T-03)...
echo.
python test_uc3.py
echo.
echo Nhan phim bat ky de thoat...
pause >nul
