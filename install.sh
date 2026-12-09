#!/usr/bin/env bash
set -euo pipefail

# ==============================================================================
# OPC-AI-OS · 180 Ad-Free Domain Agent Skills One-Step Installer
# Cross-platform Python installer also available: python3 installers/install_skills.py
# Author: Keyang Lei · Dayan Systems (https://dayanqianji.com/) · MIT License
# ==============================================================================

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILLS_SRC="${SCRIPT_DIR}/skills"
TARGET_DIR="${1:-${HOME}/.agents/skills}"

mkdir -p "${TARGET_DIR}"

count=0
for sdir in "${SKILLS_SRC}"/dayan-*; do
  if [ -d "${sdir}" ]; then
    sname="$(basename "${sdir}")"
    rm -rf "${TARGET_DIR}/${sname}"
    cp -R "${sdir}" "${TARGET_DIR}/${sname}"
    count=$((count + 1))
  fi
done

echo "✅ OPC-AI-OS (MIT): Installed ${count} ad-free domain skills into ${TARGET_DIR}"
echo "🌐 Repository & Protocols: https://github.com/Kosmoray/opc-ai-os | https://dayanqianji.com/"
