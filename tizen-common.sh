#!/bin/bash
local_ipv4() {
    local address=""
    if command -v ipconfig >/dev/null; then
        address=$(ipconfig getifaddr en0 2>/dev/null || true)
    fi
    if [[ -z "$address" ]] && command -v hostname >/dev/null; then
        address=$(hostname -I 2>/dev/null | awk '{for (i=1; i<=NF; ++i) if ($i ~ /^[0-9.]+$/) {print $i; exit}}' || true)
    fi
    printf '%s\n' "$address"
}

check_tv_ip() {
    local octet
    local -a octets
    if [[ ! $1 =~ ^[0-9]{1,3}(\.[0-9]{1,3}){3}$ ]]; then
        return 1
    fi
    IFS=. read -r -a octets <<< "$1"
    for octet in "${octets[@]}"; do
        [[ $octet == 0 || $octet != 0* ]] && (( 10#$octet <= 255 )) || return 1
    done
}

install_on_tv() {
    local method=$1 address=$2
    if ! check_tv_ip "$address"; then
        printf 'Invalid TV IPv4 address. IP da TV inválido.\n' >&2
        return 1
    fi
    case "$method" in
        docker)
            if ! command -v docker >/dev/null; then
                printf 'Docker required. Instale o Docker. https://docs.docker.com/get-started/get-docker/\n' >&2
                return 1
            fi
            docker run --rm --pull=always --platform linux/amd64 ghcr.io/georift/install-jellyfin-tizen:latest "$address"
            ;;
        sdk)
            python3 ./install_tizen.py "$address"
            ;;
        *) return 1 ;;
    esac
}

setup_tv() {
    local address ready tv_ip
    address=$(local_ipv4)
    printf 'On the TV, open Apps, enter 12345 and enable Developer Mode.\n'
    printf 'Enter the computer IP on the TV network (%s). Restart the TV.\n' "${address:-check network settings}"
    read -r -p "Is the TV ready? (yes/no) " ready
    case "$ready" in
        [Yy]|[Yy][Ee][Ss]) ;;
        *) printf 'Installation cancelled.\n'; return 0 ;;
    esac
    read -r -p "TV IPv4 address: " tv_ip
    install_on_tv "$1" "$tv_ip"
    printf 'Check Apps on the TV for Jellyfin. Open it and enter your Jellyfin server address.\n'
}
