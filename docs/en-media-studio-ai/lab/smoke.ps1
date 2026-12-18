param(
    [ValidatePattern('^[A-Za-z0-9][A-Za-z0-9_-]{0,79}$')]
    [string]$JobId = "smoke-$(Get-Date -Format yyyyMMdd-HHmmss)"
)

$ErrorActionPreference = 'Stop'
$workspace = (Resolve-Path (Join-Path $PSScriptRoot '../..')).Path
$job = Join-Path $PSScriptRoot "jobs/$JobId"
$sourceDir = Join-Path $PSScriptRoot 'sources'
$source = Join-Path $sourceDir "$JobId.mp4"

if ((Test-Path -LiteralPath $job) -or (Test-Path -LiteralPath $source)) {
    throw 'Job or source already exists. Choose a new JobId.'
}
New-Item -ItemType Directory -Path $sourceDir -Force | Out-Null

Push-Location $workspace
try {
    $fixture = @('-nostdin', '-n', '-hide_banner', '-loglevel', 'error',
        '-f', 'lavfi', '-i', 'testsrc2=size=640x360:rate=24',
        '-f', 'lavfi', '-i', 'sine=frequency=440:sample_rate=48000',
        '-t', '6', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-c:a', 'aac', $source)
    ffmpeg @fixture
    if ($LASTEXITCODE -ne 0) { throw 'Failed to generate the source fixture.' }

    .\Run.cmd analyze $source --output $job
    if ($LASTEXITCODE -ne 0) { throw 'AIVE analyze failed.' }

    $plan = @{
        title = 'Synthetic editing exercise'
        clips = @(
            @{ start = 0.5; end = 2.0; reason = 'First interval' }
            @{ start = 3.0; end = 4.5; reason = 'Second interval' }
        )
    }
    [IO.File]::WriteAllText((Join-Path $job 'plan.json'),
        ($plan | ConvertTo-Json -Depth 4), [Text.UTF8Encoding]::new($false))

    .\Run.cmd render $job
    if ($LASTEXITCODE -ne 0) { throw 'AIVE render failed.' }
    .\Run.cmd export $job
    if ($LASTEXITCODE -ne 0) { throw 'AIVE export failed.' }

    $draft = Join-Path $job 'draft.mp4'
    $report = ffprobe -v error -show_entries 'format=duration:stream=codec_type,width,height' -of json $draft
    if ($LASTEXITCODE -ne 0) { throw 'ffprobe failed.' }
    $info = ($report -join [Environment]::NewLine) | ConvertFrom-Json
    if ([math]::Abs([double]$info.format.duration - 3.0) -gt 0.10) {
        throw 'Draft is outside the expected duration tolerance.'
    }
    if ('audio' -notin $info.streams.codec_type -or 'video' -notin $info.streams.codec_type) {
        throw 'Draft must contain audio and video.'
    }
    foreach ($file in 'timeline.mlt', 'timeline-fcp7.xml') {
        if (-not (Test-Path -LiteralPath (Join-Path $job $file))) { throw "Missing $file." }
    }
    Write-Output "Verified job: $JobId"
}
finally {
    Pop-Location
}
