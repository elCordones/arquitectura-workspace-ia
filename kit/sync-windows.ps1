<#
.SYNOPSIS
    Plantilla parametritzada de sincronització híbrida 3-2-1 per a Windows (Git + rclone + Coordinador).
.DESCRIPTION
    - Sincronitza el repositori central de configuració (workspace-config).
    - Sincronitza projectes Git conservant noms reals via config/projects-map.json.
    - Sincronitza secrets i dades sensibles (RGPD) exclusivament per rclone.
    - Regenera WORKSPACE_INDEX.json, WORKSPACE_DASHBOARD.md i WORKSPACE_DASHBOARD.html.
    Llicència: GNU AGPL v3 · Adaptar paràmetres abans d'executar.
#>

param (
    [ValidateSet("pull", "push", "sync")]
    [string]$Mode = "sync",
    [string]$ProjectsRoot = "$env:USERPROFILE\Desktop\AI_WORKSPACE",
    [string]$ConfigRepoName = "workspace-config",
    [string]$RcloneRemote = "cloud_privat:Workspace_Privat_Sync",
    [string]$AgentConfigDir = "$env:USERPROFILE\.gemini"
)

$ErrorActionPreference = "Continue"
$configRepo = Join-Path $ProjectsRoot $ConfigRepoName
$filterFile = Join-Path $configRepo "config\rclone-filter.txt"
$mapFile    = Join-Path $configRepo "config\projects-map.json"
$scanner    = Join-Path $configRepo "scripts\scan_projects.py"

Write-Host "=== WORKSPACE SYNC ($($Mode.ToUpper())) | Arrel: $ProjectsRoot ===" -ForegroundColor Cyan

# 1. Configuració global (Perfil, Notes, Skills, Regles)
if (Test-Path "$configRepo\.git") {
    Push-Location $configRepo
    if ($Mode -eq "pull" -or $Mode -eq "sync") {
        git pull --rebase --autostash
    }
    Pop-Location
}

# 2. Sincronització de projectes Git (respecta visibilitat pública o privada del remote)
$repos = Get-ChildItem -Path $ProjectsRoot -Directory | Where-Object {
    (Test-Path "$($_.FullName)\.git") -and ($_.Name -ne $ConfigRepoName)
}
foreach ($repo in $repos) {
    Write-Host "[Git] $($repo.Name)" -ForegroundColor White
    Push-Location $repo.FullName
    if ($Mode -eq "pull" -or $Mode -eq "sync") { git pull --rebase --autostash }
    if ($Mode -eq "push" -or $Mode -eq "sync") {
        if (git status --porcelain) {
            git add .
            git commit -m "sync: actualitzacio automatica ($(Get-Date -Format 'yyyy-MM-dd HH:mm'))"
            git push
        }
    }
    Pop-Location
}

# 3. Canal privat (rclone): Secrets i dades RGPD (mai a Git)
if (Get-Command rclone -ErrorAction SilentlyContinue) {
    if ($Mode -eq "pull" -or $Mode -eq "sync") {
        rclone copy "$RcloneRemote/projectes_privats" "$ProjectsRoot" --update
    }
    if (($Mode -eq "push" -or $Mode -eq "sync") -and (Test-Path $filterFile)) {
        rclone copy "$ProjectsRoot" "$RcloneRemote/projectes_privats" --filter-from "$filterFile" --update
    }
}

# 4. Regeneració del Coordinador del Workspace
if ((Test-Path $scanner) -and (Get-Command python -ErrorAction SilentlyContinue)) {
    python "$scanner" --root "$ProjectsRoot" --out-dir "$ProjectsRoot"
}

Write-Host "[OK] Sincronitzacio finalitzada." -ForegroundColor Green
