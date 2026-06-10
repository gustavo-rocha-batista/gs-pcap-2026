# =============================================================================
# MISSION CONTROL AI
# Sistema Inteligente de Monitoramento de Missão Espacial
#
# Disciplina: Pensamento Computacional e Automação com Python
# Global Solution 2026 - 1º Semestre - FIAP
#
# Integrantes:
#   Davi    - RM 571744
#   Lucas   - RM 574027
#   Gustavo - RM 570672
# =============================================================================


# --- Informações da missão ---
NOME_MISSAO = "Artemis Deep Scan"
NOME_EQUIPE = "Equipe Nebula"


# =============================================================================
# ESTRUTURA PRINCIPAL DE DADOS (Seção 4 do PDF)
#
# dados_missao é uma lista de listas (matriz).
# Cada linha = um ciclo de monitoramento da missão.
# Cada coluna segue esta ordem obrigatória:
#   [temperatura, comunicacao, bateria, oxigenio, estabilidade]
#
# Ciclo 1 - inicio da missao: tudo normal, missao começa estável
# Ciclo 2 - estabilizacao dos sistemas: leve aquecimento detectado
# Ciclo 3 - queda parcial de comunicacao: sinal começa a cair
# Ciclo 4 - alerta de energia: bateria e temperatura em alerta
# Ciclo 5 - risco operacional: situação crítica em múltiplas áreas
# Ciclo 6 - tentativa de recuperacao: sistemas começam a se estabilizar
# =============================================================================

dados_missao = [
    [23, 95, 91, 97, 92],   # Ciclo 1 - inicio da missao
    [26, 82, 75, 95, 88],   # Ciclo 2 - estabilizacao dos sistemas
    [32, 61, 60, 92, 72],   # Ciclo 3 - queda parcial de comunicacao
    [37, 44, 35, 85, 52],   # Ciclo 4 - alerta de energia
    [40, 25, 17, 76, 33],   # Ciclo 5 - risco operacional
    [33, 58, 30, 83, 48],   # Ciclo 6 - tentativa de recuperacao
]


# --- Lista de áreas monitoradas (Seção 5 do PDF) ---
# Cada posição desta lista corresponde a uma coluna da matriz dados_missao:
#   posição 0 -> temperatura  -> Temperatura interna
#   posição 1 -> comunicacao  -> Comunicação com a base
#   posição 2 -> bateria      -> Sistema de energia
#   posição 3 -> oxigenio     -> Suporte de oxigênio
#   posição 4 -> estabilidade -> Estabilidade operacional

areas_monitoradas = [
    "Temperatura interna",
    "Comunicação com a base",
    "Sistema de energia",
    "Suporte de oxigênio",
    "Estabilidade operacional"
]


# =============================================================================
# FUNÇÕES DE ANÁLISE POR ÁREA (Seção 6 do PDF)
#
# Cada função recebe o valor da área, aplica as regras de classificação
# e retorna uma tupla com: (classificacao, descricao, pontuacao)
#
# Regras de pontuação (Seção 7 do PDF):
#   NORMAL  = 0 ponto
#   ATENÇÃO = 1 ponto
#   CRÍTICO = 2 pontos
# =============================================================================

def analisar_temperatura(valor):
    # Regras de alerta para temperatura (em graus Celsius):
    # menor que 18°C          -> ATENÇÃO  (frio demais para os equipamentos)
    # de 18°C até 30°C        -> NORMAL
    # maior que 30°C até 35°C -> ATENÇÃO  (aquecimento elevado)
    # maior que 35°C          -> CRÍTICO  (risco de superaquecimento)
    if valor > 35:
        return ("CRÍTICO", "Risco de superaquecimento", 2)
    elif valor > 30:
        return ("ATENÇÃO", "Temperatura elevada", 1)
    elif valor >= 18:
        return ("NORMAL", "Temperatura estável", 0)
    else:
        return ("ATENÇÃO", "Temperatura abaixo do ideal", 1)


def analisar_comunicacao(valor):
    # Regras de alerta para comunicação (em %):
    # menor que 30% -> CRÍTICO (sinal quase perdido)
    # de 30% a 59%  -> ATENÇÃO (sinal fraco)
    # 60% ou mais   -> NORMAL
    if valor < 30:
        return ("CRÍTICO", "Comunicação com a base em nível crítico", 2)
    elif valor < 60:
        return ("ATENÇÃO", "Comunicação instável", 1)
    else:
        return ("NORMAL", "Comunicação estável", 0)


