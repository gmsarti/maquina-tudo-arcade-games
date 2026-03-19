# **Documento de Arquitetura Técnica (TAD)**
**Projeto:** Suite Arcade para Raspberry Pi
**Stack:** Python 3, `pygame-ce`

## **1. Visão Geral da Arquitetura**
O sistema adota o padrão **Arquitetura Baseada em Componentes Centralizados (Core-Driven Architecture)** acoplada a uma **Máquina de Estados Finita (FSM)** para o controle de telas. Os jogos individuais funcionam como módulos "burros" em relação ao sistema operacional: eles não leem arquivos, não controlam FPS e não fecham o programa. Toda a interação com o hardware e sistema de arquivos passa estritamente pelas classes do diretório `core/`.

## **2. Diagrama de Blocos do Sistema**

```text
+-------------------------------------------------------------+
|                         main.py                             |
|  (Inicialização do Pygame, Controle de FPS e Loop Principal)|
+------------------------------+------------------------------+
                               |
+------------------------------v------------------------------+
|                      SCENE MANAGER                          |
|  (Máquina de Estados: Roteia Inputs, Updates e Draws)       |
+------+-----------------------+-----------------------+------+
       |                       |                       |
+------v------+         +------v------+         +------v------+
|    Menus    |         |   Opções    |         |   JOGOS     |
| (Seleção)   |         | (Globais/UI)|         | (Módulos)   |
+------+------+         +------+------+         +------+------+
       |                       |                       |
       |  +--------------------v--------------------+  |
       +-->                CORE / SERVIÇOS          <--+
          |                                         |
          |  [ Asset Manager ]   [ Save Manager ]   |
          |  (Carrega Skins)     (Lê/Grava JSON)    |
          +-----------------------------------------+
```

## **3. O Ciclo de Vida da Aplicação (Application Lifecycle)**

O ciclo de vida garante que o Raspberry Pi não sofra com picos de processamento na inicialização.

1.  **Fase de Boot (Cold Start):**
    * `pygame.init()` é chamado.
    * `SaveManager` lê o `save_data.json` e carrega as configurações na RAM (ex: descobre que a skin atual é a "retro_skin").
    * `AssetManager` varre a pasta `assets/retro_skin/`, valida o `skin_config.json` e pré-carrega fontes de texto globais e sons de UI.
2.  **Fase de Execução (Game Loop):**
    * Captura de eventos (I/O).
    * Despacho dos eventos para a `Scene` ativa.
    * Atualização da lógica (`update`) da `Scene` ativa.
    * Renderização (`draw`) em um *buffer* invisível.
    * `pygame.display.flip()` envia o quadro para o monitor da TV.
    * `clock.tick(60)` pausa a CPU nos milissegundos restantes para cravar 60 FPS e evitar superaquecimento do Pi.
3.  **Fase de Encerramento (Graceful Shutdown):**
    * O jogador pressiona ESC ou "Sair".
    * `SaveManager` escreve quaisquer mudanças pendentes no cartão SD.
    * `pygame.quit()` limpa a memória de vídeo de forma segura.

## **4. Padrões de Gerenciamento de Memória (O Crítico para o RPi)**

Para operar dentro do limite de 1GB de RAM do Raspberry Pi, o sistema impõe as seguintes regras arquitetônicas:

* **Instanciação Tardia (Lazy Instantiation):** O `SceneManager` guarda apenas as *classes* (referências) na memória, não os objetos instanciados. O *Flappy Bird* só passa a ocupar memória no momento exato em que o jogador clica nele no menu.
* **Destruição Ativa (Garbage Collection Forçada):** Ao sair de um jogo e voltar para o Menu, o `SceneManager` sobrescreve a variável da cena atual (`self.current_scene = MenuScene()`). A cena antiga do jogo fica sem referências e é varrida da RAM pelo Python (Garbage Collector).
* **Limpeza de Sprites:** Inimigos, canos e projéteis que saem dos limites da tela devem obrigatoriamente chamar o método `self.kill()` do Pygame para removerem a si mesmos de todos os grupos de renderização e liberarem memória imediatamente.
* **Renderização Otimizada:** Nenhuma imagem do `AssetManager` é retornada aos jogos sem antes passar por `image.convert()` (para imagens sólidas) ou `image.convert_alpha()` (para imagens com transparência). Isso delega o mapeamento de pixels para o formato nativo do display, reduzindo o custo de CPU em até 80% durante o método `draw`.

## **5. Fluxo de Áudio e Assets**

* **Skins:** O `AssetManager` atua como um *Cache/Singleton*. Quando a cena do *Flappy Bird* inicia, ela chama `AssetManager.load_game_assets('flappy_bird')`. O motor vai ao disco, carrega os *pngs* e *oggs* daquela skin e os guarda em um dicionário.
* **Troca de Skin:** Se o jogador trocar a skin no menu de Opções, o `AssetManager` executa um método `clear_cache()`, limpando todas as imagens anteriores da memória antes de carregar o novo pacote visual, prevenindo vazamentos de memória (Memory Leaks).

## **6. Despacho de Eventos (Event Dispatching)**

O motor não permite que os jogos acessem `pygame.event.get()` diretamente, pois isso esvaziaria a fila de eventos e quebraria botões globais.
* O `main.py` coleta a fila de eventos inteira.
* Filtra eventos de hardware (como `pygame.QUIT` ou um botão físico de "Desligar Máquina" no GPIO do Pi).
* Passa a lista de eventos limpa para o `SceneManager`, que a injeta na cena atual através do método genérico `process_input(events)`.
