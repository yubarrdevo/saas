# Instalação remota do Jellyfin

Use uma sessão SSH já autorizada em um computador da mesma rede da TV. A pessoa com o controle remoto precisa ativar o modo desenvolvedor, reiniciar a TV e confirmar se o app apareceu.

## Antes de começar

Escolha o método no computador remoto.

- **Docker** usa a [imagem comunitária de Georift](https://github.com/Georift/install-jellyfin-tizen). Confira se `docker info` funciona e se o Docker executa imagens Linux AMD64.
- **Tizen SDK** usa Python 3.10 ou superior, `sdb` e `tizen`. O script procura os binários no `PATH` e em `~/tizen-studio`. A [instalação do SDK](https://developer.samsung.com/smarttv/develop/getting-started/setting-up-sdk/installing-tv-sdk.html) deve estar pronta antes de iniciar.

No terminal do computador remoto, rode os comandos abaixo. Se já tiver uma cópia do repositório, entre na pasta e rode apenas o último comando.

```bash
git clone https://github.com/yuri-rod/saas.git
cd saas
./instalacao-remota.sh
```

## Oriente quem está com o controle

1. Confira o IP local sugerido pelo script. Se houver mais de uma interface de rede, escolha a que se comunica com a TV.
2. Peça à pessoa para abrir Apps, digitar `12345`, ativar o modo desenvolvedor e informar o IP do computador remoto.
3. Peça para reiniciar a TV e consultar o endereço IPv4 dela nas configurações de rede.
4. Confirme no terminal e digite o IP da TV. O método com SDK confere o pacote comunitário e seleciona a TV pelo número de série.
5. Peça para conferir a lista de aplicativos. Se o Jellyfin aparecer, abra o app e informe a URL do servidor. A pessoa pode fazer o login diretamente na TV.

## Mensagem para quem está com o controle

> Abra Apps na TV, digite 12345 e ative o modo desenvolvedor. Quando pedir o IP do computador, digite `[IP DO COMPUTADOR]`. Reinicie a TV e abra as configurações de rede. Me mande o IP que aparecer ali para eu selecionar a TV certa. Depois da instalação, confira se o Jellyfin apareceu em Apps.

## Se a TV não aparecer

Confirme se a TV e o computador remoto conseguem se comunicar. Redes de convidados podem bloquear o acesso entre aparelhos. Com o SDK instalado, use `sdb devices` para conferir a conexão. Se houver vários dispositivos, confirme o IP e a porta `26101` da TV desejada.

Se o Tizen recusar o certificado, confira o [guia de instalação manual](MANUAL_INSTALL.md). O instalador preserva o aplicativo existente. Também é possível abrir o endereço do servidor no navegador da TV enquanto a configuração é resolvida.
