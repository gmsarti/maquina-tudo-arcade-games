# Máquina Tudo Arcade Games

Suite de jogos arcade desenvolvida em Python com `pygame-ce`, otimizada para rodar em hardware de baixo custo como o Raspberry Pi 3.

## 🚀 Como Iniciar

Este projeto utiliza o `uv` para gerenciamento de dependências e ambiente virtual.

### Pré-requisitos
- [uv](https://github.com/astral-sh/uv) instalado no sistema.

### Executando o Projeto
Para iniciar a suíte arcade (atualmente na Fase 1: Fundação do Core):

```bash
uv run main.py
```

## 🧪 Testes

Os testes unitários cobrem a lógica do motor (Core), incluindo o gerenciador de cenas, assets e persistência de dados.

Para rodar os testes:
```bash
uv run pytest
```

## 🏗️ Arquitetura (Core)

A **Fase 1** estabeleceu a seguinte estrutura:

- **Scene Manager**: Máquina de estados finitos para transição entre menus e jogos.
- **Asset Manager**: Sistema de cache com pré-conversão de formato de pixel para máxima performance.
- **Save Manager**: Persistência de configurações (volume, skins) via JSON.
- **Settings**: Constantes globais e caminhos de diretório.

---
Desenvolvido como parte da estratégia de modernização de jogos arcade.