def analisar_bateria(valor):
    # Regras de alerta para bateria (em %):
    # menor que 20% -> CRÍTICO (bateria quase esgotada)
    # de 20% a 49%  -> ATENÇÃO (bateria baixa)
    # 50% ou mais   -> NORMAL
    if valor < 20:
        return ("CRÍTICO", "Bateria em nível crítico", 2)
    elif valor < 50:
        return ("ATENÇÃO", "Bateria abaixo do recomendado", 1)
    else:
        return ("NORMAL", "Energia estável", 0)


def analisar_oxigenio(valor):
    # Regras de alerta para oxigênio (em %):
    # menor que 80% -> CRÍTICO (risco à vida)
    # de 80% a 89%  -> ATENÇÃO (oxigênio abaixo do ideal)
    # 90% ou mais   -> NORMAL
    if valor < 80:
        return ("CRÍTICO", "Oxigênio em nível crítico", 2)
    elif valor < 90:
        return ("ATENÇÃO", "Oxigênio abaixo do ideal", 1)
    else:
        return ("NORMAL", "Oxigênio adequado", 0)


def analisar_estabilidade(valor):
    # Regras de alerta para estabilidade geral dos sistemas (em %):
    # menor que 40% -> CRÍTICO (sistemas fora de controle)
    # de 40% a 69%  -> ATENÇÃO (sistemas instáveis)
    # 70% ou mais   -> NORMAL
    if valor < 40:
        return ("CRÍTICO", "Estabilidade operacional crítica", 2)
    elif valor < 70:
        return ("ATENÇÃO", "Estabilidade operacional reduzida", 1)
    else:
        return ("NORMAL", "Estabilidade operacional adequada", 0)


# =============================================================================
# FUNÇÃO: classificar_ciclo
# Recebe a pontuação total do ciclo e retorna a classificação (Seção 8 do PDF)
#
# Regras:
#   0 a 2  pontos -> MISSÃO ESTÁVEL
#   3 a 5  pontos -> MISSÃO EM ATENÇÃO
#   6 a 10 pontos -> MISSÃO CRÍTICA
# =============================================================================

def classificar_ciclo(pontuacao):
    # Aplica as faixas de classificação conforme o PDF
    if pontuacao <= 2:
        return "MISSÃO ESTÁVEL"
    elif pontuacao <= 5:
        return "MISSÃO EM ATENÇÃO"
    else:
        return "MISSÃO CRÍTICA"


# =============================================================================
# FUNÇÃO: gerar_recomendacao
# Recebe a classificação do ciclo e a lista de alertas críticos gerados
# e retorna uma recomendação automática (Seção 11 do PDF)
# =============================================================================

def gerar_recomendacao(classificacao, alertas_criticos):
    # Se não há nenhum alerta crítico, a operação está normal
    if classificacao == "MISSÃO ESTÁVEL":
        return "Manter operação normal e continuar monitoramento."

    # Se há múltiplos críticos ao mesmo tempo, prioridade máxima
    if len(alertas_criticos) >= 3:
        return "Ativar modo de segurança e priorizar suporte à vida, energia e comunicação."

    # Recomendações específicas por área crítica
    # A primeira área crítica encontrada define a recomendação principal
    recomendacoes = {
        "temperatura":    "Verificar controle térmico da missão.",
        "comunicacao":    "Tentar restabelecer contato com a base.",
        "bateria":        "Ativar modo de economia de energia.",
        "oxigenio":       "Acionar protocolo de suporte à vida.",
        "estabilidade":   "Reduzir operações não essenciais."
    }

    # Percorre os alertas críticos e retorna a primeira recomendação encontrada
    for alerta in alertas_criticos:
        if alerta in recomendacoes:
            return recomendacoes[alerta]

    # Caso de atenção sem crítico específico mapeado
    return "Monitorar sistemas em atenção e preparar plano de contingência."


# =============================================================================
# FUNÇÃO: analisar_tendencia
# Compara a pontuação do primeiro ciclo com a do último (Seção 9 do PDF)
# e retorna uma string com a tendência da missão
# =============================================================================

def analisar_tendencia(riscos_por_ciclo):
    # Pega o risco do primeiro e do último ciclo para comparar
    risco_inicial = riscos_por_ciclo[0]
    risco_final   = riscos_por_ciclo[-1]

    if risco_final > risco_inicial:
        return "A missão apresentou tendência de piora."
    elif risco_final < risco_inicial:
        return "A missão apresentou tendência de melhora."
    else:
        return "A missão permaneceu estável em relação ao início."


