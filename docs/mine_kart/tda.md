# **Documento de Arquitetura Técnica (TAD) - Módulo: Mine-Kart**

## **1. Visão Geral da Arquitetura do Módulo**
O módulo `mine_kart` utiliza uma **Arquitetura de Esteira (Treadmill/Scroll Architecture)** combinada com um **Gerenciador de Chunks (Pedaços)**. O jogador (Carrinho) permanece estático no eixo X visual (ex: cravado a 200 pixels da borda esquerda), enquanto todo o universo do jogo (Trilhos, Fundos, Moedas) recebe um vetor negativo no eixo X. 

## **2. Diagrama de Classes e Responsabilidades**

A arquitetura isola completamente a física do jogador da lógica de montagem do cenário.

* **`MineKartScene` (A Ponte):**
    * Implementa a interface do `SceneManager`.
    * Gerencia a tela de Game Over rápida (já que este jogo pune erros instantaneamente e exige recomeços ágeis).
* **`MineKartLevel` (O Controlador da Esteira):**
    * Mantém a `scroll_speed` (velocidade global da fase).
    * Controla as camadas de Parallax (Fundos).
    * Coordena a detecção de colisão contínua entre o `Kart` e os `TrackSegments` (Trilhos).
* **`ChunkManager` (O Construtor):**
    * Lê matrizes ou listas predefinidas (ex: `chunk_01 = [reto, reto, buraco, rampa_sobe]`).
    * Instancia os objetos físicos fora da tela (à direita) no exato *frame* em que o *chunk* anterior termina de entrar na tela.
* **`Kart` (O Jogador):**
    * **Estados de Máquina:** `is_grounded` (no chão), `is_jumping` (subindo), `is_falling` (caindo).
    * **Física:** Possui variáveis `velocity_y`, `gravity` e `jump_hold_timer`.
* **`TrackSegment` (A Plataforma):**
    * Objetos sólidos que compõem o chão. Movimentam-se para a esquerda a cada *frame* usando a `scroll_speed`.
* **`Obstacle` / `Collectible` (Elementos interativos):**
    * Barricadas ou Moedas. São atrelados ao movimento (scroll) dos `TrackSegments` onde nasceram.

## **3. Engenharia do Pulo Analógico (Variável)**

A mecânica central do jogo (pulo longo vs pulo curto) não usa uma física complexa de motor real, mas sim um truque matemático atrelado aos *frames*:

1. **O Início (Aperto de Tecla):** Quando o jogador aperta a tecla de pulo e `is_grounded == True`, o `Kart` recebe uma `velocity_y` negativa (ex: -12) e o estado muda para `is_jumping`. Um contador `jump_hold_timer` inicia no valor máximo (ex: 15 frames).
2. **A Manutenção (Tecla Segurada):** Durante o método `update()`, se a tecla continuar pressionada e o `jump_hold_timer > 0`:
    * A gravidade padrão (ex: 0.8) é ignorada ou reduzida (ex: 0.2).
    * O contador `jump_hold_timer` diminui em 1.
3. **A Queda (Soltura ou Limite):** Se o jogador soltar a tecla **OU** o `jump_hold_timer` chegar a 0:
    * O estado muda para `is_falling`.
    * A gravidade total (0.8) volta a atuar sobre a `velocity_y`, puxando o carrinho bruscamente para baixo.

## **4. Otimização Crítica para o Raspberry Pi 3**

Para garantir que o jogo não trave ou sofra quedas abaixo de 60 FPS com a geração constante de cenário:

### **A. Prevenção de "Tunneling" (Raycasting Simplificado)**
Em jogos rápidos, o carrinho pode estar no Y=100 em um *frame* e no Y=120 no próximo. Se o chão estiver no Y=110, o *sprite* atravessa o trilho sem registrar colisão (Tunneling). 
* **A Solução:** Em vez de checar apenas a intersecção atual do retângulo, o `MineKartLevel` testa: *A parte inferior do carrinho no frame anterior era menor que o topo do trilho, e no frame atual é maior?* Se sim, forçamos o carrinho para a posição exata do topo do trilho e ativamos `is_grounded = True`.

### **B. Destruição por Fronteira (Culling)**
O `ChunkManager` monitora a posição `rect.right` de todos os `TrackSegments`. Assim que o valor for menor que `0` (saiu totalmente da tela pela esquerda), o objeto chama `self.kill()`. A RAM é liberada imediatamente, garantindo que a fase infinita nunca ocupe mais do que a memória de 2 *chunks* visíveis.

### **C. Parallax via Blitting Contínuo**
As 3 camadas de fundo (Montanhas Distantes, Caverna Média, Trilhos do Fundo) não são instanciadas como centenas de *Sprites*. O sistema usa 3 imagens longas (repetíveis) carregadas do `AssetManager`. O `MineKartLevel` apenas move as coordenadas de desenho (`surface.blit`) dessas texturas para a esquerda em velocidades reduzidas (ex: 10%, 30% e 60% da `scroll_speed`). Quando a imagem sai da tela, a coordenada X reseta para 0. Custo de CPU quase nulo.
