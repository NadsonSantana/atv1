from Vetor import Vetor
from Tupla import ParChaveValor

class Ordena:

    def countingSort(self, vetor_de_pares, char_index, max_ascii=256):
        
        n_itens = vetor_de_pares.get_tamanho()
        
        lista_saida = Vetor(n_itens)
        for i in range(n_itens):
            lista_saida.set_adiciona(None) 
        
        cont = Vetor(max_ascii)
        for i in range(max_ascii):
            cont.set_adiciona(0) 
        
        for i in range(n_itens):
            item_par = vetor_de_pares.get_indice(i)
            chave = item_par.chave
            codigo_char = ord(chave[char_index])
            
            val_atual = cont.get_indice(codigo_char)
            cont.set_atribuir(codigo_char, val_atual + 1)

        for i in range(1, max_ascii):
            val_i = cont.get_indice(i)
            val_prev = cont.get_indice(i - 1)
            cont.set_atribuir(i, val_i + val_prev)
        
        i = n_itens - 1
        while i >= 0:
            item_par = vetor_de_pares.get_indice(i)
            chave = item_par.chave
            codigo_char = ord(chave[char_index])
            
            saida_index = cont.get_indice(codigo_char) - 1
            lista_saida.set_atribuir(saida_index, item_par)
            
            val_atual = cont.get_indice(codigo_char)
            cont.set_atribuir(codigo_char, val_atual - 1)
            i -= 1
        
        return lista_saida

    def radixSort(self, vetor_de_pares, tamanho):
        
        if vetor_de_pares.get_tamanho() == 0:
            return vetor_de_pares
        
        for codigo_char in range(tamanho - 1, -1, -1):
            vetor_de_pares = self.countingSort(vetor_de_pares, codigo_char)
        
        return vetor_de_pares

    def ordenaLex(self, vetor_dados):
        tam = 20
        vetor_decorado = Vetor()

        for i in range(vetor_dados.get_tamanho()):
            linha = vetor_dados.get_indice(i)
            chave_radix = linha
            
            item_par = ParChaveValor(chave_radix, linha)
            vetor_decorado.set_adiciona(item_par)

        vetor_ordenado_decorado = self.radixSort(vetor_decorado, tam)

        vetor_final = Vetor()
        for i in range(vetor_ordenado_decorado.get_tamanho()):
            item_par = vetor_ordenado_decorado.get_indice(i)
            vetor_final.set_adiciona(item_par.valor) 
        
        return vetor_final