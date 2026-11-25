# Preview light theme, 10web.io style (25 Nov 2026 16:00 IST, PREVIEW ONLY)
- CSS: /assets/site-light/site-light-b5f8f5ae788e.css. The dark CSS /assets/site-dark/site-dark-6a8f68e746da.css stays on the server untouched.
- switch_theme.py swaps the single theme tag (CSS link and inline theme script) in the 1,743 preview pages. Nothing else changes.
  Back to dark: cd ~/domains/aiuseflow.com/public_html/preview && python3 ~/aiuseflow_preview_backup_20261125_light/switch_theme.py dark ~/aiuseflow_preview_backup_20261125_light/files.txt
  Back to light: same command with `light`.
- Backup taken before the change: ~/aiuseflow_preview_backup_20261125_light/preview-before-light.tgz
