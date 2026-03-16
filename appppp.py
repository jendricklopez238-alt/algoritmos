print("usuario")
usua = input((""))
print("contraseña")
contra = int(input())
print("edad")
edad = int(input())
if usua == "jhan mario"and contra == 2020:
    print("el usuario puede entrar")
    if edad < 18:
        print("acceso denegado")
    else:
        print("acceso consedido a todas las opciones")
else:
    print("acceso denegado")