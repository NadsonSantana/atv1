import os
from Vetor import Vetor 

class Arquivo:
    def __init__(self, info):
        self.info = info
        self.diretorio = 'data'
        self.caminho_arquivo = f'{self.diretorio}/{self.info}.txt'
    
    def get_dados(self):
        vetor_dados = Vetor() 
        
        with open(self.caminho_arquivo, 'r', encoding='utf-8') as arquivo:
            for linha in arquivo:
                linha_limpa = linha.strip()
                if linha_limpa: 
                    vetor_dados.set_adiciona(linha_limpa)
        
        return vetor_dados

    def escrever(self, nome_arquivo, vetor_dados):
      
        caminho_saida = f'{self.diretorio}/{nome_arquivo}'
        print(f"Escrevendo em: {caminho_saida}...")

        with open(caminho_saida, 'w', encoding='ascii', errors='replace') as arquivo:
                for i in range(vetor_dados.get_tamanho()):
                    linha = vetor_dados.get_indice(i)
                    arquivo.write(f"{linha}\n")
        
        print("Arquivo gerado com sucesso!!!")