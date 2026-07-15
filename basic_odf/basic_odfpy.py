from odf import load
from odf.opendocument import load, OpenDocument, OpenDocumentText
import csv, sys, os

class ColunaInexistenteNoArquivoCsv(Exception):
    def __init__(self, coluna_inexistente : str):
        self.coluna_inexistente = coluna_inexistente


def altera_conteudo(elemento, data):
    if hasattr(elemento,'data'):
        for chave,valor in data.items():
            elemento.data = elemento.data.replace(chave, valor)
    elif hasattr(elemento,'childNodes'):
        for elemento in elemento.childNodes:
            altera_conteudo(elemento, data)


def testa_conteudo_alterado(nome_saida):
    documento = load(nome_saida)
    for elemento in documento.text.childNodes:
        str_elemento = str(elemento)
        if "NOME" in str_elemento or "IDADE" in str_elemento or 'TELEFONE' in str_elemento:
            raise Exception("testa_altera_conteudo: não deu certo")


def gera_novo_documento(template_name, dados, output_name):
    template = load(template_name)
    altera_conteudo(template.text, dados)
    template.save(output_name)


def get_dict_from_csv(caminho : str, colunas_para_validar = []):
    with open(caminho,"r") as csvfile:
        leitor = csv.reader(csvfile, delimiter=',')
        cabecalho = next(leitor)

        #Verifica existência de colunas
        for coluna in colunas_para_validar:
            if not coluna in cabecalho:
                raise ColunaInexistenteNoArquivoCsv(coluna)

        dados = []
        for line in leitor:
            dados.append(dict(zip(cabecalho,line)))

        return dados


def validar_entradas():
    if  len(sys.argv) >= 2 and sys.argv[1].split(".")[1] != "odt" or \
        len(sys.argv) >= 3 and sys.argv[2].split(".")[1] != "csv":
        raise ValueError


def main():
    try:
        validar_entradas()

        nome_do_template       = sys.argv[1] if len(sys.argv) >= 2 else "template.odt"
        nome_do_csv            = sys.argv[2] if len(sys.argv) >= 3 else "data.csv"
        coluna_nome_arq_gerado = sys.argv[3] if len(sys.argv) >= 4 else "NOME"

        objetos = get_dict_from_csv(nome_do_csv)

        for objeto in objetos:
            nome_saida = objeto[coluna_nome_arq_gerado]+".odt"
            gera_novo_documento(nome_do_template, objeto, nome_saida)
            print(f'documento{nome_saida} gerado com sucesso!')

        print(f'{len(objetos)} gerados com sucesso!!')


    except ValueError:
        print(f"utilize este script no seguinte padrão:\n"
              f"python {os.path.basename(__file__)} nome_do_template.odt nome_do_csv.csv COLUNA_NOME_ARQUIVOS_GERADOS\n\n")

        print("Caso omita os parâmetros, o padrão é:\n"
              f"python {os.path.basename(__file__)} template.odt data.csv NOME\n\n")

        print("DICA: Não use caracteres especiais nos campos a serem modificados dentro do template")

    except FileNotFoundError as erro:
        print(f"Desculpe não encontrei o arquivo {erro.filename}")
    except ColunaInexistenteNoArquivoCsv as erro:
        print(f"Faltou a coluna '{erro.coluna_inexistente}'  nos dados:")
    except Exception as erro:
        print(f"erro desconhecido: {erro}")


if __name__ == "__main__":
    main()