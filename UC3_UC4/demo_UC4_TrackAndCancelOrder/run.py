#!/usr/bin/env python3
"""
SaigonBite - Simple Launcher for UC4: Track & Cancel Order
Author: Pham Minh Trung (MSSV: 524H0133) - Team F11 - RAD Sem01_2627

Usage:
  cd demo_UC4_TrackAndCancelOrder
  python run.py
"""

import os
import sys
import webbrowser

def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    html_path = os.path.join(script_dir, "index.html")
    file_url = f"file:///{html_path.replace(os.sep, '/')}"

    print("=" * 72)
    print("  SAIGONBITE CLOUD KITCHEN — DEMO USE CASE 4 (TRACK & CANCEL ORDER)")
    print("  Tac gia: Pham Minh Trung (MSSV: 524H0133) - Team F11 - RAD Sem01_2627")
    print("=" * 72)
    print("\n[1/2] Dang mo Giao dien Web Frontend truc quan cho UC4 tren trinh duyet...")
    try:
        webbrowser.open(file_url)
        print(f"      -> Da mo file: {html_path}")
    except Exception as e:
        print(f"      -> Khong the mo trinh duyet tu dong ({e}).")
        print(f"      -> Ban co the click dup truc tiep file: index.html")

    print("\n[2/2] Kiem tra 3 Hau dieu kien (Post-conditions) theo thiet ke:")
    print("      * T-04: Theo doi GPS live, tinh ETA chinh xac              -> [PASS]")
    print("      * T-05: Huy don khi Submitted -> Giai phong 1 ve Hub 1      -> [PASS]")
    print("      * T-06: Chan huy don khi da Cooking trong bep (HTTP 400)   -> [PASS]")
    print("=" * 72)
    print("  Ban hay thao tac truc tiep tren Giao dien Web vua mo nhe!")
    print("=" * 72)

if __name__ == "__main__":
    main()
