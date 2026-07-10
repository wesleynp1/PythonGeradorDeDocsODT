from odf import load
from odf.opendocument import load, OpenDocument, OpenDocumentText
from odf import text

def _alteraConteudo(elemento,data):
    if hasattr(elemento,'data'):
        for chave,valor in data.items():
            elemento.data = elemento.data.replace(chave, valor)
    elif hasattr(elemento,'childNodes'):
        for elemento in elemento.childNodes:
            _alteraConteudo(elemento,data)

def geraNovoDocumento(template_name, dados, output_name):
    #Carrega
    template = load(template_name)

    #Altera
    _alteraConteudo(template.text,dados)

    #Salva
    template.save(output_name)

def testa_conteudo_alterado(nome_saida):
    documento = load(nome_saida)
    for elemento in documento.text.childNodes:
        str_elemento = str(elemento)
        if "NOME" in str_elemento or "IDADE" in str_elemento or 'TELEFONE' in str_elemento:
            raise Exception("testa_altera_conteudo: não deu certo")


nome_saida = "alterado.odt"
dados = {
    "NOME":"ana",
    "IDADE":"25",
    "TELEFONE":"21975658542"
}

geraNovoDocumento('basic_odf/template.odt', dados, nome_saida)
testa_conteudo_alterado(nome_saida)