# 🎨 Bíblia de Arte e Áudio — Maquina Tudo Arcade

**Projeto:** Suite Arcade para Raspberry Pi  
**Stack Gráfico:** `pygame-ce`  
**Resolução Interna:** `640x360` (upscaled para o monitor)  
**FPS Alvo:** 60  
**Formato de Imagem:** `.png` (com transparência: `use_alpha=True`)  
**Formato de Áudio:** `.ogg` (codec livre, ideal para RPi)

---

## Como o Sistema de Skins Funciona

O `AssetManager` (`core/asset_manager.py`) é um **singleton com cache** que centraliza toda leitura de assets do disco. Nenhum jogo acessa o sistema de arquivos diretamente.

- Os assets de cada skin ficam em `assets/skins/<nome_da_skin>/`
- A skin ativa é lida do `SaveManager` (`SaveManager.get("current_skin", "default")`)
- Cada skin deve ter um `skin_config.json` na raiz da sua pasta com os campos:

```json
{
    "name": "Nome da Skin",
    "author": "Autor",
    "version": "1.0.0"
}
```

- O `AssetManager.clear_cache()` é chamado automaticamente pelo `SceneManager` a cada troca de cena com transição (fade), garantindo que nenhum asset de um jogo anterior permaneça na RAM.

### Convenção de Caminhos

Todo asset é referenciado por um **caminho relativo** a partir de `assets/`:

```python
# Exemplo de chamada no código (bird.py):
AssetManager.get_image(f"skins/{skin}/flappy/bird_mid.png", use_alpha=True)
```

---

## 1. O Sistema Core (Menus e Interface)

Pasta: `assets/skins/<nome_da_skin>/ui/`

Esses assets são usados pelas cenas em `scenes/`: `MenuScene`, `GameSelector` e `GlobalOptions`.

### Telas e Fundos

| Arquivo | Resolução | Uso |
|---|---|---|
| `bg_main_menu.png` | 640×360 | Fundo da `MenuScene` ("MAQUINA TUDO") |
| `bg_game_selector.png` | 640×360 | Fundo da `GameSelector` ("SELECIONE O JOGO") |
| `bg_options.png` | 640×360 | Fundo da `GlobalOptions` (volume, skin) |

### Fontes

Atualmente o código usa `AssetManager.get_font(None, size)` (fonte do sistema) e `AssetManager.get_font("Arial", size)`. Para usar uma fonte customizada, coloque o arquivo `.ttf` em `assets/skins/<nome_da_skin>/ui/` e passe o caminho completo para `get_font`.

| Arquivo | Uso |
|---|---|
| `font_main.ttf` | Fonte global — títulos grandes (tamanho 64), itens de menu (32), footer (18–20) |

### Paleta de Cores do Core (hard-coded em `core/settings.py`)

| Constante | Valor RGB | Uso |
|---|---|---|
| `COLOR_BACKGROUND` | `(15, 15, 20)` | Fundo escuro padrão de todas as cenas |
| `COLOR_TEXT` | `(240, 240, 245)` | Itens de menu não selecionados |
| `COLOR_ACCENT` | `(100, 150, 255)` | Item selecionado, títulos e destaques |
| `COLOR_LOADING_BAR` | `(50, 200, 100)` | Barra de carregamento (`LoadingScene`) |

### Áudio de UI

| Arquivo | Uso |
|---|---|
| `sfx_menu_move.ogg` | Navegação entre itens (cima/baixo nas setas) |
| `sfx_menu_select.ogg` | Confirmação de seleção (ENTER) |
| `sfx_menu_back.ogg` | Voltar (ESC) |
| `bgm_menu.ogg` | Música de fundo do fliperama (loop) — volume controlado via `GlobalOptions` (padrão `0.5`) |

> **Nota técnica:** O volume é salvo via `SaveManager.set("volume", valor)` e aplicado com `pygame.mixer.music.set_volume(volume / 100.0)`. O valor padrão é `50` (50%).

---

## 2. Flappy Bird

Pasta: `assets/skins/<nome_da_skin>/flappy/`

Código principal: `games/flappy_bird/`

### Pássaro — `Bird` (bird.py)

O código carrega `bird_mid.png` como frame padrão. O pássaro tem `34×24` pixels como fallback (surface amarela `(255, 200, 0)`).

> A rotação visual baseada na velocidade está prevista no código mas marcada como `# TODO` (`# self.rotate()`). Ao implementar assets animados, os 3 frames devem ser carregados manualmente no `update()`.

| Arquivo | Resolução | Uso |
|---|---|---|
| `bird_up.png` | 34×24 | Frame de subida (flap ativo) |
| `bird_mid.png` | 34×24 | Frame padrão / neutro — **este é o carregado atualmente** |
| `bird_down.png` | 34×24 | Frame de queda |

### Canos — `Pipe` (pipe.py)

O código tenta carregar `pipe_top.png` e `pipe_bottom.png`. Se não encontrar, tenta `pipe.png` e o espelha verticalmente via `pygame.transform.flip`. O fallback é uma surface verde `(50, 200, 50)` de `50×400`.

