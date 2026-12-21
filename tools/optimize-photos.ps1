param(
    [string]$SourceDirectory = (Join-Path $env:USERPROFILE 'Downloads'),
    [string]$OutputDirectory = (Join-Path (Split-Path $PSScriptRoot -Parent) 'public/images/villa')
)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
$photos = [ordered]@{
    'DSC00013' = 'entrance'
    'DSC00018' = 'garden-wide'
    'DSC00026' = 'garden'
    'DSC00027' = 'villa-front'
    'DSC00029' = 'villa-angle'
    'DSC00030' = 'villa-exterior'
    'DSC00039' = 'villa-wide'
    'DSC00230' = 'rooftop-terrace'
    'DSC00231' = 'rooftop-lounge'
    'DSC00290' = 'bedroom'
    'DSC00291' = 'bedroom-detail'
    'DSC00300' = 'bedroom-balcony'
    'DSC00304' = 'bedroom-view'
    'DSC00366' = 'dining-living'
    'DSC00618' = 'dining-room'
    'DSC00620' = 'dining-table'
    'DSC00623' = 'dining-detail'
    'DSC00635' = 'living-room'
}
New-Item -ItemType Directory -Force -Path $OutputDirectory | Out-Null
$codec = [System.Drawing.Imaging.ImageCodecInfo]::GetImageEncoders() | Where-Object MimeType -eq 'image/jpeg'
foreach ($entry in $photos.GetEnumerator()) {
    $source = Join-Path $SourceDirectory ($entry.Key + '.JPG')
    if (!(Test-Path -LiteralPath $source)) { throw "Missing photo: $source" }
    $original = [System.Drawing.Image]::FromFile($source)
    try {
        foreach ($width in @(480, 960, 1920)) {
            $height = [int][Math]::Round($original.Height * $width / $original.Width)
            $bitmap = [System.Drawing.Bitmap]::new($width, $height)
            $graphics = [System.Drawing.Graphics]::FromImage($bitmap)
            $parameters = [System.Drawing.Imaging.EncoderParameters]::new(1)
            try {
                $graphics.CompositingQuality = [System.Drawing.Drawing2D.CompositingQuality]::HighQuality
                $graphics.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
                $graphics.PixelOffsetMode = [System.Drawing.Drawing2D.PixelOffsetMode]::HighQuality
                $graphics.DrawImage($original, 0, 0, $width, $height)
                $parameters.Param[0] = [System.Drawing.Imaging.EncoderParameter]::new([System.Drawing.Imaging.Encoder]::Quality, [long]80)
                $target = Join-Path $OutputDirectory ("{0}-{1}.jpg" -f $entry.Value, $width)
                $bitmap.Save($target, $codec, $parameters)
            } finally {
                $parameters.Dispose()
                $graphics.Dispose()
                $bitmap.Dispose()
            }
        }
        Write-Output $entry.Value
    } finally { $original.Dispose() }
}
