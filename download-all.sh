#!/usr/bin/env bash
# Downloads every skill in skills/index.json into a local ./skills directory,
# preserving the category subfolder structure. Usage: ./download-all.sh [dest_dir]
set -euo pipefail

CATALOG_URL="https://raw.githubusercontent.com/Majorwhiskey/Agent-Skills/main/skills/index.json"
RAW_BASE="https://raw.githubusercontent.com/Majorwhiskey/Agent-Skills/main/"
DEST="${1:-.}"

if ! command -v curl >/dev/null 2>&1; then
  echo "error: curl is required" >&2
  exit 1
fi

if ! command -v jq >/dev/null 2>&1; then
  echo "error: jq is required (https://stedolan.github.io/jq/)" >&2
  exit 1
fi

echo "Fetching catalog from ${CATALOG_URL}"
catalog="$(curl -fsSL "${CATALOG_URL}")"

count="$(echo "${catalog}" | jq '.skills | length')"
echo "Found ${count} skills. Downloading into ${DEST}/skills/ ..."

# Single-file skills are downloaded by their `path`; bundle skills (type "bundle",
# e.g. kicad-routing) ship a `files` array of every file in the skill folder.
echo "${catalog}" | jq -r '.skills[] | (.files // [.path])[]' | while IFS= read -r path; do
  out="${DEST}/${path}"
  mkdir -p "$(dirname "${out}")"
  curl -fsSL "${RAW_BASE}${path}" -o "${out}"
  echo "  downloaded ${path}"
done

echo "Done. ${count} skills saved under ${DEST}/skills/"
