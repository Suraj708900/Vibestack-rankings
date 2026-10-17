#!/usr/bin/env bash
# Builds a Hostinger-ready bundle: ./make_dist.sh [OUT_DIR] [PRODUCTS_DIR]
# Static build runs on a temp COPY with SITE_BASE, so the repo/Vercel output is untouched.
set -euo pipefail
SITE="$(cd "$(dirname "$0")/.." && pwd)"; HOST="$SITE/hostinger"
OUT="${1:-/workspace/aiuseflow-dist}"; PRODUCTS="${2:-/workspace/products}"; BASE="${SITE_BASE:-https://aiuseflow.com}"
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT
cp -a "$SITE" "$TMP/site"; rm -rf "$TMP/site/.git" "$TMP/site/hostinger"; find "$TMP/site" -name __pycache__ -prune -exec rm -rf {} +
( cd "$TMP/site" && SITE_BASE="$BASE" LEGAL_VARIANT=hostinger python3 build.py )
cp "$TMP/site/data/first-seen.json" "$SITE/data/first-seen.json"  # persist first-seen dates (recently-added feed)
sed -i "s#https://vibestack-rankings.vercel.app#$BASE#g" "$TMP/site/embed.js"
# Rebrand (hostinger build only): VibeStack Rankings / VibeStack -> AIUseFlow in all text assets
BRAND="${SITE_NAME:-AIUseFlow}"
sed -i "s/vibestack-embed/aiuseflow-embed/g; s/vibestackEmbed/aiuseflowEmbed/g" "$TMP/site/embed.js" "$TMP/site/embed.html"
grep -rlZ --include='*.html' --include='*.js' --include='*.json' --include='*.txt' --include='*.xml' --include='*.css' --include='*.svg' --include='*.webmanifest' -e VibeStack "$TMP/site" | xargs -0 -r sed -i "s/VibeStack Rankings/$BRAND/g; s/VibeStack/$BRAND/g"
# keep any previously deployed private config/storage when rebuilding locally
[ -f "$OUT/private/config.php" ] && cp -a "$OUT/private/config.php" "$TMP/config.keep"
rm -rf "$OUT/public_html"; mkdir -p "$OUT/public_html" "$OUT/private/products" "$OUT/private/storage"
P="$OUT/public_html"
( cd "$TMP/site" && tar --exclude='./api' --exclude='./node_modules' --exclude='*.py' --exclude='*.md' --exclude='./package.json' \
    --exclude='./vercel.json' --exclude='./.vercelignore' --exclude='./.gitignore' --exclude='./content' --exclude='__pycache__' -cf - . ) | ( cd "$P" && tar -xf - )
mkdir -p "$P/api"; cp "$HOST"/api/*.php "$P/api/"; cp "$HOST/htaccess" "$P/.htaccess"; cp "$HOST/ads.txt" "$P/ads.txt"
printf '<FilesMatch "^_">\n  Require all denied\n</FilesMatch>\n' > "$P/api/.htaccess"
python3 "$HOST/seo_pass.py" "$P" "$HOST/lastmod.json" "$BASE"
python3 "$HOST/make_404.py" "$P"
python3 "$HOST/scrub_email.py" "$P"
cp "$HOST/deny.htaccess" "$OUT/private/.htaccess"; cp "$HOST/deny.htaccess" "$OUT/private/storage/.htaccess"; cp "$HOST/deny.htaccess" "$OUT/private/products/.htaccess"
cp "$HOST/config.sample.php" "$OUT/private/config.sample.php"
cp "$HOST/data_index.php" "$OUT/private/index.php"; cp "$HOST/data_index.php" "$OUT/private/storage/index.php"; cp "$HOST/data_index.php" "$OUT/private/products/index.php"
[ -f "$TMP/config.keep" ] && cp -a "$TMP/config.keep" "$OUT/private/config.php"
cp "$PRODUCTS"/*.zip "$OUT/private/products/" 2>/dev/null || echo "WARN: no product zips in $PRODUCTS"
cp "$HOST/DEPLOY.md" "$OUT/DEPLOY.md"; mkdir -p "$OUT/dev"; cp "$HOST/router.php" "$OUT/dev/router.php"
echo "dist: $OUT  files=$(find "$OUT" -type f | wc -l)  size=$(du -sh "$OUT" | cut -f1)"