# =============================================================================
# FUNÇÃO: identificar_area_mais_afetada
# Soma a pontuação acumulada de cada área ao longo de todos os ciclos
# e retorna a área com maior pontuação total (Seção 10 do PDF)
# =============================================================================

def identificar_area_mais_afetada(pontuacao_por_area):
    # Percorre as áreas e encontra qual acumulou mais pontos de risco
    maior_pontuacao = -1
    area_mais_afetada = ""

    for i in range(len(areas_monitoradas)):
        if pontuacao_por_area[i] > maior_pontuacao:
            maior_pontuacao   = pontuacao_por_area[i]
            area_mais_afetada = areas_monitoradas[i]

    return area_mais_afetada


# =============================================================================
# FUNÇÃO: gerar_relatorio_final
# Exibe o relatório consolidado da missão com todas as métricas calculadas
# ao longo dos ciclos (Seção 11 do PDF - exibição final)
# =============================================================================

def gerar_relatorio_final(riscos_por_ciclo, pontuacao_por_area, ciclos_criticos):
    # Calcula as médias de cada coluna da matriz dados_missao
    total_ciclos = len(dados_missao)

    media_temp  = sum(c[0] for c in dados_missao) / total_ciclos
    media_com   = sum(c[1] for c in dados_missao) / total_ciclos
    media_bat   = sum(c[2] for c in dados_missao) / total_ciclos
    media_oxi   = sum(c[3] for c in dados_missao) / total_ciclos
    media_est   = sum(c[4] for c in dados_missao) / total_ciclos

    # Encontra o ciclo com maior pontuação de risco
    maior_risco       = max(riscos_por_ciclo)
    ciclo_mais_critico = riscos_por_ciclo.index(maior_risco) + 1  # +1 porque começa em 1

    # Risco médio da missão
    risco_medio = sum(riscos_por_ciclo) / total_ciclos

    # Quantidade de ciclos classificados como MISSÃO CRÍTICA
    qtd_criticos = sum(1 for r in riscos_por_ciclo if r >= 6)

    # Tendência geral da missão
    tendencia = analisar_tendencia(riscos_por_ciclo)

    # Área que acumulou mais pontos de risco
    area_afetada = identificar_area_mais_afetada(pontuacao_por_area)

    # Classificação final baseada na média de risco
    classificacao_final = classificar_ciclo(round(risco_medio))

    # Conclusão automática baseada na classificação final
    if classificacao_final == "MISSÃO ESTÁVEL":
        conclusao = ("A missão foi concluída com sucesso. "
                     "Todos os sistemas operaram dentro dos parâmetros normais.")
    elif classificacao_final == "MISSÃO EM ATENÇÃO":
        conclusao = ("A missão apresentou instabilidade relevante durante a operação. "
                     "Apesar da tentativa de recuperação no último ciclo, ainda existem "
                     "sistemas em atenção e a equipe deve manter o plano de contingência ativo.")
    else:
        conclusao = ("A missão operou em estado crítico por tempo prolongado. "
                     "É necessária revisão completa dos sistemas antes de um novo lançamento.")

    # --- Exibição do relatório final ---
    print("=" * 60)
    print("RELATÓRIO FINAL DA MISSÃO")
    print("=" * 60)
    print(f"Missão: {NOME_MISSAO}")
    print(f"Equipe: {NOME_EQUIPE}")
    print()
    print(f"Quantidade de ciclos analisados: {total_ciclos}")
    print()
    print(f"Média de temperatura  : {media_temp:.2f} °C")
    print(f"Média de comunicação  : {media_com:.2f}%")
    print(f"Média de bateria      : {media_bat:.2f}%")
    print(f"Média de oxigênio     : {media_oxi:.2f}%")
    print(f"Média de estabilidade : {media_est:.2f}%")
    print()
    print(f"Ciclo mais crítico       : Ciclo {ciclo_mais_critico}")
    print(f"Maior pontuação de risco : {maior_risco}")
    print(f"Risco médio da missão    : {risco_medio:.2f}")
    print(f"Quantidade de ciclos críticos: {qtd_criticos}")
    print()
    print(f"Tendência da missão:")
    print(f"  {tendencia}")
    print()
    print("Pontuação acumulada por área:")
    for i in range(len(areas_monitoradas)):
        print(f"  {areas_monitoradas[i]}: {pontuacao_por_area[i]} pontos")
    print()
    print(f"Área mais afetada:")
    print(f"  {area_afetada}")
    print()
    print(f"Classificação final da missão:")
    print(f"  {classificacao_final}")
    print()
    print("Conclusão:")
    print(f"  {conclusao}")
    print("=" * 60)


