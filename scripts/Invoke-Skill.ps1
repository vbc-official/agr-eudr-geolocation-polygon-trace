<#
.SYNOPSIS
PowerShell runner for standalone skill repository agr-eudr-geolocation-polygon-trace.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/agr-eudr-geolocation-polygon-trace'
)

$ErrorActionPreference = 'Stop'
$SkillId = '396'
$SkillSlug = 'agr-eudr-geolocation-polygon-trace'
$RepoUrl = 'https://github.com/vbc-official/agr-eudr-geolocation-polygon-trace.git'

$RequiredInputs = @(
    @{ Field = 'Mặt hàng & mã HS xuất khẩu'; Detail = 'Danh mục sản phẩm thuộc 7 nhóm hàng hóa EUDR (cà phê, cao su, gỗ, ca cao, dầu cọ, đậu nành, gia súc) và mã HS đối chiếu Phụ lục I EUDR.' },
    @{ Field = 'Danh sách hộ trồng / chủ rừng'; Detail = 'Thông tin các hộ nông dân hoặc lâm trường cung cấp nguyên liệu, diện tích từng lô đất và giấy tờ chứng minh quyền sử dụng đất hợp pháp.' },
    @{ Field = 'Dữ liệu không gian địa lý hiện có'; Detail = 'Tọa độ GPS điểm hoặc file ranh giới bản đồ địa chính/shapefile/KML hiện có của vùng nguyên liệu.' },
    @{ Field = 'Quy trình thu mua & chế biến'; Detail = 'Sơ đồ luồng hàng từ vườn/rừng -> đại lý thu gom -> nhà máy chế biến -> đóng container xuất khẩu.' }
)
$Checklist = @(
    'Hướng dẫn kỹ thuật đo vẽ Polygon / Point chuẩn WGS 84 và cấu trúc file GeoJSON nộp EUDR',
    'Bộ hồ sơ kiểm chứng tính hợp pháp quyền sử dụng đất theo pháp luật Việt Nam',
    'Quy trình tách biệt chuỗi cung ứng (Segregation SOP) tại đại lý thu gom và nhà máy',
    'Checklist dữ liệu đầu vào phục vụ Tuyên bố thẩm định trách nhiệm giải trình (DDS)'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Chuẩn bị tọa độ đa giác (Polygon Geolocation) đáp ứng quy định EUDR châu Âu'
            Category = 'Nông nghiệp, OCOP, HTX & ESG Xanh'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
