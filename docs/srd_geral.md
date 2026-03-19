## **Documento de Requisitos de Software (SRD)**
**Projeto:** Suite Arcade para Raspberry Pi
**Plataforma Alvo:** Raspberry Pi 3 (1GB RAM)
**Stack Tecnológica:** Python, `uv` (Gerenciamento de pacotes), `pygame-ce` (Motor gráfico)

### **1. Visão Geral do Projeto**
Desenvolver uma suíte integrada contendo quatro jogos arcade independentes, acessíveis através de um menu unificado. O sistema contará com um motor de customização (Sistema de Skins) que permite alterar dinamicamente os recursos visuais e sonoros de cada jogo com base em pacotes de *assets* pré-configurados.

### **2. Arquitetura do Sistema**
O projeto segue uma arquitetura modular dividida em três pilares principais para garantir escalabilidade e eficiência de memória:

* **O Motor (Core):** Responsável pelo *Game Loop*, controle de tempo (FPS) e gerenciamento de estados.
    * **Scene Manager:** Máquina de estados que controla as transições entre menus, opções e o gameplay. Destrói cenas inativas para liberar RAM.
* **O Sistema de Skins (Asset Manager):** Módulo centralizado para leitura de disco. Carrega imagens e sons apenas quando requisitados e os converte para o formato de display do Pygame para aceleração de renderização.
* **Módulos dos Jogos:** Pacotes independentes de lógica de gameplay. Cada jogo não possui conhecimento dos outros jogos ou do sistema de arquivos, dependendo inteiramente do *Core* para insumos e do *Asset Manager* para mídia.

### **3. Requisitos Funcionais (RF)**

* **RF01 - Menu de Seleção:** O sistema deve ter uma tela inicial que permita ao usuário navegar e selecionar qual dos 4 jogos deseja jogar.
* **RF02 - Sistema de Opções:** * Deve existir uma tela de opções globais (ex: volume master, controles gerais).
    * Deve existir uma tela de opções específicas antes de iniciar cada jogo (ex: dificuldade, seleção da skin).
* **RF03 - Sistema de Skins:** O usuário deve poder escolher diferentes pacotes gráficos/sonoros. Ao trocar uma skin, o sistema deve descarregar os *assets* antigos da RAM e carregar os novos baseando-se em arquivos de manifesto (ex: JSON).
* **RF04 - Jogo 1 (Flappy Bird):** Implementar física de gravidade, controle de salto único ("flap"), *scroll* infinito de obstáculos (canos) e sistema de pontuação.
* **RF05 - Jogo 2 (Frogger):** Implementar movimentação em grid (grade), evasão de obstáculos em movimento lateral e zonas de segurança.
* **RF06 - Jogo 3 (Junimo Kart):** Implementar física avançada de plataforma, salto com inércia e geração processual (ou baseada em *chunks*) de trilhos.
* **RF07 - Jogo 4 (Geraldo's Quest):** Implementar movimentação em 8 direções, sistema de tiro independente do movimento (*twin-stick shooter*), sistema de hordas de inimigos e *power-ups*.

### **4. Requisitos Não Funcionais (RNF)**

* **RNF01 - Desempenho:** O sistema deve manter uma taxa de atualização estável (alvo de 60 FPS) no hardware do Raspberry Pi 3.
* **RNF02 - Gerenciamento de Memória:** Para não estourar a RAM de 1GB do Raspberry Pi, o sistema é estritamente proibido de carregar *assets* de jogos que não estão em uso no momento. 
* **RNF03 - Resolução Escalonada:** Para garantir o RNF01, a resolução interna de renderização deve ser fixada em um tamanho menor (ex: 854x480 ou 640x360) e escalonada (*upscaled*) para preencher o monitor final.
* **RNF04 - Otimização de Mídia:** Todas as superfícies gráficas carregadas devem passar pelo método `.convert()` ou `.convert_alpha()` nativo do Pygame antes de entrarem no *Game Loop*.
