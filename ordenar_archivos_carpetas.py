import os
import shutil

#Ruta donde estan los archivos a ordenar
ruta = r"C:\Users\FACS\Documents"

#Crear carpetas destino si no existen

tipos = ["Imagenes","Documentos","Videos","Musica","Comprimidos","Documentos_txt","PDF"]

for carpeta in tipos:
    ruta_carpeta=os.path.join(ruta, carpeta)
    if not os.path.exists(ruta_carpeta):
        os.makedirs(ruta_carpeta) 

for archivo in os.listdir(ruta):

    if archivo.endswith("jpg") or archivo.endswith("png"):
        shutil.move(os.path.join(ruta, archivo), os.path.join(ruta, "Imagenes",archivo) )
    
    elif archivo.endswith(".pdf"):
        shutil.move(os.path.join(ruta,archivo), os.path.join(ruta,"PDF",archivo))

    elif archivo.endswith(".mp4"):
        shutil.move(os.path.join(ruta,archivo), os.path.join(ruta,"Videos",archivo))

    
    elif archivo.endswith(".mp3"):
        shutil.move(os.path.join(ruta,archivo), os.path.join(ruta,"Musica",archivo))

    elif archivo.endswith(".docx"):
        shutil.move(os.path.join(ruta,archivo), os.path.join(ruta,"Documentos",archivo))
    
    

