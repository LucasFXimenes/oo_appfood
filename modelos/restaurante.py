# Utilizando métodos especiais do Python
# __init__ é o construtor da classe
# self referencia a instância do objeto

class Restaurante:
    restaurantes = []

    def __init__(self, nome, categoria):
        self._nome = nome.title()
        self._categoria = categoria.upper()
        self._ativo = False
        Restaurante.restaurantes.append(self)

    def __str__(self):
        return f'{self._nome} | {self._categoria}'

    @classmethod
    def listar_restaurantes(cls):
        print(f'{"Nome do Restaurante".ljust(25)} | {"Categoria".ljust(25)} | Status')
        print('-' * 65)
        for restaurante in cls.restaurantes:
            print(
                f'{restaurante._nome.ljust(25)} | '
                f'{restaurante._categoria.ljust(25)} | '
                f'{restaurante.ativo}'
            )

    @property # Alterando a forma de visualização do atributo privado
    def ativo(self):
        return '✔️' if self._ativo else '❌'

    def alternar_estado(self):
        self._ativo = not self._ativo


# Instâncias
restaurante_praca = Restaurante('Restaurante Praça', 'Gourmet')
restaurante_pizza = Restaurante('Pizzaria Express', 'Italiana')

# Alterando estado
restaurante_praca.alternar_estado()

# Listagem
Restaurante.listar_restaurantes()
