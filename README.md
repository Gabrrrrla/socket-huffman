## Projeto: Codificação e Compressão via Sockets TCP
Este projeto foi desenvolvido para a Atividade Acadêmica de Teoria da Informação, com o objetivo de demonstrar a transmissão de arquivos através de sockets, utilizando algoritmos de compressão de dados para otimizar o envio.

# 👥 Integrantes
Ana Beatriz Stahl

Emanuele Schlemmer

Gabriela Bley

Luisa Becker

# 📝 Descrição do Projeto
O sistema consiste em uma arquitetura Cliente-Servidor baseada no protocolo TCP.

Cliente: Realiza a leitura de um arquivo de texto (codificacao.txt), aplica o algoritmo de Codificação de Huffman para comprimir o conteúdo e envia os dados codificados junto com a tabela de frequências (dicionário) para o servidor.

Servidor: Recebe o pacote de dados, utiliza o dicionário para decodificar a string de bits recebida e reconstrói o texto original, apresentando-o integralmente na tela.

# 🛠️ Algoritmo Utilizado: Huffman
Escolhemos a Codificação de Huffman, um método de compressão sem perda (lossless).

Funcionamento: O algoritmo analisa a frequência de cada caractere no texto e atribui códigos binários de comprimentos variáveis. Caracteres mais frequentes recebem códigos menores, enquanto os menos frequentes recebem códigos maiores.

Vantagem: Reduz significativamente a quantidade de bits enviados pela rede em comparação ao padrão ASCII (8 bits por caractere).

# 🚀 Como Executar
Pré-requisitos
Python 3.x instalado.

O arquivo codificacao.txt deve estar no mesmo diretório que o script do cliente.

# Passo a passo
Iniciar o servidor, execute no terminal:

```bash
python servidor.py
```
O servidor ficará em modo de espera (listening).

Iniciar o cliente, execute em outro terminal:

```bash
python cliente.py
```
# Resultado:
O cliente mostrará a comparação de tamanho (bits originais vs. bits comprimidos). O servidor exibirá o texto reconstruído idêntico ao conteúdo do arquivo .txt.
