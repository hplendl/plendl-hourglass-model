#!/usr/bin/env bash
# Weekly refresh (Treasury/OMB edition): refresh Treasury and FRED (CPI/M2/GS10 only) data, rebuild outputs/latest,
# archive a dated copy, commit, push. Nothing is posted to social media.
set -euo pipefail
cd "$(dirname "$0")"
D=$(date +%F)
git pull --rebase --quiet || true
python3 -m pytest -q tests
rm -rf outputs/latest
python3 -m hourglass.run --out outputs/latest --date "$D" --refresh --refresh-v4
mkdir -p "outputs/runs/$D"
cp outputs/latest/* "outputs/runs/$D/"
git add -A outputs data
if git diff --cached --quiet; then echo "No changes."; exit 0; fi
git -c user.name="Harry Plendl" -c user.email="12847375+hplendl@users.noreply.github.com" commit -q -m "Weekly run $D (Treasury/OMB data)"
git push -q origin HEAD
echo "Published run $D"
