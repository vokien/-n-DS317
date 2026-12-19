# Cập nhật mục lục, danh mục bảng/hình (trường TOC, PAGE) rồi lưu DOCX và xuất PDF bằng Microsoft Word.
# Dùng: powershell -File cap_nhat_truong_va_xuat_pdf.ps1 <bao_cao.docx> <bao_cao.pdf>
param([string]$InPath, [string]$OutPath)
$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0
try {
    $full = (Resolve-Path $InPath).Path
    $doc = $word.Documents.Open($full, $false, $false)
    $doc.Fields.Update() | Out-Null
    foreach ($t in $doc.TablesOfContents) { $t.Update() }
    $doc.Repaginate()
    foreach ($t in $doc.TablesOfContents) { $t.UpdatePageNumbers() }
    $doc.Save()
    $doc.ExportAsFixedFormat($OutPath, 17)  # 17 = wdExportFormatPDF
    $doc.Close($false)
    Write-Output "OK $OutPath"
} finally {
    $word.Quit()
    [System.Runtime.Interopservices.Marshal]::ReleaseComObject($word) | Out-Null
}
