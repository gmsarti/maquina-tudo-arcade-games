## **Especificação de Dados e Arquitetura de Save**

### **1. Estrutura do Save Global (`save_data.json`)**
Este arquivo será a "memória" do seu fliperama. Ele deve ser armazenado na raiz do projeto ou em uma pasta `data/`. O motor do jogo deve ler este arquivo apenas uma vez ao ligar o Raspberry Pi e salvar as alterações no cartão SD apenas quando o usuário sair de um jogo ou alterar uma configuração (para não desgastar o cartão SD com escritas contínuas).

#### **Exemplo de Estrutura Padrão:**
```json
{
  "global_settings": {
    "master_volume": 1.0,
    "current_skin": "default_skin",
    "fullscreen": false,
    "crt_filter_enabled": false
  },
  "games": {
    "flappy_bird": {
      "high_score": 0,
      "games_played": 0
    },
    "frogger": {
      "high_score": 0,
      "highest_level": 1
    },
    "junimo_kart": {
      "high_score": 0,
      "coins_collected": 0
    },
    "prairie_king": {
      "high_score": 0,
      "furthest_stage": 1,
      "total_lives_lost": 0
    }
  }
}
```

#### **Dicionário de Dados (`save_data.json`):**
* **`global_settings` (Obrigatório):**
    * `master_volume`: *Float (0.0 a 1.0)*. Controla o volume geral do Pygame. Padrão: `1.0`.
    * `current_skin`: *String*. O nome exato da pasta dentro de `assets/` que deve ser carregada. Padrão: `"default_skin"`.
    * `fullscreen`: *Booleano*. Define se o `pygame.display` deve usar a flag `pygame.FULLSCREEN`. Padrão: `true` (ideal para o Raspberry Pi).
* **`games` (Obrigatório):** Objeto contendo as chaves exatas dos 4 jogos.
    * **Regra de Segurança (Fallback):** Se o motor tentar ler o `high_score` do Flappy Bird e o arquivo JSON estiver corrompido ou apagado, o sistema **deve** recriar o arquivo automaticamente com os valores zerados (padrão) em vez de exibir um erro fatal.

---

### **2. Manifesto do Sistema de Skins (`skin_config.json`)**
Este arquivo deve existir obrigatoriamente dentro de cada subpasta na sua pasta `assets/` (ex: `assets/retro_skin/skin_config.json`). Ele diz ao `AssetManager` como se comportar ao carregar aqueles gráficos.

#### **Exemplo de Estrutura Padrão:**
```json
{
  "metadata": {
    "skin_name": "Retro 8-Bit Arcade",
    "author": "Seu Nome",
    "version": "1.0",
    "description": "Uma skin com visual de Nintendinho."
  },
  "supported_games": [
    "flappy_bird",
    "frogger"
  ],
  "ui_colors": {
    "background": [15, 15, 30],
    "primary_text": [255, 255, 0],
    "highlight_text": [0, 255, 255]
  },
  "audio_override": {
    "bgm_volume_multiplier": 0.8,
    "sfx_volume_multiplier": 1.0
  }
}
```

#### **Dicionário de Dados (`skin_config.json`):**
* **`metadata` (Obrigatório):** Informações para exibir no "Menu de Seleção de Skins" (ex: mostrar o nome do autor e a descrição da skin na tela da TV).
* **`supported_games` (Obrigatório):** *Array de Strings*. Lista quais jogos esta skin suporta. 
    * **Regra de Segurança:** Se o jogador escolher o *Junimo Kart*, mas a skin atual só tiver `["flappy_bird"]` nesta lista, o `AssetManager` deve carregar os gráficos da `default_skin` silenciosamente para evitar que o jogo trave por falta de imagens.
* **`ui_colors` (Obrigatório):** *Array de Inteiros [R, G, B]*. O Pygame precisa de tuplas RGB para desenhar textos e menus. Ter isso no JSON permite que uma skin "Dark Mode" tenha menus pretos, enquanto uma skin "Neon" tenha menus roxos, sem alterar o código Python.
* **`audio_override` (Opcional):** Algumas skins podem ter músicas muito mais altas que outras. Esses multiplicadores ajudam a normalizar o áudio sem precisar editar os arquivos `.ogg` em um software de áudio.

---

### **3. Regras de Entrada e Saída (I/O) para o Raspberry Pi**
Para garantir que o seu jogo não destrua o cartão SD (já que cartões SD têm um limite de ciclos de leitura/escrita):
1.  **Carregamento Único:** O `save_data.json` é lido apenas uma vez no `main.py` e armazenado em um dicionário Python na memória RAM.
2.  **Salvamento Estratégico:** A função de salvar (escrever no disco) só deve ser acionada em momentos de transição de tela. Exemplo: Quando o jogador morre no Flappy Bird e clica em "Voltar para o Menu", ou quando ele muda o volume e sai da "Tela de Opções". **Nunca salve o arquivo a cada frame ou a cada ponto marcado.**
