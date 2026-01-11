from kivy.app import App
from kivy.lang import Builder   
from kivy.uix.boxlayout import BoxLayout
from operacoes_pas import calcula_nota_parte
import os, sys
from kivy.resources import resource_add_path, resource_find
Builder.load_file("tela.kv") #Builder interface
Builder.load_file("start.kv")
Builder.load_file("parte1.kv")
Builder.load_file("resultados.kv")
num_questoes = []
num_acertos = []
num_erros = []
notas = []
class Layout_inicio(BoxLayout):
    def __init__(self, **kwargs):   
        super().__init__(**kwargs) 
        
class TelaSecundaria(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
class Parte1(BoxLayout):
    def __init__(self, num_parte = None, analise = None, **kwargs):
        super().__init__(**kwargs)
        self.num_parte = num_parte
        self.analise = analise #é se estamos olhando para o número de acertos, erros ou total de questoes.
        mensagens = [['Diga o número total de questões na parte',''], ['Diga quantas questões você acertou na parte', '. Lembre-se que na tipo D, sua nota está no intervalo 0 a 3'], ['Diga quantas questões você errou na parte','']]
        if(analise == 'num_questoes'):
            verif = 0
        elif analise == 'num_acertos':
            verif = 1
        else:
            verif = 2
        self.ids.num_parte.text = f'{mensagens[verif][0]} {num_parte} da prova{mensagens[verif][1]}'
        self.ids.titulo.text = f'Parte {self.num_parte}'
    def verificar_campos(self):

        input_1 = self.ids.tipo_a.text
        input_2 = self.ids.tipo_b.text
        input_3 = self.ids.tipo_c.text
        input_4 = self.ids.tipo_d.text
        self.lista =  [input_1, input_2, input_3, input_4]
        try:
            for i in range(len(self.lista)):
                self.lista[i] = int(self.lista[i])  
            self.ids.confirmar_notas.opacity = 1  # Torna o botão visível
            self.ids.confirmar_notas.disabled = False  # Ativa o botão
        except(ValueError):
            self.ids.confirmar_notas.opacity = 0  # Torna o botão invisível
            self.ids.confirmar_notas.disabled = True  # Desativa o botão
        
            
    def salvar_valores(self):
        global num_acertos,  num_erros, num_questoes, notas
        # Salvar os valores (imprimir no console por enquanto)
        print(f"Valores digitados: {self.lista}")
        if self.analise == 'num_questoes':
            num_questoes = self.lista.copy()
        elif self.analise == 'num_acertos':
            num_acertos = self.lista.copy()
        else:
            num_erros = self.lista.copy()
        if(self.analise == 'num_questoes'):
            
            App.get_running_app().calcula_num_acertos(self.num_parte, 'num_acertos')
        elif self.analise == 'num_acertos':
            App.get_running_app().calcula_num_acertos(self.num_parte, 'num_erros')
        elif(self.num_parte == 1):
            notas.append(calcula_nota_parte(self.num_parte, num_questoes, num_acertos, num_erros)) 
            App.get_running_app().calcula_num_acertos(self.num_parte + 1, 'num_questoes')
        else:
            notas.append(calcula_nota_parte(self.num_parte, num_questoes, num_acertos, num_erros))
            print(num_acertos, num_erros, num_questoes)
            App.get_running_app().tela_mostrar_as_notas()
        
class Resultados(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.ids.nota_parte_1.text = f'Nota da parte 1: {notas[0]}'
        self.ids.nota_parte_2.text = f'Nota da parte 2: {notas[1]}'
        self.ids.nota_total.text = f'Nota final: {sum(notas)}'

    
            
            

        
        
        
class Aplicativo(App):  
    def build(self):
        return Layout_inicio() 
    def start(self):        
        self.root.clear_widgets()
        self.root.add_widget(TelaSecundaria())
    def calcula_parte_1(self):  
        self.root.clear_widgets()
        self.root.add_widget(Parte1(num_parte = 1, analise = 'num_questoes'))
    def calcula_num_acertos(self, num_parte, analise):
        self.root.clear_widgets()
        self.root.add_widget(Parte1(num_parte=num_parte, analise= analise))
    def tela_de_carregamento(self):
        self.root.clear_widgets()
    def tela_mostrar_as_notas(self):
        self.root.clear_widgets()
        self.root.add_widget(Resultados())
        
if __name__ == '__main__': 
    Aplicativo().run()  
    