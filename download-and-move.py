# Importa o módulo time, que permite trabalhar com tempo.
# Neste código, será utilizado para criar pausas na execução.
import time

# Importa o módulo random, que permite gerar números aleatórios.
import random

# Importa o módulo os, que permite interagir com o sistema operacional.
# Será utilizado para trabalhar com arquivos, pastas e caminhos.
import os

# Importa o módulo shutil, que permite copiar, mover
# e excluir arquivos e diretórios.
import shutil


# Importa a classe Observer da biblioteca Watchdog.
# Observer significa "observador".
# É responsável por monitorar alterações em uma pasta.
from watchdog.observers import Observer

# Importa a classe responsável por gerenciar eventos
# relacionados aos arquivos e diretórios.
from watchdog.events import FileSystemEventHandler


# Guarda o caminho da pasta de origem dos arquivos.
# Neste caso, será monitorada a pasta Downloads.
from_dir = "C:/Users/marci/Downloads"

# Guarda o caminho da pasta de destino dos arquivos organizados.
to_dir = "C:/Users/marci/Desktop/Esudos/Programação/Arquivos_Baixados"


# Cria um dicionário que relaciona categorias de arquivos
# com suas respectivas extensões.
# Cada chave representa o nome de uma pasta.
# Cada valor representa uma lista de extensões permitidas.
dir_tree = {

    # Arquivos de imagem.
    "Image_Files": [".gif",".png",".jpg",".jpeg",".jfif",".webp"],

    # Arquivos de vídeo.
    "Video_Files": [".mpg",".mp2",".mpeg",".mpv",".mp4",".m4p",".avi",".mov"],

    # Arquivos de documentos.
    "Documents_Files": [".ppt",".pdf",".doc",".xls",".csv",".txt",".pptx",".xlsx",".docx"],

    # Arquivos de instalação e executáveis.
    "Setup_Files": [".exe", ".bin", ".cmd", ".msi", ".dmg"]
}


