# **Documento de Arquitetura Técnica (TAD) - Módulo: Geraldo's Quest**

## **1. Visão Geral da Arquitetura do Módulo**
O módulo `geraldos_quest` adota um padrão de **Gerenciamento de Entidades Desacoplado**, onde o Nível (`Level`) atua como um controlador central que coordena cinco grupos de *sprites* distintos: Jogador, Inimigos, Projéteis do Jogador, Projéteis de Inimigos e Coletáveis. A arquitetura exige o uso extensivo de `pygame.math.Vector2` para garantir desempenho vetorial na movimentação em 8 direções.

## **2. Diagrama de Classes e Responsabilidades**

A estrutura é hierárquica, mas com delegação pesada para o `WaveManager` (Gerenciador de Ondas) para limpar a lógica principal do Nível.

* **`GeraldoScene` (A Ponte Core):**
    * Implementa a interface do `SceneManager`.
    * Recebe os eventos de teclado e roteia exclusivamente para o Nível.
    * Controla as transições macro: Nível -> Loja do Mercador -> Nível.
* **`GeraldoLevel` (A Arena):**
    * Instancia o Mapa (obstáculos estáticos) e as zonas de *spawn*.
    * Roda a rotina de detecção de colisão (Broad-phase usando `pygame.sprite.groupcollide`).
    * Instancia o `WaveManager` e repassa o delta de tempo (dt) para ele.
* **`WaveManager` (O Maestro da Horda):**
    * Classe estritamente lógica (não desenha nada).
    * Lê dicionários de configuração das ondas.
    * Controla temporizadores internos e invoca as instâncias de Inimigos nas bordas da tela quando é hora de agir.
* **`Player` (Geraldo):**
    * Mantém dois vetores independentes: `movement_vector` e `aim_vector`.
    * Gerencia o *cooldown* de disparo para não atirar em todos os *frames*.
* **`Enemy` (Classe Base) e Derivados (`Orc`, `Imp`, `Gargoyle`):**
    * Herdam de `pygame.sprite.Sprite`.
    * Possuem o método `calculate_path(target_pos)`, que atualiza seu vetor de movimento em direção ao jogador. Diferentes inimigos sobrescrevem este método (ex: o Voador ignora os obstáculos no caminho).
* **`Projectile` (A Bala):**
    * Entidade de lógica burra. Instanciada com uma posição inicial, um vetor de direção e uma velocidade. Apenas viaja nessa linha reta até colidir ou sair da tela.

## **3. Padrão de Controle Twin-Stick (Desacoplamento Vetorial)**

Para permitir andar para a esquerda enquanto atira para a direita, a classe `Player` separa os inputs em dois blocos no seu método `process_input`:

1.  **Eixo de Movimento (WASD):** Lê as teclas pressionadas e gera um vetor `(x, y)`. Se o jogador pressionar W e D, o vetor será `(1, -1)`. A arquitetura **exige** que este vetor seja normalizado (`vector.normalize()`) para evitar que o movimento diagonal seja mais rápido que o ortogonal.
2.  **Eixo de Ação (Setas):** Lê as setas do teclado. Se uma seta estiver pressionada e o *cooldown* de tiro estiver zerado, um `Projectile` é instanciado e recebe o vetor puramente ortogonal (ex: `(1, 0)` para a Seta Direita). O ato de atirar aplica um multiplicador momentâneo de `0.7` na velocidade de movimento.

## **4. Otimização de Colisão e RAM (Foco no Pi 3)**

O cruzamento de dados de colisões entre 30 inimigos e 20 balas ativas é o maior gargalo deste jogo. A arquitetura determina as seguintes regras:

* **Colisão por Grupos Otimizada:** Em vez de fazer laços `for` aninhados manuais, o Nível deve usar `pygame.sprite.groupcollide(bullets_group, enemies_group, True, True)`. O Pygame executa essa função em C (linguagem de baixo nível), tornando-a dezenas de vezes mais rápida que um laço escrito em Python. Os booleanos `True, True` garantem que tanto a bala quanto o inimigo chamem `.kill()` automaticamente na memória se colidirem.
* **Hitboxes por Máscara Apenas Sob Demanda:** Colisões com o cenário (pedras) usam intersecção de retângulos (AABB). Apenas a colisão "Inimigo vs Jogador" pode usar encolhimento de retângulos (`rect.inflate`) para ser mais justa com o jogador. Máscaras de pixels (`pygame.mask`) estão proibidas neste módulo para poupar CPU.
* **Culling de Projéteis:** O método `update()` do `Projectile` verifica se `self.rect` está contido dentro do `screen_rect`. Se sair 1 pixel fora da tela, a bala chama `self.kill()`.

## **5. Fluxo da Máquina de Estados da Horda**

O `WaveManager` não é um loop infinito descontrolado. Ele opera em ciclos finitos:

1.  **`Spawning`:** Lê o script da onda atual. Gera inimigos. Verifica constantemente a contagem: `if len(enemies_group) >= MAX_ENEMIES_ALLOWED: pause_spawn()`.
2.  **`Clearing`:** O script da onda acabou (todos os inimigos previstos foram gerados). O sistema agora aguarda o `enemies_group` ficar vazio.
3.  **`Wave Complete`:** Os inimigos acabaram. Toca som de vitória. Exibe uma escada/porta animada no centro da tela.
4.  **`Transition`:** O jogador toca na saída. O `SceneManager` suspende a tela do Nível e injeta a tela do `Shop` (Mercador).
