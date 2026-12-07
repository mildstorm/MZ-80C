# Apply mz80c.patch to a MAME source tree and build an mz80-only MAME (mz80.exe).
#
#   powershell -File mame\build_mz80.ps1 [-Mame D:\msys64\home\milds\mame] [-Jobs 4]
#
# Needs MSYS2 with the UCRT64 toolchain (mingw-w64-ucrt-x86_64-gcc, make, python).
param(
    [string]$Mame = 'D:\msys64\home\milds\mame',
    [string]$Msys = 'D:\msys64',
    [int]$Jobs = 4
)
$ErrorActionPreference = 'Stop'
$patch = Join-Path $PSScriptRoot 'mz80c.patch'

# 1. apply the patch unless it is already in the tree
git -C $Mame apply --check $patch 2>$null
if ($LASTEXITCODE -eq 0) {
    git -C $Mame apply $patch
    Write-Host 'mz80c.patch applied'
} else {
    git -C $Mame apply --reverse --check $patch 2>$null
    if ($LASTEXITCODE -ne 0) { throw 'mz80c.patch neither applies nor is already applied; see mame/README.md' }
    Write-Host 'mz80c.patch already applied'
}

# 2. build. MSYSTEM must be set BEFORE bash starts: exporting it inside "bash -lc" is too late,
#    the login profile has already set up the plain MSYS environment and genie then writes
#    D:/msys64/usr/bin/gcc into the generated makefiles.
$env:MSYSTEM = 'UCRT64'
$env:CHERE_INVOKING = '1'
Push-Location $Mame
try {
    & "$Msys\usr\bin\bash.exe" -lc "make SUBTARGET=mz80 SOURCES=src/mame/sharp/mz80.cpp MINGW64=/ucrt64 -j$Jobs"
    if ($LASTEXITCODE -ne 0) { throw "make failed ($LASTEXITCODE)" }
    & .\mz80.exe -listroms mz80c
} finally {
    Pop-Location
}