| Arquivo | Resolução | Uso |
|---|---|---|
| `pipe_top.png` | 52×400+ | Cano superior (invertido, posicionado pelo `bottomleft`) |
| `pipe_bottom.png` | 52×400+ | Cano inferior (posicionado pelo `topleft`) |
| `pipe.png` | 52×400+ | Alternativo unificado — será espelhado pelo código se necessário |

> **Constantes de jogo** (`flappy_bird/settings.py`): `PIPE_SPEED = 3`, gap entre canos `= 120px`, spawn a cada `1500ms`.

### Cenário

| Arquivo | Resolução | Uso |
|---|---|---|
| `bg_sky.png` | 640×360 | Fundo de céu (estático) |
| `ground.png` | 800×60 | Chão com scroll contínuo (deve ser mais largo que 640px para simular movimento) |

### Áudio

| Arquivo | Uso |
|---|---|
| `sfx_flap.ogg` | Som do pulo (`FLAP_POWER = -7`) |
| `sfx_point.ogg` | Ponto marcado (cano ultrapassado) |
| `sfx_hit.ogg` | Colisão com cano ou limites da tela → `game_over = True` |

---

## 3. Frogger (Atravessador)

Pasta: `assets/skins/<nome_da_skin>/frogger/`

> **Status:** `available: False` no `GameSelector` — marcado como "Em breve".  
> Assets são especificados para orientar o desenvolvimento futuro.

*(Grade base: 32×32 pixels)*

### O Sapo

| Arquivo | Resolução | Uso |
|---|---|---|
| `frog_idle.png` | 32×32 | Sapo parado, virado para cima |
| `frog_jump.png` | 32×32 | Frame de pulo — o código rotacionará `±90°` ou `180°` conforme a direção |

### A Rodovia (Obstáculos Mortais)

| Arquivo | Resolução | Uso |
|---|---|---|
| `car_sedan.png` | 32×32 | Carro comum — ocupa 1 bloco |
| `car_sport.png` | 32×32 | Carro rápido — ocupa 1 bloco |
| `truck.png` | 64×32 ou 96×32 | Caminhão longo — ocupa 2 ou 3 blocos horizontais |

### O Rio (Plataformas Seguras)

| Arquivo | Resolução | Uso |
|---|---|---|
| `log_small.png` | 64×32 | Tronco pequeno |
| `log_medium.png` | 96×32 | Tronco médio |
| `log_large.png` | 128×32 | Tronco grande |
| `turtle_swim.png` | 32×32 | Tartaruga — superfície segura |
| `turtle_dive.png` | 32×32 | Tartaruga afundando — superfície insegura (timing) |

### Cenário

| Arquivo | Resolução | Uso |
|---|---|---|
| `board_layout.png` | 640×360 | Fundo único com calçadas, asfalto e água (a pista é estática) |

---

## 4. Mine-Kart (Junimo Kart)

Pasta: `assets/skins/<nome_da_skin>/mine_kart/`

> **Status:** `available: False` no `GameSelector` — marcado como "Em breve".

### O Carrinho

| Arquivo | Resolução | Uso |
|---|---|---|
| `kart_idle.png` | 48×48 | Carrinho em movimento normal |
| `kart_jump.png` | 48×48 | Frame de salto |
| `kart_fall.png` | 48×48 | Frame de queda (após pico do salto) |

### Cenário — Blocos

| Arquivo | Resolução | Uso |
|---|---|---|
| `rail_straight.png` | 64×64 | Trilho reto padrão |
| `rail_slope_up.png` | 64×64 | Rampa subindo |
| `rail_slope_down.png` | 64×64 | Rampa descendo |
| `obstacle_barricade.png` | 32×48 | Madeira bloqueando o caminho |
| `collectible_gem.png` | 16×16 | Gema coletável |

### Fundo — Efeito Parallax

O parallax será feito com 3 camadas em velocidades diferentes:

| Arquivo | Resolução | Velocidade |
|---|---|---|
| `bg_layer_1_sky.png` | 640×360 | Estática |
| `bg_layer_2_mountains.png` | 800×360 | Lenta |
| `bg_layer_3_cave.png` | 800×360 | Rápida (mais próxima) |

---

## 5. Geraldo's Quest

Pasta: `assets/skins/<nome_da_skin>/geraldos_quest/`

Código principal: `games/geraldos_quest/`

> *Grade base: 32×32 pixels — facilita colisões no sistema top-down.*

### Geraldo — `Player` (player.py)

Controles: **WASD** para mover (8 direções normalizadas), **Setas** para atirar. O player tem `32×32` como fallback (surface verde `(100, 200, 100)` com indicador branco de direção). O código calcula `math.atan2` para o ângulo de orientação — ao implementar sprites, substitua o `pass` por `pygame.transform.rotate()`.

