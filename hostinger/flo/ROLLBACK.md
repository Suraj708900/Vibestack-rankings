# Flo (preview only, 26 Nov 2026 ~12:30 IST). Live NOT changed.
Backup: ~/aiuseflow_preview_backup_20261126_flo/ (preview-before-flo.tgz = 2,625 preview html, files.txt, md5-before.txt)
Rollback preview:
ssh -i ~/.ssh/hostinger_ed25519 -p 65002 u788467405@91.108.107.137 'cd ~/domains/aiuseflow.com/public_html/preview && tar xzf ~/aiuseflow_preview_backup_20261126_flo/preview-before-flo.tgz && rm -rf assets/flo api/flo-chat.php api/flo-ai.php api/flo-kb.json'
Live deploy (only after Suraj's new yes): bash flo/deploy-live.sh  (backs up live html first; prints its own rollback)
