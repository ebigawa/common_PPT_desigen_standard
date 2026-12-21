# Insert the original GLB into the native-3D demo, rotate it on slide 2, and
# apply a Morph transition (by object) to EVERY slide, including cover and
# how-it-works page. Requires desktop PowerPoint (COM).
#
# Usage (from any folder):
#   pwsh -File assets/tools/finish_3d_demo.ps1
param(
    [string]$Assets = (Split-Path -Parent $PSScriptRoot)
)
$ErrorActionPreference = 'Stop'
$base = Join-Path $Assets 'tools/slide-3d-model-demo-base.pptx'
$out  = Join-Path $Assets 'slide-3d-model-demo.pptx'
$glb  = Join-Path $Assets 'field-terminal.glb'
if (-not (Test-Path -LiteralPath $base)) { throw "Missing base deck: $base" }
if (-not (Test-Path -LiteralPath $glb))  { throw "Missing GLB: $glb" }
$pp = $null; $pres = $null
try {
    $pp = New-Object -ComObject PowerPoint.Application
    try { $pp.Visible = $false } catch {}
    $pres = $pp.Presentations.Open($base, 0, 0, 0)
    $coords = @(
        @(8.38, 1.85, 4.00, 4.00),
        @(8.38, 1.85, 4.00, 4.00)
    )
    $rotations = @(
        @(8, 24, -4),
        @(10, 68, -4)
    )
    for ($i = 1; $i -le 2; $i++) {
        $slide = $pres.Slides.Item($i)
        $c = $coords[$i - 1]
        $shape = $slide.Shapes.Add3DModel($glb, 0, -1, ($c[0] * 72), ($c[1] * 72), ($c[2] * 72), ($c[3] * 72))
        $shape.Name = '!!model'
        $m = $shape.Model3D
        $r = $rotations[$i - 1]
        $m.RotationX = $r[0]; $m.RotationY = $r[1]; $m.RotationZ = $r[2]
        Write-Output "slide ${i}: !!model rot=($($r -join ','))"
    }
    foreach ($slide in $pres.Slides) {
        $tr = $slide.SlideShowTransition
        $tr.EntryEffect = 3954   # ppEffectMorphByObject
        try { $tr.Duration = 0.7 } catch {}
        Write-Output "slide $($slide.SlideIndex): EntryEffect=$($tr.EntryEffect)"
    }
    $pres.SaveAs($out)
    Write-Output "saved $out; Morph set on all $($pres.Slides.Count) slides"
}
finally {
    if ($pres) { try { $pres.Close() } catch {} }
    if ($pp) { try { $pp.Quit() } catch {} }
    [System.GC]::Collect(); [System.GC]::WaitForPendingFinalizers()
}
