import time
import random
import os
import shutil

from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

# Adição do caminho da pasta "Downloads"
from_dir = "C:/Users/marci/Downloads"

# Pasta de destino - caminho da nova pasta + /Arquivos_Baixados
to_dir = "C:/Users/marci/Desktop/Esudos/Programação/Arquivos_Baixados"

dir_tree = {
    "Image_Files": [".gif",".png",".jpg",".jpeg",".jfif",".webp"],
    "Video_Files": [".mpg",".mp2",".mpeg",".mpv",".mp4",".m4p",".avi",".mov"],
    "Documents_Files": [".ppt",".pdf",".doc",".xls",".csv",".txt",".pptx",".xlsx",".docx"],
    "Setup_Files": [".exe", ".bin", ".cmd", ".msi", ".dmg"]
}

# Classe Gerenciadora de Eventos
class FileMovementHandler(FileSystemEventHandler):
    # Código para gerenciar o evento de criação de um novo arquivo no diretório
    def on_created(self, event):
        # print(event)
        name, extension = os.path.splitext(event.src_path)
        for key, value in dir_tree.items():
            if extension in value:
                file_name = os.path.basename(event.src_path)
                print("Baixado", file_name)

                path1 = from_dir + "/" + file_name
                path2 = to_dir + "/" + key
                path3 = to_dir + "/" + key + "/" + file_name

                time.sleep(1)

                if os.path.exists(path2):
                    print("Diretório Existe...")
                    time.sleep(1)

                    if os.path.exists(path3):
                        print("Arquivo existente em " + key + ".....")
                        print("Renomeando arquivo " + file_name + ".....")
                        new_file_name = os.path.splitext(file_name)[0] + str(random.randint(0,999)) + os.path.splitext(file_name)[1]
                        path4 = to_dir + "/" + key + "/" + new_file_name
                        print("Movendo " + file_name + ".....")

                        # Movendo de path1 --> path4
                        shutil.move(path1,path4)

                        time.sleep(1)

                    else:
                        os.makedirs(path2)
                        print("Movendo " + file_name + ".....")
                        shutil.move(path1,path3)

                        time.sleep(1)

                else:
                    print("Criando Diretório...")
                    os.makedirs(path2)
                    print("Movendo " + file_name + ".....")
                    shutil.move(path1,path3)

                    time.sleep(1)
                    
                    
# Inicialização da Classe Gerenciadora de Eventos
event_handler = FileMovementHandler()

# Inicialização do Observer
observer = Observer()

# Agendamento do Observer
observer.schedule(event_handler, from_dir, recursive=True)

# Início do Observer
observer.start()

try:
    while True:
        time.sleep(2)
        print("executando...")
except KeyboardInterrupt:
    print("Interrompido!")
    observer.stop()