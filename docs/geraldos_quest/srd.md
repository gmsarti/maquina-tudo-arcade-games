## **SRD Específico - Módulo: Geraldo's Quest**
**Dependências Core:** `SceneManager`, `AssetManager` e `SaveManager`.
**Objetivo:** Implementar um *arena shooter top-down* com controles independentes de movimento e tiro, hordas de inimigos e persistência de upgrades entre fases.

### **1. Visão Geral do Sistema**
Diferente do Flappy Bird, onde os objetos se movem em um único eixo, Geraldo's Quest exige um sistema bidimensional completo. O módulo deve gerenciar múltiplos grupos de *sprites* interagindo simultaneamente (Projéteis, Jogador, Inimigos, Obstáculos e Coletáveis), além de uma Máquina de Estados interna para gerenciar as "Ondas" (Waves) e a "Loja" (Shop).

### **2. Requisitos Funcionais (RF)**

* **RF01 - Controle Twin-Stick (Desacoplado):**
    * O sistema de *input* deve processar a movimentação (ex: WASD) e o disparo (ex: Setas Direcionais) de forma estritamente independente.
    * O personagem deve ser capaz de andar em 8 direções, mas atirar apenas em 4 direções (Cima, Baixo, Esquerda, Direita).
* **RF02 - Gerenciador de Hordas (Wave System):**
    * O nível deve ler um cronograma de *spawns* (ex: "Onda 1 dura 60 segundos, spawna 1 inimigo Básico a cada 2 segundos. Aos 30s, começa a spawnar 1 Voador a cada 5 segundos").
    * Os inimigos só podem surgir em "Zonas de Spawn" válidas (bordas da tela) para não aparecerem em cima do jogador.
* **RF03 - Comportamentos de IA (Pathfinding Simplificado):**
    * **Inimigos Terrestres:** Devem calcular um vetor de direção em direção ao centro do jogador, mas devem parar ao colidir com obstáculos físicos (caixas/pedras).
    * **Inimigos Voadores:** O cálculo do vetor ignora colisões com obstáculos estáticos.
* **RF04 - Motor de Colisão Híbrido:**
    * **Jogador vs Cenário:** Colisão "deslizante" (se o jogador anda na diagonal contra uma parede, ele deve deslizar no eixo livre em vez de travar completamente).
    * **Projétil vs Entidades:** Colisão destrutiva. O projétil some e aplica 1 de dano ao inimigo.
    * **Inimigo vs Jogador:** Colisão destrutiva fatal (1 Hit Kill). O jogador perde 1 vida e a tela é limpa momentaneamente.
* **RF05 - Sistema de Status Temporários (Power-ups):**
    * A coleta de um *power-up* deve iniciar um cronômetro (ex: 5 segundos) e sobrescrever o método de disparo padrão do jogador (ex: trocar de tiro simples para espingarda em cone) ou alterar sua velocidade máxima.
* **RF06 - Persistência da Loja (Upgrades):**
    * O módulo deve possuir uma tela de Mercador carregada a cada X ondas. O jogador pode trocar o atributo `moedas_coletadas` por incrementos nos atributos `dano_tiro` ou `vidas_extras`.

### **3. Integração com o Motor e Sistema de Skins (INT)**

* **INT01 - Delegação Massiva de Assets:** Como o jogo possui muitos atores, o módulo deve carregar um dicionário completo de *sprites* através do `AssetManager` na inicialização da Cena, incluindo diferentes texturas de chão para variar as arenas.
* **INT02 - Leitura/Escrita de Saves:** Ao entrar na loja ou sofrer *Game Over*, o módulo deve comunicar ao `SaveManager` para registrar as moedas acumuladas e o estágio mais alto alcançado no arquivo global `save_data.json`.

### **4. Requisitos Não Funcionais Críticos (RNF) - Otimização para Raspberry Pi 3**

* **RNF01 - Teto Máximo de Entidades (Hard Cap):** Um Raspberry Pi 3 não conseguirá manter 60 FPS com 150 inimigos calculando colisões simultaneamente em Python. O sistema **deve** impor um limite rígido (ex: Máximo de 30 inimigos vivos na tela simultaneamente). O gerenciador de hordas deve pausar o *spawn* se o teto for atingido.
* **RNF02 - Matemática Vetorial Otimizada:** Funções trigonométricas complexas (`math.sin`, `math.cos`, `math.atan2`) são muito custosas para a CPU se calculadas por 30 inimigos a cada um dos 60 *frames* por segundo. O módulo deve usar a classe embutida otimizada do Pygame (`pygame.math.Vector2`) para normalização e cálculo de distância.
* **RNF03 - Culling Agressivo de Projéteis:** Assim como no Flappy Bird, qualquer bala (do jogador ou do inimigo) que tocar a borda da tela deve imediatamente chamar o método `kill()` para ser removida da RAM.
* **RNF04 - Partículas Descartáveis:** Se houver explosões ou efeitos de sangue/fumaça, eles não devem ter cálculos de física. Devem ser apenas animações de poucos *frames* que se autodestroem rapidamente para não poluir o *Garbage Collector*.
