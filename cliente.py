# Autoras: Ana Beatriz Stahl, Emanuele Schlemmer, Gabriela Bley e Luisa Becker
import socket
import json
import heapq
from collections import Counter

def gerar_arvore_huffman(texto):
    frequencias = Counter(texto)
    heap = [[frequencia, [caractere, ""]] for caractere, frequencia in frequencias.items()]
    heapq.heapify(heap)
    
    while len(heap) > 1:
        baixo = heapq.heappop(heap)
        alto = heapq.heappop(heap)
        for par in baixo[1:]:
            par[1] = '0' + par[1]
        for par in alto[1:]:
            par[1] = '1' + par[1]
        heapq.heappush(heap, [baixo[0] + alto[0]] + baixo[1:] + alto[1:])
    
    return dict(sorted(heapq.heappop(heap)[1:], key=lambda x: (len(x[-1]), x)))

def iniciar_cliente():
    host = '127.0.0.1'
    porta = 65432

    try:
        with open("codificacao.txt", "r", encoding="utf-8") as f:
            conteudo = f.read()

        # Primeiro: gera códigos de Huffman baseados no texto
        tabela_codigos = gerar_arvore_huffman(conteudo)
        
        # Segundo: codifica/comprime o texto
        texto_comprimido = "".join(tabela_codigos[char] for char in conteudo)
        
        # Terceiro: repara pacote
        pacote = {
            "arvore": tabela_codigos,
            "bits": texto_comprimido
        }
        mensagem = json.dumps(pacote)

        print(f"Tamanho original: {len(conteudo) * 8} bits")
        print(f"Tamanho comprimido: {len(texto_comprimido)} bits")

        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect((host, porta))
            s.sendall(mensagem.encode('utf-8'))
            
            resposta = s.recv(1024)
            print(f"\nResposta do Servidor: {resposta.decode('utf-8')}")

    except FileNotFoundError:
        print("Erro: Arquivo 'codificacao.txt' não encontrado")

if __name__ == "__main__":
    iniciar_cliente()