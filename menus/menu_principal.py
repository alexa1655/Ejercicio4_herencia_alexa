from clases.Herencia2.pez import Pez
from clases.Herencia2.perro import Perro
from clases.Herencia2.gato import Gato

def menuPrincipal():
    cat= Gato("Felino","Michi",10)
    dog= Perro("Canino","Kira", 45)
    fish= Pez("Vertebrado acuatico", "Chompas",2)
    
    while True:
        print(":Menu:")
        print("1. Gato")
        print("2. Perro")
        print("3. Pez")
        print("4. Salir")
    
        OP= int(input("Ingrese la opcion: "))
        match(OP):
            case 1:
                print(cat)
                cat.respirar()
                cat.Maullar()
                print()
            case 2:
                print(dog)
                dog.respirar()
                dog.Ladrar()
                print()
            case 3:
                print(fish)
                fish.respirar()
                fish.Nadar()
                print()
            case 4:
                print("Hasta pronto")
                break
            case _:
                print("Opcion no valida, intente otra vez")
                print()