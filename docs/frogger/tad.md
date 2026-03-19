# **Documento de Arquitetura Técnica (TAD) - Módulo: Frogger**

## **1. Visão Geral da Arquitetura do Módulo**
O módulo `frogger` opera sobre uma **Arquitetura de Grade Espacial (Spatial Grid)** acoplada a um sistema de **Reciclagem de Objetos (Object Pooling)**. O espaço de jogo não é um plano contínuo, mas sim uma matriz bidimensional rígida. A física de velocidade é transferida do indivíduo (Carro) para o contêiner (Faixa/Lane).

## **2. Diagrama de Classes e Responsabilidades**

A hierarquia é desenhada para isolar os cálculos. O Nível não atualiza os Carros diretamente; ele atualiza as Faixas.

* **`FroggerScene` (A Ponte):**
    * Implementa a interface do `SceneManager`.
    * Gerencia os estados de transição (ex: animação de morte, tela de "Nível Concluído").
* **`FroggerLevel` (O Tabuleiro):**
    * Mantém um dicionário ou lista de objetos `Lane` (Faixas), indexados pela coordenada Y lógica (ex: `self.lanes[5]` é a faixa do meio do rio).
    * Roteia o *input* direcional para a entidade `Frog`.
    * Gerencia a pontuação e as "Casinhas" de destino (Nichos).
* **`Lane` (O Contêiner Lógico):**
    * **Atributos:** `grid_y` (linha), `speed`, `direction` (1 para direita, -1 para esquerda), `is_water` (Booleano) e `entities` (Lista de objetos nesta faixa).
    * **Responsabilidade:** Atualizar a posição física de todas as suas entidades baseando-se em sua velocidade e reciclar entidades que saem da tela.
* **`Frog` (O Jogador):**
    * **Atributos Vitais:** `grid_x`, `grid_y` (posição lógica) e `pixel_x`, `pixel_y` (posição física na tela para animação de pulo).
    * **Estado:** `riding` (Referência ao tronco em que está montado, ou `None`).
* **`Obstacle` (Carros, Troncos, Tartarugas):**
    * Entidades de dados burras. Não possuem lógica de movimento própria (`update` vazio ou focado apenas na animação do sprite). Elas são movidas forçosamente pela classe `Lane` à qual pertencem.

## **3. Matemática da Movimentação em Grade**

O jogo distingue estritamente a **Posição Lógica** da **Posição Física**.

* **Posição Lógica:** Onde o sapo "está" nas regras do jogo (ex: `grid_x = 5`, `grid_y = 10`). O tamanho do mapa lógico pode ser de 16 colunas por 13 linhas.
* **Posição Física (Pixels):** Onde o Pygame desenha o *sprite*. Calculado como `pixel_x = grid_x * TILE_SIZE`.
* **O Pulo (*Tweening*):** Quando o jogador aperta "Cima", `grid_y` é decrementado em 1 imediatamente. A física e a colisão já consideram o sapo no novo bloco. No entanto, o `pixel_y` do *sprite* é interpolado gradativamente ao longo de 5 a 8 *frames* para criar a ilusão de um pulo suave.

## **4. Otimização Crítica (Foco no Raspberry Pi 3)**

### **A. Reciclagem Infinita (Object Pooling - RNF01)**
Nenhum objeto é instanciado (`__init__`) ou destruído (`kill()`) durante o *gameplay*. 
O método `update` de uma `Lane` funciona assim:
1. Adiciona a `speed` ao `pixel_x` de todos os carros da lista.
2. Verifica: Se o carro saiu pela direita (`rect.left > SCREEN_WIDTH`), ele reposiciona o carro imediatamente à esquerda (`rect.right = -BUFFER_ESPAÇO`).
Isso mantém o uso de RAM estático do primeiro ao último segundo de jogo.

### **B. Colisão por Particionamento Espacial (Row-based Collision - RNF02)**
Em vez de usar `pygame.sprite.spritecollide` contra todos os 40 veículos/troncos da tela, a colisão é cirúrgica e de custo `O(1)`.
O método de colisão no `FroggerLevel` funciona nesta ordem exata:
1. Qual é o `grid_y` atual do Sapo? (Ex: Linha 7).
2. Pega a `Lane` correspondente: `current_lane = self.lanes[7]`.
3. Faz a verificação geométrica de retângulos *apenas* contra os 3 ou 4 objetos que estão dentro do `current_lane.entities`.

## **5. A Mecânica de Carona (Riding System)**

O Rio (metade superior da tela) inverte a lógica de sobrevivência. Na rodovia, colidir é morrer. No rio, **não colidir** é morrer.

* **Rotina de Checagem do Rio:**
    * Se a faixa atual tiver `is_water == True`:
        * Testa colisão com os objetos da faixa (Troncos).
        * Se colidir: Define `Frog.riding = tronco_colidido`.
        * Se **NÃO** colidir: O sapo caiu na água. Invoca rotina de morte.
* **A Carona:** Durante o `update` principal do `Frog`, se `self.riding` não for `None`, a posição física `pixel_x` do sapo recebe um incremento exato igual à velocidade da faixa do tronco. Se essa carona arrastar o sapo para fora dos limites da tela, a rotina de morte é ativada.
