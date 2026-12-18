# Chuẩn bị tọa độ đa giác (Polygon Geolocation) đáp ứng quy định EUDR châu Âu

> **Nhóm chuyên môn:** Nông nghiệp, OCOP, HTX & ESG Xanh | **Kho độc lập:** `vbc-official/agr-eudr-geolocation-polygon-trace` | **Giấy phép:** MIT

Hướng dẫn doanh nghiệp xuất khẩu cà phê, cao su, gỗ và sản phẩm gỗ sang Liên minh châu Âu (EU) thu thập tọa độ GPS/đa giác (Polygon) vùng trồng, kiểm tra mốc không gây mất rừng sau 31/12/2020, lập hồ sơ thẩm định trách nhiệm giải trình (DDS) theo Quy định EUDR.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Chuẩn bị tọa độ đa giác (Polygon Geolocation) đáp ứng quy định EUDR châu Âu** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Doanh nghiệp xuất khẩu cà phê, cao su, gỗ, ca cao hoặc các sản phẩm chế biến từ các mặt hàng này sang thị trường EU cần chuẩn bị dữ liệu EUDR.
- Cần hướng dẫn kỹ thuật thu thập tọa độ điểm (Point) cho lô đất < 4 ha và tọa độ đa giác (Polygon) cho lô đất >= 4 ha ở định dạng GeoJSON.
- Cần xây dựng hệ thống tách biệt lô hàng (Segregation) và nộp Tuyên bố thẩm định trách nhiệm giải trình (Due Diligence Statement - DDS) trên Hệ thống thông tin EU.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `agr-eudr-geolocation-polygon-trace` để thực hiện: Chuẩn bị tọa độ đa giác (Polygon Geolocation) đáp ứng quy định EUDR châu Âu."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Chuẩn bị tọa độ đa giác (Polygon Geolocation) đáp ứng quy định EUDR châu Âu."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Chuẩn bị tọa độ đa giác (Polygon Geolocation) đáp ứng quy định EUDR châu Âu."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Quy định (EU) 2023/1115 về Chống phá rừng và suy thoái rừng của Liên minh châu Âu (EUDR - EU Deforestation Regulation).
- Mốc thời gian cắt giảm (Cut-off date): Ngày 31/12/2020 - sản phẩm xuất khẩu sang EU tuyệt đối không được sản xuất trên đất bị phá rừng hoặc suy thoái rừng sau ngày 31/12/2020.
- Pháp luật Việt Nam về Lâm nghiệp (Luật Lâm nghiệp 2017), Đất đai (Luật Đất đai 2024) và quyền sử dụng đất hợp pháp tại vùng sản xuất.

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Mặt hàng & mã HS xuất khẩu** | Danh mục sản phẩm thuộc 7 nhóm hàng hóa EUDR (cà phê, cao su, gỗ, ca cao, dầu cọ, đậu nành, gia súc) và mã HS đối chiếu Phụ lục I EUDR. |
| **Danh sách hộ trồng / chủ rừng** | Thông tin các hộ nông dân hoặc lâm trường cung cấp nguyên liệu, diện tích từng lô đất và giấy tờ chứng minh quyền sử dụng đất hợp pháp. |
| **Dữ liệu không gian địa lý hiện có** | Tọa độ GPS điểm hoặc file ranh giới bản đồ địa chính/shapefile/KML hiện có của vùng nguyên liệu. |
| **Quy trình thu mua & chế biến** | Sơ đồ luồng hàng từ vườn/rừng -> đại lý thu gom -> nhà máy chế biến -> đóng container xuất khẩu. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Mặt hàng & mã HS xuất khẩu": "<Danh mục sản phẩm thuộc 7 nhóm hàng hóa EUDR (cà>",
  "Danh sách hộ trồng / chủ rừng": "<Thông tin các hộ nông dân hoặc lâm trường cung c>",
  "Dữ liệu không gian địa lý hiện có": "<Tọa độ GPS điểm hoặc file ranh giới bản đồ địa c>",
  "Quy trình thu mua & chế biến": "<Sơ đồ luồng hàng từ vườn/rừng -> đại lý thu gom >"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Xác định phạm vi mã HS chịu EUDR và thiết lập chuỗi cung ứng tách biệt
  - Kiểm tra mã HS của sản phẩm xuất khẩu có nằm trong Phụ lục I của EUDR hay không.
  - Thiết lập quy trình tách biệt vật lý (Segregation) tại điểm thu mua và nhà máy: tuyệt đối không trộn lẫn nguyên liệu có tọa độ hợp lệ với nguyên liệu trôi nổi không rõ nguồn gốc (vì EUDR không chấp nhận mô hình Mass Balance trộn lẫn).

### Bước 2: Thu thập tọa độ địa lý (Geolocation) chuẩn WGS 84 / GeoJSON
  - Đối với lô đất có diện tích < 4 hecta (trừ gia súc): Thu thập ít nhất 01 tọa độ điểm (Point - Vĩ độ/Kinh độ với tối thiểu 6 chữ số thập phân, hệ quy chiếu WGS 84) hoặc khuyến khích đo luôn đa giác.
  - Đối với lô đất có diện tích >= 4 hecta: Bắt buộc đo vẽ ranh giới khép kín dạng Đa giác (Polygon) gồm nhiều điểm đỉnh nối liền nhau, xuất ra định dạng GeoJSON chuẩn.

### Bước 3: Kiểm tra chéo bản đồ rừng mốc 31/12/2020 và tính hợp pháp đất đai
  - Chồng lấp (overlay) lớp tọa độ GeoJSON lên ảnh vệ tinh lịch sử và bản đồ hiện trạng rừng mốc 31/12/2020 để xác minh 0% diện tích bị phá rừng sau mốc thời gian này.
  - Thu thập bản sao Giấy chứng nhận quyền sử dụng đất (Sổ đỏ/Sổ xanh) hoặc hợp đồng giao khoán đất lâm nghiệp hợp pháp theo pháp luật Việt Nam.

### Bước 4: Đánh giá rủi ro (Risk Assessment) và Giảm thiểu rủi ro
  - Đánh giá rủi ro trộn lẫn trong chuỗi thu gom qua nhiều cấp đại lý/thương lái.
  - Áp dụng các biện pháp giảm thiểu rủi ro (kiểm tra thực địa, đối chiếu sản lượng thu mua với diện tích vườn) để đưa mức rủi ro về 'Không đáng kể' (Negligible Risk).

### Bước 5: Cung cấp dữ liệu cho nhà nhập khẩu EU nộp DDS trên EU Information System
  - Truyền file GeoJSON cùng hồ sơ tính hợp pháp cho nhà nhập khẩu tại EU để họ nộp Tuyên bố thẩm định trách nhiệm giải trình (DDS) lên Cổng thông tin EUDR và nhận Mã tham chiếu DDS (Reference Number) điền vào tờ khai hải quan.
  - Lưu trữ toàn bộ dữ liệu định vị, đánh giá rủi ro và mã tham chiếu DDS tối thiểu 05 năm kể từ ngày xuất khẩu để sẵn sàng phục vụ kiểm tra hậu kiểm của cơ quan có thẩm quyền EU.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Quy tắc kích thước tọa độ EUDR (Điều 9): Lô đất < 4 ha cho phép dùng 1 điểm tọa độ (Point) hoặc Polygon; Lô đất >= 4 ha BẮT BUỘC dùng Polygon khép kín (điểm đầu và điểm cuối trùng nhau).
- Độ chính xác tọa độ: Hệ tọa độ WGS 84 (EPSG:4326), tối thiểu 6 chữ số sau dấu phẩy (ví dụ: `12.666194, 108.037750`) để đảm bảo sai số vị trí dưới ~10 cm - 1 mét.
- Quy tắc Không trộn lẫn: Nếu một lô cà phê xuất khẩu trộn 99% hàng có tọa độ hợp lệ với 1% hàng không rõ nguồn gốc, toàn bộ lô hàng đó bị coi là không tuân thủ EUDR.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Lấy tọa độ của nhà văn hóa xã, trụ sở HTX hoặc kho thu mua thay cho tọa độ thực tế của từng lô vườn/rừng trồng.
- [!] File GeoJSON bị lỗi hình học (đa giác không khép kín, tự cắt nhau, sai hệ tọa độ VN-2000 chưa chuyển đổi sang WGS 84) khiến hệ thống EU từ chối tiếp nhận.
- [!] Thu mua qua thương lái cấp 1, cấp 2 rồi trộn chung bao bì tại kho mà không gắn mã truy xuất từng vườn.

### Checklist đầu ra bắt buộc
- [ ] Hướng dẫn kỹ thuật đo vẽ Polygon / Point chuẩn WGS 84 và cấu trúc file GeoJSON nộp EUDR
- [ ] Bộ hồ sơ kiểm chứng tính hợp pháp quyền sử dụng đất theo pháp luật Việt Nam
- [ ] Quy trình tách biệt chuỗi cung ứng (Segregation SOP) tại đại lý thu gom và nhà máy
- [ ] Checklist dữ liệu đầu vào phục vụ Tuyên bố thẩm định trách nhiệm giải trình (DDS)

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/agr-eudr-geolocation-polygon-trace.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\agr-eudr-geolocation-polygon-trace` (Windows) hoặc `~/.gemini/config/plugins/agr-eudr-geolocation-polygon-trace` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/agr-eudr-geolocation-polygon-trace/` vào `.agents/skills/agr-eudr-geolocation-polygon-trace` hoặc `.claude/skills/agr-eudr-geolocation-polygon-trace`.

### Cấu trúc tệp trong Repository
```text
agr-eudr-geolocation-polygon-trace/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/agr-eudr-geolocation-polygon-trace/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
