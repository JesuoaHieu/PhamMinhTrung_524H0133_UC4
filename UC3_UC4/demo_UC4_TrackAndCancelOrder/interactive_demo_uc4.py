#!/usr/bin/env python3
"""
SaigonBite - Interactive CLI Demo for UC4: Track & Cancel Order
Author: Pham Minh Trung (MSSV: 524H0133) - Customer Stream Lead
Team F11 - Requirements Analysis and Design (RAD) - Sem01_2627
"""

import sys
import time

class UC4DemoCLI:
    def __init__(self):
        self.hub1_tickets = 28
        self.hub1_max = 30
        self.order_status = "Submitted"
        self.courier_name = "Tran Van Chien"
        self.courier_gps = (10.7725, 106.6980)
        self.eta_minutes = 25

    def print_header(self):
        print("\n" + "=" * 70)
        print("  SAIGONBITE CLOUD KITCHEN - INTERACTIVE DEMO USE CASE 4")
        print("  UC4: Track an order & Cancel order (Live GPS, State Machine & Release)")
        print("  Tac gia / Thuyet trinh: Pham Minh Trung (MSSV: 524H0133) - Team F11")
        print("=" * 70)

    def show_status(self):
        print("\n[THONG TIN THEO DOI DON HANG #ORD-1001]")
        print(f"  * Trang thai hien tai (State)  : [{self.order_status}]")
        print(f"  * Cong suat Hub 1 (Ben Thanh)  : {self.hub1_tickets}/{self.hub1_max} ve dang phuc vu")
        print(f"  * Tai xe giao hang (Courier)   : {self.courier_name}")
        print(f"  * Toa do GPS Shipper           : {self.courier_gps[0]}° N, {self.courier_gps[1]}° E")
        print(f"  * Uoc tinh thoi gian giao (ETA): {self.eta_minutes} phut")
        print("  * Dia chi khach hang           : 120 Le Loi, Ben Thanh, Q1 (1.2 km)")

    def track_order(self):
        print("\n--- THUC HIEN THAO TAC: TRUY VAN GPS & ETA THOI GIAN THUC ---")
        time.sleep(0.3)
        print(">>> [POST-CONDITION T-04 PASSED - LIVE TELEMETRY]:")
        print(f"    - Don hang #ORD-1001 dang o trang thai: '{self.order_status}'.")
        print(f"    - Shipper {self.courier_name} dang di chuyen voi van toc 24 km/h.")
        print(f"    - Toa do GPS cap nhat: {self.courier_gps[0]}, {self.courier_gps[1]}.")
        print(f"    - ETA du kien: {self.eta_minutes} phut.")

    def advance_cooking(self):
        if self.order_status == "Cancelled":
            print("\n[LOI]: Don hang da bi huy, khong the vao bep nau.")
            return
        self.order_status = "Cooking"
        self.eta_minutes = 20
        print("\n>>> [STATE TRANSITION]: Don hang #ORD-1001 chuyen sang 'Cooking' (Bep dang nau).")
        print("    Luu y nghiep vu: Tu thoi diem nay, quyen huy don se bi he thong KHOA LAI.")

    def advance_transit(self):
        if self.order_status == "Cancelled":
            print("\n[LOI]: Don hang da bi huy.")
            return
        self.order_status = "In_Transit"
        self.eta_minutes = 12
        print("\n>>> [STATE TRANSITION]: Don hang #ORD-1001 chuyen sang 'In_Transit' (Shipper dang giao).")
        print(f"    Shipper {self.courier_name} da lay hang tai Hub 1. ETA rut ngan con: 12 phut.")

    def advance_delivered(self):
        if self.order_status == "Cancelled":
            print("\n[LOI]: Don hang da bi huy.")
            return
        self.order_status = "Delivered"
        self.eta_minutes = 0
        print("\n>>> [STATE TRANSITION]: Don hang #ORD-1001 chuyen sang 'Delivered' (Hoan tat giao hang).")

    def cancel_order_attempt(self):
        print(f"\n--- THUC HIEN THAO TAC: YEU CAU HUY DON KHI DANG O [{self.order_status}] ---")
        time.sleep(0.3)
        if self.order_status in ("Submitted", "Pending"):
            self.order_status = "Cancelled"
            self.hub1_tickets = max(0, self.hub1_tickets - 1)
            print(">>> [POST-CONDITION T-05 PASSED - CAPACITY DEALLOCATION]:")
            print("    [HTTP 200 OK - HUY DON THANH CONG]")
            print("    Don hang duoc huy hop le vi bep chua bat dau nau.")
            print("    Trang thai don doi sang: 'Cancelled'.")
            print(f"    HE THONG GIAI PHONG 1 VE CONG SUAT: Hub 1 giam xuong con {self.hub1_tickets}/{self.hub1_max} ve.")
        else:
            print(">>> [POST-CONDITION T-06 PASSED - CANCELLATION GUARD]:")
            print("    [HTTP 400 BAD REQUEST - TU CHOI HUY DON!]")
            print(f"    CANH BAO VI PHAM NGHIEP VU: Don hang da o trang thai '{self.order_status}' (bep dang nau / shipper dang giao).")
            print("    He thong KHOA chuc nang huy de tranh ton that thiet hai nguyen vat lieu cho quan!")

    def run_tests(self):
        print("\n--- CHAY BO KIEM THU TU DONG POST-CONDITIONS (UC4) ---")
        import subprocess
        subprocess.run([sys.executable, "test_uc4.py"])

    def menu(self):
        while True:
            self.print_header()
            self.show_status()
            print("\n[CHON PHIM DE DEMO CHO THAY XEM]:")
            print("  1. Truy van vi tri GPS shipper & ETA thoi gian thuc (T-04)")
            print("  2. Bep nhan don -> Chuyen sang trang thai 'Cooking'")
            print("  3. Shipper lay hang -> Chuyen sang trang thai 'In_Transit'")
            print("  4. Hoan tat don hang -> Chuyen sang 'Delivered'")
            print("  5. THU NGHIEM HUY DON HANG (Kiem tra quy tac nghiep vu T-05 va T-06)")
            print("  6. Reset lai don ve Submitted & Hub 1 ve 28 ve")
            print("  7. Chay kiem thu tu dong Post-conditions UC4 (T-04, T-05, T-06)")
            print("  0. Thoat demo")

            try:
                choice = input("\nNhap lua chon cua ban (0-7): ").strip()
            except (KeyboardInterrupt, EOFError):
                break

            if choice == "1":
                self.track_order()
            elif choice == "2":
                self.advance_cooking()
            elif choice == "3":
                self.advance_transit()
            elif choice == "4":
                self.advance_delivered()
            elif choice == "5":
                self.cancel_order_attempt()
            elif choice == "6":
                self.order_status = "Submitted"
                self.hub1_tickets = 28
                self.eta_minutes = 25
                print("\n[RESET]: Da dua don ve 'Submitted' va Hub 1 ve 28 ve.")
            elif choice == "7":
                self.run_tests()
            elif choice == "0":
                print("\nKet thuc phien demo UC4. Cam on ban!")
                break
            else:
                print("\nLua chon khong hop le, vui long chon tu 0 den 7.")

            try:
                input("\n>> Nhan Enter de tiep tuc...")
            except (KeyboardInterrupt, EOFError):
                break

if __name__ == "__main__":
    cli = UC4DemoCLI()
    cli.menu()
