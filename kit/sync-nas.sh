#!/usr/bin/env bash
# =====================================================================
# sync-nas.sh — Plantilla per a Node 24/7 (NAS Synology/QNAP/TrueNAS,
# Mini-PC Linux o Raspberry Pi) en Docker Alpine o tasca cron cada 15 min.
# Llicència: GNU AGPL v3 · Configura les variables d'entorn al teu gust.
# Recomanat: apuntar RCLONE_REMOTE a un remot xifrat client-side (rclone crypt: cloud_crypt:).
# =====================================================================

set -u

WORKSPACE_ROOT="${WORKSPACE_ROOT:-/data/workspace}"
PROJECTS_DIR="${PROJECTS_DIR:-$WORKSPACE_ROOT/projects}"
CONFIG_REPO="${CONFIG_REPO:-$WORKSPACE_ROOT/workspace-config}"
FILTER_FILE="$CONFIG_REPO/config/rclone-filter.txt"
MAP_FILE="$CONFIG_REPO/config/projects-map.json"
RCLONE_REMOTE="${RCLONE_REMOTE:-cloud_crypt:}"
LOG_FILE="${LOG_FILE:-$WORKSPACE_ROOT/sync.log}"

mkdir -p "$PROJECTS_DIR"
log() { echo "[$(date '+%Y-%m-%d %H:%M:%S')] $1" >> "$LOG_FILE"; }

log "=== Iniciant cicle de sincronitzacio 24/7 ==="

# 1. Configuracio central i blindatge obligatori .gitignore_global
if [ -d "$CONFIG_REPO/.git" ]; then
    cd "$CONFIG_REPO" || true
    git pull --rebase --autostash >> "$LOG_FILE" 2>&1
fi

if [ -f "$CONFIG_REPO/config/.gitignore_global" ]; then
    git config --global core.excludesfile "$CONFIG_REPO/config/.gitignore_global"
elif [ -f "$CONFIG_REPO/gitignore_global.txt" ]; then
    git config --global core.excludesfile "$CONFIG_REPO/gitignore_global.txt"
fi

EXCLUDES_FILE="$(git config --global core.excludesfile || true)"
EXCLUDES_PATH="${EXCLUDES_FILE/#\~/$HOME}"
if [ -z "$EXCLUDES_FILE" ] || [ ! -f "$EXCLUDES_PATH" ]; then
    log "[ERROR] core.excludesfile no configurat o inexistent; s'avorta el cicle per seguretat."
    exit 1
fi

# 2. Projectes Git mapejats
if [ -f "$MAP_FILE" ] && command -v jq >/dev/null 2>&1; then
    jq -r 'to_entries[] | "\(.key)|\(.value)"' "$MAP_FILE" | while IFS='|' read -r clone_url folder_name; do
        [ -n "$clone_url" ] && [ -n "$folder_name" ] || continue
        target_dir="$PROJECTS_DIR/$folder_name"
        if [ ! -d "$target_dir/.git" ]; then
            git clone "$clone_url" "$target_dir" >> "$LOG_FILE" 2>&1
        fi
        if [ -d "$target_dir/.git" ]; then
            cd "$target_dir" || continue
            git pull --rebase --autostash >> "$LOG_FILE" 2>&1
        fi
    done
fi

# 3. Canal privat (rclone): Secrets i dades RGPD (recomanat sobre rclone crypt)
# Nota: 'copy --update' no propaga esborrats per evitar buidar el remot per accident.
# Per suprimir definitivament dades RGPD, elimina-les tambe al remot (rclone deletefile/purge) i a cada equip.
if command -v rclone >/dev/null 2>&1 && [ -f "$FILTER_FILE" ]; then
    REMOTE_BASE="${RCLONE_REMOTE%/}"
    rclone copy "$REMOTE_BASE/projectes_privats" "$PROJECTS_DIR" --update >> "$LOG_FILE" 2>&1
    rclone copy "$PROJECTS_DIR" "$REMOTE_BASE/projectes_privats" --filter-from "$FILTER_FILE" --update >> "$LOG_FILE" 2>&1
fi

# 4. Regeneracio del Coordinador (compatible amb visor mobil nomes-lectura via VPN)
if [ -f "$CONFIG_REPO/scripts/scan_projects.py" ] && command -v python3 >/dev/null 2>&1; then
    python3 "$CONFIG_REPO/scripts/scan_projects.py" --root "$PROJECTS_DIR" --out-dir "$WORKSPACE_ROOT" >> "$LOG_FILE" 2>&1
fi

log "=== Cicle finalitzat ==="
