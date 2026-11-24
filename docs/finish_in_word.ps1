# Opens the built SRS in Word, fills in the table of contents and page numbers, saves it, and exports a PDF copy.
# Run after build_srs.py:  powershell -ExecutionPolicy Bypass -File finish_in_word.ps1
$docx = Join-Path $PSScriptRoot "KIHEBO-PILGRIMS-SRS.docx"
$pdf  = Join-Path $PSScriptRoot "KIHEBO-PILGRIMS-SRS.pdf"
$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0
try {
    $doc = $word.Documents.Open($docx, $false, $false, $false)
    foreach ($toc in $doc.TablesOfContents) { $toc.Update() }
    $doc.Save()
    "contents updated"
    $doc.SaveAs2([string]$pdf, 17)
    "pdf saved"
    $doc.Close(0)
} finally {
    $word.Quit()
}
