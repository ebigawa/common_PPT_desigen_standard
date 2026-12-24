# Finish the flat->perspective Morph demo with desktop PowerPoint.
# - groups all plane_* shapes on each slide into one native group named !!plane
# - sets a 3D perspective camera on BOTH states (flat: 0/0/0; slide 2: X -21, Y 18, Z -6)
# - writes Morph (by object) on every slide at 1.2s
# - saves assets/slide-space-demo.pptx
$ErrorActionPreference = 'Stop'
$tools = Split-Path -Parent $MyInvocation.MyCommand.Path
$assets = Split-Path -Parent $tools
$base = Join-Path $tools 'space-demo-base.pptx'
$out = Join-Path $assets 'slide-space-demo.pptx'
$pp = $null; $pres = $null
try {
    $pp = New-Object -ComObject PowerPoint.Application
    try { $pp.Visible = $false } catch {}
    $pres = $pp.Presentations.Open($base, 0, 0, 0)
    for ($i = 1; $i -le $pres.Slides.Count; $i++) {
        $s = $pres.Slides.Item($i)
        $idx = @()
        for ($j = 1; $j -le $s.Shapes.Count; $j++) {
            $nm = $s.Shapes.Item($j).Name
            if ($nm -like 'plane_*') { $idx += $j }
        }
        if ($idx.Count -lt 2) { throw "slide ${i}: expected plane_* shapes, found $($idx.Count)" }
        $grp = $s.Shapes.Range([int[]]$idx).Group()
        $grp.Name = '!!plane'
        $grp.ThreeD.Perspective = -1      # msoTrue: perspective
        $grp.ThreeD.FieldOfView = 45
        if ($i -eq 1) {
            $grp.ThreeD.RotationX = 0
            $grp.ThreeD.RotationY = 0
            $grp.ThreeD.RotationZ = 0
        } else {
            $grp.ThreeD.RotationX = -21
            $grp.ThreeD.RotationY = 18
            $grp.ThreeD.RotationZ = -6
            # small drift so the tilted plane keeps a breathing margin inside the slide
            $grp.Left = $grp.Left - 0.10 * 72
            $grp.Top = $grp.Top - 0.12 * 72
            # the plane recedes slightly as it tilts; keeps the whole board inside the slide
            $cx = $grp.Left + $grp.Width / 2
            $cy = $grp.Top + $grp.Height / 2
            $grp.Width = $grp.Width * 0.90
            $grp.Height = $grp.Height * 0.90
            $grp.Left = $cx - $grp.Width / 2
            $grp.Top = $cy - $grp.Height / 2
        }
        $s.SlideShowTransition.EntryEffect = 3954   # Morph by object
        $s.SlideShowTransition.Duration = 1.2
        Write-Output "slide ${i}: !!plane members=$($grp.GroupItems.Count); 3D rot=($($grp.ThreeD.RotationX),$($grp.ThreeD.RotationY),$($grp.ThreeD.RotationZ)); EntryEffect=$($s.SlideShowTransition.EntryEffect)"
    }
    $pres.SaveAs($out)
    $pres.Close(); $pres = $null
    Write-Output "Saved $out"
} catch {
    Write-Output "ERROR: $($_.Exception.Message)"
    throw
} finally {
    if ($pres) { try { $pres.Close() } catch {} }
    if ($pp) { try { $pp.Quit() } catch {} }
    [System.GC]::Collect(); [System.GC]::WaitForPendingFinalizers()
}
