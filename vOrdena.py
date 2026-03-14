from mArquivo import Arquivo
 
class Vetor:

    def countingSort(self, lista, char_index, max_ascii=256):
        n_itens = len(lista)
        lista_saida = [None]*n_itens
        cont = [0]*max_ascii

        for i in range(n_itens):
            chave = lista[i][0]
            codigo_char = ord(chave[char_index])
            cont[codigo_char] += 1

        for i in range(1, max_ascii):
            cont[i] += cont[i-1]
        
        i = n_itens-1
        while i >= 0:
            item = lista[i]
            chave = item[0]
            codigo_char = ord(chave[char_index])

            saida_index = cont[codigo_char] - 1

            lista_saida[saida_index] = item
            cont[codigo_char] -= 1
            i -= 1

        return lista_saida
    
    def radixSort(self, lista, tamanho):
        if len(lista) == 0:
            return []
        
        for codigo_char in range(tamanho-1, -1, -1):
            lista = Vetor.countingSort(lista, codigo_char)
        
        return lista
    
    def ordenaAnoTipo(self, lista):
        tam = 8
        nova_lista = []

        for i in lista:
            divide = i.split('-')

            tipo = divide[1]
            ano = divide[2]
            
            chave_radix = ano+tipo
            nova_lista.append((chave_radix, i))

        lista_ordenada = Vetor.radixSort(nova_lista, tam)

        lista_ano_tipo = [i for chave, i in lista_ordenada]

        return lista_ano_tipo

    def ordenaLex(self, lista):
        tam = 20
        nova_lista = []

        for i in lista:
            chave_radix = i
            nova_lista.append((chave_radix, i))

        lista_ordenada = Vetor.radixSort(nova_lista, tam)
        lista_lex = [i for chave, i in lista_ordenada]
        return lista_lex