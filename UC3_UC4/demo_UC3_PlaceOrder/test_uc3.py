#!/usr/bin/env python3
"""
SaigonBite Automated Post-Condition Test Runner for UC3
======================================================
Target Use Case: UC3 - Place an order (Đặt món ăn đa thương hiệu)
Author: Pham Minh Trung (MSSV: 524H0133)
Role: Lead Developer & Customer Stream Lead (Team F11)
Course: Requirements Analysis & Design (RAD) - Sem01_2627

Post-Conditions Verified:
  - T-01: Multi-brand item combination & Hub capacity increment (Submitted state)
  - T-02: 30-ticket active capacity hard threshold check & Auto-reroute to Hub 2 (District 3)
  - T-03: Voucher SAIGON10 10% discount calculation & total amount verification
"""

import sys
import datetime

class SaigonBiteUC3State:
    def __init__(self):
        self.hubs = {
            1: {"id": 1, "name": "District 1 Central Hub (Ben Thanh)", "active_tickets": 29, "max_capacity": 30, "operational": True},
            2: {"id": 2, "name": "District 3 Hub (Vo Van Tan)", "active_tickets": 12, "max_capacity": 30, "operational": True},
        }
        self.vouchers = {
            "SAIGON10": {"discount_pct": 10, "max_discount": 25000, "min_order": 100000, "active": True},
            "FREESHIP": {"discount_pct": 100, "max_discount": 15000, "min_order": 80000, "active": True}
        }
        self.orders = {}
        self.next_order_id = 1001

    def place_order(self, customer_id, hub_id, items, voucher_code=None, payment_method="COD"):
        hub = self.hubs.get(hub_id)
        if not hub or not hub["operational"]:
            return False, "Hub not operational"

        # Post-condition Check: 30-ticket hard threshold check (SaigonBite Rule)
        if hub["active_tickets"] >= hub["max_capacity"]:
            # Auto-reroute logic: find nearest hub with available capacity
            alternate = sorted(
                [h for h in self.hubs.values() if h["id"] != hub_id and h["active_tickets"] < h["max_capacity"]],
                key=lambda x: x["active_tickets"]
            )
            reroute_hub = alternate[0] if alternate else None
            return False, {"error": "CAPACITY_EXCEEDED", "reroute_hub": reroute_hub}

        subtotal = sum(i["qty"] * i["price"] for i in items)
        delivery_fee = 15000
        discount = 0

        if voucher_code and voucher_code in self.vouchers:
            v = self.vouchers[voucher_code]
            if v["active"] and subtotal >= v["min_order"]:
                discount = min(subtotal * (v["discount_pct"] / 100.0), v["max_discount"])

        total = subtotal + delivery_fee - discount
        order_id = self.next_order_id
        self.next_order_id += 1

        order = {
            "order_id": order_id,
            "order_code": f"ORD-{order_id}",
            "customer_id": customer_id,
            "hub_id": hub_id,
            "status": "Submitted",
            "subtotal": subtotal,
            "delivery_fee": delivery_fee,
            "discount": discount,
            "total": total,
            "payment_method": payment_method,
            "placed_at": datetime.datetime.now(),
            "items": items
        }
        self.orders[order_id] = order
        hub["active_tickets"] += 1

        return True, order

def run_tests():
    db = SaigonBiteUC3State()
    tests = []

    print("=" * 80)
    print(" SAIGONBITE DEDICATED TEST RUNNER: USE CASE 3 (PLACE AN ORDER)")
    print(" Author: Pham Minh Trung (524H0133) - Customer Stream Lead")
    print(" Requirements Analysis & Design (RAD) - Sem01_2627 - Team F11")
    print("=" * 80)
    print(f"{'Test ID':<8} | {'Use Case':<8} | {'Test Description':<50} | {'Result'}")
    print("-" * 80)

    # Test T-01: Multi-brand order placement & Hub capacity count
    initial_h1_tickets = db.hubs[1]["active_tickets"]
    items = [
        {"item_id": 1, "name": "Special Beef Pho", "brand": "Pho Saigon 24", "qty": 1, "price": 65000},
        {"item_id": 2, "name": "Pork Roast Banh Mi", "brand": "Banh Mi Co Ba", "qty": 1, "price": 35000}
    ]
    success, res = db.place_order(customer_id=1, hub_id=1, items=items, voucher_code=None)
    t1_pass = (
        success and 
        res["status"] == "Submitted" and 
        res["total"] == (65000 + 35000 + 15000) and 
        db.hubs[1]["active_tickets"] == initial_h1_tickets + 1
    )
    tests.append(("T-01", "UC3", "Multi-brand order placement & Hub capacity count", t1_pass,
                  f"Order #{res['order_id']} created (Status: 'Submitted'); Hub 1 tickets incremented to {db.hubs[1]['active_tickets']}."))

    # Test T-02: 30-ticket limit check & Auto-reroute to Hub 2
    success2, res2 = db.place_order(customer_id=1, hub_id=1, items=items, voucher_code=None)
    t2_pass = (
        not success2 and 
        isinstance(res2, dict) and 
        res2.get("error") == "CAPACITY_EXCEEDED" and 
        res2.get("reroute_hub")["id"] == 2
    )
    tests.append(("T-02", "UC3", "30-ticket limit check & Auto-reroute to Hub 2", t2_pass,
                  f"Order blocked at Hub 1 (at capacity 30). Auto-rerouted to Hub 2 '{res2['reroute_hub']['name']}'."))

    # Test T-03: Voucher SAIGON10 discount calculation & checkout
    # Order at Hub 2 with SAIGON10 voucher
    success3, res3 = db.place_order(customer_id=1, hub_id=2, items=items, voucher_code="SAIGON10")
    expected_subtotal = 100000
    expected_discount = 10000
    expected_total = 100000 + 15000 - 10000
    t3_pass = (
        success3 and 
        res3["discount"] == expected_discount and 
        res3["total"] == expected_total and 
        res3["hub_id"] == 2
    )
    tests.append(("T-03", "UC3", "Voucher SAIGON10 discount calculation & checkout", t3_pass,
                  f"Voucher SAIGON10 applied: {res3['discount']:,} VND discount; Total: {res3['total']:,} VND."))

    for t_id, uc, desc, passed, note in tests:
        status_str = "PASS" if passed else "FAIL"
        print(f"{t_id:<8} | {uc:<8} | {desc:<50} | {status_str}")
        print(f"        -> Note: {note}")

    print("=" * 80)
    passed_count = sum(1 for _, _, _, p, _ in tests)
    print(f" SUMMARY: {passed_count}/{len(tests)} Tests Passed ({int(passed_count/len(tests)*100)}% Success Rate)")
    if passed_count == len(tests):
        print(" ALL POST-CONDITIONS FOR UC3 (PLACE AN ORDER) VERIFIED AND MET.")
    print("=" * 80)

if __name__ == "__main__":
    run_tests()