# =============================================================================
# BLOCO PRINCIPAL - execução do sistema
#
# Este bloco percorre todos os ciclos da matriz dados_missao,
# aplica as funções de análise, exibe os resultados por ciclo
# e ao final chama o relatório consolidado.
# =============================================================================

# Listas que acumulam resultados ao longo dos ciclos
riscos_por_ciclo   = []   # pontuação total de risco de cada ciclo
pontuacao_por_area = [0, 0, 0, 0, 0]  # acumulador de risco por área (5 áreas)

# Cabeçalho do sistema
print("=" * 60)
print("MISSION CONTROL AI")
print("=" * 60)
print(f"Missão: {NOME_MISSAO}")
print(f"Equipe: {NOME_EQUIPE}")
print(f"Quantidade de ciclos analisados: {len(dados_missao)}")
print("=" * 60)

# Percorre cada ciclo da matriz dados_missao (Requisito 7 - estrutura de repetição)
for numero_ciclo in range(len(dados_missao)):

    # Extrai os valores do ciclo atual pelos índices da matriz
    ciclo        = dados_missao[numero_ciclo]
    temperatura  = ciclo[0]
    comunicacao  = ciclo[1]
    bateria      = ciclo[2]
    oxigenio     = ciclo[3]
    estabilidade = ciclo[4]

    # Chama cada função de análise e recebe (classificação, descrição, pontuação)
    result_temp  = analisar_temperatura(temperatura)
    result_com   = analisar_comunicacao(comunicacao)
    result_bat   = analisar_bateria(bateria)
    result_oxi   = analisar_oxigenio(oxigenio)
    result_est   = analisar_estabilidade(estabilidade)

    # Calcula a pontuação total do ciclo somando as 5 pontuações individuais
    pontuacao_ciclo = (result_temp[2] + result_com[2] + result_bat[2]
                       + result_oxi[2] + result_est[2])

    # Guarda a pontuação do ciclo na lista de riscos
    riscos_por_ciclo.append(pontuacao_ciclo)

    # Acumula a pontuação de cada área no vetor de pontuação por área
    pontuacao_por_area[0] += result_temp[2]
    pontuacao_por_area[1] += result_com[2]
    pontuacao_por_area[2] += result_bat[2]
    pontuacao_por_area[3] += result_oxi[2]
    pontuacao_por_area[4] += result_est[2]

    # Classifica o ciclo com base na pontuação total
    classificacao_ciclo = classificar_ciclo(pontuacao_ciclo)

    # Identifica quais áreas estão em estado CRÍTICO neste ciclo
    # (usado pela função gerar_recomendacao para sugerir a ação correta)
    alertas_criticos = []
    if result_temp[0] == "CRÍTICO":
        alertas_criticos.append("temperatura")
    if result_com[0] == "CRÍTICO":
        alertas_criticos.append("comunicacao")
    if result_bat[0] == "CRÍTICO":
        alertas_criticos.append("bateria")
    if result_oxi[0] == "CRÍTICO":
        alertas_criticos.append("oxigenio")
    if result_est[0] == "CRÍTICO":
        alertas_criticos.append("estabilidade")

    # Gera a recomendação automática para este ciclo
    recomendacao = gerar_recomendacao(classificacao_ciclo, alertas_criticos)

    # --- Exibe os dados do ciclo atual no terminal ---
    print(f"\nCICLO {numero_ciclo + 1}")
    print("-" * 60)
    print(f"Temperatura  : {temperatura} °C  | {result_temp[0]}  | {result_temp[1]}")
    print(f"Comunicação  : {comunicacao}%    | {result_com[0]}  | {result_com[1]}")
    print(f"Bateria      : {bateria}%        | {result_bat[0]}  | {result_bat[1]}")
    print(f"Oxigênio     : {oxigenio}%       | {result_oxi[0]}  | {result_oxi[1]}")
    print(f"Estabilidade : {estabilidade}%   | {result_est[0]}  | {result_est[1]}")
    print()
    print(f"Pontuação de risco do ciclo: {pontuacao_ciclo}")
    print(f"Classificação do ciclo: {classificacao_ciclo}")
    print(f"Recomendação: {recomendacao}")

# Após percorrer todos os ciclos, exibe o relatório final consolidado
print()
gerar_relatorio_final(riscos_por_ciclo, pontuacao_por_area, [])
