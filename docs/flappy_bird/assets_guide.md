Para que o seu Flappy Bird ganhe vida e se integre perfeitamente ao nosso **Sistema de Skins** (RF03), precisamos padronizar quais arquivos o `AssetManager` vai procurar na pasta de cada skin.

Pensando no hardware do Raspberry Pi 3, recomendo fortemente o uso de `.png` para imagens (suporta transparência leve) e `.ogg` para áudio (excelente compressão com baixo uso de CPU para decodificar).

Aqui está a lista completa e estruturada dos *assets* que você precisará ter dentro da pasta de cada skin (ex: `assets/default_skin/flappy/`):

### **1. Gráficos (Imagens / Sprites)**

* **`bird_up.png`, `bird_mid.png`, `bird_down.png`**
    * **Descrição:** Os frames de animação do personagem. Alternar entre eles cria a ilusão de bater as asas.
    * **Dica:** O tamanho clássico é algo em torno de 34x24 pixels.
* **`pipe_top.png` e `pipe_bottom.png`**
    * **Descrição:** Os obstáculos. O `pipe_top` é o cano virado para baixo (teto) e o `pipe_bottom` é o cano virado para cima (chão).
    * **Otimização:** Você pode ter apenas uma imagem (`pipe.png`) e usar o Pygame para invertê-la verticalmente (`pygame.transform.flip`), economizando espaço em disco e RAM.
* **`background.png`**
    * **Descrição:** O cenário de fundo (cidade, floresta, espaço).
    * **Dica:** Deve ter altura suficiente para cobrir a tela inteira (ex: 480px de altura). Pode ser uma imagem estática para economizar processamento.
* **`ground.png`**
    * **Descrição:** A textura do chão.
    * **Dica:** Esta imagem precisa ser mais larga que a tela para que possamos movê-la continuamente para a esquerda e criar o efeito de rolagem infinita (*parallax*).

### **2. Áudio (Efeitos Sonoros e Música)**

* **`sfx_wing.ogg`**
    * **Descrição:** O som curto e característico de "swoosh" tocado toda vez que o jogador aperta a Barra de Espaço.
* **`sfx_point.ogg`**
    * **Descrição:** O "plim" ou som de moeda que toca quando o pássaro passa pelo centro de um par de canos.
* **`sfx_hit.ogg`**
    * **Descrição:** O som de impacto seco tocado no exato frame em que o pássaro colide com um obstáculo.
* **`sfx_die.ogg` (Opcional)**
    * **Descrição:** Um som de queda tocado logo após o impacto, enquanto o pássaro cai em direção ao chão na tela de Game Over.
* **`music_bg.ogg` (Opcional)**
    * **Descrição:** Música de fundo. O Flappy Bird original não tem, mas como você está fazendo um sistema de skins, uma skin "Cyberpunk" poderia ter uma música synthwave rodando em loop!

### **3. Interface de Usuário (UI)**

* **`message_ready.png`**
    * **Descrição:** A imagem com as instruções iniciais (ex: "Aperte Espaço") exibida antes do primeiro pulo (Estado de Espera).
* **`message_gameover.png`**
    * **Descrição:** O letreiro principal exibido quando o jogador perde.
* **Fonte TTF (`font.ttf`) ou Sprites de Números (`0.png` a `9.png`)**
    * **Descrição:** Para exibir a pontuação. Usar uma fonte `.ttf` é mais fácil de programar, mas usar imagens para cada número (sprites) dá um visual muito mais autêntico de fliperama e permite texturas customizadas por skin.

### **4. O Manifesto da Skin (Metadados)**

* **`skin_config.json`**
    * **Descrição:** Um arquivo de texto simples na raiz da pasta da skin que diz ao seu jogo quem é o autor, o nome da skin e algumas configurações específicas.
    * **Exemplo de uso:** Definir a cor do fundo caso a skin não use uma imagem de `background.png`, ou o volume padrão dos efeitos sonoros daquela skin específica.
