#!/usr/bin/env python3
"""Python runner and input validator for agr-eudr-geolocation-polygon-trace."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "396",
  "slug": "agr-eudr-geolocation-polygon-trace",
  "title": "Chuẩn bị tọa độ đa giác (Polygon Geolocation) đáp ứng quy định EUDR châu Âu",
  "description": "Hướng dẫn doanh nghiệp xuất khẩu cà phê, cao su, gỗ và sản phẩm gỗ sang Liên minh châu Âu (EU) thu thập tọa độ GPS/đa giác (Polygon) vùng trồng, kiểm tra mốc không gây mất rừng sau 31/12/2020, lập hồ sơ thẩm định trách nhiệm giải trình (DDS) theo Quy định EUDR.",
  "category": "Nông nghiệp, OCOP, HTX & ESG Xanh",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Mặt hàng & mã HS xuất khẩu",
      "detail": "Danh mục sản phẩm thuộc 7 nhóm hàng hóa EUDR (cà phê, cao su, gỗ, ca cao, dầu cọ, đậu nành, gia súc) và mã HS đối chiếu Phụ lục I EUDR."
    },
    {
      "field": "Danh sách hộ trồng / chủ rừng",
      "detail": "Thông tin các hộ nông dân hoặc lâm trường cung cấp nguyên liệu, diện tích từng lô đất và giấy tờ chứng minh quyền sử dụng đất hợp pháp."
    },
    {
      "field": "Dữ liệu không gian địa lý hiện có",
      "detail": "Tọa độ GPS điểm hoặc file ranh giới bản đồ địa chính/shapefile/KML hiện có của vùng nguyên liệu."
    },
    {
      "field": "Quy trình thu mua & chế biến",
      "detail": "Sơ đồ luồng hàng từ vườn/rừng -> đại lý thu gom -> nhà máy chế biến -> đóng container xuất khẩu."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Xác định phạm vi mã HS chịu EUDR và thiết lập chuỗi cung ứng tách biệt",
      "actions": [
        "Kiểm tra mã HS của sản phẩm xuất khẩu có nằm trong Phụ lục I của EUDR hay không.",
        "Thiết lập quy trình tách biệt vật lý (Segregation) tại điểm thu mua và nhà máy: tuyệt đối không trộn lẫn nguyên liệu có tọa độ hợp lệ với nguyên liệu trôi nổi không rõ nguồn gốc (vì EUDR không chấp nhận mô hình Mass Balance trộn lẫn)."
      ]
    },
    {
      "stepTitle": "Thu thập tọa độ địa lý (Geolocation) chuẩn WGS 84 / GeoJSON",
      "actions": [
        "Đối với lô đất có diện tích < 4 hecta (trừ gia súc): Thu thập ít nhất 01 tọa độ điểm (Point - Vĩ độ/Kinh độ với tối thiểu 6 chữ số thập phân, hệ quy chiếu WGS 84) hoặc khuyến khích đo luôn đa giác.",
        "Đối với lô đất có diện tích >= 4 hecta: Bắt buộc đo vẽ ranh giới khép kín dạng Đa giác (Polygon) gồm nhiều điểm đỉnh nối liền nhau, xuất ra định dạng GeoJSON chuẩn."
      ]
    },
    {
      "stepTitle": "Kiểm tra chéo bản đồ rừng mốc 31/12/2020 và tính hợp pháp đất đai",
      "actions": [
        "Chồng lấp (overlay) lớp tọa độ GeoJSON lên ảnh vệ tinh lịch sử và bản đồ hiện trạng rừng mốc 31/12/2020 để xác minh 0% diện tích bị phá rừng sau mốc thời gian này.",
        "Thu thập bản sao Giấy chứng nhận quyền sử dụng đất (Sổ đỏ/Sổ xanh) hoặc hợp đồng giao khoán đất lâm nghiệp hợp pháp theo pháp luật Việt Nam."
      ]
    },
    {
      "stepTitle": "Đánh giá rủi ro (Risk Assessment) và Giảm thiểu rủi ro",
      "actions": [
        "Đánh giá rủi ro trộn lẫn trong chuỗi thu gom qua nhiều cấp đại lý/thương lái.",
        "Áp dụng các biện pháp giảm thiểu rủi ro (kiểm tra thực địa, đối chiếu sản lượng thu mua với diện tích vườn) để đưa mức rủi ro về 'Không đáng kể' (Negligible Risk)."
      ]
    },
    {
      "stepTitle": "Cung cấp dữ liệu cho nhà nhập khẩu EU nộp DDS trên EU Information System",
      "actions": [
        "Truyền file GeoJSON cùng hồ sơ tính hợp pháp cho nhà nhập khẩu tại EU để họ nộp Tuyên bố thẩm định trách nhiệm giải trình (DDS) lên Cổng thông tin EUDR và nhận Mã tham chiếu DDS (Reference Number) điền vào tờ khai hải quan.",
        "Lưu trữ toàn bộ dữ liệu định vị, đánh giá rủi ro và mã tham chiếu DDS tối thiểu 05 năm kể từ ngày xuất khẩu để sẵn sàng phục vụ kiểm tra hậu kiểm của cơ quan có thẩm quyền EU."
      ]
    }
  ],
  "rules": [
    "Quy tắc kích thước tọa độ EUDR (Điều 9): Lô đất < 4 ha cho phép dùng 1 điểm tọa độ (Point) hoặc Polygon; Lô đất >= 4 ha BẮT BUỘC dùng Polygon khép kín (điểm đầu và điểm cuối trùng nhau).",
    "Độ chính xác tọa độ: Hệ tọa độ WGS 84 (EPSG:4326), tối thiểu 6 chữ số sau dấu phẩy (ví dụ: `12.666194, 108.037750`) để đảm bảo sai số vị trí dưới ~10 cm - 1 mét.",
    "Quy tắc Không trộn lẫn: Nếu một lô cà phê xuất khẩu trộn 99% hàng có tọa độ hợp lệ với 1% hàng không rõ nguồn gốc, toàn bộ lô hàng đó bị coi là không tuân thủ EUDR."
  ],
  "pitfalls": [
    "Lấy tọa độ của nhà văn hóa xã, trụ sở HTX hoặc kho thu mua thay cho tọa độ thực tế của từng lô vườn/rừng trồng.",
    "File GeoJSON bị lỗi hình học (đa giác không khép kín, tự cắt nhau, sai hệ tọa độ VN-2000 chưa chuyển đổi sang WGS 84) khiến hệ thống EU từ chối tiếp nhận.",
    "Thu mua qua thương lái cấp 1, cấp 2 rồi trộn chung bao bì tại kho mà không gắn mã truy xuất từng vườn."
  ],
  "checklist": [
    "Hướng dẫn kỹ thuật đo vẽ Polygon / Point chuẩn WGS 84 và cấu trúc file GeoJSON nộp EUDR",
    "Bộ hồ sơ kiểm chứng tính hợp pháp quyền sử dụng đất theo pháp luật Việt Nam",
    "Quy trình tách biệt chuỗi cung ứng (Segregation SOP) tại đại lý thu gom và nhà máy",
    "Checklist dữ liệu đầu vào phục vụ Tuyên bố thẩm định trách nhiệm giải trình (DDS)"
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