Atributos de estado que afetam o visual (ver `player.py`):
- `self.rapid_fire` → cooldown de tiro reduzido para `BULLET_COOLDOWN // 2 = 100ms`
- `self.speed_boost` → velocidade aumentada para `PLAYER_SPEED * 1.5`
- `self.shielded` → escudo circular desenhado em `(150, 150, 255)` ao redor do player no `level.py`

| Arquivo | Resolução | Uso |
|---|---|---|
| `geraldo_idle.png` | 32×32 | Parado (sem input de movimento) |
| `geraldo_run_1.png` | 32×32 | Frame de corrida 1 |
| `geraldo_run_2.png` | 32×32 | Frame de corrida 2 |

### Projéteis — `Bullet` (bullet.py)

O tiro é um círculo amarelo `(255, 255, 0)` de `8×8`. Velocidade: `BULLET_SPEED = 8`. É destruído ao sair da tela (`self.kill()`).

| Arquivo | Resolução | Uso |
|---|---|---|
| `bullet_normal.png` | 8×8 | Tiro padrão (pequeno para permitir múltiplos simultâneos) |
| `bullet_rapid.png` | 8×8 | Visual alternativo com `rapid_fire` ativo (opcional) |

### Inimigos — `Enemy` (enemy.py)

O inimigo é um losango vermelho `(255, 100, 100)` de `32×32`. Spawna fora da tela pelos 4 lados e persegue o player. Velocidade aleatória entre `ENEMY_SPEED_MIN = 1.5` e `ENEMY_SPEED_MAX = 3.0`.

| Arquivo | Resolução | Uso |
|---|---|---|
| `enemy_orc.png` | 32×32 | Inimigo básico (speed range padrão) |
| `enemy_bat.png` | 24×24 | Inimigo rápido e voador (ajustar `ENEMY_SIZE` e hitbox) |
| `enemy_ogre.png` | 48×48 | Inimigo subchefe (future: mais vida, velocidade menor) |

### Power-ups — `PowerUp` (powerup.py)

São círculos com cores específicas de `POWERUP_COLORS` (`settings.py`). Duração: `POWERUP_DURATION = 5000ms`. Drop rate ao matar inimigo: 10%.

| Arquivo | Resolução | Cor placeholder | Efeito |
|---|---|---|---|
| `powerup_rapid_fire.png` | 20×20 | `(255, 150, 0)` laranja | Cooldown de tiro ÷ 2 |
| `powerup_speed.png` | 20×20 | `(0, 255, 255)` ciano | Velocidade × 1.5 |
| `powerup_shield.png` | 20×20 | `(200, 200, 255)` azul claro | Imunidade + destroça inimigos no contato |

### Arena e Props

| Arquivo | Resolução | Uso |
|---|---|---|
| `floor_tile.png` | 32×32 | Chão tileável que preenche a arena (640×360) |
| `prop_crate.png` | 32×32 | Caixa — bloqueia tiros e movimento |
| `prop_hole.png` | 32×32 | Buraco — bloqueia movimento, mas deixa tiros passarem |
| `item_heart.png` | 16×16 | Vida extra (mecânica futura de HP múltiplo) |

### Sistema de Waves (level.py)

| Constante | Valor | Descrição |
|---|---|---|
| `SPAWN_RATE_START` | 2000ms | Intervalo inicial entre spawns |
| `SPAWN_RATE_MIN` | 500ms | Intervalo mínimo (dificuldade máxima) |
| `SPAWN_DECREMENT` | 50ms | Redução por inimigo spawnado |
| `INITIAL_ENEMIES` | 5 | Inimigos na wave 1 |
| `WAVE_ENEMIES_INCREMENT` | 3 | Incremento por wave |

### Áudio

| Arquivo | Uso |
|---|---|
| `sfx_shoot.ogg` | Ao disparar |
| `sfx_enemy_hit.ogg` | Inimigo destruído (score +10) |
| `sfx_powerup.ogg` | Power-up coletado |
| `sfx_player_death.ogg` | Game Over (`game_over = True`) |
| `bgm_geraldo.ogg` | Música de fundo da arena (loop) |

---

## Ordem de Implementação Recomendada

1. **Assets de UI** (`ui/`) — desbloqueiam os menus imediatamente visíveis
2. **Flappy Bird** (`flappy/`) — único jogo em produção com maior necessidade de polish visual
3. **Geraldo's Quest** (`geraldos_quest/`) — segundo jogo disponível; os placeholders coloridos já funcionam
4. **Frogger e Mine-Kart** — podem ser preparados em paralelo, pois os jogos estão marcados como "Em breve"

---

## Checklist de Entrega de Assets

Para cada skin nova, verificar:

- [ ] `skin_config.json` presente na raiz da skin
- [ ] Todos os PNGs passam por `.convert()` ou `.convert_alpha()` (o `AssetManager` já faz isso automaticamente)
- [ ] Arquivos `.ogg` testados no Raspberry Pi (codec de áudio suportado)
- [ ] Nenhum asset ultrapassa 1MB individualmente (limite de RAM do RPi 3)
- [ ] Pasta de skin segue a estrutura: `assets/skins/<nome>/ui/`, `assets/skins/<nome>/flappy/`, etc.
