from fastapi import FastAPI
from pydantic import BaseModel, Field, validator
from typing import Optional
from gerenciador import GerenciadorDeContatos as maneger

app = FastAPI()


class CriarContato(BaseModel):
    nome: str = Field(..., min_length=1)
    celular: str = Field(..., min_length=10, max_length=11)
    endereco: Optional[str] = None

    @validator("celular", pre=True)
    def validar_none_celular_criar(cls, v):
        if v is None or v == "":
            raise ValueError("Celular é obrigatório")
        if not v.isdigit():
            raise ValueError("Celular deve conter apenas números")
        return v
        
    @validator("endereco", pre=True)
    def validar_none_endereco_criar(cls, v):
        if v == "":
            return None
        return v


class AtualizarContato(BaseModel):
    id: int = Field(..., ge=1)
    nome: Optional[str] = Field(None, min_length=1)
    celular: Optional[str] = Field(None, min_length=10, max_length=11)
    endereco: Optional[str] = None

    @validator("nome", pre=True)
    def validar_none_nome_atualizar(cls, nome):
        if nome == "":
            return None
        return nome
    @validator("celular", pre=True)
    def validar_none_celular_atualizar(cls, celular):
        if celular is None or celular == "":
            return None
        if not celular.isdigit():
            raise ValueError("Celular deve conter apenas números")
        return celular
    @validator("endereco", pre=True)
    def validar_none_endereco_atualizar(cls, endereco):
        if endereco == "":
            return None
        return endereco

class Id(BaseModel):
    id: int = Field(..., ge=1)


agenda = maneger()

@app.post("/adiciona_contato")
def adicionar(contato: CriarContato):
    return {"msg": "Cliente adicionado", "dados":
            agenda.add_contato(
                contato.nome,
                contato.celular,
                contato.endereco
                )}

@app.get("/lista_contatos")
def listar():
    return {"msg": "Lista", "dados":
            agenda.listar_contatos()
            }

@app.put("/atualiza_contatos")
def atualizar(contato: AtualizarContato):
    return {"msg": "Cliente atualizado",
            "dados": agenda.atualizar_contatos(
            contato.id,
            contato.nome,
            contato.celular,
            contato.endereco
            )}

@app.delete("/deleta_contato")
def deletar(id: Id):
    return {"msg": agenda.remover_contatos(id.id)}

@app.put("/favorita_contato")
def favoritar(id: Id):
    return {"msg": agenda.favoritar_contato(id.id)}
                
@app.get("/busca_por_nome")
def buscar_nome(nome: str):
    return {"msg": "Cliente atualizado",
            "dados": agenda.buscar_por_nome(nome)}