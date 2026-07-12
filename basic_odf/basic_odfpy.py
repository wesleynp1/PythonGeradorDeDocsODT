from odf import load
from odf.opendocument import load, OpenDocument, OpenDocumentText
import csv

def altera_conteudo(elemento, data):
    if hasattr(elemento,'data'):
        for chave,valor in data.items():
            elemento.data = elemento.data.replace(chave, valor)
    elif hasattr(elemento,'childNodes'):
        for elemento in elemento.childNodes:
            altera_conteudo(elemento, data)


def gera_novo_documento(template_name, dados, output_name):
    template = load(template_name)
    altera_conteudo(template.text, dados)
    template.save(output_name)


def testa_conteudo_alterado(nome_saida):
    documento = load(nome_saida)
    for elemento in documento.text.childNodes:
        str_elemento = str(elemento)
        if "NOME" in str_elemento or "IDADE" in str_elemento or 'TELEFONE' in str_elemento:
            raise Exception("testa_altera_conteudo: não deu certo")


def read_csv(caminho : str):
    with open(caminho,"r") as csvfile:
        leitor = csv.reader(csvfile, delimiter=',')
        cabecalho = next(leitor)
        dados = []
        for line in leitor:
            dados.append(dict(zip(cabecalho,line)))

        return dados


def main():
    for objeto in read_csv("basic_odf/dados_example.csv"):
        nome_saida = objeto["NOME"]+".odt"
        gera_novo_documento('basic_odf/template.odt', objeto, nome_saida)
        testa_conteudo_alterado(nome_saida)


if __name__ == "__main__":
    main()