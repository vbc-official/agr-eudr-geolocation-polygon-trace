#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="396"
SKILL_SLUG="agr-eudr-geolocation-polygon-trace"
REPO_URL="https://github.com/vbc-official/agr-eudr-geolocation-polygon-trace.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Mặt hàng & mã HS xuất khẩu" "Danh mục sản phẩm thuộc 7 nhóm hàng hóa EUDR (cà phê, cao su, gỗ, ca cao, dầu cọ, đậu nành, gia súc) và mã HS đối chiếu Phụ lục I EUDR."
  printf '  - %s: %s\n' "Danh sách hộ trồng / chủ rừng" "Thông tin các hộ nông dân hoặc lâm trường cung cấp nguyên liệu, diện tích từng lô đất và giấy tờ chứng minh quyền sử dụng đất hợp pháp."
  printf '  - %s: %s\n' "Dữ liệu không gian địa lý hiện có" "Tọa độ GPS điểm hoặc file ranh giới bản đồ địa chính/shapefile/KML hiện có của vùng nguyên liệu."
  printf '  - %s: %s\n' "Quy trình thu mua & chế biến" "Sơ đồ luồng hàng từ vườn/rừng -> đại lý thu gom -> nhà máy chế biến -> đóng container xuất khẩu."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Hướng dẫn kỹ thuật đo vẽ Polygon / Point chuẩn WGS 84 và cấu trúc file GeoJSON nộp EUDR"
  printf '%s\n' "2. [ ] Bộ hồ sơ kiểm chứng tính hợp pháp quyền sử dụng đất theo pháp luật Việt Nam"
  printf '%s\n' "3. [ ] Quy trình tách biệt chuỗi cung ứng (Segregation SOP) tại đại lý thu gom và nhà máy"
  printf '%s\n' "4. [ ] Checklist dữ liệu đầu vào phục vụ Tuyên bố thẩm định trách nhiệm giải trình (DDS)"
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
