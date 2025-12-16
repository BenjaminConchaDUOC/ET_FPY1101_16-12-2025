import os
os.system("cls")



def stock_productos(marca):
    if marca == "HP":
        print("El stock es: 2")
    elif marca == "LENOVO":
        print("El stock es: 3")
    elif marca == "ASUS":
         print("El stock es: 2")
    elif marca == "DELL":
         print("El stock es: 1")
        

productos = {'8475HD': ['HP', 15.6, '8GB', 'DD', '1T', 'Intel Core i5', 'Nvidia GTX1050'], 
'2175HD': ['lenovo', 14, '4GB', 'SSD', '512GB', 'Intel Core i5', 'Nvidia GTX1050'], 
'JjfFHD': ['Asus', 14, '16GB', 'SSD', '256GB', 'Intel Core i7', 'Nvidia RTX2080Ti'], 
'fgdxFHD': ['HP', 15.6, '8GB', 'DD', '1T', 'Intel Core i3', 'integrada'], 
'GF75HD': ['Asus', 15.6, '8GB', 'DD', '1T', 'Intel Core i7', 'Nvidia GTX1050'], 
'123FHD': ['lenovo', 14, '6GB', 'DD', '1T', 'AMD Ryzen 5', 'integrada'], 
'342FHD': ['lenovo', 15.6, '8GB', 'DD', '1T', 'AMD Ryzen 7', 'Nvidia GTX1050'], 
'UWU131HD': ['Dell', 15.6, '8GB', 'DD', '1T', 'AMD Ryzen 3', 'Nvidia GTX1050'], 
} 

stock = {"8475HD": [387990,10], "2175HD": [327990,4], "JjfFHD": [424990,1],
'fgdxFHD': [664990,21], "123FHD": [290890,32], "342FHD2": [444990,7],
'GF75HD': [749990,2], 'UWU131HD': [349990,1], 'FS1230HD': [249990,0],
}




while True:
    print("""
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
        preciomin=int(input("inrese precio min: "))
        if preciomin <= 0:
            print("Debe ingresar valores enteros!!")
        else:
            preciomax=int(input("Ingrese precio maximo: "))
            if preciomax > 800000:
                print("No hay notebooks en ese rango de precios. ")
            else:
                break
        print("")

    

    

    if marca == "HP":
        print(len(productos['8475HD'],productos['fgdxFHD']))
    elif marca == "LENOVO":
        print(len(productos['2175HD'],productos['123FHD'],productos['342FHD']))
    elif marca == "ASUS":
         print(len(productos['JjfFHD'],productos['GF75HD']))
    elif marca == "DELL":
         print(productos['UWU131HD'])