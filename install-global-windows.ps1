$ErrorActionPreference = "Stop"
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$TargetDir = Join-Path $HOME ".gemini\config\skills"

New-Item -ItemType Directory -Force -Path $TargetDir | Out-Null
$SkillNames = @(
    "trinity-mate-positioning"
)
foreach ($Name in $SkillNames) {
    $Src = Join-Path $ScriptDir "skills\$Name"
    $Dst = Join-Path $TargetDir $Name
    if (Test-Path $Dst) {
        Remove-Item -Path $Dst -Recurse -Force
    }
    Copy-Item -Path $Src -Destination $Dst -Recurse -Force
}

Write-Host "[OK] Installed $($SkillNames.Count) skill(s) to: $TargetDir" -ForegroundColor Green
Write-Host "[TIP] Start a new Antigravity conversation to load the installed skill(s)." -ForegroundColor Cyan
