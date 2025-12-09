import os
import csv
import random
import bisect
from collections import Counter

def ler_sequencia_cronologica():
    pasta_blocks = 'blocks'
    todos_blocos = [] 
    
    if not os.path.exists(pasta_blocks):
        print(f"Erro: Pasta '{pasta_blocks}' não encontrada.")
        return []

    arquivos = [f for f in os.listdir(pasta_blocks) if f.endswith('.tsv')]
    print(f"Lendo {len(arquivos)} arquivos de log...")

    for arquivo in arquivos:
        caminho = os.path.join(pasta_blocks, arquivo)
        try:
            with open(caminho, 'r', encoding='utf-8', errors='replace') as f:
                leitor = csv.DictReader(f, delimiter='\t')
                for linha in leitor:
                    try:
                        bloco_id = int(linha['id'])
                        miner = linha['guessed_miner'].strip()
                        if miner:
                            todos_blocos.append((bloco_id, miner))
                    except ValueError:
                        continue 
        except Exception as e:
            print(f"Erro no arquivo {arquivo}: {e}")

    todos_blocos.sort(key=lambda x: x[0])
    
    return [x[1] for x in todos_blocos]

def conta_consecutivos(lista_mineradores, alvo):
    c = 0
    for i in range(len(lista_mineradores) - 1):
        if lista_mineradores[i] == alvo and lista_mineradores[i+1] == alvo:
            c += 1
    return c

def main():
    print("--- DETECÇÃO DE MINERAÇÃO EGOÍSTA (ANÁLISE DE SEQUÊNCIA) ---")
    
    sequencia_real = ler_sequencia_cronologica()
    total_blocos = len(sequencia_real)
    
    if total_blocos == 0:
        return

    contagem = Counter(sequencia_real)
    top_miner, qtd_real = contagem.most_common(1)[0]
    
    p_hashrate = qtd_real / total_blocos

    consecutivos_reais = conta_consecutivos(sequencia_real, top_miner)

    print(f"Total de Blocos: {total_blocos}")
    print(f"Minerador Analisado: {top_miner}")
    print(f"Hashrate (p): {p_hashrate:.4f}")
    print(f"Sequências Consecutivas REAIS (Ocorrências de {top_miner}->{top_miner}): {consecutivos_reais}")
    print("-" * 50)
    
    n_simulacoes = 100000
    resultados_simulados = []
    
    print(f"Simulando {n_simulacoes} cenários aleatórios")
    
    for _ in range(n_simulacoes):
        seq_simulada = [1 if random.random() < p_hashrate else 0 for _ in range(total_blocos)]
        
        c = 0
        for i in range(total_blocos - 1):
            if seq_simulada[i] == 1 and seq_simulada[i+1] == 1:
                c += 1
        
        resultados_simulados.append(c)

    resultados_simulados.sort()
    
    posicao = bisect.bisect_left(resultados_simulados, consecutivos_reais)
    p_value = 1 - (posicao / n_simulacoes)
    
    media_simulada = sum(resultados_simulados) / n_simulacoes

    print("-" * 50)
    print("RESULTADOS DA SIMULAÇÃO:")
    print(f"Média de consecutivos esperada (Aleatório): {media_simulada:.2f}")
    print(f"Consecutivos observados (Real): {consecutivos_reais}")
    print(f"Posição no Ranking: {posicao}/{n_simulacoes}")
    print(f"P-Valor: {p_value:.5f}")
    print("-" * 50)
    
    print("CONCLUSÃO:")
    if p_value < 0.05:
        print(f"REJEITAMOS. Há indícios de anomalia.")
    else:
        print(f"ACEITAMOS. Comportamento Compatível com Honestidade.")

if __name__ == "__main__":
    main()