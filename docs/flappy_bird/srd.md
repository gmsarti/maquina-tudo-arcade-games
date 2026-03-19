Aqui está o Documento de Requisitos de Software (SRD) detalhado especificamente para o módulo do **Flappy Bird**. Ele define o escopo exato de como o jogo deve se comportar e como ele se conecta ao resto do seu fliperama.

---

## **SRD Específico - Módulo: Flappy Bird**
**Dependências Core:** `SceneManager` (para controle de estado) e `AssetManager` (para gráficos/sons).
**Objetivo:** Recriar a mecânica clássica de sobrevivência infinita com rolagem lateral, totalmente integrado ao sistema de customização da suíte.

### **1. Visão Geral do Jogo**
O jogador controla um personagem (pássaro) que está em constante queda livre. O objetivo é usar um único botão de ação para impulsionar o personagem para cima, navegando por lacunas geradas aleatoriamente entre pares de obstáculos (canos) que se movem continuamente da direita para a esquerda.

### **2. Requisitos Funcionais (RF)**

* **RF01 - Estado de Espera:** O jogo deve carregar em um estado "Pausado/Aguardando". O pássaro deve ficar estático (ou com animação de voo neutra) no terço esquerdo da tela. A física e o surgimento de obstáculos só devem ser ativados no primeiro *input* do jogador.
* **RF02 - Sistema de Física:**
    * **Gravidade:** Uma força constante deve puxar o personagem para baixo em todos os *frames* ativos.
    * **Salto (Flap):** O *input* do jogador deve aplicar uma força negativa instantânea (para cima), anulando a velocidade de queda atual e impulsionando o personagem.
* **RF03 - Geração de Obstáculos (Pipes):**
    * Os obstáculos devem ser gerados aos pares (um no teto apontando para baixo, um no chão apontando para cima).
    * A lacuna (espaço por onde o jogador passa) deve ter um tamanho vertical fixo.
    * A posição vertical (altura) dessa lacuna deve ser aleatória a cada novo par gerado.
* **RF04 - Sistema de Pontuação:** O jogo deve somar 1 ponto inteiro à pontuação atual no momento exato em que o centro do eixo X do personagem ultrapassar o centro do eixo X de um par de obstáculos.
* **RF05 - Condições de Derrota (Game Over):** O jogo entra em estado de *Game Over* e a rolagem da tela para imediatamente se o personagem colidir com:
    * Qualquer obstáculo (cano superior ou inferior).
    * O limite inferior da tela (chão).
    * O limite superior da tela (teto).

### **3. Integração com o Motor e Sistema de Skins**

* **INT01 - Delegação de Assets:** O módulo do jogo não deve carregar imagens ou sons diretamente do disco. Ele deve solicitar os *assets* (sprite do pássaro, imagem do cano, som de pulo, som de pontuação) através da classe `AssetManager`.
* **INT02 - Controle de Cenas:** Ao detectar o *Game Over*, o módulo deve sobrepor uma interface de "Tentar Novamente" e aguardar um *input* para reiniciar o próprio nível ou solicitar ao `SceneManager` que retorne ao menu anterior.

### **4. Requisitos Não Funcionais (RNF) Específicos**

* **RNF01 - Otimização de RAM (Garbage Collection):** Todo e qualquer obstáculo (cano) que ultrapassar o limite esquerdo da tela e não for mais visível deve ser destruído da memória (`self.kill()` no Pygame) imediatamente. O hardware do Raspberry Pi não suporta acumular objetos invisíveis na memória.
* **RNF02 - Precisão de Colisão (Hitboxes):** As colisões não devem ser calculadas com base no retângulo total (*bounding box*) da imagem se a imagem tiver muitos pixels transparentes. O jogo deve usar colisões refinadas (ex: encolhendo o retângulo de colisão do pássaro em alguns pixels ou usando `pygame.mask` se a performance permitir) para evitar que o jogador sinta que morreu injustamente.
