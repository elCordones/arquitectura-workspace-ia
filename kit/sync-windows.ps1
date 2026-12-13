<#
.SYNOPSIS
    Plantilla parametritzada de sincronització híbrida 3-2-1 per a Windows (Git + rclone + Coordinador).
.DESCRIPTION
    - Verifica obligatòriament que core.excludesfile està actiu i bloqueja secrets a l'staging abans de fer commit.
    - Sincronitza (pull i push) el repositori central de configuració (workspace-config: PROFILE.md, notes/, mapa).
    - Clona i sincronitza projectes Git conservant noms reals via config/projects-map.json.
    - Sincronitza secrets i dades sensibles (RGPD) exclusivament per rclone (recomanat amb remot xifrat client-side rclone crypt: cloud_crypt:).
    - Inclou mode 'purge' per suprimir definitivament un fitxer o carpeta sensible (dret de supressió RGPD) sense efecte bumerang.
    - Regenera WORKSPACE_INDEX.json, WORKSPACE_DASHBOARD.md i WORKSPACE_DASHBOARD.html.
    Llicència: GNU AGPL v3 · Adaptar paràmetres abans d'executar.
#>

param (
    [ValidateSet("pull", "push", "sync", "purge")]
    [string]$Mode = "sync",
    [string]$ProjectsRoot = "$env:USERPROFILE\Desktop\AI_WORKSPACE",
    [string]$ConfigRepoName = "workspace-config",
    [string]$RcloneRemote = "cloud_crypt:",
    [string]$AgentConfigDir = "$env:USERPROFILE\.gemini",
    [string]$PurgeRelativePath = ""
)

$ErrorActionPreference = "Continue"
$configRepo = Join-Path $ProjectsRoot $ConfigRepoName
$filterFile = Join-Path $configRepo "config\rclone-filter.txt"
$mapFile    = Join-Path $configRepo "config\projects-map.json"
$scanner    = Join-Path $configRepo "scripts\scan_projects.py"

$SecretStageRegex = '(^|/)(\.env(\..+)?|.*\.env|mcp_config\.json|rclone\.conf|oauth_creds\.json|.*\.(pem|key|pfx|secret)|.*secrets\.json|.*credentials\.json|client_secret.*\.json|service-account.*\.json|_privada/.*)$'

function Resolve-HomePath([string]$PathValue) {
    if (-not $PathValue) { return "" }
    if ($PathValue -eq "~") { return $HOME }
    if ($PathValue -match '^~[\\/]') {
        return Join-Path $HOME ($PathValue.Substring(2))
    }
    return $PathValue
}

function Assert-GlobalGitignore {
    $configured = (git config --global core.excludesfile 2>$null)
    if ($configured) { $configured = $configured.Trim() }
    $resolved = Resolve-HomePath $configured

    if ($resolved -and (Test-Path -LiteralPath $resolved -PathType Leaf)) {
        Write-Host "[OK] core.excludesfile actiu: $resolved" -ForegroundColor DarkGreen
        return
    }

    $candidates = @(
        (Join-Path $configRepo "config\.gitignore_global"),
        (Join-Path $configRepo "gitignore_global.txt"),
        (Join-Path $HOME ".gitignore_global")
    )
    foreach ($cand in $candidates) {
        if (Test-Path -LiteralPath $cand -PathType Leaf) {
            git config --global core.excludesfile "$cand"
            Write-Host "[OK] core.excludesfile activat automaticament: $cand" -ForegroundColor Green
            return
        }
    }

    Write-Host "[ERROR CRITIC] git config --global core.excludesfile no esta configurat o apunta a un fitxer inexistent." -ForegroundColor Red
    Write-Host "               Copia gitignore_global.txt a ~/.gitignore_global i executa:" -ForegroundColor Yellow
    Write-Host "               git config --global core.excludesfile ~/.gitignore_global" -ForegroundColor Yellow
    Write-Host "               Avortant sincronitzacio per evitar filtracions a Git." -ForegroundColor Red
    exit 1
}

