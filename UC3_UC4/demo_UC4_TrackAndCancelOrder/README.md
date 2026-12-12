# Use Case 4: Track an Order & Cancel Order (Theo dõi tiến độ & Hủy đơn)
## Dedicated Demo Package for Pham Minh Trung (MSSV: 524H0133)

**Course:** Requirements Analysis and Design (RAD) – Sem01_2627  
**Team:** Team F11  
**Author & Presenter:** **Phạm Minh Trung (524H0133)**  
**Role:** Customer Stream Lead (Scrum Master Sprint 1)

---

## 1. Mục tiêu & Phạm vi của Use Case 4
Use Case 4 xử lý việc theo dõi và thay đổi trạng thái vòng đời của đơn hàng:
1. **Theo dõi trạng thái thời gian thực (Order Lifecycle Tracking):** Quản lý tiến độ qua 4 giai đoạn bằng máy trạng thái hữu hạn (Finite State Machine):
   `Submitted` $\rightarrow$ `Cooking` $\rightarrow$ `In_Transit` $\rightarrow$ `Delivered`.
2. **Định vị GPS Shipper trực tiếp (Live Telemetry & ETA):** Truy xuất tọa độ thời gian thực của tài xế (`10.7725, 106.6980`), vận tốc và thời gian dự kiến giao hàng (ETA).
3. **Quy tắc kiểm soát hủy đơn (State-Guarded Cancellation):**
   - **Được phép hủy:** Khi đơn hàng còn ở trạng thái `Submitted` (chưa vào bếp nấu). Khi hủy thành công, hệ thống giải phóng ngay lập tức **1 vé công suất** trả về cho Hub (`hub.CurrentActiveTickets--`).
   - **Bị cấm hủy:** Khi đơn hàng đã chuyển sang trạng thái `Cooking` (bếp đã nhận đơn chế biến). Hệ thống trả về mã lỗi HTTP 400 để chống lãng phí nguyên vật liệu.

---

## 2. Các file trong thư mục này
- `index.html`: Giao diện Web Frontend độc lập, trực quan, chuyên sâu cho UC4 (có thanh tiến trình 4 bước và bản đồ GPS chuyển động).
- `test_uc4.py`: Kịch bản kiểm thử tự động 3 hậu điều kiện (T-04, T-05, T-06) chạy trong 0.5 giây.
- `run_demo_uc4.bat`: File 1-click kích hoạt đồng thời cả Web UI và kịch bản test.
- `README.md`: Hướng dẫn thuyết trình và vấn đáp này.

---

## 3. Cách demo trước Giảng viên (30 giây lấy điểm tối đa)
1. **Mở giao diện:** Click đúp vào `run_demo_uc4.bat` (hoặc mở trực tiếp `index.html`).
2. **Thao tác 1 (Demo Tracking & Chuyển trạng thái):**
   - Đơn `ORD-1001` đang ở `Submitted`, ETA `25 phút`.
   - Bấm nút **[Chuyển sang: Cooking]** $\rightarrow$ Bước 2 sáng đèn.
   - Bấm nút **[Chuyển sang: In_Transit]** $\rightarrow$ Icon Shipper trên bản đồ chuyển động mượt mà, ETA giảm còn `12 phút`.
   - Nói với Thầy: *"Thưa Thầy, hệ thống tự động cập nhật tọa độ GPS và tính toán ETA chuẩn xác theo vòng đời đơn hàng (Test T-04 PASS)"*.
3. **Thao tác 2 (Demo Luật Chặn Hủy Đơn khi đang Cooking):**
   - Trong khi đơn đang ở trạng thái `Cooking`, bấm nút **[Hủy đơn hàng ngay]**.
   - Hộp cảnh báo màu đỏ bật lên: *"Từ chối Hủy Đơn: Đơn hàng đã ở trạng thái Cooking nên không thể hủy"*.
   - Nói với Thầy: *"Thưa Thầy, theo đúng Business Rule của SaigonBite, khi bếp đã chuẩn bị món, hệ thống lập tức khóa quyền hủy đơn để bảo vệ chi phí vận hành (Test T-06 PASS)"*.
4. **Thao tác 3 (Demo Hủy hợp lệ & Giải phóng vé công suất):**
   - Bấm nút **[Reset Demo]** ở góc trên để đưa đơn về `Submitted` (Hub 1: 28 vé).
   - Bấm nút **[Hủy đơn hàng ngay]**.
   - Màn hình báo thành công, đơn chuyển sang `Cancelled` màu đỏ và thanh công suất Hub 1 giảm ngay từ 28 xuống **27 vé**!
   - Nói với Thầy: *"Thưa Thầy, việc giải phóng vé diễn ra nguyên tử (atomic deallocation), giúp trạm có thể nhận đơn mới ngay lập tức (Test T-05 PASS)"*.

---

## 4. Ma trận kiểm thử Post-conditions (100% PASS)
| Test ID | Tên Post-Condition | Kết quả kiểm chứng | Trạng thái |
| :---: | :--- | :--- | :---: |
| **T-04** | Real-time order tracking & courier GPS telemetry | Theo dõi trạng thái đơn hàng, tọa độ GPS shipper `10.7725, 106.6980` và ETA. | **PASS** |
| **T-05** | Order cancellation before cooking & capacity release | Hủy đơn khi còn ở `Submitted`, đơn sang `Cancelled`, Hub giảm 1 vé công suất. | **PASS** |
| **T-06** | Reject order cancellation when status is 'Cooking' | Chặn hủy đơn khi đơn đã chuyển sang `Cooking` trong bếp (HTTP 400). | **PASS** |
