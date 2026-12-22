#!/usr/bin/env bash
set -euo pipefail
source ./config.sh
. lib/storage.sh

case "${1:-list}" in
  add) notes_add "$2" ;;
  list) notes_list ;;
esac
