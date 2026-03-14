class Vetor:
    def __init__(self, capacidade=10):
        self.dados = [None]*capacidade
        self.tamanho = 0
        self.capacidade = capacidade
    
    def get_tamanho(self):
        return self.tamanho
    
    def get_indice(self, indice):
        if 0 <= indice < self.tamanho:
            return self.dados[indice]
     
    
    def set_atribuir(self, indice, valor):
        if 0 <= indice < self.tamanho:
            self.dados[indice] = valor
    
    def set_redimensiona(self):
        
        nova_capacidade = self.capacidade * 2
        novos_dados = [None] * nova_capacidade
        
        for i in range(self.tamanho):
            novos_dados[i] = self.dados[i] 
            
        self.dados = novos_dados
        self.capacidade = nova_capacidade
        
    def set_adiciona(self, valor):        
        if self.tamanho == self.capacidade:
            self.set_redimensiona()
            
        self.dados[self.tamanho] = valor
        self.tamanho += 1