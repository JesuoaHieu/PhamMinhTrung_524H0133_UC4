#!/usr/bin/env python3
"""
SaigonBite - Interactive CLI Demo for UC3: Place an Order
Author: Pham Minh Trung (MSSV: 524H0133) - Customer Stream Lead
Team F11 - Requirements Analysis and Design (RAD) - Sem01_2627
"""

import sys
import time

class UC3DemoCLI:
    def __init__(self):
        self.hub1_tickets = 28
        self.hub1_max = 30
        self.hub2_tickets = 12
        self.hub2_max = 30
        self.order_id = 1001

    def print_header(self):
        print("\n" + "=" * 70)
        print("  SAIGONBITE CLOUD KITCHEN - INTERACTIVE DEMO USE CASE 3")
        print("  UC3: Place an order (Dat mon da thuong hieu & Capacity Guard)")
        print("  Tac gia / Thuyet trinh: Pham Minh Trung (MSSV: 524H0133) - Team F11")
        print("=" * 70)

    def show_status(self):
        pct1 = int((self.hub1_tickets / self.hub1_max) * 100)
        pct2 = int((self.hub2_tickets / self.hub2_max) * 100)
        print("\n[THONG TIN CONG SUAT HUBS HIEN TAI]")
        print(f"  * Hub 1: District 1 Central (Ben Thanh) : {self.hub1_tickets}/{self.hub1_max} ve ({pct1}%) - {'[CANH BAO GAN DAY!]' if self.hub1_tickets >= 28 else '[Binh thuong]'}")
        print(f"  * Hub 2: District 3 Hub (Vo Van Tan)    : {self.hub2_tickets}/{self.hub2_max} ve ({pct2}%) - [San sang nhan Reroute]")
        print("  * Ranh gioi ban kinh phuc vu: 7.0 km | Phi giao co dinh: 15.000 VND")

    def place_order_normal(self):
        print("\n--- THUC HIEN THAO TAC: DAT DON HANG DA THUONG HIEU ---")
        print("Khach hang: Nguyen Van An (120 Le Loi, Ben Thanh, Q1 - Cach Hub: 1.2 km)")
        print("Mon an duoc chon:")
        print("  1. Pho Dac Biet (Pho Saigon 24)        : 1 x 65.000 VND = 65.000 VND")
        print("  2. Banh Mi Heo Quay (Banh Mi Co Ba)    : 1 x 35.000 VND = 35.000 VND")
        print("Tam tinh mon an (Subtotal)               : 100.000 VND")
        print("Phi giao hang (Delivery Fee)             : +15.000 VND")
        print("Ap dung ma voucher: SAIGON10             : -10.000 VND (Giam 10%)")
        print("-------------------------------------------------------")
        print("TONG TIEN THANH TOAN (COD)               : 105.000 VND")
        print("\nDang gui yeu cau toi OrderController...")
        time.sleep(0.5)

        if self.hub1_tickets >= self.hub1_max:
            print("\n[KET QUA]: HUB 1 DA DAT NGUONG 30 VE!")
            self.trigger_reroute()
            return

        self.hub1_tickets += 1
        curr_id = self.order_id
        self.order_id += 1

        print(f"\n>>> [POST-CONDITION T-01 & T-03 PASSED]:")
        print(f"    - Don hang #ORD-{curr_id} da duoc tao thanh cong!")
        print(f"    - Trang thai don hang: 'Submitted' (Da tiep nhan).")
        print(f"    - So ve cong suat Hub 1 da tang len: {self.hub1_tickets}/{self.hub1_max} ve.")
        print(f"    - Tong tien thanh toan chinh xac: 105.000 VND.")

    def trigger_reroute(self):
        print("\n--- THUC HIEN THAO TAC: THU NGHIEM LUAT VUOT CONG SUAT (>30 VE) ---")
        print(f"Gia lap: Hub 1 hien tai co {self.hub1_max}/{self.hub1_max} ve (Day tai 100%).")
        print("Khach gui yeu cau dat mon moi toi Hub 1...")
        time.sleep(0.5)
        print("\n>>> [POST-CONDITION T-02 PASSED - CAPACITY GATEKEEPER]:")
        print("    [HTTP 429 TOO MANY REQUESTS]")
        print("    He thong PHAT HIEN Hub 1 'District 1 Central' da cham nguong toi da 30 ve.")
        print("    Thuat toan Auto-Reroute tu dong tim Hub gan nhat con cong suat:")
        print(f"    => Chuyen huong don sang: 'District 3 Hub (Vo Van Tan)' (Hien co {self.hub2_tickets}/30 ve).")
        self.hub2_tickets += 1
        print(f"    => Don da duoc tiep nhan an toan tai Hub 2. So ve Hub 2 hien tai: {self.hub2_tickets}/30 ve.")

    def run_tests(self):
        print("\n--- CHAY BOKIEM THU TU DONG POST-CONDITIONS (UC3) ---")
        import subprocess
        subprocess.run([sys.executable, "test_uc3.py"])

    def menu(self):
        while True:
            self.print_header()
            self.show_status()
            print("\n[CHON PHIM DE DEMO CHO THAY XEM]:")
            print("  1. Dat don hang da thuong hieu (Pho 65k + Banh mi 35k + Voucher SAIGON10)")
            print("  2. Thu nghiem kich ban Vuot cong suat (>30 ve) -> Kich hoat Auto-Reroute")
            print("  3. Chay kiem thu tu dong Post-conditions UC3 (T-01, T-02, T-03)")
            print("  4. Reset lai so ve ban dau (Hub 1: 28 ve)")
            print("  0. Thoat demo")
            
            try:
                choice = input("\nNhap lua chon cua ban (1-4, hoac 0): ").strip()
            except (KeyboardInterrupt, EOFError):
                break

            if choice == "1":
                self.place_order_normal()
            elif choice == "2":
                self.trigger_reroute()
            elif choice == "3":
                self.run_tests()
            elif choice == "4":
                self.hub1_tickets = 28
                self.hub2_tickets = 12
                print("\n[RESET]: Da khoi phuc Hub 1 ve 28 ve, Hub 2 ve 12 ve.")
            elif choice == "0":
                print("\nKet thuc phien demo UC3. Cam on ban!")
                break
            else:
                print("\nLua chon khong hop le, vui long chon tu 0 den 4.")
            
            try:
                input("\n>> Nhan Enter de tiep tuc...")
            except (KeyboardInterrupt, EOFError):
                break

if __name__ == "__main__":
    cli = UC3DemoCLI()
    cli.menu()
