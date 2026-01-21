#REGISTRO DE USUARIOS NOMBRE SEXO Y CONTRASEÑA, CREAR VARIABLES 

registros={}

agregar_usuarios=1
sexo=1
contraseña=1
opcion =1
buscar_usuario=1
eliminar_usuario=1

print("*** Bienvenido ***")
print(" *** Menù ***")
int(input(f"Ingrese la Opcion que desea . \n1.- Ingresar Usuario \n2.-Buscar Usuario \n3.-Eliminar Usuario \n4 Salir"))

def registros():
        
    if agregar_usuarios == 1:
        agregar_usuarios= input(f"Ingresa Nombre de Usuario que desea Agregar {agregar_usuarios} ")
        print("Usuario Agregado Exitosamente  ")
    elif agregar_usuarios in sexo:
        sexo= int(input(f"Ingresa tu Sexo. {sexo}\n 1.- F \n 2.- M "))
        print("Opcion Ingresada no es valida ")

    
    