## **Game Design Document (GDD) - Mine-Kart**

### **1. Visão Geral (Elevator Pitch)**
**Mine-Kart** é um jogo de plataforma e reflexos rápidos do gênero *auto-runner* (corrida automática). O jogador controla um carrinho de mina que se desloca incessantemente para a direita em alta velocidade. O único controle disponível é o salto, que deve ser milimetricamente calculado para saltar sobre buracos, desviar de barricadas e pousar em trilhos suspensos antes que o carrinho descarrile.

### **2. Loop Principal de Gameplay**
1.  **O Impulso:** O carrinho é solto no trilho e imediatamente começa a ganhar velocidade até atingir a velocidade de cruzeiro da fase. A tela rola automaticamente para a direita.
2.  **O Desafio:** O trilho não é contínuo. Ele se quebra em abismos, sobe em plataformas flutuantes e possui obstáculos mortais.
3.  **A Ação:** O jogador usa a mecânica de pulo longo/curto para navegar pelo percurso gerado.
4.  **A Coleta:** Moedas (ou minérios) estão espalhadas no ar para guiar o jogador (indicando a rota ideal de pulo) e para somar pontos extras.
5.  **Conclusão:** O jogador deve chegar à placa de "Fim da Linha" para vencer o estágio. Qualquer queda no abismo ou batida de frente em uma parede resulta em perda de vida e reinício do estágio atual.

### **3. Controles e Mecânicas Core**
* **Aceleração Automática:** O jogador não controla a velocidade nem pode frear. O carrinho se move sozinho no eixo X da tela (ou o cenário rola para trás, criando a ilusão de movimento).
* **Pulo Analógico (Variável):** Esta é a mecânica mais importante do jogo.
    * **Toque Rápido:** Um salto baixo e curto.
    * **Segurar o Botão:** O carrinho desafia a gravidade por alguns milissegundos a mais, resultando em um salto muito mais alto e longo.
* **Física de Pouso:** O carrinho só pode pular se as suas rodas estiverem em contato com um trilho sólido. Não há pulo duplo no ar.
* **Sistema de Vidas:** O jogador começa com 3 vidas. Perder todas resulta em *Game Over*.

### **4. Entidades do Jogo**

#### **A. O Cenário (Trilhos e Abismos)**
A fase é montada através de *Chunks* (Pedaços de pista pré-desenhados) que se conectam.
* **Trilho Reto:** A plataforma básica segura.
* **Trilho Rampa:** Inclinações de 45 graus que lançam o carrinho para cima ou o fazem descer rapidamente.
* **Trilhos Desmoronando:** Trilhos com cor diferente que caem 1 segundo após o carrinho passar por cima.
* **Abismos:** O espaço vazio abaixo da tela. Cair nele é fatal.

#### **B. Obstáculos Mortais**
* **Barricadas de Madeira:** Bloqueios no meio do trilho. Se o carrinho bater de frente (eixo X), ele quebra. O jogador deve pular por cima.
* **Geleias / Slimes:** Inimigos estáticos no trilho. Se o carrinho passar por cima, sofre um leve solavanco que prejudica o cálculo do próximo pulo.

#### **C. Coletáveis e Pontuação**
* **Moedas de Ouro:** Dão pontos simples.
* **Três Gemas Preciosas:** Cada fase tem 3 gemas coloridas escondidas em rotas muito difíceis (rotas alternativas superiores). Coletar as três garante uma Vida Extra ao final do nível.

### **5. Progressão e Geração de Fases**
O jogo pode funcionar no modo **Progresso (Fases)** ou **Infinito (Arcade)**. Focando no modo Fases:
* **Mundo 1 (A Mina Básica):** Velocidade normal, saltos fáceis, abismos curtos.
* **Mundo 2 (Caverna de Gelo):** Carrinho escorrega (demora mais para estabilizar ao pousar), rampas mais íngremes.
* **Mundo 3 (Fábrica/Vulcão):** Velocidade altíssima, trilhos móveis (elevadores) e necessidade de reações quase instantâneas.
