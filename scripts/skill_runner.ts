import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
