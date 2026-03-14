class Arquivo:
    def __init__(self, info):
        self.info = info
        self.diretorio_data = 'data'
        self.caminho_arquivoa = f'{self.diretorio_data}/{self.info}.txt'
    
    def lerArquivo(self):
        with open(f'data/{self.info}.txt', 'r') as arquivo:
            linhas = arquivo.readlines()
    
    def get_dados(self):
        linhas_padrao = self.lerArquivo()
        lista_linhas = [linha.strip() for linha in linhas_padrao]

        return lista_linhas
    
    def escrever(self, nome_arquivo, dados:list):
        caminho_saida = f'{self.diretorio_data}/{nome_arquivo}'
        print(f"Escrevendo em: {caminho_saida}...")

        with open(caminho_saida, 'w', encoding='ascii', errors='replace') as arquivo:
                for linha in dados:
                    arquivo.write(f"{linha}\n")
        
        print("Arquivo gerado com sucesso!!!")


arquivo1 = Arquivo('p-10')
arquivo1.lerArquivo()