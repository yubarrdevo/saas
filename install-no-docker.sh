#!/bin/bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
source ./tizen-common.sh

printf 'The Tizen CLI will install the latest verified Jellyfin.wgt from jeppevinkel/jellyfin-tizen-builds.\n'
setup_tv sdk