function Invoke-SafeGitCommit {
    param (
        [string]$RepoLabel,
        [string]$CommitMsg
    )
    if (-not (git status --porcelain)) { return $true }

    git add .
    $staged = @(git diff --cached --name-only 2>$null)
    $blocked = @($staged | Where-Object {
        ($_ -match $SecretStageRegex) -and ($_ -notmatch '(^|/)\.env\.example$')
    })
    if ($blocked.Count -gt 0) {
        git reset | Out-Null
        Write-Host "[ALERTA SEGURETAT] Commit avortat a '$RepoLabel': fitxers sensibles detectats a l'staging:" -ForegroundColor Red
        foreach ($b in $blocked) { Write-Host "   - $b" -ForegroundColor Yellow }
        return $false
    }

    git commit -m "$CommitMsg"
    if ($LASTEXITCODE -eq 0) {
        git push
    }
    return $true
}

Write-Host "=== WORKSPACE SYNC ($($Mode.ToUpper())) | Arrel: $ProjectsRoot ===" -ForegroundColor Cyan

# Mode especial: Esborrat definitiu RGPD (local + remot rclone) per evitar l'efecte bumerang de copy --update
if ($Mode -eq "purge") {
    if (-not $PurgeRelativePath -or ($PurgeRelativePath -match '\.\.')) {
        Write-Host "[ERROR] Especifica una ruta relativa valida amb -PurgeRelativePath (ex: 'EDU - App/alumnat.csv')." -ForegroundColor Red
        exit 1
    }
    $cleanRel = $PurgeRelativePath.TrimStart('\', '/')
    $localTarget = Join-Path $ProjectsRoot $cleanRel
    $remoteRel = $cleanRel.Replace('\', '/')
    $remoteBase = $RcloneRemote.TrimEnd('/')
    $remoteTarget = "$remoteBase/projectes_privats/$remoteRel"

    $wasDir = $false
    if (Test-Path -LiteralPath $localTarget) {
        $wasDir = (Get-Item -LiteralPath $localTarget).PSIsContainer
        Remove-Item -LiteralPath $localTarget -Recurse -Force
        Write-Host "[OK] Suprimit en local: $localTarget" -ForegroundColor Green
    } else {
        Write-Host "[!] No existia en local: $localTarget" -ForegroundColor Yellow
    }

    if (Get-Command rclone -ErrorAction SilentlyContinue) {
        if ($wasDir) {
            rclone purge "$remoteTarget"
        } else {
            rclone deletefile "$remoteTarget"
        }
        Write-Host "[OK] Suprimit al remot privat: $remoteTarget" -ForegroundColor Green
    } else {
        Write-Host "[!] rclone no trobat: recorda suprimir tambe '$remoteTarget' manualment." -ForegroundColor Yellow
    }

    Write-Host "[RECORDATORI RGPD] Elimina tambe aquesta ruta als altres equips (o no facis 'push' des d'un equip que encara la conservi)." -ForegroundColor Cyan
    exit 0
}

# 1. Pull inicial de configuracio global (Perfil, Notes, Skills, Regles, Mapa)
if (Test-Path "$configRepo\.git") {
    Push-Location $configRepo
    if ($Mode -eq "pull" -or $Mode -eq "sync") {
        git pull --rebase --autostash
    }
    Pop-Location
}

# Comprovacio de seguretat obligatoria abans de tocar cap repositori Git
Assert-GlobalGitignore

# Carregar mapa de repositoris (RepoURL -> NomCarpetaReal)
$projectsMap = [ordered]@{}
$mapExisted = Test-Path -LiteralPath $mapFile
if ($mapExisted) {
    try {
        $jsonObj = Get-Content -LiteralPath $mapFile -Raw -Encoding UTF8 | ConvertFrom-Json
        foreach ($prop in $jsonObj.PSObject.Properties) {
            $projectsMap[$prop.Name] = $prop.Value
        }
    } catch {
        Write-Host "[!] No s'ha pogut llegir $mapFile; es continua sense mapa." -ForegroundColor Yellow
    }
}

# 2A. Sincronitzacio de projectes Git existents en local
$localRemotes = @{}
$repos = Get-ChildItem -Path $ProjectsRoot -Directory | Where-Object {
    (Test-Path "$($_.FullName)\.git") -and ($_.Name -ne $ConfigRepoName)
}
foreach ($repo in $repos) {
    Write-Host "[Git] $($repo.Name)" -ForegroundColor White
    Push-Location $repo.FullName
    if ($Mode -eq "pull" -or $Mode -eq "sync") {
        git pull --rebase --autostash
    }
    if ($Mode -eq "push" -or $Mode -eq "sync") {
        $msg = "sync: actualitzacio automatica ($(Get-Date -Format 'yyyy-MM-dd HH:mm'))"
        Invoke-SafeGitCommit -RepoLabel $repo.Name -CommitMsg $msg | Out-Null
    }
    $originUrl = (git remote get-url origin 2>$null)
    if ($originUrl) {
        $cleanOrigin = $originUrl.Trim()
        $localRemotes[$cleanOrigin] = $repo.Name
        $projectsMap[$cleanOrigin] = $repo.Name
    }
    Pop-Location
}

# 2B. En pull/sync, clonar projectes del mapa que encara faltin en aquest equip
if ($Mode -eq "pull" -or $Mode -eq "sync") {
    foreach ($url in @($projectsMap.Keys)) {
        $folderName = $projectsMap[$url]
        if (-not $folderName) { continue }
        $targetPath = Join-Path $ProjectsRoot $folderName
        if (-not $localRemotes.ContainsKey($url) -and -not (Test-Path -LiteralPath $targetPath)) {
            Write-Host "[Git Clone] $folderName <- $url" -ForegroundColor Cyan
            git clone "$url" "$targetPath"
        }
    }
}

# 2C. En push/sync, desar mapa actualitzat i pujar canvis de workspace-config (PROFILE.md, notes/, mapa)
if (($Mode -eq "push" -or $Mode -eq "sync") -and (Test-Path "$configRepo\.git")) {
    if ($mapExisted -or $projectsMap.Count -gt 0) {
        $mapDir = Split-Path -Path $mapFile -Parent
        if (-not (Test-Path -LiteralPath $mapDir)) {
            New-Item -ItemType Directory -Force -Path $mapDir | Out-Null
        }
        $projectsMap | ConvertTo-Json -Depth 3 | Set-Content -LiteralPath $mapFile -Encoding UTF8
    }
    Push-Location $configRepo
    $cfgMsg = "chore(config): sync perfil, notes i mapa ($(Get-Date -Format 'yyyy-MM-dd HH:mm'))"
    Invoke-SafeGitCommit -RepoLabel $ConfigRepoName -CommitMsg $cfgMsg | Out-Null
    Pop-Location
}

# 3. Canal privat (rclone): Secrets i dades RGPD (mai a Git; recomanat remot rclone crypt)
# Nota: 'copy --update' conserva el fitxer mes recent i no propaga esborrats per seguretat.
# Sincronitza abans d'editar el mateix fitxer en un altre equip, i usa '-Mode purge' per suprimir dades RGPD.
if (Get-Command rclone -ErrorAction SilentlyContinue) {
    $remoteBase = $RcloneRemote.TrimEnd('/')
    if ($Mode -eq "pull" -or $Mode -eq "sync") {
        rclone copy "$remoteBase/projectes_privats" "$ProjectsRoot" --update
    }
    if (($Mode -eq "push" -or $Mode -eq "sync") -and (Test-Path -LiteralPath $filterFile)) {
        rclone copy "$ProjectsRoot" "$remoteBase/projectes_privats" --filter-from "$filterFile" --update
    }
}

# 4. Regeneracio del Coordinador del Workspace
if ((Test-Path -LiteralPath $scanner) -and (Get-Command python -ErrorAction SilentlyContinue)) {
    python "$scanner" --root "$ProjectsRoot" --out-dir "$ProjectsRoot"
}

Write-Host "[OK] Sincronitzacio finalitzada." -ForegroundColor Green
