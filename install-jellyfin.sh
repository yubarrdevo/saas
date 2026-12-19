#!/bin/bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
source ./tizen-common.sh

printf 'Docker will pull the current community installer from ghcr.io/georift/install-jellyfin-tizen.\n'
setup_tv docker
