# 🚀 Mission Control AI
### Sistema Inteligente de Monitoramento de Missão Espacial

**Global Solution 2026 — 1º Semestre | Pensamento Computacional e Automação com Python | FIAP**

---

## 👥 Integrantes

| Nome | RM     |
|------|--------|
| Davi | 571744 |
| Lucas | 574027 |
| Gustavo | 570672 |
---

## 📋 Descrição do Projeto

O **Mission Control AI** é um sistema em Python que simula o monitoramento inteligente de uma missão espacial experimental chamada **Artemis Deep Scan**.

O sistema analisa 6 ciclos de monitoramento, cada um com 5 informações da missão (temperatura, comunicação, bateria, oxigênio e estabilidade), gera alertas automáticos, calcula o nível de risco de cada ciclo e apresenta um relatório final com a situação da operação.

---

## 🛰️ Missão simulada

| Informação | Valor |
|------------|-------|
| Nome da missão | Artemis Deep Scan |
| Nome da equipe | Equipe Nebula |
| Ciclos monitorados | 6 |

**Narrativa dos ciclos:**
- Ciclo 1 — Início da missão (tudo estável)
- Ciclo 2 — Estabilização dos sistemas
- Ciclo 3 — Queda parcial de comunicação
- Ciclo 4 — Alerta de energia
- Ciclo 5 — Risco operacional (pico crítico)
- Ciclo 6 — Tentativa de recuperação

---

## ⚙️ Como executar

**Pré-requisito:** Python 3 instalado. Não é necessária nenhuma biblioteca externa.

```bash
python mission_control.py
```

O programa exibe no terminal a análise de cada ciclo e o relatório final da missão.

---

## 🗂️ Estrutura do repositório

```
mission-control-ai/
│
├── README.md             ← documentação do projeto
└── mission_control.py    ← código principal do sistema
```

---

## 📊 Estrutura dos dados

O sistema usa uma matriz chamada `dados_missao` — uma lista de listas onde cada linha é um ciclo e cada coluna é uma informação monitorada:

```python
dados_missao = [
    [temperatura, comunicacao, bateria, oxigenio, estabilidade],
    ...
]
```

**Exemplo de ciclo:**
```
[23, 95, 91, 97, 92]  ->  Ciclo 1: todos os sistemas normais
[40, 25, 17, 76, 33]  ->  Ciclo 5: situação crítica em todas as áreas
```

---

## 🚨 Regras de alerta

### Temperatura (°C)
| Condição | Classificação |
|----------|--------------|
| Menor que 18°C | ATENÇÃO |
| De 18°C a 30°C | NORMAL |
| Maior que 30°C até 35°C | ATENÇÃO |
| Maior que 35°C | CRÍTICO |

### Comunicação (%)
| Condição | Classificação |
|----------|--------------|
| Menor que 30% | CRÍTICO |
| De 30% a 59% | ATENÇÃO |
| 60% ou mais | NORMAL |

### Bateria (%)
| Condição | Classificação |
|----------|--------------|
| Menor que 20% | CRÍTICO |
| De 20% a 49% | ATENÇÃO |
| 50% ou mais | NORMAL |

### Oxigênio (%)
| Condição | Classificação |
|----------|--------------|
| Menor que 80% | CRÍTICO |
| De 80% a 89% | ATENÇÃO |
| 90% ou mais | NORMAL |

### Estabilidade (%)
| Condição | Classificação |
|----------|--------------|
| Menor que 40% | CRÍTICO |
| De 40% a 69% | ATENÇÃO |
| 70% ou mais | NORMAL |

---

## 🎯 Pontuação e classificação de risco

**Pontuação por classificação:**
- NORMAL = 0 ponto
- ATENÇÃO = 1 ponto
- CRÍTICO = 2 pontos

**Classificação do ciclo (máximo 10 pontos por ciclo):**
| Pontuação | Classificação |
|-----------|--------------|
| 0 a 2 pontos | MISSÃO ESTÁVEL |
| 3 a 5 pontos | MISSÃO EM ATENÇÃO |
| 6 a 10 pontos | MISSÃO CRÍTICA |

---

## 🔧 Funções do sistema

O sistema possui 8 funções:

| Função | Descrição |
|--------|-----------|
| `analisar_temperatura()` | Classifica a temperatura e retorna alerta + pontuação |
| `analisar_comunicacao()` | Classifica a comunicação e retorna alerta + pontuação |
| `analisar_bateria()` | Classifica a bateria e retorna alerta + pontuação |
| `analisar_oxigenio()` | Classifica o oxigênio e retorna alerta + pontuação |
| `analisar_estabilidade()` | Classifica a estabilidade e retorna alerta + pontuação |
| `classificar_ciclo()` | Classifica o ciclo com base na pontuação total |
| `analisar_tendencia()` | Compara risco do primeiro e último ciclo |
| `identificar_area_mais_afetada()` | Encontra a área com maior pontuação acumulada |
| `gerar_recomendacao()` | Gera recomendação automática com base nos alertas |
| `gerar_relatorio_final()` | Exibe o relatório consolidado da missão |

---

## 📈 Resultado da missão simulada

Com os dados da missão **Artemis Deep Scan**, o sistema identificou:

- **Ciclo mais crítico:** Ciclo 5 (pontuação 10 — todas as áreas críticas)
- **Área mais afetada:** Temperatura interna (6 pontos acumulados)
- **Tendência da missão:** Piora (risco inicial 0, risco final 5)
- **Classificação final:** MISSÃO EM ATENÇÃO

---

*FIAP — Faculdade de Informática e Administração Paulista | São Paulo, 2025*