# Cria uma classe responsável por gerenciar a movimentação dos arquivos.
# Essa classe herda as funcionalidades de FileSystemEventHandler.
# Dessa forma, consegue responder aos eventos detectados pelo Watchdog.
class FileMovementHandler(FileSystemEventHandler):

    # Cria um método que será executado automaticamente
    # quando um novo arquivo ou diretório for criado na pasta monitorada.
    # self = representa a própria instância da classe.
    # event = contém as informações sobre o evento detectado.
    def on_created(self, event):

        # Mostraria as informações do evento no terminal (está desativado).
        # print(event)

        # Separa o caminho do elemento criado em raiz e extensão.
        # event.src_path = caminho completo do arquivo ou pasta criada.
        # name = caminho sem a extensão.
        # extension = extensão do arquivo, incluindo o ponto.
        name, extension = os.path.splitext(event.src_path)

        # Percorre todas as chaves e valores do dicionário dir_tree.
        # items() permite acessar a chave e o valor simultaneamente.
        # key = nome da categoria (pasta).
        # value = lista de extensões daquela categoria.
        for key, value in dir_tree.items():

            # Verifica se a extensão do arquivo pertence à categoria atual.
            if extension in value:

                # Pega somente o nome do arquivo, sem o caminho completo.
                # basename() retorna a última parte de um caminho.
                file_name = os.path.basename(event.src_path)

                # Mostra no terminal o nome do arquivo identificado.
                print("Baixado", file_name)


                # Monta o caminho completo do arquivo de origem.
                path1 = from_dir + "/" + file_name

                # Monta o caminho da pasta correspondente à categoria.
                path2 = to_dir + "/" + key

                # Monta o caminho completo que o arquivo terá no destino.
                path3 = to_dir + "/" + key + "/" + file_name


                # Pausa a execução durante 1 segundo.
                # Essa pausa dá um pequeno tempo para o arquivo
                # ficar disponível antes de ser movimentado.
                time.sleep(1)


                # Verifica se a pasta de destino já existe.
                if os.path.exists(path2):

                    # Informa que o diretório foi encontrado.
                    print("Diretório Existe...")

                    # Pausa a execução durante 1 segundo.
                    time.sleep(1)


                    # Verifica se já existe um arquivo com o mesmo nome
                    # dentro da pasta de destino.
                    if os.path.exists(path3):

                        # Informa que já existe um arquivo com esse nome.
                        print("Arquivo existente em " + key + ".....")

                        # Informa que o novo arquivo será renomeado.
                        print("Renomeando arquivo " + file_name + ".....")


                        # Cria um novo nome para o arquivo.
                        # splitext(file_name)[0] = nome sem a extensão.
                        # randint(0,999) = gera um número aleatório de 0 a 999.
                        # str() = converte o número em texto.
                        # splitext(file_name)[1] = extensão original.
                        new_file_name = os.path.splitext(file_name)[0] + str(random.randint(0,999)) + os.path.splitext(file_name)[1]

                        # Monta o caminho de destino utilizando o novo nome.
                        path4 = to_dir + "/" + key + "/" + new_file_name

                        # Informa que o arquivo será movimentado.
                        print("Movendo " + file_name + ".....")


                        # Move o arquivo da pasta de origem para o destino,
                        # utilizando o novo nome para evitar duplicidade.
                        # Movendo de path1 --> path4
                        shutil.move(path1,path4)

                        # Pausa a execução durante 1 segundo.
                        time.sleep(1)


                    # Executa este bloco quando a pasta existe,
                    # mas não existe um arquivo com o mesmo nome.
                    else:

                        # Tenta criar a pasta de destino.
                        # ATENÇÃO: a pasta já existe neste bloco,
                        # portanto essa linha pode provocar um erro.
                        os.makedirs(path2)

                        # Informa que o arquivo será movimentado.
                        print("Movendo " + file_name + ".....")

                        # Move o arquivo mantendo seu nome original.
                        shutil.move(path1,path3)

                        # Pausa a execução durante 1 segundo.
                        time.sleep(1)


                # Executa este bloco quando a pasta de destino não existe.
                else:

                    # Informa que um novo diretório será criado.
                    print("Criando Diretório...")

                    # Cria a pasta correspondente à categoria do arquivo.
                    # makedirs() também cria diretórios intermediários,
                    # caso eles não existam.
                    os.makedirs(path2)

                    # Informa que o arquivo será movimentado.
                    print("Movendo " + file_name + ".....")

                    # Move o arquivo para a pasta que acabou de ser criada.
                    shutil.move(path1,path3)

                    # Pausa a execução durante 1 segundo.
                    time.sleep(1)


# Cria uma instância da classe FileMovementHandler.
# Essa instância será responsável por tratar os eventos detectados.
event_handler = FileMovementHandler()


# Cria uma instância da classe Observer.
# O observador será responsável por monitorar a pasta Downloads.
observer = Observer()


# Configura o monitoramento da pasta de origem.
# event_handler = responsável por tratar os eventos detectados.
# from_dir = caminho da pasta que será monitorada.
# recursive=True = também monitora todas as subpastas.
observer.schedule(event_handler, from_dir, recursive=True)


# Inicia o monitoramento da pasta.
# A partir deste momento, o Observer começa a detectar alterações.
observer.start()


# Cria um bloco try para executar o código
# e permitir o tratamento de possíveis exceções.
try:

    # Mantém o programa em execução continuamente.
    while True:

        # Pausa a execução durante 2 segundos a cada repetição.
        time.sleep(2)

        # Informa que o programa continua em funcionamento.
        print("executando...")


# Captura a interrupção realizada pelo usuário.
# KeyboardInterrupt normalmente acontece ao pressionar Ctrl + C.
except KeyboardInterrupt:

    # Informa que o programa foi interrompido.
    print("Interrompido!")

    # Solicita o encerramento do monitoramento da pasta.
    observer.stop()