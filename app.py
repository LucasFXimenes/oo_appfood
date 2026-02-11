from modelos.restaurante import Restaurante

restaurante_praca = Restaurante('Praça','Gourmet')
restaurante_mexicano = Restaurante('Mexicanfood','Mexicana')
restaurante_japones = Restaurante ('Japa','Japones')

restaurante_mexicano.alternar_estado()

restaurante_mexicano.receber_avaliacao('Ana', 10)
restaurante_mexicano.receber_avaliacao('Bruno', 5)
restaurante_mexicano.receber_avaliacao('Carla', 8)

def main():
    Restaurante.listar_restaurantes()

if __name__ == '__main__':
    main()
