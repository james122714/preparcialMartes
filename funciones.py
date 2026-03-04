import random

def registrar_empleado(id,nombre,documento,contraseña):
    empleado={}
    empleado["id"]=id
    empleado["nombre"]=nombre
    empleado["documento"]=documento
    empleado["contraseña"]=contraseña
    return empleado


def acceder_plataforma(documento,documento_db,contraseña,contraseña_db):
    for intento in range(1,4):
        if documento==documento_db and contraseña==contraseña_db:
            print("✋welcome")
            return True
        else:
            print("❌datos incorrectos, intente de nuevo{intento}")
    return False

def simular_medicion(numero_medidas,rango,rango_inicial,rango_final):
    mediciones=[]
    for _ in range(numero_medidas):
        medida=random.randint(rango_inicial,rango_final)
        mediciones.append(medida)
    return mediciones

def calcular_promedio(mediciones):
    return sum(mediciones)/len(mediciones)

def clasificar_medida(promedio):
    if promedio >0 and promedio <=250:
        print("apagar sistema")
    elif promedio >250 and promedio<=400:
        print("ok")
    elif promedio>400:
        print("alarma")
    else:
        print("revisar sus medios")

