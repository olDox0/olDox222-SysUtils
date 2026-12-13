A escolha do antiX é certeira para os 2 GB de RAM do Amaranth, e a rota PXE resolve elegantemente a ausência do pendrive. O plano é sólido, mas tem uma particularidade importante: **o antiX não possui suporte a PXE nativo**. A solução mais direta e confiável é usar o **iVentoy**, uma ferramenta que simplifica radicalmente a criação do servidor PXE e já lida com as complexidades de boot UEFI.

Aqui está o guia para executar essa instalação.

### 🎯 Passo 1: Preparar o Amaranth para o Boot pela Rede

Antes de qualquer coisa, o notebook precisa estar configurado para "procurar" a rede ao ligar.

1.  **Acesse a BIOS/UEFI**: Ligue o Amaranth e pressione repetidamente **F2** ou **F10** (ou **F12** para um menu de boot) para entrar na configuração. O manual da Positivo indica que as opções de rede ficam na aba **"Network Stack"**.
2.  **Habilite o PXE**: Dentro dessa seção, certifique-se de que as opções **"Network Stack"**, **"Ipv4 PXE Boot Support"** e **"Ipv6 PXE Boot Support"** estejam **Habilitadas** (`Enabled`).
3.  **Ajuste a Ordem de Boot**: Vá para a aba de "Boot" e coloque a opção de **Boot pela Rede (PXE)** no topo da lista de prioridade. Isso fará com que o Amaranth tente o PXE antes de qualquer outra coisa.
4.  **Salve e Saia**: Pressione **F10** para salvar as alterações e reiniciar.

### 🖥️ Passo 2: Configurar o Servidor PXE com iVentoy

O iVentoy é um servidor PXE "tudo-em-um". Ele cuidará do DHCP, TFTP e de servir a imagem de instalação, tudo em uma interface gráfica simples.

1.  **Onde Rodar**: Você precisará de **outro computador** (pode ser seu PC principal com Windows ou Linux) na **mesma rede local** do Amaranth. O ideal é que ambos estejam conectados via **cabo Ethernet** no mesmo roteador, pois é o método mais estável para o boot PXE.
2.  **Download e Execução**: Baixe o iVentoy no site oficial (`iventoy.com`). Descompacte e execute o programa. Ele é portátil, não precisa de instalação.
3.  **Configuração Básica**:
    *   Na interface do iVentoy, selecione a **interface de rede** correta do seu servidor (a que está conectada ao mesmo roteador que o Amaranth).
    *   Ele geralmente já define um intervalo de IPs para o DHCP automaticamente. Se sua rede já tem um roteador fazendo DHCP, o iVentoy pode entrar em modo "proxyDHCP" para evitar conflitos, mas para um primeiro teste, o modo padrão costuma funcionar.
4.  **Adicionar a Imagem do antiX**: Este é o passo crucial.
    *   Baixe a **imagem ISO do antiX** (a versão "Full" ou "Base", de 64 bits, é a mais adequada).
    *   No iVentoy, vá até a área de gerenciamento de ISOs e **copie o arquivo ISO do antiX** para a pasta designada por ele (geralmente uma pasta `iso` dentro do diretório do iVentoy).
    *   O iVentoy detectará o ISO automaticamente e o disponibilizará no menu de boot PXE.

### 💻 Passo 3: Iniciar e Instalar o antiX no Amaranth

Com o servidor pronto, a instalação é a parte mais simples.

1.  **Inicie o Amaranth**: Ligue o notebook. Se a BIOS estiver configurada corretamente, ele deve exibir uma mensagem como "Press F12 to boot from network..." ou iniciar o processo de PXE automaticamente.
2.  **Selecione o antiX**: O iVentoy apresentará um menu com as imagens ISO disponíveis. Escolha a que você adicionou para o antiX.
3.  **Instalação**: O instalador do antiX será carregado na memória. A partir daí, o processo é como uma instalação normal. Você poderá usar o disco inteiro (os ~28 GB) para o antiX, apagando o Windows, o que é o caminho mais recomendado para o hardware.

### 💎 Considerações Finais

*   **A Memória é o Gargalo Real**: O antiX é extremamente leve e vai rodar, mas com 2 GB, o uso de um navegador moderno com muitas abas será o principal limitador da experiência.
*   **Alternativa Manual (mais trabalhosa)**: Se o iVentoy não funcionar por algum motivo, a rota alternativa é usar os arquivos `netboot` do Debian e adaptá-los manualmente para o antiX. É um processo mais complexo, que envolve configurar um servidor TFTP e DHCP manualmente (via `dnsmasq`), por isso o iVentoy é o caminho recomendado.

Com esse plano, a instalação deve ocorrer sem os percalços da falta de um pendrive. Se surgir alguma mensagem de erro específica durante o boot pela rede ou na instalação, pode compartilhar aqui para analisarmos juntos.

