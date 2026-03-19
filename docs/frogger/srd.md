## **SRD Específico - Módulo: Frogger (Atravessador)**
**Dependências Core:** `SceneManager`, `AssetManager` e `SaveManager`.
**Objetivo:** Implementar um sistema de movimentação travada em grade (*grid-based*), sistema de carona em plataformas móveis e reciclagem contínua de obstáculos na tela.

### **1. Visão Geral do Sistema**
O módulo `frogger` não utiliza vetores de inércia ou gravidade. O mapa é virtualmente fatiado em uma grade de blocos (ex: 12 linhas horizontais x 16 colunas verticais). A movimentação do jogador é tratada como um teletransporte de um bloco para o outro, enquanto os obstáculos e plataformas se movem em velocidades constantes horizontalmente.

### **2. Requisitos Funcionais (RF)**

* **RF01 - Movimentação Restrita (Grid Snapping):**
    * O *input* do jogador (Setas ou WASD) não deve aplicar aceleração. Deve alterar a coordenada lógica do jogador (ex: de `[x:5, y:10]` para `[x:5, y:9]`).
    * O sistema deve realizar uma interpolação visual rápida (*tweening*) apenas para que o pulo não pareça um "teletransporte instantâneo" aos olhos do jogador, mas a colisão é calculada com base no destino final.
* **RF02 - Sistema de Faixas (Lanes):**
    * O mapa deve ser dividido em faixas horizontais independentes.
    * Cada faixa possui suas próprias regras configuráveis: Direção (Esquerda ou Direita), Velocidade, Tipo de Objeto (Carro, Caminhão, Tronco) e Espaçamento entre objetos.
* **RF03 - Mecânica de Carona (Riding/Parenting):**
    * Se o jogador estiver na metade superior da tela (O Rio) e colidir com uma plataforma segura (Tronco/Tartaruga), o estado do jogador muda para `riding = True`.
    * Enquanto estiver neste estado, a coordenada X do jogador deve ser incrementada em cada *frame* com o exato mesmo valor da velocidade da plataforma em que ele está.
* **RF04 - Condições de Vitória/Derrota:**
    * **Morte Terrestre:** Colisão de retângulo (*AABB*) com qualquer veículo na rodovia.
    * **Morte Aquática:** Estar na área do Rio e **NÃO** estar colidindo com uma plataforma segura (ou seja, caiu na água).
    * **Morte por Limite:** Sair totalmente da tela pela esquerda ou direita (mesmo se estiver seguro em cima de um tronco) ou o cronômetro chegar a zero.
    * **Pontuação/Vitória:** Chegar a um dos 5 nichos de destino (Y=0). Se o nicho já estiver ocupado, o jogador rebate e morre. Preencher os 5 nichos limpa o tabuleiro e aumenta a dificuldade (velocidade global do nível).

### **3. Integração com o Motor e Sistema de Skins (INT)**

* **INT01 - Mapeamento de Sprites do Grid:** O `AssetManager` deve ser capaz de carregar e fatiar *spritesheets* para animar o sapo pulando (frame parado, frame no ar) e as tartarugas afundando.
* **INT02 - Salvamento de Recordes:** Quando o jogador perder todas as vidas, o módulo envia a pontuação total e o nível máximo alcançado para o `SaveManager` gravar no arquivo `save_data.json`.

### **4. Requisitos Não Funcionais Críticos (RNF) - Otimização para Raspberry Pi 3**

* **RNF01 - Object Pooling (Reciclagem Infinita):** Diferente de *Geraldo's Quest* ou *Flappy Bird*, onde destruímos (`kill()`) o que sai da tela, no Frogger os carros são persistentes. Quando um carro sai pela borda direita da tela, sua coordenada X deve ser imediatamente movida para a borda esquerda (fora da visão). **Nenhum objeto deve ser criado ou destruído na RAM durante o gameplay**, economizando muito processamento (Garbage Collection).
* **RNF02 - Colisão Otimizada por Faixa (Row-based Collision):** Para economizar CPU, o jogo não deve testar a colisão do sapo contra *todos* os carros da tela. O código deve primeiro verificar em qual faixa (Y) o sapo está. Se o sapo está na faixa 5, o sistema só calcula a colisão contra os 3 ou 4 carros que pertencem à faixa 5. Isso reduz a matemática de colisão em mais de 80%.
* **RNF03 - Resolução Múltipla de Blocos:** O tamanho do bloco da grade deve ser calculado dinamicamente baseado na resolução lida do `settings.py`, garantindo que o jogo preencha perfeitamente a tela inteira sem esticar ou achatar os *sprites*.
