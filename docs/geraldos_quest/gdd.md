## **Game Design Document (GDD) - Geraldo's Quest**

### **1. Visão Geral (Elevator Pitch)**
**Geraldo's Quest** é um jogo de sobrevivência em arena (*arena shooter*) com visão *top-down* inspirado nos clássicos *twin-stick shooters*. O jogador controla Geraldo, que deve sobreviver a hordas de inimigos em mapas de tela única, atirando em 4 direções, coletando moedas e usando *power-ups* temporários para limpar a tela e avançar para o próximo estágio.

### **2. Loop Principal de Gameplay**
1.  **Surgimento (Spawn):** Geraldo aparece no centro da tela. Inimigos começam a surgir das bordas do mapa de forma contínua.
2.  **Combate & Sobrevivência:** O jogador deve desviar e atirar nos inimigos. Qualquer contato com um inimigo resulta na perda de uma vida (1 Hit Kill).
3.  **Coleta:** Inimigos derrotados têm chance de dropar moedas, vidas extras ou *power-ups*.
4.  **Avanço:** Após um tempo determinado sobrevivendo (ou após derrotar um número X de inimigos), a horda cessa e uma saída se abre, levando ao próximo estágio.

### **3. Controles e Mecânicas Core**
* **Movimentação:** 8 direções (Teclas WASD ou Direcionais). O personagem colide com os limites da tela e obstáculos internos.
* **Tiro:** 4 direções ortogonais (Cima, Baixo, Esquerda, Direita). Tiro independente do movimento. Atirar reduz levemente a velocidade de movimento de Geraldo para balanceamento.
* **Sistema de Vidas:** O jogo começa com 3 vidas. O jogo termina (*Game Over*) se o contador chegar a zero.

### **4. Entidades do Jogo**

#### **A. Os Inimigos**
Para manter o jogo interessante, a horda é composta por diferentes perfis de IA:
* **Básico (Orc/Zumbi):** Movimenta-se em linha reta ou diagonal na direção do jogador. Velocidade média.
* **Rápido (Diabrete/Lobo):** Movimenta-se erraticamente. Muito rápido, mas com pausas frequentes.
* **Voador (Gárgula/Morcego):** Ignora os obstáculos do mapa (passa por cima de pedras/buracos). Vai direto ao jogador.
* **Atirador (Ogro com Arco):** Mantém distância e atira projéteis lentos na direção de Geraldo.

#### **B. O Cenário (Arenas)**
Os estágios são compostos por uma grade estática (*grid*).
* **Zonas de Spawn:** Portas ou bordas específicas por onde os inimigos entram (o jogador não pode atirar para fora da tela).
* **Obstáculos Físicos:** Caixotes, cercas ou pedras que bloqueiam tanto o movimento quanto os tiros.
* **Barreiras Visuais:** Buracos ou rios que bloqueiam o movimento, mas permitem que tiros (e inimigos voadores) passem por cima.

#### **C. Power-ups (Efeitos Temporários)**
Itens que caem no chão e duram poucos segundos após coletados, mudando drasticamente o rumo da partida:
* **Metralhadora:** Aumenta exponencialmente a taxa de disparo (*fire rate*).
* **Escopeta:** Atira 3 ou 5 projéteis em formato de cone.
* **Estrela Cadente:** Tiros saem em todas as 8 direções simultaneamente.
* **Bota de Velocidade:** Geraldo corre mais rápido e não sofre penalidade de velocidade ao atirar.
* **Bomba (Nuke):** Limpa imediatamente todos os inimigos da tela (não afeta chefes).

#### **5. Progressão e Lojinha**
A cada transição de mundo (ex: após 3 estágios normais), o jogador encontra um Mercador.
* O jogador usa as moedas coletadas para comprar melhorias permanentes.
* **Upgrades disponíveis:** Dano do tiro (para inimigos que precisem de 2 hits no futuro), Velocidade do tiro, ou Vidas extras.
