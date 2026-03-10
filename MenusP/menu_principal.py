from clases.Herencia2.Pez import pez
from clases.Herencia2.Perro import perro
from clases.Herencia2.Gato import gato

def MenuPrincipal():
    cat = gato("Felino","Michi",10)
    dog = perro("Canino", "Kira", 45)
    fish = pez("Vertebrado acuático", "Chompas", 2)
    
    while True:
        print("::Menú::")
        print("1. Gato")
        print("2. Perro")
        print("3. Pez")
        print("4. Salir")
    
        OP = int(input("Ingrese la opción: "))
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
                print("Hasta pronto...")
                break
            
            case _:
                print("Opción no válida, intente otra vez")
                print()