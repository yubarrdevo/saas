#!/bin/bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
source ./tizen-common.sh

printf 'Use o computador que está na mesma rede da TV.\n'
printf '1. Docker com a imagem de Georift\n2. Tizen Studio com o pacote de jeppevinkel\n'
read -r -p "Escolha 1 ou 2, ou pressione Enter para cancelar. " choice
case "$choice" in
    1) method=docker ;;
    2) method=sdk ;;
    *) printf 'Instalação cancelada.\n'; exit 0 ;;
esac

computer_ip=$(local_ipv4)
printf 'Peça a quem está na TV para abrir Apps, digitar 12345 e ativar o modo desenvolvedor.\n'
printf 'Informe o IP deste computador na rede da TV (%s). Confira a interface antes de continuar.\n' "${computer_ip:-consulte as configurações da rede}"
printf 'Reinicie a TV e consulte o endereço IPv4 dela em Configurações de rede.\n'
read -r -p "A TV já reiniciou e está pronta? (s/n) " ready
case "$ready" in
    [Ss]|[Ss][Ii][Mm]) ;;
    *) printf 'Instalação cancelada.\n'; exit 0 ;;
esac
read -r -p "Endereço IPv4 da TV: " tv_ip
install_on_tv "$method" "$tv_ip"

read -r -p "O Jellyfin aparece na lista de apps da TV? (s/n) " visible
case "$visible" in
    [Ss]|[Ss][Ii][Mm])
        read -r -p "URL do servidor Jellyfin, ou Enter para configurar na TV: " server
        printf 'Abra o Jellyfin e informe o endereço do servidor%s.\n' "${server:+ ($server)}"
        ;;
    *)
        printf 'Confira a conexão, o certificado e a mensagem do instalador. Veja INSTALACAO_REMOTA.md.\n' >&2
        exit 1
        ;;
esac
