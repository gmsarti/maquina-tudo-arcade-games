# Máquina Tudo Arcade Games (v0.1.1) 🕹️

Suite de jogos arcade desenvolvida em Python com `pygame-ce`, otimizada para rodar em hardware de baixo custo como o Raspberry Pi 3. Esta versão marca a conclusão da **Fase 6** do projeto, entregando uma experiência multijogos completa e funcional.

## 🎮 Jogos Incluídos

Atualmente, a suíte conta com 4 jogos clássicos reimaginados:

1.  **Flappy Bird**: Desvie dos canos com precisão e alcance a maior pontuação.
2.  **Frogger**: Atravesse a rua e o rio com segurança para chegar ao seu objetivo.
3.  **Geraldo's Quest**: Um shooter twin-stick frenético com inimigos e power-ups.
4.  **Mine Kart**: Um runner infinito de alta velocidade em trilhos de mina.

## ✨ Funcionalidades Principais

-   **Seletor de Jogos**: Menu intuitivo para alternar entre os jogos disponíveis.
-   **Navegação Fluida**: Uso da tecla `Esc` para retornar aos menus sem fechar a aplicação.
-   **Sistema de Recordes (High Scores)**: Recordes persistentes para cada jogo.
-   **Opções Globais**: Controle de volume e configurações de sistema.
-   **Otimização para RPi**: Performance fluida a 60 FPS com gerenciamento eficiente de memória.

## 🏁 Alô maquinatudos!

Se você não é desenvolvedor e quer apenas rodar os jogos no seu computador (Windows ou Mac), siga este passo a passo simplificado:

1.  **Instale o GitHub Desktop**:
    -   Baixe e instale o [GitHub Desktop](https://desktop.github.com/). Isso facilita baixar o projeto sem usar comandos complicados.
2.  **Clone o Projeto**:
    -   No GitHub Desktop, vá em `File` > `Clone Repository`.
    -   Cole o link: `https://github.com/gmsarti/maquina-tudo-arcade-games.git` e clique em `Clone`.
3.  **Instale o "uv"**:
    -   O `uv` é a ferramenta que prepara tudo para o jogo rodar.
    -   **No Mac**: Abra o "Terminal" e cole: `curl -LsSf https://astral.sh/uv/install.sh | sh`
    -   **No Windows**: Abra o "PowerShell" e cole: `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`
4.  **Rode o Jogo**:
    -   No seu Terminal (Mac) ou PowerShell (Windows), entre na pasta do projeto:
        `cd Documents/GitHub/maquina-tudo-arcade-games` (ou o local onde você clonou).
    -   Digite o comando mágico:
        ```bash
        uv run main.py
        ```
    -   O `uv` vai baixar as bibliotecas necessárias automaticamente na primeira vez. Divirta-se!

---

## 🚀 Como Iniciar

Este projeto utiliza o `uv` para gerenciamento de dependências e ambiente virtual.

### Pré-requisitos
- [uv](https://github.com/astral-sh/uv) instalado no sistema.

### Executando o Projeto
```bash
uv run main.py
```

## 🧪 Testes e Qualidade

O projeto conta com mais de 50 testes automatizados cobrindo:
- Lógica dos motores de cada jogo.
- Persistência de dados e `SaveManager`.
- Gerenciamento de cenas e transições.

Para rodar os testes e ver a cobertura:
```bash
uv run pytest --cov=.
```

## 🏗️ Arquitetura (v0.1.0)

-   **Scene Manager**: Gerencia transições suaves (fade) entre menus e jogos.
-   **Asset Manager**: Sistema de cache para imagens, sons e fontes.
-   **Save Manager**: Centraliza a persistência de recordes e configurações em JSON.
-   **Otimização de UI**: Interface limpa e responsiva, ajustada para resolução 640x360.

---
Desenvolvido como parte da estratégia de modernização de jogos arcade.
