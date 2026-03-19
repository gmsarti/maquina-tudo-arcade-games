# Backlog: Geraldo's Quest

Este documento contém as User Stories e Tasks para o desenvolvimento do jogo **Geraldo's Quest**, um *twin-stick shooter* integrado à Suite Arcade para Raspberry Pi.

---

## **1. Mecânicas Principais (Core Mechanics)**

### **US01 - Movimentação do Jogador (8 Direções)**
*Como jogador, quero me mover em 8 direções para desviar dos inimigos e navegar pelo cenário.*
- [ ] **Task 1.1:** Mapear inputs para os eixos X e Y (Teclado/Arcade Stick via Camada de Abstração do Core).
- [ ] **Task 1.2:** Implementar normalização de vetores para evitar velocidade dobrada na diagonal.
- [ ] **Task 1.3:** Implementar detecção de colisão com as bordas da tela.
- [ ] **Task 1.4:** Integrar animações de movimento (Idle/Walk) baseadas na skin atual.

### **US02 - Sistema de Tiro Twin-Stick**
*Como jogador, quero atirar em qualquer direção independentemente da minha movimentação.*
- [ ] **Task 2.1:** Implementar lógica de disparo baseada no estado dos botões de ação (Mapeamento Twin-Stick simulado).
- [ ] **Task 2.2:** Criar classe `Projectile` com sistema de limpeza automática ao sair da tela (`self.kill()`).
- [ ] **Task 2.3:** Implementar cadência de tiro (cooldown) e velocidade do projétil.
- [ ] **Task 2.4:** Adicionar efeitos sonoros de disparo via `AssetManager`.
- [ ] **Task 2.5:** Implementar suporte a música de fundo `music_bg.ogg` com controle de volume.

### **US03 - Hordas de Inimigos**
*Como jogador, quero enfrentar hordas progressivas de inimigos para testar minhas habilidades.*
- [ ] **Task 3.1:** Implementar sistema de *spawning* em ondas (waves) nas bordas da tela.
- [ ] **Task 3.2:** Desenvolver IA básica de perseguição (seguir coordenadas do jogador).
- [ ] **Task 3.3:** Implementar sistema de vida para inimigos e animação/SFX de morte.
- [ ] **Task 3.4:** Otimização: Garantir que inimigos mortos sejam removidos da memória imediatamente.

---

## **2. Progressão e Gameplay**

### **US04 - Ciclo de Jogo e Estados (FSM)**
*Como jogador, quero ter uma experiência clara de início, derrota e retorno ao menu.*
- [ ] **Task 4.1:** Criar classe `GeraldoScene` herdando da base de cenas do motor.
- [ ] **Task 4.2:** Implementar tela de Game Over com exibição da pontuação final.
- [ ] **Task 4.3:** Integrar transição de cena de volta para o `Menu Principal`.
- [ ] **Task 4.4:** Garantir limpeza total da RAM ao sair do jogo (Lazy Instantiation).

### **US05 - Sistema de Power-ups**
*Como jogador, quero coletar itens para melhorar minhas chances de sobrevivência.*
- [ ] **Task 5.1:** Criar sistema de drop aleatório ao derrotar inimigos.
- [ ] **Task 5.2:** Implementar Power-ups: `Rapid Fire`, `Shield` e `Speed Boost`.
- [ ] **Task 5.3:** Adicionar temporizadores para power-ups com efeitos expiraveis.

---

## **3. Integração de Sistema e Dados**

### **US06 - Integração com Asset Manager (Skins)**
*Como desenvolvedor, quero que o jogo suporte o sistema de skins global.*
- [ ] **Task 6.1:** Configurar carregamento de assets via `AssetManager.load_game_assets('geraldos_quest')`.
- [ ] **Task 6.2:** Aplicar `.convert()` e `.convert_alpha()` em todos os sprites carregados (Performance RPi).
- [ ] **Task 6.3:** Implementar lógica de fallback para a `default_skin` caso os assets da skin atual faltem.

### **US07 - Sistema de Salvamento e Recordes**
*Como jogador, quero que meus recordes e progresso sejam salvos permanentemente.*
- [ ] **Task 7.1:** Integrar com o `SaveManager` para registrar `high_score`, `furthest_wave` e `total_enemies_killed`.
- [ ] **Task 7.2:** Implementar salvamento persistente no `save_data.json` apenas em transições de cena (Evitar desgaste do SD).
- [ ] **Task 7.3:** Carregar recordes atuais na inicialização da cena.

---

## **4. Performance e Polimento (Raspberry Pi 3)**

### **US08 - Otimização para Hardware Alvo**
*Como jogador, quero que o jogo rode a 60 FPS estáveis no Raspberry Pi 3.*
- [ ] **Task 8.1:** Validar performance de renderização (evitar criação de objetos no loop principal).
- [ ] **Task 8.2:** Implementar colisões simplificadas (Rect Collisions) para manter o baixo uso de CPU.
- [ ] **Task 8.3:** Verificar escalonamento de resolução conforme `RNF03` do SRD.
