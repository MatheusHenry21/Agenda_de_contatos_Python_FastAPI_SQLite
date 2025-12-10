#gerenciador

from fastapi import HTTPException

import contatoMolde
from contatoMolde import Contato
from data.dbCreate import criar_banco
from data.dao import add, listar, atualizar, deletar, buscar_nome, buscar_id, atualizar_fav
from data.dao import existencia_id, existencia_nome

def error_code_404(contatos):
    if not contatos:
        raise HTTPException(
            status_code=404,
            detail= "Não há nenhum contato nessa agenda!"
        )
    return contatos

def id_error_code_404(id):
    if not existencia_id(id):
        raise HTTPException(
            status_code=404,
            detail="Índice não encontrado"
        )

class GerenciadorDeContatos:
    def __init__(self):
        criar_banco()

    def add_contato(self, nome, celular, endereco):
        celularT = Contato.numeroCelular(celular)
        if not endereco:
            endereco = "NÃO INFORMADO"
        novoContato = Contato(nome, celularT, endereco)
        add(novoContato.nome, novoContato.celular, novoContato.endereco)
        return f"contato '{nome}' foi adicionado com sucesso!"

    def listar_contatos(self):
        contatos = listar()
        error_code_404(contatos) 

        lista = []
        for totais in contatos:
            contato = contatoMolde.ContatoListar(
                totais[0],
                totais[1],
                totais[2],
                totais[3],
                totais[4])
            lista.append(contato)
        return lista

    def atualizar_contatos(self, id, nome, celular, endereco):
        contatoAtual = buscar_id(id)
        if not contatoAtual:
            raise HTTPException(status_code=404,
                                detail="Contato não encontrado"
                                )
        contatoAtual = contatoAtual[0]
        if not nome:
            nome = contatoAtual[1]
        if not celular:
            celularT = contatoAtual[2]
        else:
            celularT = Contato.numeroCelular(celular)
        if not endereco:
            endereco = contatoAtual[3]
        atualizar(id, nome, celularT, endereco)
        return "Contato atualizado com sucesso"

    def remover_contatos(self, id):
        id_error_code_404(id)
        
        deletar(id)
        return "O contato foi excluído com sucesso!"
        
    def favoritar_contato(self, id):
        situacao = buscar_id(id)
        if not situacao:
            raise HTTPException(404, "Contato não encontrado")
        situacao = situacao[0]
        fav = not bool(situacao[4])
        atualizar_fav(id, fav)
        return f"O contato atualizado."

    def buscar_por_nome(self, nome):
        contato = buscar_nome(nome)
        if not contato:
            raise HTTPException(
                status_code=404,
                detail="Contato não encontrado"
            )

        contato_fmt=[]
        for c in contato:
            contato_fmt.append(
                contatoMolde.ContatoListar(c[0], c[1], c[2], c[3], c[4])
            )
        return contato_fmt