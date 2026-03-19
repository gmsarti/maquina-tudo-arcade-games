# **Documento de Arquitetura Técnica (TAD) - Módulo: Flappy Bird**

## **1. Visão Geral da Arquitetura do Módulo**
O módulo `flappy_bird` utiliza o padrão **Entity-Component-System (ECS) simplificado**, suportado nativamente pelos grupos de *Sprites* do Pygame. Ele atua como uma "caixa preta" para o motor principal do fliperama: o motor apenas injeta os *inputs* e pede para a cena se desenhar, sem precisar entender a gravidade ou a lógica de colisão internas.

## **2. Diagrama de Classes e Responsabilidades**

A estrutura é estritamente hierárquica (Top-Down). A Cena controla o Nível, e o Nível controla os Atores.

* **`FlappyScene` (A Ponte):** * Herda a interface esperada pelo `SceneManager` global.
    * Responsável apenas por capturar a tecla "Espaço", a tecla "Enter" (para restart) e repassar a ordem de atualização (`update`) e desenho (`draw`) para o `Level`.
    * Injeta o `AssetManager` e o `SaveManager` no módulo (futuramente).
* **`Level` (O Maestro):**
    * Gerencia os grupos de renderização (`pygame.sprite.Group`).
    * Controla a Máquina de Estados local (`active`, `game_over`).
    * Gerencia o temporizador de surgimento (*spawn timer*) dos canos.
    * Calcula a matemática de colisão (*hitboxes*) e o incremento da pontuação.
* **`Bird` (O Ator Principal):**
    * Herda de `pygame.sprite.Sprite`.
    * Gerencia sua própria física vetorial no eixo Y (Gravidade constante vs. Impulso do salto).
    * Atualiza o frame da sua própria animação baseado na sua velocidade (ex: bico apontando para cima ao pular, para baixo ao cair).
* **`Pipe` (O Obstáculo):**
    * Herda de `pygame.sprite.Sprite`.
    * Possui apenas comportamento linear (movimento constante no eixo X).
    * Carrega a *flag* booleana `passed` para garantir que o jogador não ganhe pontos duplicados pelo mesmo cano.

## **3. Fluxo de Execução (Frame a Frame)**

A cada *tick* do relógio (60 vezes por segundo), o fluxo de dados desce em cascata:

1.  **Input:** O `main.py` passa a lista de eventos para `FlappyScene.process_input()`. Se a tecla Espaço for pressionada, a cena invoca `Level.bird.flap()`.
2.  **Update Lógico:** `FlappyScene.update()` chama `Level.update()`.
    * O Nível chama o `update()` de todos os *sprites* vivos.
    * O Pássaro recalcula sua posição Y.
    * Os Canos recalculam sua posição X.
    * O Nível cruza os dados: *O retângulo do Pássaro sobrepõe o retângulo de algum Cano?* Se sim, aciona o estado `game_over = True`.
3.  **Draw (Renderização):** `FlappyScene.draw(surface)` chama `Level.draw(surface)`.
    * O fundo é pintado.
    * O grupo de *sprites* é desenhado no *buffer* da tela.
    * A interface de usuário (Pontuação ou Letreiro de Game Over) é desenhada por cima de tudo (*Z-index* mais alto).

## **4. Otimização de Memória e CPU (Foco no Pi 3)**

Para garantir que o módulo não cause vazamento de memória (Memory Leak) ou quedas de *framerate*:

* **Destruição Ativa (Culling):** No método `update` da classe `Pipe`, existe a verificação `if self.rect.right < 0`. Assim que o cano sai da área visível da tela à esquerda, o método `self.kill()` é invocado. Isso remove a instância de todos os grupos do Pygame, permitindo que o *Garbage Collector* do Python libere a memória RAM instantaneamente.
* **Reaproveitamento de Spritesheet (Asset Caching):** O `Bird` e o `Pipe` não abrem imagens usando `pygame.image.load()`. Eles buscam a superfície de imagem pré-carregada e já convertida (`.convert_alpha()`) no dicionário global mantido pelo `AssetManager`, poupando ciclos de CPU e acesso lento ao cartão SD.
* **Hitboxes Simplificadas:** Para economizar processamento, a colisão usa matemática de intersecção de retângulos (AABB - *Axis-Aligned Bounding Box*) via `pygame.sprite.spritecollide`. Colisões baseadas em máscara de pixels (`pygame.mask`) são evitadas a menos que estritamente necessárias, pois custam muito mais CPU.

## **5. Máquina de Estados do Nível**

O jogo transita por três estados distintos e rígidos:

1.  **`Aguardando` (`active = False`, `game_over = False`):** Física de gravidade desligada. Canos não são gerados. Exibe letreiro instrucional. Transita para *Rodando* ao receber o evento de pulo.
2.  **`Rodando` (`active = True`, `game_over = False`):** Loop principal do jogo. Aplica gravidade e rola o cenário. Transita para *Game Over* em caso de colisão geométrica.
3.  **`Game Over` (`active = True`, `game_over = True`):** Trava o `update()` de todos os elementos (a tela congela no frame exato da morte). Habilita a escuta da tecla Enter para destruir a instância atual de `Level` e instanciar uma nova, reiniciando o ciclo.
