# Backlog do Core - Suíte Arcade Raspberry Pi

Este documento contém as Histórias de Usuário (User Stories) e as respectivas tarefas técnicas para a implementação do motor principal (Core) do sistema arcade.

---

## **Estrutura de Histórias de Usuário**

### **1. Inicialização e Ciclo de Vida do Sistema (Boot & Loop)**
**Como** o sistema arcade, 
**Eu quero** inicializar o hardware e gerenciar o loop principal de execução, 
**Para que** os jogos rodem de forma estável a 60 FPS sem superaquecer o Raspberry Pi.

- [ ] **Tarefa 1.1:** Inicializar repositório Git e configurar ambiente `uv` (`pyproject.toml`).
- [ ] **Tarefa 1.2:** Configurar `main.py` com `pygame.init()`.
- [ ] **Tarefa 1.3:** Implementar o loop principal (`while running`) com controle de tempo via `clock.tick(60)`.
- [ ] **Tarefa 1.4:** Criar a estrutura base de pastas (`core/`, `assets/`, `data/`, `games/`).
- [ ] **Tarefa 1.5:** Implementar o desligamento seguro (*Graceful Shutdown*), garantindo que o `pygame.quit()` seja chamado ao sair.
- [ ] **Tarefa 1.6:** Implementar o sistema de Log centralizado para depuração no Raspberry Pi.

---

### **2. Gerenciamento de Cenas (Scene Manager)**
**Como** desenvolvedor, 
**Eu quero** uma máquina de estados centralizada para gerenciar a transição entre telas, 
**Para que** a memória RAM seja liberada ao trocar de um jogo para o menu principal.

- [ ] **Tarefa 2.1:** Implementar a classe base `Scene` com métodos `process_input`, `update` e `draw`.
- [ ] **Tarefa 2.2:** Criar o `SceneManager` que armazena a cena atual e delega as chamadas do loop principal.
- [ ] **Tarefa 2.3:** Implementar a lógica de *Lazy Instantiation* (instanciar cenas apenas quando necessário).
- [ ] **Tarefa 2.4:** Garantir a destruição ativa de referências para acionar o *Garbage Collector* ao trocar de cena.

---

### **3. Persistência de Dados (Save Manager)**
**Como** jogador, 
**Eu quero** que minhas pontuações (High Scores) e configurações de volume sejam salvas, 
**Para que** eu não perca meu progresso ao desligar a máquina.

- [ ] **Tarefa 3.1:** Criar o `SaveManager` para ler o `save_data.json` no boot.
- [ ] **Tarefa 3.2:** Implementar o dicionário de memória para acesso rápido às configurações globais (`global_settings`).
- [ ] **Tarefa 3.3:** Criar o mecanismo de *Salvamento Estratégico* (gravar no cartão SD apenas em transições de tela).
- [ ] **Tarefa 3.4:** Implementar o *Fallback* de segurança: recriar o JSON padrão caso o arquivo esteja corrompido ou ausente.

---

### **4. Sistema de Skins e Assets (Asset Manager)**
**Como** usuário, 
**Eu quero** poder trocar o visual dos meus jogos através de skins, 
**Para que** eu possa ter diferentes experiências estéticas (ex: Retro, Neon).

- [ ] **Tarefa 4.1:** Criar o `AssetManager` centralizado.
- [ ] **Tarefa 4.2:** Implementar a leitura e validação do manifesto `skin_config.json`.
- [ ] **Tarefa 4.3:** Implementar o carregamento otimizado com `.convert()` e `.convert_alpha()`.
- [ ] **Tarefa 4.4:** Criar o sistema de *fallback* para carregar assets da `default_skin` caso o jogo não seja suportado pela skin atual.
- [ ] **Tarefa 4.5:** Implementar o método `clear_cache()` para limpeza total da RAM ao trocar de skin.

---

### **5. Interface de Usuário e Menu de Seleção**
**Como** jogador, 
**Eu quero** uma interface intuitiva para escolher entre os 4 jogos disponíveis, 
**Para que** eu possa selecionar rapidamente o que quero jogar usando o controle arcade.

- [ ] **Tarefa 5.1:** Desenvolver a `MenuScene` (Tela de Seleção de Jogos).
- [ ] **Tarefa 5.2:** Implementar a Tela de Opções Globais (Volume, Resolução, Fullscreen).
- [ ] **Tarefa 5.3:** Criar a Tela de Opções de Pré-Jogo (Seleção de Skin e Dificuldade).
- [ ] **Tarefa 5.4:** Implementar a navegação de menu baseada em eventos (teclado/joystick) injetados pelo `main.py`.
- [ ] **Tarefa 5.5:** Implementar transições visuais suaves (Fade In/Out) entre cenas.

---

### **8. Integração de Hardware (I/O)**
**Como** montador, 
**Eu quero** mapear os botões físicos do arcade para comandos do sistema, 
**Para que** a máquina funcione sem depender de um teclado externo.

- [ ] **Tarefa 8.1:** Implementar camada de abstração de Input para suportar tanto Teclado quanto GPIO (RPi.GPIO).
- [ ] **Tarefa 8.2:** Mapear botões físicos (Start, Select, JoyStick) para eventos de sistema do Pygame.
- [ ] **Tarefa 8.3:** Criar script de auto-run para iniciar o Suite Arcade no boot do Raspberry Pi (Linux Service).

---

### **6. Otimização para Raspberry Pi 3**
**Como** sistema, 
**Eu quero** rodar em uma resolução interna menor e fazer o upscale para a TV, 
**Para que** o desempenho se mantenha em 60 FPS constantes.

- [ ] **Tarefa 6.1:** Configurar a resolução interna (ex: 480p) e implementar o upscale para o display final via `pygame.transform.scale`.
- [ ] **Tarefa 6.2:** Criar utilitário para garantir que todos os Sprites usem `.kill()` ao sair da tela.
- [ ] **Tarefa 6.3:** Validar o uso de memória RAM (limite de 1GB) durante a execução de cada jogo.

---

### **7. Documentação de Hardware**
**Como** montador, 
**Eu quero** instruções claras de como configurar o hardware do Raspberry Pi, 
**Para que** eu possa montar a máquina arcade corretamente.

- [ ] **Tarefa 7.1:** Preencher `docs/hardware_setup_guide.md` com pinagem GPIO e configurações de display do RPi.
