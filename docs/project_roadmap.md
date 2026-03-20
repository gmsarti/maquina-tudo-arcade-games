# Estratégia de Desenvolvimento e Roadmap

Este documento define a ordem de implementação recomendada para a Suíte Arcade, priorizando a estabilidade do motor (*Core*) e a validação rápida de hipóteses através de um jogo inicial simples (*PoC*).

---

## **Visão Geral das Fases**

```mermaid
graph TD
    A[Fase 1: Fundação do Core]:::completed --> B[Fase 2: Primeiro Jogo - Flappy Bird]:::completed
    B --> C[Fase 3: Refinamento de UI e UX]:::completed
    C --> D[Fase 4: Jogo Avançado - Geraldo's Quest]:::completed
    D --> E[Fase 5: Jogo Clássico - Frogger]:::completed
    E --> F[Fase 6: Corrida - Mine Kart]:::completed
    F --> G[Fase 7: Integração de Hardware e Produção]
    classDef completed fill:#4CAF50,color:#fff;
```

---

## **Fase 1: Fundação do Core (Semana 1)**
*Objetivo: Criar o esqueleto do sistema que suportará todos os jogos.*

1.  **Boot & Setup:** Configurar o repositório, ambiente `uv` e o `main.py` com o loop de 60 FPS.
2.  **Scene Manager:** Implementar a máquina de estados. Sem ele, não conseguimos trocar de tela.
3.  **Asset Manager (MVP):** Implementar o carregamento básico de imagens com `.convert()`.
4.  **Save Manager (MVP):** Implementar leitura/escrita de JSON para persistir uma configuração simples (ex: Volume).

> [!IMPORTANT]
> A Fase 1 termina com um "Hello World" visual onde o `SceneManager` consegue alternar entre uma tela de "Loading" e uma tela "Menu" vazia.

---

## **Fase 2: Validação de Motor - Flappy Bird (Semana 2)**
*Objetivo: Testar os sistemas do Core com um jogo de mecânica simples.*

1.  **Cena de Gameplay:** Integrar a `FlappyScene` ao motor.
2.  **Física e Input:** Implementar a gravidade e o pulo (usando a abstração de input do Core).
3.  **Skins:** Primeiro teste real do `AssetManager`. Carregar os assets do Flappy Bird via skin.
4.  **Loop de High Score:** Integrar com o `SaveManager` para salvar o recorde ao morrer.

---

## **Fase 3: Menu e Experiência do Usuário (Semana 3)**
*Objetivo: Transformar o projeto de um jogo isolado em uma suíte arcade.*

1.  **MenuScene Final:** Implementar a navegação visual para seleção de jogos.
2.  **Global Options:** Criar as telas de volume, resolução e troca de skin global.
3.  **Transições:** Adicionar Fades entre as cenas para um acabamento premium.
4.  **Asset Management Avançado:** Implementar o `clear_cache()` para garantir que a memória seja limpa ao trocar de skin/jogo.

---

## **Fase 4: Complexidade - Geraldo's Quest (Semana 4-5)**
*Objetivo: Implementar o jogo mais complexo da suíte.*

1.  **8-Direction Movement:** Movimentação fluida e colisões de borda.
2.  **Twin-Stick Simulator:** Lógica de tiro independente usando botões ou sticks.
3.  **Wave System:** IA de perseguição e gerenciamento de hordas.
4.  **Power-ups:** Sistema de buffs temporários.

---

## **Fase 5: Jogo Clássico - Frogger (Semana 6)**
*Objetivo: Implementar o clássico jogo de travessia, validando mecânicas de grade e colisão discreta.*

1.  **Grid Movement:** Movimentação baseada em células (tile-by-tile) com animação de transição suave.
2.  **Lane System:** Implementar pistas de tráfego e toras de rio com velocidades e densidades variáveis.
3.  **Collision Detection:** Detecção de colisão discreta com veículos, água e destinos.
4.  **Lives & Progression:** Sistema de vidas, timer por tentativa e avanço de níveis com dificuldade crescente.

---

## **Fase 6: Corrida - Mine Kart (Semana 7)**
*Objetivo: Implementar um jogo de corrida top-down por trilhos de mina com obstáculos.*

1.  **Track Scrolling:** Rolagem vertical do cenário simulando movimento do kart pela pista.
2.  **Obstacle System:** Geração procedural de obstáculos (pedras, buracos, outros karts) nas trilhas.
3.  **Boost & Items:** Sistema de itens (boost de velocidade, escudo) coletáveis na pista.
4.  **Score & Laps:** Placar de distância percorrida ou voltas, integrado ao `SaveManager` para recorde.

---

## **Fase 7: Hardware e Otimização Final (Semana 8)**
*Objetivo: Preparar para o "mundo real" no Raspberry Pi 3.*

1.  **GPIO Integration:** Mapear os controles físicos do arcade real.
2.  **Performance Tuning:** Validação dos 60 FPS constantes e ajuste de `pygame.transform.scale` (Upscale).
3.  **Linux Service:** Configurar o script de auto-run no Raspberry Pi.
4.  **Documentação Final:** Finalizar guias de montagem e hardware.

---

## **Matriz de Prioridade (MoSCoW)**

| Prioridade | Itens |
| :--- | :--- |
| **Must Have** | Core (FSM/Asset/Save), Menu de Seleção, Flappy Bird, Mapeamento GPIO. |
| **Should Have** | Geraldo's Quest, Sistema de Skins, Opções de Volume/Resolução. |
| **Could Have** | Transições de Fade, Power-ups em Geraldo's Quest, Animações no Menu. |
| **Won't Have** | Jogo Multiplayer Online, Download de skins via nuvem. |

---

> [!NOTE]
> **Versão 0.1.0 Concluída!**
> Todas as mecânicas core, 4 jogos e sistemas de navegação/persistência estão validados e testados.
