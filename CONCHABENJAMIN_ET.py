import os
os.system("cls")



def stock_productos(marca):
    if marca == "HP":
        print(f"MODELOS DISPONIBLES:\n {productos["8475HD"],productos["FGXFHD"]}")
        print(f"El stock es: {stock["8475HD"][1] + stock["FGXFHD"][1]}")
    elif marca == "LENOVO":
        print(f"MODELOS DISPONIBLES:\n {productos["2175HD"],productos["123FHD"],productos["342FHD"]}")
        print(f"El stock es: {stock["2175HD"][1] + stock["123FHD"][1]+stock["342FHD"][1]}")
    elif marca == "ASUS":
        print(f"MODELOS DISPONIBLES:\n {productos["JJFFHD"],productos["GF75HD"]}")
        print(f"El stock es: {stock["JJFFHD"][1] + stock["GF75HD"][1]}")
    elif marca == "DELL":
        print(f"MODELOS DISPONIBLES:\n {productos["UWU131HD"]}")
        print(f"El stock es: {stock["UWU131HD"][1]}")

def actualizar_precio(modelo,precio):
    stock[modelo][0]=precio
    
    return print("Precio actualizado!!")


    
        

productos = {"8475HD": ['HP', 15.6, '8GB', 'DD', '1T', 'Intel Core i5', 'Nvidia GTX1050'], 
"2175HD": ['lenovo', 14, '4GB', 'SSD', '512GB', 'Intel Core i5', 'Nvidia GTX1050'], 
"JJFFHD": ['Asus', 14, '16GB', 'SSD', '256GB', 'Intel Core i7', 'Nvidia RTX2080Ti'], 
"FGXFHD": ['HP', 15.6, '8GB', 'DD', '1T', 'Intel Core i3', 'integrada'], 
"GF75HD": ['Asus', 15.6, '8GB', 'DD', '1T', 'Intel Core i7', 'Nvidia GTX1050'], 
"123FHD": ['lenovo', 14, '6GB', 'DD', '1T', 'AMD Ryzen 5', 'integrada'], 
"342FHD": ['lenovo', 15.6, '8GB', 'DD', '1T', 'AMD Ryzen 7', 'Nvidia GTX1050'], 
"UWU131HD": ['Dell', 15.6, '8GB', 'DD', '1T', 'AMD Ryzen 3', 'Nvidia GTX1050']
} 

stock = {"8475HD": [387990,10], "2175HD": [327990,4], "JJFFHD": [424990,1],
"FGXFHD": [664990,21], "123FHD": [290890,32], "342FHD2": [444990,7],
"UWU131HD": [349990,2],"GF75HD":[300000,1]
}



while True:
    while True:
        print("""\n
        *** MENU PRINCIPAL ***
        1.	Stock marca
        2.	Búsqueda por precio
        3.	Actualizar precio
        4.	Salir
        """)
        try:
            opcion=int(input("Ingrese una opcion: "))
            break
        
        except:
            print("opcion invalida")
    
    if opcion == 1:
        marca=input("Ingrese marca a consultar: ").upper()
        if marca == "HP" or "ASUS" or "LENOVO" or "DELL":
            stock_productos(marca)

        


    elif opcion == 2:
        while True:
            precio_minimo=int(input("inrese precio min: "))
            precio_maximo=int(input("ingrese precio max: "))
            


    elif opcion == 3:
        while True:
            modelo=input("Ingrese modelo a actualizar: ").upper()
            precio=int(input("Ingrese precio nuevo: "))

            actualizar_precio(modelo,precio)

            opcion=input("Desea actualizar otro precio (s/n)?: ").upper()

            if opcion == "SI":
                continue
            elif opcion =="NO":
                break
            else:
                print("Opcion invalida")




    elif opcion == 4:
        print("Programa finalizado.")
        break
    else:
        print("Debe seleccionar una opción válida!! ")
    

    
