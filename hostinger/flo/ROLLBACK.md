# Flo (preview only, 26 Nov 2026 ~12:30 IST). Live NOT changed.
Backup: ~/aiuseflow_preview_backup_20261126_flo/ (preview-before-flo.tgz = 2,625 preview html, files.txt, md5-before.txt)
Rollback preview:
ssh -i ~/.ssh/hostinger_ed25519 -p 65002 u788467405@91.108.107.137 'cd ~/domains/aiuseflow.com/public_html/preview && tar xzf ~/aiuseflow_preview_backup_20261126_flo/preview-before-flo.tgz && rm -rf assets/flo api/flo-chat.php api/flo-ai.php api/flo-kb.json'
Live deploy (only after Suraj's new yes): bash flo/deploy-live.sh  (backs up live html first; prints its own rollback)

## Flo v2 LIVE (26 Nov 2026, 13:22 IST, approved by Suraj 13:05)
- Backup: ~/aiuseflow_live_backup_flo_20261126_1322/ (live-before-flo.tgz, files.txt, md5-before.txt, protected-md5.txt, flo-chat.v1-deployed.php)
- Rollback: cd ~/domains/aiuseflow.com/public_html && tar xzf ~/aiuseflow_live_backup_flo_20261126_1322/live-before-flo.tgz && rm -rf api/flo-chat.php api/flo-ai.php api/flo-kb.json assets/flo
- Preview v2 backup: ~/aiuseflow_preview_backup_20261126_flo_v2/preview-before-flo-v2.tgz
