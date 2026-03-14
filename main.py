from Arquivo import Arquivo
from Ordena import Ordena

if __name__ == "__main__":

    print("Recebendo os dados...")
    arquivo1 = Arquivo('p-10')
    arquivo2 = Arquivo('p-100')
    arquivo3 = Arquivo('p-1000')
    arquivo4 = Arquivo('p-100000')
    arquivo5 = Arquivo('p-1000000')

    print("Fazendo a leitura...")
    dados1 = arquivo1.get_dados()
    dados2 = arquivo2.get_dados()
    dados3 = arquivo3.get_dados()
    dados4 = arquivo4.get_dados()
    dados5 = arquivo5.get_dados()

    ordena = Ordena()
    dados_lex = ordena.ordenaLex(dados5)
    nome_saida = "base_ordenada.txt"

    arquivo1.escrever(nome_saida, dados_lex) 