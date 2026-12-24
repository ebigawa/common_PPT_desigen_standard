# Finish the cross-axis spatial opener with desktop PowerPoint.
# - adds a staggered Wipe-from-top to each of the 3 bullet_* text shapes
#   (After Previous; 0.42s each).  Per-shape Wipe = a real top-down wipe;
#   a group Wipe rendered as a soft fade in our PowerPoint 365 test.
# - confirms Morph on every slide (1.0s) and saves assets/slide-space-demo.pptx
# After this script, run:
#   python assets/tools/morph_transition.py --apply --duration 1000 assets/slide-space-demo.pptx
# (PowerPoint COM's Duration=1.0 saves spd="slow"; the apply step writes explicit p14:dur=1000.)
$ErrorActionPreference = 'Stop'
$tools = Split-Path -Parent $MyInvocation.MyCommand.Path
$assets = Split-Path -Parent $tools
$base = Join-Path $tools 'space-demo-base.pptx'
$out = Join-Path $assets 'slide-space-demo.pptx'
$msoAnimEffectWipe = 22
$msoAnimTriggerAfterPrevious = 3
$msoAnimDirectionTop = 10    # Wipe from top
$pp = $null; $pres = $null
try {
    $pp = New-Object -ComObject PowerPoint.Application
    try { $pp.Visible = $false } catch {}
    $pres = $pp.Presentations.Open($base, 0, 0, 0)

    $s1 = $pres.Slides.Item(1)
    $s2 = $pres.Slides.Item(2)

    # three staggered Wipe-from-top effects: 01 -> 02 -> 03 from x downward.
    # Do NOT group for this Wipe: group Wipe fell back to a soft fade in PowerPoint 365.
    $seq = $s2.TimeLine.MainSequence
    $added = 0
    for ($j = 1; $j -le $s2.Shapes.Count; $j++) {
        $sh = $s2.Shapes.Item($j)
        if ($sh.Name -like 'bullet_*') {
            $eff = $seq.AddEffect($sh, $msoAnimEffectWipe, 0, $msoAnimTriggerAfterPrevious, -1)
            $eff.EffectParameters.Direction = $msoAnimDirectionTop
            $eff.Timing.Duration = 0.42
            Write-Output "Wipe from top -> $($sh.Name): direction=$($eff.EffectParameters.Direction), duration=$($eff.Timing.Duration)s"
            $added++
        }
    }
    if ($added -ne 3) { throw "expected 3 bullet_* shapes on slide 2, found $added" }

    # every slide is Morph (by object); 1.0s for this composition change
    for ($i = 1; $i -le $pres.Slides.Count; $i++) {
        $pres.Slides.Item($i).SlideShowTransition.EntryEffect = 3954
        $pres.Slides.Item($i).SlideShowTransition.Duration = 1.0
    }
    Write-Output "slide1 EntryEffect=$($s1.SlideShowTransition.EntryEffect) duration=$($s1.SlideShowTransition.Duration)"
    Write-Output "slide2 EntryEffect=$($s2.SlideShowTransition.EntryEffect) duration=$($s2.SlideShowTransition.Duration)"
    Write-Output "slide2 animations=$($seq.Count)"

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
