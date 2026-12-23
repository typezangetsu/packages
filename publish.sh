#!/usr/bin/env bash
# publish.sh: puts site/ (from build.sh) on the gh-pages branch, as its only commit, so old packages don't pile up.
set -euo pipefail
cd "$(dirname "$0")"; [ -s site/apt/dists/stable/InRelease ] && [ -s site/arch/x86_64/zangetsu.db.sig ]
echo pkgs.zangetsu.dev > site/CNAME; cat > site/index.html <<'X'
<!doctype html><meta charset="utf-8"><title>Packages</title>
<meta http-equiv="refresh" content="0; url=https://github.com/typezangetsu/packages#readme">
<a href="https://github.com/typezangetsu/packages#readme">How to install Hakobune and Hitsu with apt or pacman</a>
X
export GIT_INDEX_FILE=$(mktemp -u); trap 'rm -f "$GIT_INDEX_FILE"' EXIT
git --work-tree=site add -A -f .
c=$(git commit-tree "$(git write-tree)" -m "Packages")
git push -qf origin "$c:refs/heads/gh-pages"; echo "published $(git rev-parse --short "$c")"
