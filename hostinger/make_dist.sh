#!/usr/bin/env bash
# Builds a Hostinger-ready bundle: ./make_dist.sh [OUT_DIR] [PRODUCTS_DIR]
# Static build runs on a temp COPY with SITE_BASE, so the repo/Vercel output is untouched.
set -euo pipefail
SITE="$(cd "$(dirname "$0")/.." && pwd)"; HOST="$SITE/hostinger"
VARIANT="${VARIANT:-prod}"  # prod | preview (staging build for preview.aiuseflow.com)
[ "$VARIANT" = preview ] && DEF_OUT=/workspace/aiuseflow-dist-preview || DEF_OUT=/workspace/aiuseflow-dist
# EEA cookie banner + Google Consent Mode v2 (hostinger/consent/, ga_tag.py): ON for preview only. Production stays unchanged unless built with GA_CONSENT=1 (prepared, not deployed).
[ "$VARIANT" = preview ] && export GA_CONSENT="${GA_CONSENT:-1}" || export GA_CONSENT="${GA_CONSENT:-0}"
# Product covers + per-product views/likes/comments/verified reviews (products_build.py, api/product*.php): preview only for now.
if [ "$VARIANT" = preview ]; then export PRODUCT_ENGAGE="${PRODUCT_ENGAGE:-1}" PRODUCT_ASSET_BASE="${PRODUCT_ASSET_BASE:-https://${PREVIEW_HOST:-preview.aiuseflow.com}}"; else export PRODUCT_ENGAGE="${PRODUCT_ENGAGE:-0}"; fi
OUT="${1:-$DEF_OUT}"; PRODUCTS="${2:-/workspace/products}"; BASE="${SITE_BASE:-https://aiuseflow.com}"
# Unsplash photos: fetched into the REPO (data/unsplash.json + img/photos/us-*.webp) so the cache persists; 0 requests when cached
[ -n "${UNSPLASH_ACCESS_KEY:-}" ] && ( cd "$SITE" && python3 unsplash_fetch.py ) || true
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
[ -f "$OUT/public_html/_data/config.php" ] && cp -a "$OUT/public_html/_data/config.php" "$TMP/config.keep"  # preview layout
rm -rf "$OUT/public_html"; mkdir -p "$OUT/public_html" "$OUT/private/products" "$OUT/private/storage"
P="$OUT/public_html"
( cd "$TMP/site" && tar --exclude='./api' --exclude='./node_modules' --exclude='*.py' --exclude='*.md' --exclude='./package.json' \
    --exclude='./vercel.json' --exclude='./.vercelignore' --exclude='./.gitignore' --exclude='./content' --exclude='__pycache__' -cf - . ) | ( cd "$P" && tar -xf - )
mkdir -p "$P/api"; cp "$HOST"/api/*.php "$P/api/"; cp "$HOST/htaccess" "$P/.htaccess"; cp "$HOST/ads.txt" "$P/ads.txt"
[ "$PRODUCT_ENGAGE" = 1 ] || rm -f "$P/api/product.php" "$P/api/product_page.php" "$P/product-engage.js"
# Growth platform phase 1 (free checker, /report share pages, card image): preview only until Suraj approves (GROWTH=1 to include).
[ "${GROWTH:-0}" = 1 ] || [ "$VARIANT" = preview ] || rm -f "$P/api/audit.php" "$P/api/report.php" "$P/api/card.php" "$P/api/_audit.php" "$P/api/_psi.php"
printf '<FilesMatch "^_">\n  Require all denied\n</FilesMatch>\n' > "$P/api/.htaccess"
if [ "$GA_CONSENT" = 1 ]; then  # banner script, free geo endpoint, Hostinger GeoIP (fills $_SERVER[GEOIP_COUNTRY_CODE] for api/geo.php)
  cp "$HOST/consent/consent.js" "$P/consent.js"; cp "$HOST/consent/geo.php" "$P/api/geo.php"
  { printf '# Hostinger GeoIP (free, server-side country for /api/geo.php -> EEA cookie banner)\nGeoIPEnable On\n\n'; cat "$P/.htaccess"; } > "$TMP/ht" && mv "$TMP/ht" "$P/.htaccess"
fi
LASTMOD="$HOST/lastmod.json"; if [ "$VARIANT" = preview ]; then cp "$HOST/lastmod.json" "$TMP/lastmod.json"; LASTMOD="$TMP/lastmod.json"; fi  # preview never touches the prod lastmod store
python3 "$HOST/seo_pass.py" "$P" "$LASTMOD" "$BASE"
python3 "$HOST/make_404.py" "$P"
python3 "$HOST/scrub_email.py" "$P"
[ "$VARIANT" = preview ] && export CONTACT_EMAIL="${CONTACT_EMAIL:-contact@aiuseflow.com}" || true  # public contact mailbox (preview only for now)
python3 "$HOST/contact_email.py" "$P"
cp "$HOST/deny.htaccess" "$OUT/private/.htaccess"; cp "$HOST/deny.htaccess" "$OUT/private/storage/.htaccess"; cp "$HOST/deny.htaccess" "$OUT/private/products/.htaccess"
cp "$HOST/config.sample.php" "$OUT/private/config.sample.php"
cp "$HOST/data_index.php" "$OUT/private/index.php"; cp "$HOST/data_index.php" "$OUT/private/storage/index.php"; cp "$HOST/data_index.php" "$OUT/private/products/index.php"
[ -f "$TMP/config.keep" ] && cp -a "$TMP/config.keep" "$OUT/private/config.php"
cp "$PRODUCTS"/*.zip "$OUT/private/products/" 2>/dev/null || echo "WARN: no product zips in $PRODUCTS"
cp "$HOST/DEPLOY.md" "$OUT/DEPLOY.md"; mkdir -p "$OUT/dev"; cp "$HOST/router.php" "$OUT/dev/router.php"
# prod: pin CSS/JS to the current LIVE files (hostinger/live-assets/) so pages uploaded by routines carry live ?v= strings
[ "$VARIANT" = preview ] || python3 "$HOST/pin_live_assets.py" "$P" --copy-assets "$P"
# sanity: no Vercel analytics on Hostinger, the 5 files missing on live 2026-10-17 must be present
! grep -rlq --include='*.html' "/_vercel/" "$P" || { echo "ERROR: /_vercel/ scripts left in dist"; exit 1; }
for f in t/harbor.html t/harmonai.html t/have-i-been-trained.html assets/logos/cursor.png assets/logos/custompod-io.png favicon.ico favicon.svg apple-touch-icon.png; do [ -f "$P/$f" ] || { echo "ERROR: missing $f"; exit 1; }; done
if [ "$VARIANT" = preview ]; then python3 "$HOST/ai_pages.py" "$P"; else rm -f "$P/api/ai.php" "$P/api/_ai.php"; fi  # AI Studio (Aiqana/Groq/mock): preview only
if [ "$VARIANT" = preview ]; then python3 "$HOST/preview_variant.py" "$OUT" "${PREVIEW_HOST:-preview.aiuseflow.com}"; fi
echo "dist ($VARIANT): $OUT  files=$(find "$OUT" -type f | wc -l)  size=$(du -sh "$OUT" | cut -f1)"
