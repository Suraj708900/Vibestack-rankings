# Rollback (preview only)

From the preview docroot:

```
cd ~/domains/aiuseflow.com/public_html/preview
python3 ~/aiuseflow_preview_backup_20261125_usecases/remove_usecases.py ~/aiuseflow_preview_backup_20261125_usecases/files.txt
```

Or restore the HTML tarball (does not remove the asset files; they are unused after the tag is gone):

```
cd ~/domains/aiuseflow.com/public_html/preview
tar -xzf ~/aiuseflow_preview_backup_20261125_usecases/preview-html-before-usecases.tgz
```

To also remove the assets:

```
rm -f ~/domains/aiuseflow.com/public_html/preview/assets/usecases/usecases-d0cd5815b4b6.css
rm -f ~/domains/aiuseflow.com/public_html/preview/assets/usecases/usecases-a1608bd3d6c1.js
```

Do not run any of this on the live docroot.
