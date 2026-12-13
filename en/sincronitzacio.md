# Hybrid Sync, 3-2-1 Backup & GDPR Shielding

> Syncing code folders with generic cloud clients (Dropbox, Drive Desktop, Synology Drive) eventually corrupts Git repositories. And uploading student spreadsheets or .env files to GitHub is unacceptable. The solution is physically splitting the two channels.

## How the 3-2-1 backup rule is satisfied

- **3+ COPIES · Desktop, Laptop, 24/7 Node & Cloud**: No single machine is a single point of failure. A lost or broken laptop is recovered by cloning the repository map and pulling the private channel.
- **2 MEDIA TYPES · Local (NVMe/RAID Btrfs) + External**: Local computer drives and home server RAID combined with versioned external storage (Private GitHub + rclone Cloud).
- **1 OFFSITE · Versioned offsite copy**: Git preserves the entire history of code and memory offsite; rclone replicates secrets and sensitive files to your chosen private cloud.

## Hardware options for the 24/7 Node (no expensive NAS required)

In my production environment I use a Synology home NAS with Docker and Btrfs snapshots, but the sync-nas.sh script only requires Linux, Git, rclone, jq, and Python 3. You can replicate it on any of these options:

| Hardware option | Power / Indicative cost | Strengths | When to choose it |
| --- | --- | --- | --- |
| Home NAS (Synology, QNAP, UGREEN, TrueNAS) | ~15–25 W · Medium-high cost | Redundant RAID, native Btrfs/ZFS snapshots, built-in Docker, and visual management. | If you already own a home NAS or want centralized family storage (author's real setup). |
| Low-power Mini-PC (Intel N100 / NUC + Linux or Proxmox) | ~6–12 W · ~€150–250 | Very capable for Docker, local services, and ZFS/Btrfs; quiet and expandable. | Best price-to-performance ratio if building a home server from scratch. |
| Raspberry Pi 4 / 5 with USB or NVMe SSD | ~3–6 W · ~€80–130 | Minimal 24/7 power draw, more than enough for Git + rclone + Coordinator every 15 min. | Most affordable and compact choice for continuous unattended backups. |
| No 24/7 server (PC + Laptop only) | €0 extra | Zero server maintenance: the 1-click script syncs whenever you switch machines. | Ideal at Level 3 if PC + Laptop + GitHub + Cloud already gives you enough safety. |

## 7 production lessons & safety guarantees

### Never run folder-sync clients over .git

Synology Drive, OneDrive, and Google Drive Desktop trigger lock conflicts (.git/index.lock) and duplicate thousands of node_modules files. Manual 1-click sync on Windows machines + a 15-minute cycle on the 24/7 node prevents locks while you work.

### Preserve real names with accents and spaces (projects-map.json)

GitHub slugs don't allow accents or spaces. A central JSON file maps every repository URL to the exact real folder name across all machines, automatically reconciling renames.

### Avoid the "boomerang effect" when deleting projects

If you delete a local folder without removing it from projects-map.json, the next sync will automatically re-clone it from GitHub. Always unlink it from the map first.

### Critical 2026 notice: personal OAuth Client ID for rclone

rclone's shared Google Drive client_id is being phased out in 2026. Create your own free OAuth app in Google Cloud Console in Production mode, or use private Nextcloud/WebDAV/S3 as your rclone target.

### Public repositories without exposing internal notes (_privada/PROJECT_STATUS.md)

When publishing a project on GitHub Pages, you may not want to expose internal roadmaps or session history. By storing status inside _privada/PROJECT_STATUS.md (globally ignored by Git and included in rclone-filter.txt), the public repository stays clean while scan_projects.py still indexes it normally.

### Client-side encryption with rclone crypt & local exceptions (!sample_data.csv)

A plain rclone copy to commercial cloud storage relies on provider-side encryption. For student data (GDPR) or secrets, wrap your remote with rclone crypt (cloud_crypt:) so contents and filenames leave your device encrypted (and store rclone.conf + crypt keys in a password manager). If a repo needs to commit a non-sensitive sample CSV, add !sample_data.csv to that project's local .gitignore, which overrides the global excludesfile.

### Permanent GDPR deletion & concurrent edits (copy --update vs bisync)

The kit scripts default to rclone copy --update so an empty folder can never wipe the cloud by mistake. This requires two habits: sync before editing the same sensitive file on another device (newest timestamp wins) and run -Mode purge -PurgeRelativePath (or rclone deletefile + local deletion on every device) to permanently erase personal data without boomerang resurrection. Users needing automatic delete propagation and conflict detection can opt into rclone bisync.

