# Use Case 3: Place an Order (Đặt món ăn đa thương hiệu)
## Dedicated Demo Package for Pham Minh Trung (MSSV: 524H0133)

**Course:** Requirements Analysis and Design (RAD) – Sem01_2627  
**Team:** Team F11  
**Author & Presenter:** **Phạm Minh Trung (524H0133)**  
**Role:** Customer Stream Lead (Scrum Master Sprint 1)

---

## 1. Mục tiêu & Phạm vi của Use Case 3
Use Case 3 xử lý toàn bộ quy trình đặt hàng từ phía khách hàng trên mô hình Cloud Kitchen (OFDH):
1. **Gộp giỏ hàng đa thương hiệu (Multi-brand Cart):** Khách chọn món từ nhiều quán ảo (`Phở Sài Gòn 24`, `Bánh Mì Cô Ba`, `Trà Đào Gong Cha`) cùng thuộc Hub 1 (Bến Thành) vào chung 1 đơn duy nhất.
2. **Tính phí giao hàng cố định:** 15.000 VNĐ cho đơn hàng trong bán kính 7.0 km.
3. **Chiết tính Voucher:** Áp dụng mã `SAIGON10` (giảm 10%, tối đa 25.000đ cho đơn từ 100.000đ).
4. **Quy tắc chặn công suất (Capacity Guard):** Mỗi Hub chỉ được phục vụ tối đa **30 vé đồng thời**.
5. **Thuật toán tự động Reroute:** Khi Hub 1 đạt 30 vé, hệ thống tự động chặn đơn và chuyển hướng (Auto-Reroute) sang Hub lân cận còn trống (Hub 2 - Võ Văn Tần) với mã HTTP 429.

---

## 2. Các file trong thư mục này
- `index.html`: Giao diện Web Frontend độc lập, trực quan, chuyên sâu cho UC3.
- `test_uc3.py`: Kịch bản kiểm thử tự động 3 hậu điều kiện (T-01, T-02, T-03) chạy trong 0.5 giây.
- `run_demo_uc3.bat`: File 1-click kích hoạt đồng thời cả Web UI và kịch bản test.
- `README.md`: Hướng dẫn thuyết trình và vấn đáp này.

---

## 3. Cách demo trước Giảng viên (30 giây lấy điểm tối đa)
1. **Mở giao diện:** Click đúp vào `run_demo_uc3.bat` (hoặc mở trực tiếp `index.html`).
2. **Thao tác 1 (Đặt hàng thông thường):**
   - Giữ nguyên số lượng 1 tô Phở (65k) + 1 Bánh mì (35k) + Voucher `SAIGON10` -> Tổng tiền: 105.000đ.
   - Bấm nút **[1. Đặt đơn hàng ngay]**.
   - Chỉ vào màn hình nói: *"Thưa Thầy, đơn đã tạo thành công ở trạng thái Submitted, và thanh công suất Hub 1 tăng từ 28 lên 29/30 vé (Test T-01 & T-03 PASS)"*.
3. **Thao tác 2 (Kích hoạt luật quá tải 30 vé & Auto-Reroute):**
   - Bấm nút **[2. Thử nghiệm kịch bản Vượt công suất (>30 vé)]**.
   - Hộp thông báo màu vàng bật lên.
   - Nói với Thầy: *"Thưa Thầy, khi Hub 1 đạt ngưỡng tối đa 30 vé, thuật toán Capacity Guard của em lập tức kích hoạt, trả về mã HTTP 429 và tự động chuyển hướng đơn sang Hub 2 Võ Văn Tần còn trống (Test T-02 PASS)"*.

---

## 4. Ma trận kiểm thử Post-conditions (100% PASS)
| Test ID | Tên Post-Condition | Kết quả kiểm chứng | Trạng thái |
| :---: | :--- | :--- | :---: |
| **T-01** | Multi-brand order placement & Hub capacity count | Đơn hàng tạo ở trạng thái `Submitted`, Hub 1 tăng 1 vé. | **PASS** |
| **T-02** | 30-ticket limit check & Auto-reroute to Hub 2 | Chặn đơn khi Hub 1 đủ 30 vé, tự động reroute sang Hub 2. | **PASS** |
| **T-03** | Voucher SAIGON10 discount calculation & checkout | Giảm 10.000đ từ voucher `SAIGON10`, tổng thanh toán 105.000đ. | **PASS** |
