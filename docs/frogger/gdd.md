## **Game Design Document (GDD) - Frogger (Atravessador)**

### **1. Visão Geral (Elevator Pitch)**
O jogo é um *arcade* clássico de precisão e *timing*. O jogador controla um anfíbio que começa na parte inferior da tela e precisa chegar em segurança até as "casinhas" (nichos) no topo da tela. Para isso, ele deve atravessar uma rodovia movimentada e um rio perigoso, lutando contra o tempo.

### **2. Loop Principal de Gameplay**
1.  **Surgimento:** O jogador nasce na calçada inferior, em uma zona segura. Um cronômetro começa a contagem regressiva.
2.  **A Rodovia:** O jogador avança pulando por "faixas" horizontais de asfalto, desviando de veículos que cruzam a tela em velocidades e direções variadas. Qualquer contato com um veículo é morte instantânea.
3.  **A Área de Descanso:** O jogador chega ao canteiro central, uma zona segura que divide o mapa, podendo planejar a segunda metade.
4.  **O Rio:** O jogador deve pular sobre troncos e cascos de tartaruga que flutuam em direções opostas. Cair na água (ou sair da tela montado em um tronco) é morte instantânea.
5.  **Objetivo:** O jogador deve alinhar seus pulos finais para entrar em um dos 5 nichos vazios no topo da tela. 
6.  **Reinício/Avanço:** Ao preencher um nicho, o jogador volta à base para levar o próximo sapo. Ao preencher os 5 nichos, a fase é concluída, a dificuldade aumenta e o mapa reinicia.

### **3. Controles e Mecânicas Core**
* **Movimentação em Grade (Grid):** O jogo é mentalmente dividido em quadrados (ex: 40x40 pixels). Um toque direcional (Cima, Baixo, Esquerda, Direita) não aplica "velocidade" ao jogador, mas sim um "teletransporte animado" exato para o próximo bloco da grade.
* **Carona (Riding):** Quando o jogador pula em cima de um tronco ou tartaruga no rio, ele herda a velocidade e direção daquele objeto automaticamente, sem precisar apertar nenhum botão.
* **Sistema de Vidas e Tempo:** O jogador tem 3 vidas iniciais. Ficar parado por muito tempo zera a barra de tempo na parte inferior da tela, resultando na perda de uma vida.

### **4. Entidades do Jogo**

#### **A. Obstáculos Terrestres (A Rodovia)**
* **Carros Básicos:** Ocupam 1 bloco da grade. Velocidade média.
* **Caminhões/Ônibus:** Ocupam 2 ou 3 blocos. Velocidade lenta, mas criam "muralhas" difíceis de desviar.
* **Carros Esportivos:** Ocupam 1 bloco. Velocidade muito alta.
*(Nota: Todos os veículos que saem da tela por um lado reaparecem imediatamente pelo lado oposto, em loop contínuo).*

#### **B. Plataformas Flutuantes (O Rio)**
* **Troncos:** Plataformas seguras de tamanhos variados (curto, médio, longo). Movem-se a velocidades constantes.
* **Tartarugas:** Movem-se em grupos de 2 ou 3. 
* **Tartarugas Mergulhadoras (Variação):** Periodicamente afundam na água por alguns segundos. Se o jogador estiver em cima quando afundarem, ele morre.

#### **C. Perigos Especiais e Bônus**
* **Moscas (Bônus):** Podem aparecer aleatoriamente em um dos nichos vazios no topo. Chegar lá enquanto a mosca estiver presente concede pontos extras.
* **Crocodilo (Perigo):** Pode aparecer no rio (substituindo um tronco) ou escondido em um dos nichos do topo. Pular na boca dele é letal.

### **5. Progressão e Dificuldade**
A cada fase concluída (todos os 5 nichos preenchidos), o jogo avança de nível. A dificuldade escala alterando as seguintes variáveis:
* **Velocidade Geral:** Veículos e plataformas se movem mais rápido.
* **Densidade:** Mais carros na tela simultaneamente, menos espaço entre eles.
* **Frequência de Mergulho:** As tartarugas afundam mais rápido e ficam submersas por mais tempo.
* **Tempo:** O cronômetro corre mais rápido, forçando o jogador a tomar decisões arriscadas.
