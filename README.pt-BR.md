# Jellyfin para TV Samsung

Este projeto instala o cliente Jellyfin em TVs Samsung compatíveis com Tizen. Você precisa de um servidor Jellyfin para assistir aos vídeos. Se quiser testar antes, abra o endereço do servidor no navegador da TV. Em uma rede doméstica, por exemplo, ele pode ser `http://192.168.1.50:8096`.

[English](README.md) · [Instalação remota](INSTALACAO_REMOTA.md) · [Guia do SDK](MANUAL_INSTALL.md)

## Prepare a TV

1. Abra Apps no controle remoto e digite `12345`. Ative o modo desenvolvedor.
2. Informe o IP do computador que fará a instalação. Confira se o endereço corresponde à interface conectada à rede da TV.
3. Reinicie a TV. Nas configurações de rede, anote o IP da própria TV. Esse é o endereço que o instalador vai pedir.

Os menus variam entre modelos. A Samsung explica como [conectar a TV ao ambiente de desenvolvimento](https://developer.samsung.com/smarttv/develop/getting-started/using-sdk/tv-device.html).

## Instale com Docker

Em um computador Linux ou macOS na mesma rede da TV, abra o Docker e rode os comandos no Bash.

```bash
git clone https://github.com/yuri-rod/saas.git
cd saas
./install-jellyfin.sh
```

O script baixa a imagem atual do [instalador comunitário de Georift](https://github.com/Georift/install-jellyfin-tizen) a cada execução. Em Macs com Apple Silicon, o Docker precisa conseguir executar imagens Linux AMD64.

## Instale com o Tizen SDK

Com Python 3.10 ou mais recente, `sdb` e `tizen` instalados, rode `./install-no-docker.sh` na pasta do projeto. Mantenha os arquivos auxiliares no mesmo diretório.

O script baixa o arquivo `Jellyfin.wgt` da [versão comunitária mais recente](https://github.com/jeppevinkel/jellyfin-tizen-builds/releases/latest), confere o tamanho, o SHA-256 publicado no GitHub e a presença do manifesto. A instalação só segue se o número de série informado aparecer como conectado.

## Abra o aplicativo

Procure Jellyfin na lista de apps da TV e informe o endereço do seu servidor. Se a TV rejeitar a atualização por divergência de certificado, confira o perfil usado na instalação anterior. A remoção do app pode apagar as configurações locais.

Para ajudar alguém à distância, siga o [passo a passo em português](INSTALACAO_REMOTA.md). Para instalar um pacote assinado por você, consulte os [comandos do Tizen SDK](MANUAL_INSTALL.md#install-a-package-yourself).
