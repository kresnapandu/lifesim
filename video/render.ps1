# Render lifesim diorama frames (1080x1920 PNG) with headless Microsoft Edge.
# Usage (from the repo root):
#   powershell -File video/render.ps1 -Run run2 -Years 2027,2033,2036,2042,2048
# Each year: build_frame.py writes video/out/<run>_<year>/frame_data.js, then Edge
# screenshots frame.html and the page's own layout check is printed (OK = no clipped text).
param(
  [string]$Run = "run2",
  [int[]]$Years = @(2036)
)
$ErrorActionPreference = "Stop"
$video = $PSScriptRoot
$edge = "${env:ProgramFiles(x86)}\Microsoft\Edge\Application\msedge.exe"
$prof = Join-Path $env:TEMP "lifesim-edge-profile"
$page = "file:///" + ((Join-Path $video "frame.html") -replace '\\', '/')
$common = "--headless=new", "--enable-unsafe-swiftshader", "--use-angle=swiftshader", "--hide-scrollbars",
          "--force-device-scale-factor=1", "--virtual-time-budget=60000", "--user-data-dir=$prof", "--window-size=1080,1920"
foreach ($y in $Years) {
  python (Join-Path $video "build_frame.py") --run $Run --year $y | Out-Null
  if ($LASTEXITCODE) { throw "build_frame.py failed for $y" }
  $url = "$page`?data=out/${Run}_$y/frame_data.js"
  $png = Join-Path $video "out\${Run}_$y\frame_$y.png"
  Start-Process $edge -ArgumentList ($common + "--screenshot=$png", $url) -Wait
  $dom = Join-Path $env:TEMP "lifesim-frame-dom.html"
  Start-Process $edge -ArgumentList ($common + "--dump-dom", $url) -Wait -RedirectStandardOutput $dom
  $check = (Select-String -Path $dom -Pattern 'data-check="([^"]*)"').Matches.Groups[1].Value
  "{0}: {1}  layout check: {2}" -f $y, $png, $check
}
