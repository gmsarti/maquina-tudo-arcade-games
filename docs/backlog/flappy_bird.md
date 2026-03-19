# Backlog: Flappy Bird

Este documento detalha as histórias de usuário e tarefas técnicas para a implementação do módulo Flappy Bird, seguindo as diretrizes do SRD, TAD e Assets Guide.

---

## **História 1: Infraestrutura e Estados de Cena**
*Como desenvolvedor, quero estabelecer a estrutura básica do jogo e a máquina de estados para que o jogo possa ser iniciado, jogado e reiniciado corretamente.*

- [ ] **FB-01:** Criar a classe `FlappyScene` herdando da interface do `SceneManager`.
- [ ] **FB-02:** Implementar a classe `Level` (Maestro) para gerenciar grupos de sprites e lógica de jogo.
- [ ] **FB-03:** Implementar Máquina de Estados local: `Aguardando`, `Rodando` e `Game Over`.
- [ ] **FB-04:** Configurar o estado `Aguardando` (estático, aguardando primeiro pulo) e exibir imagem `message_ready.png`.
- [ ] **FB-05:** Implementar lógica de reinicialização (tecla Enter no Game Over) para instanciar um novo `Level`.

## **História 2: O Ator Principal (Bird) e Física**
*Como jogador, quero controlar o pássaro com impulsos para cima para navegar entre os obstáculos.*

- [ ] **FB-06:** Criar a classe `Bird` herdando de `pygame.sprite.Sprite`.
- [ ] **FB-07:** Implementar sistema de gravidade constante (aceleração no eixo Y).
- [ ] **FB-08:** Implementar método `flap()` para aplicar impulso negativo instantâneo (pulo).
- [ ] **FB-09:** Implementar troca de animação (`bird_up`, `bird_mid`, `bird_down`) baseada na velocidade vertical.
- [ ] **FB-10:** Adicionar rotação visual ao pássaro (bico para cima ao pular, para baixo ao cair).

## **História 4: Obstáculos e Movimentação do Mundo**
*Como jogador, quero que o cenário se mova e obstáculos apareçam randomicamente para criar o desafio.*

- [ ] **FB-11:** Criar a classe `Pipe` herdando de `pygame.sprite.Sprite`.
- [ ] **FB-12:** Implementar movimento linear constante dos canos da direita para a esquerda.
- [ ] **FB-13:** Implementar gerador de canos (spawn timer) com altura de lacuna aleatória.
- [ ] **FB-14:** Implementar "Culling": destruir objetos `Pipe` (`self.kill()`) ao saírem da tela à esquerda (RNF01).
- [ ] **FB-15:** Implementar rolagem de cenário infinita para o `background.png` e `ground.png`.

## **História 5: Colisões e Condições de Derrota**
*Como jogador, quero que o jogo termine se eu bater em um cano ou no chão, para que haja um desafio real.*

- [ ] **FB-16:** Implementar detecção de colisão AABB (retângulos) entre `Bird` e grupo de `Pipes`.
- [ ] **FB-17:** Implementar detecção de colisão com limites da tela (teto e chão).
- [ ] **FB-18:** Implementar transição para o estado `Game Over` ao detectar colisão (congelar movimento).
- [ ] **FB-19:** Refinar Hitboxes para evitar mortes "injustas" (encolher retângulos de colisão).

## **História 6: Pontuação e Interface (UI)**
*Como jogador, quero ver minha pontuação aumentar ao passar pelos canos para medir meu progresso.*

- [ ] **FB-20:** Implementar lógica de pontuação (incrementar ao passar pelo centro do eixo X dos canos).
- [ ] **FB-21:** Adicionar flag `passed` no objeto `Pipe` para evitar contagem dupla de pontos.
- [ ] **FB-22:** Renderizar a pontuação na tela usando fonte TTF ou sprites de números da skin.
- [ ] **FB-23:** Exibir o letreiro `message_gameover.png` na tela de derrota.
- [ ] **FB-24:** Integrar com o `SaveManager` para salvar `high_score` ao final da partida.

## **História 7: Integração de Assets e Som**
*Como jogador, quero que o jogo tenha os visuais e filhos da skin selecionada para uma experiência imersiva.*

- [ ] **FB-25:** Integrar com o `AssetManager` para carregar todos os gráficos via sistema de skins (INT01).
- [ ] **FB-26:** Implementar trigger de efeitos sonoros: `sfx_wing` (pulo), `sfx_point` (ponto), `sfx_hit` (colisão).
- [ ] **FB-27:** Implementar música de fundo `music_bg.ogg` com controle de volume pelo `SaveManager`.
- [ ] **FB-28:** Validar leitura do `skin_config.json` para ajustes finos de cores e volumes.
