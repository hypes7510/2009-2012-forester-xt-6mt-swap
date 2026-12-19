# Rebuild v2 classes + tests and run the self-tests (each with a 120 s kill timer).
# Run from anywhere:  powershell -ExecutionPolicy Bypass -File build-and-test.ps1
$ErrorActionPreference = 'Continue'
$b   = 'C:\Users\<user>\Desktop\car\tools\build'
$jdk = "$b\jdk8u472-b08\bin"
$v1  = 'C:\Users\<user>\Desktop\car\tools\RomRaider-ECU-TCU-CAN'
$w   = "$b\v2"
$cp  = "$v1\RomRaider.jar;$v1\lib\*"

Remove-Item "$w\classes", "$w\test-classes" -Recurse -Force -ErrorAction SilentlyContinue
New-Item -ItemType Directory -Force "$w\classes", "$w\test-classes" | Out-Null

$srcs = Get-ChildItem "$w\src" -Recurse -Filter *.java | ForEach-Object FullName
& "$jdk\javac.exe" -nowarn -encoding UTF-8 -source 1.6 -target 1.6 -cp $cp -d "$w\classes" $srcs 2>&1 |
    Where-Object { "$_" -match 'error|\.java:\d+' }
if ($LASTEXITCODE -ne 0) { "COMPILE FAILED (src)"; exit 1 }
"classes: $((Get-ChildItem "$w\classes" -Recurse -Filter *.class).Count)"

$tsrc = Get-ChildItem "$w\test-src" -Recurse -Filter *.java | ForEach-Object FullName
& "$jdk\javac.exe" -nowarn -encoding UTF-8 -cp "$w\classes;$cp" -d "$w\test-classes" $tsrc 2>&1 |
    Where-Object { "$_" -match 'error|\.java:\d+' }
if ($LASTEXITCODE -ne 0) { "COMPILE FAILED (tests)"; exit 1 }

# RomRaider finds its i18n bundles relative to the working folder -> run from the dist folder.
$allOk = $true
foreach ($t in 'DualTargetSelfTest', 'Iso15765DualSelfTest', 'V2FeatureSelfTest', 'DecoderSelfTest', 'ReviewFixSelfTest', 'DriveFixSelfTest', 'ReloadFixSelfTest', 'ViewerSelfTest', 'WarnSelfTest', 'ScanToolSelfTest') {
    $log = "$w\testrun\$t.txt"
    $p = Start-Process -FilePath "$jdk\java.exe" -WorkingDirectory $v1 -NoNewWindow -PassThru `
        -RedirectStandardOutput $log -RedirectStandardError "$log.err" `
        -ArgumentList '-cp', "`"$w\test-classes;$w\classes;$cp`"", "dualtest.$t", "`"$w\testrun\out`""
    if (-not $p.WaitForExit(120000)) { Stop-Process -Id $p.Id -Force; "$t : TIMEOUT (killed)"; $allOk = $false; continue }
    $r = Get-Content $log
    $pass = ($r | Select-String '^PASS').Count
    $fail = ($r | Select-String '^FAIL').Count
    "$t : PASS=$pass FAIL=$fail exit=$($p.ExitCode)"
    $r | Select-String '^FAIL|not refused' | ForEach-Object { "   $_" }
    if ($fail -gt 0 -or $pass -eq 0) { $allOk = $false; Get-Content "$log.err" | Select-String 'Exception' | Select-Object -First 3 }
}
# Accuracy traps + memory: a 10-minute synthetic drive decoded inside the app's old 256 MB limit.
$bench = & powershell -NoProfile -ExecutionPolicy Bypass -File "$w\run-bench.ps1" -Minutes 10 -TimeoutSec 240
$bp = ($bench | Select-String '^PASS').Count
$bf = ($bench | Select-String '^FAIL|TIMEOUT').Count
"BigCaptureBench(10 min, 256 MB) : PASS=$bp FAIL=$bf  $(($bench | Select-String '^TIME') -replace 'status:.*','')"
$bench | Select-String '^FAIL|TIMEOUT' | ForEach-Object { "   $_" }
if ($bf -gt 0 -or $bp -eq 0) { $allOk = $false }
Remove-Item "$v1\dual-test-logger*.xml" -ErrorAction SilentlyContinue
if ($allOk) { "ALL TESTS PASSED" } else { "SOME TESTS FAILED" }
