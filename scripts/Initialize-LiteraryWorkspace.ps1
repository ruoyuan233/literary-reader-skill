param(
  [string]$ProjectRoot = (Get-Location).Path,
  [string]$WorksFolderName = "作品集"
)

$ErrorActionPreference = "Stop"

function Ensure-Directory([string]$Path) {
  if (-not (Test-Path -LiteralPath $Path)) {
    New-Item -ItemType Directory -Path $Path | Out-Null
    return $true
  }
  return $false
}

function Ensure-File([string]$Path, [string]$Content = "") {
  if (-not (Test-Path -LiteralPath $Path)) {
    $parent = Split-Path -Parent $Path
    Ensure-Directory $parent | Out-Null
    $utf8 = New-Object System.Text.UTF8Encoding $false
    [System.IO.File]::WriteAllText($Path, $Content, $utf8)
    return $true
  }
  return $false
}

function Add-ProjectInstructionBlock([string]$AgentsPath) {
  $start = "<!-- literary-reader-init:start -->"
  $end = "<!-- literary-reader-init:end -->"
  $lines = @(
    $start,
    "## Literary Reader Project Initialization",
    "",
    "- Treat this workspace as the user's local literary portfolio project.",
    "- Use literary-reader for reading, analysis, comparison, formatting, organizing, and discussion of local literary works.",
    "- Keep Codex-generated backups in 备份/, with timestamped filenames.",
    "- Store per-article context logs in 文章上下文/, mirroring the independent article structure under 作品集/.",
    "- When a specific article is mentioned, read its corresponding context log before responding or editing.",
    "- When adding a new article, also create its corresponding context log file.",
    "- When editing an article that exists in both 作品集/作品集.docx and an independent .docx, synchronize both unless the user says otherwise.",
    "- Preserve the required article opening structure: title, repeated body-title, timestamp, blank line, then tab-indented body paragraphs.",
    "- Preserve Word's same-style paragraph spacing preference: do not add spacing between paragraphs of the same style.",
    $end
  )
  $block = $lines -join [Environment]::NewLine
  $utf8 = New-Object System.Text.UTF8Encoding $false

  if (-not (Test-Path -LiteralPath $AgentsPath)) {
    [System.IO.File]::WriteAllText($AgentsPath, "# Project Instructions`r`n`r`n$block", $utf8)
    return "created"
  }

  $text = [System.IO.File]::ReadAllText($AgentsPath, [System.Text.Encoding]::UTF8)
  if ($text.Contains($start)) { return "already-present" }

  $updated = $text.TrimEnd() + "`r`n`r`n" + $block
  [System.IO.File]::WriteAllText($AgentsPath, $updated, $utf8)
  return "appended"
}

$root = [System.IO.Path]::GetFullPath($ProjectRoot)
if (-not (Test-Path -LiteralPath $root)) {
  throw "Project root does not exist: $root"
}

$works = Join-Path $root $WorksFolderName
$backup = Join-Path $root "备份"
$contextRoot = Join-Path $root "文章上下文"
$agents = Join-Path $root "AGENTS.md"

$createdDirs = 0
$createdContextFiles = 0
if (Ensure-Directory $backup) { $createdDirs++ }
if (Ensure-Directory $contextRoot) { $createdDirs++ }

if (Test-Path -LiteralPath $works) {
  Get-ChildItem -LiteralPath $works -Directory | ForEach-Object {
    $sectionContext = Join-Path $contextRoot $_.Name
    if (Ensure-Directory $sectionContext) { $createdDirs++ }

    Get-ChildItem -LiteralPath $_.FullName -File -Filter "*.docx" | ForEach-Object {
      $stem = [System.IO.Path]::GetFileNameWithoutExtension($_.Name)
      $contextFile = Join-Path $sectionContext ($stem + ".md")
      if (Ensure-File $contextFile) { $createdContextFiles++ }
    }
  }
}

$agentsStatus = Add-ProjectInstructionBlock $agents

[pscustomobject]@{
  ProjectRoot = $root
  WorksFolder = $works
  BackupFolder = $backup
  ContextRoot = $contextRoot
  CreatedDirectories = $createdDirs
  CreatedContextFiles = $createdContextFiles
  AgentsInstructions = $agentsStatus
}