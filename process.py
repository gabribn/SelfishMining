import os
import csv
from collections import Counter

def main():
    pasta_blocks = 'blocks'
    
    contador_mineradores = Counter()
    
    if not os.path.exists(pasta_blocks):
        return


    arquivos = os.listdir(pasta_blocks)
    
    arquivos_tsv = [f for f in arquivos if f.endswith('.tsv')]

    if not arquivos_tsv:
        return

    for arquivo in arquivos_tsv:
        caminho_completo = os.path.join(pasta_blocks, arquivo)
        
        try:
            with open(caminho_completo, mode='r', encoding='utf-8', errors='replace') as f:
                leitor = csv.DictReader(f, delimiter='\t')
                
                for linha in leitor:
                    minerador = linha['guessed_miner'].strip()
                    
                    if minerador:
                        contador_mineradores[minerador] += 1
                        
        except Exception as e:
            print(f"Erro ao ler {arquivo}: {e}")

    print("\n" + "="*30)
    print("TOP 3 MINERADORES MAIS PODEROSOS")
    print("="*30)

    top_3 = contador_mineradores.most_common(3)

    for posicao, (nome, qtd) in enumerate(top_3, start=1):
        print(f"{posicao}º Lugar: {nome} ({qtd} blocos)")

    print("="*30)
    
    total_blocos = sum(contador_mineradores.values())
    print(f"Total de blocos analisados: {total_blocos}")

if __name__ == "__main__":
    main()