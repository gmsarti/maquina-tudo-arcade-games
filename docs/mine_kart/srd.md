## **SRD Específico - Módulo: Mine-Kart**
**Dependências Core:** `SceneManager`, `AssetManager` e `SaveManager`.
**Objetivo:** Implementar um *auto-runner* de plataforma com física de pulo variável (analógica), rolagem contínua de cenário (*scroll*) e geração de pista baseada em blocos pré-fabricados (*chunks*).

### **1. Visão Geral do Sistema**
O módulo `mine_kart` deve simular inércia e gravidade. O eixo X (horizontal) do jogador é travado em uma velocidade constante em relação ao cenário, enquanto o eixo Y (vertical) é manipulado por vetores de gravidade e impulso. O mapa não é carregado de uma vez só; ele é "montado" dinamicamente fora da visão do jogador e destruído assim que sai da tela.

### **2. Requisitos Funcionais (RF)**

* **RF01 - Movimentação e Câmera (Auto-Scroll):**
    * O carrinho deve ter uma velocidade fixa no eixo X.
    * Visualmente, o carrinho pode permanecer na metade esquerda da tela enquanto os objetos (trilhos, fundos, obstáculos) se movem para a esquerda, criando a ilusão de avanço rápido.
* **RF02 - Física de Pulo Variável (Analog Jump):**
    * Ao pressionar o botão de pulo (ex: Espaço), uma força vertical negativa (impulso) é aplicada.
    * Se o jogador **mantiver** o botão pressionado, a força da gravidade deve ser levemente reduzida por um tempo máximo determinado (ex: 300ms), resultando em um arco de pulo mais longo e alto.
    * Soltar o botão restaura a gravidade total imediatamente, "puxando" o carrinho para baixo, permitindo saltos curtos e precisos.
* **RF03 - Sistema de Pouso (Grounded State):**
    * O pulo só pode ser iniciado se o estado do carrinho for `is_grounded == True`.
    * O estado `is_grounded` só é ativado se a parte inferior (*bottom*) da *hitbox* do carrinho estiver em colisão com o topo de uma *hitbox* de trilho válido.
* **RF04 - Geração de Pista (Chunk System):**
    * A pista deve ser construída unindo "Peças" (Chunks). Um Chunk é um agrupamento de trilhos, abismos e obstáculos com largura fixa (ex: tela cheia ou meia tela).
    * O módulo deve possuir uma fila de Chunks. Assim que o Chunk atual atinge o meio da tela, o sistema deve sortear e posicionar o próximo Chunk conectando-o perfeitamente ao final do anterior.
* **RF05 - Condições de Derrota:**
    * **Queda (Abismo):** A coordenada Y do carrinho ultrapassa o limite inferior da tela.
    * **Impacto Frontal:** A parte frontal (*right*) da *hitbox* do carrinho colide com a lateral esquerda (*left*) de um obstáculo sólido (barricada ou parede do trilho).

### **3. Integração com o Motor e Sistema de Skins (INT)**

* **INT01 - Carregamento de Chunks:** O `AssetManager` deve ser capaz de fornecer não apenas imagens isoladas, mas mapas de colisão para os trilhos inclinados (rampas), caso a skin atual possua rampas desenhadas em ângulos diferentes.
* **INT02 - Efeito Parallax:** O módulo deve solicitar múltiplas camadas de fundo ao `AssetManager` (ex: fundo distante, pilares do meio, trilho frontal) para rolá-las em velocidades diferentes, dando profundidade à mina.

### **4. Requisitos Não Funcionais Críticos (RNF) - Otimização para Raspberry Pi 3**

* **RNF01 - Otimização de Rolagem e Culling:** Todo e qualquer elemento de trilho, moeda ou obstáculo que cruzar o limite esquerdo da tela (`rect.right < 0`) deve obrigatoriamente acionar o método `kill()` para liberar a RAM instantaneamente.
* **RNF02 - Correção de Colisão em Alta Velocidade (Tunneling Prevention):** Como o carrinho se move muito rápido, ele pode pular a verificação de colisão em um *frame* e atravessar um trilho fino. A lógica de colisão vertical deve usar projeção (*raycasting* simplificado) ou retângulos expandidos para garantir que o carrinho não "vaze" pelo chão se o Raspberry Pi oscilar de 60 para 40 FPS momentaneamente.
* **RNF03 - Limite de Camadas Parallax:** Para não sobrecarregar o método `draw` (renderização é o maior gargalo do Pygame), o efeito Parallax do fundo deve ser limitado a no máximo 3 camadas além do trilho principal.
