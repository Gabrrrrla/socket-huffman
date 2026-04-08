import socket
import json

def decodificar_huffman(bitstring, arvore):
    # a gente inverteu o dicionário da árvore pra facilitar a busca > código: caractere
    arvore_invertida = {v: k for k, v in arvore.items()}
    texto_decodificado = ""
    buffer_bits = ""
    
    for bit in bitstring:
        buffer_bits += bit
        if buffer_bits in arvore_invertida:
            texto_decodificado += arvore_invertida[buffer_bits]
            buffer_bits = ""
            
    return texto_decodificado

def iniciar_servidor():
    host = '127.0.0.1'
    porta = 65432

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((host, porta))
        s.listen()
        print(f"Servidor aguardando em {host}:{porta}...")
        
        conexao, endereco = s.accept()
        with conexao:
            print(f"Conectado a {endereco}")
            
            dados_brutos = conexao.recv(10000).decode('utf-8')
            pacote = json.loads(dados_brutos)
            
            arvore = pacote['arvore']
            bits = pacote['bits']
            
            texto_final = decodificar_huffman(bits, arvore)
            
            print("\n--- TEXTO ORIGINAL RECONSTRUÍDO ---")
            print(texto_final)
            print("-----------------------------------\n")
            
            conexao.sendall("O texto reconstruído pelo servidor!".encode('utf-8'))

if __name__ == "__main__":
    iniciar_servidor()