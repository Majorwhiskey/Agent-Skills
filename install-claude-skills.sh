#!/usr/bin/env bash
# Installs every skill in skills/index.json as a Claude Code skill
# (a <dest>/<id>/SKILL.md with name/description frontmatter, bundles copied whole)
# so Claude Code loads them automatically instead of needing copy-paste.
#
# Usage (run from inside a clone of this repo):
#   ./install-claude-skills.sh            # installs into ./.claude/skills (this project only)
#   ./install-claude-skills.sh --user     # installs into ~/.claude/skills (every project)
#   ./install-claude-skills.sh /some/dir  # installs into /some/dir/skills
set -euo pipefail

if [[ ! -f skills/index.json ]]; then
  echo "error: run this from the root of a clone of this repo (skills/index.json not found)" >&2
  exit 1
fi

if ! command -v jq >/dev/null 2>&1; then
  echo "error: jq is required (https://stedolan.github.io/jq/)" >&2
  exit 1
fi

if [[ "${1:-}" == "--user" ]]; then
  DEST="${HOME}/.claude/skills"
else
  DEST="${1:-.claude/skills}"
fi

mkdir -p "${DEST}"
echo "Installing skills into ${DEST} ..."

count="$(jq '.skills | length' skills/index.json)"

for i in $(seq 0 $((count - 1))); do
  skill="$(jq -c ".skills[${i}]" skills/index.json)"
  id="$(echo "${skill}" | jq -r '.id')"
  name="$(echo "${skill}" | jq -r '.name')"
  desc="$(echo "${skill}" | jq -r '.description')"
  type="$(echo "${skill}" | jq -r '.type // "file"')"
  path="$(echo "${skill}" | jq -r '.path')"

  out_dir="${DEST}/${id}"

  if [[ "${type}" == "bundle" ]]; then
    bundle_dir="$(dirname "${path}")"
    rm -rf "${out_dir}"
    cp -r "${bundle_dir}" "${out_dir}"
    echo "  installed ${id} (bundle, from ${bundle_dir})"
  else
    mkdir -p "${out_dir}"
    {
      echo "---"
      echo "name: ${id}"
      printf 'description: "%s"\n' "${desc//\"/\\\"}"
      echo "---"
      echo
      cat "${path}"
    } > "${out_dir}/SKILL.md"
    echo "  installed ${id} (${name})"
  fi
done

echo "Done. ${count} skills installed into ${DEST}"