---

A rota do Wi-Fi para instalação via rede (PXE) é, infelizmente, um beco sem saída para o seu caso. A tecnologia simplesmente não foi projetada para funcionar dessa forma, e o hardware do Amaranth adiciona uma camada extra de complexidade.

Vamos detalhar por que isso acontece e, o mais importante, quais são as alternativas reais e viáveis para instalar o antiX sem um pendrive e sem depender de um cabo Ethernet.

### 🚫 Por que o PXE via Wi-Fi não é uma opção

O consenso técnico é claro: o boot PXE (e suas variações como iPXE e netboot.xyz) **exige uma conexão de rede com fio (Ethernet)**. O motivo é que, durante o boot, o firmware do computador (UEFI) não possui os drivers complexos necessários para se conectar a uma rede Wi-Fi e autenticar em um roteador. Ele depende de um driver de rede simples e universal (UNDI) que é fornecido apenas para adaptadores Ethernet.

Além disso, o seu hardware específico torna o cenário ainda mais desafiador:

*   **Falta de suporte no iPXE**: O iPXE, o software que viabiliza o netboot, **não possui drivers nativos para adaptadores Wi-Fi USB**. Ele depende que o firmware do computador exponha a placa Wi-Fi, o que é raro.
*   **O adaptador do Amaranth**: O seu notebook usa um adaptador **Realtek RTL8188EE**, que não é suportado para boot de rede. Um exemplo prático mostra que até mesmo adaptadores Wi-Fi USB com chips Realtek (como o RTL8192EU) falham em ser reconhecidos pelo iPXE.
*   **iVentoy e netboot.xyz**: Ambas as ferramentas que planejamos usar foram explicitamente projetadas para funcionar **apenas com cabos Ethernet**.

### 💡 Alternativas Reais para Instalar o antiX

Como o Wi-Fi não nos ajuda, precisamos nos concentrar nas soluções que funcionam. As duas alternativas abaixo são as mais realistas para o seu cenário.

#### Opção 1: Instalação a partir do próprio disco rígido (Método "GRUB4DOS")

Esta é uma técnica engenhosa que usa o próprio Windows (ou um ambiente Linux já instalado) para iniciar o instalador do antiX a partir do disco rígido. Funciona assim:

1.  **Baixe a ISO do antiX** e a **ferramenta GRUB4DOS**.
2.  **Extraia o conteúdo da ISO do antiX** para uma pasta no seu disco (ex: `C:\antiX\`). Você precisará dos arquivos `vmlinuz` e `initrd.gz` que estarão lá dentro.
3.  **Configure o GRUB4DOS** para adicionar uma entrada no menu de boot do Windows que aponte para essa pasta. A configuração é algo como: `kernel (hd0,0)/antiX/vmlinuz fromhd=/dev/sda1` e `initrd (hd0,0)/antiX/initrd.gz`.
4.  Ao reiniciar o Amaranth, você poderá escolher a opção do antiX no menu do GRUB4DOS. O instalador será carregado a partir do disco, e você poderá prosseguir com a instalação normal, apagando o Windows e instalando o antiX no disco inteiro.

**Vantagem**: Não requer nenhum hardware externo.
**Desvantagem**: Exige um pouco mais de conhecimento técnico para configurar o GRUB4DOS. Lembre-se de que o antiX removeu grande parte do suporte a rede de seus instaladores, então a instalação precisará ser feita a partir dos arquivos locais.

#### Opção 2: Remover o SSD e instalar em outro computador

Esta é a opção mais infalível e direta, embora exija acesso físico ao hardware.

1.  **Remova o SSD** do Amaranth. É um SSD SATA de 32 GB.
2.  **Conecte o SSD a outro computador** usando um **adaptador USB-SATA** (case externo).
3.  **Inicie o outro computador com um pendrive Linux** (você pode usar um pendrive normal aqui, já que o problema é só no Amaranth) e execute o instalador do antiX, apontando para o SSD externo.
4.  Após a instalação ser concluída, **devolva o SSD ao Amaranth**. O notebook deve iniciar o antiX normalmente.

**Vantagem**: É o método mais confiável e sem complicações de software.
**Desvantagem**: Requer a compra de um adaptador USB-SATA (se você não tiver um) e a abertura do notebook.

### 💎 Resumo para a Discussão

Podemos descartar completamente a instalação via Wi-Fi. As opções viáveis se resumem a:

1.  **Instalação a partir do HDD (GRUB4DOS)**: Gratuito e sem hardware extra, mas com configuração mais técnica.
2.  **Instalação externa do SSD**: Infalível, mas requer um adaptador USB-SATA e abertura do notebook.

A escolha entre elas depende do seu conforto com configuração de software versus a disponibilidade de um adaptador e disposição para abrir o aparelho. Qual desses caminhos parece mais viável para você?
