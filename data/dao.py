from data.dbCreate import resgatar

def add(nome, celular, endereco):
    db = resgatar()
    sql = db.cursor()
    sql.execute('''
        INSERT INTO contatos(nome, celular, endereco, favorito)
        VALUES(?, ?, ?, 0)
        ''',(nome, celular, endereco)
        )
    db.commit()
    db.close()

def listar():
    db = resgatar()
    sql = db.cursor()
    sql.execute('''
            SELECT * FROM contatos
            ORDER BY nome;
        ''')
    dados = sql.fetchall()
    db.close()
    return dados

def atualizar(id, nome, celular, endereco):
    db = resgatar()
    sql = db.cursor()
    sql.execute('''
        UPDATE contatos
        SET nome=?, celular=?, endereco=?
        WHERE id=?
    ''', (nome, celular, endereco, id))
    db.commit()
    db.close()

def deletar(id):
    db = resgatar()
    sql = db.cursor()
    sql.execute('''
        DELETE FROM contatos WHERE id=?
    ''',(id,))
    db.commit()
    db.close()

def atualizar_fav(id, fav):
    db = resgatar()
    sql = db.cursor()
    sql.execute('''
        UPDATE contatos
        SET favorito=?
        WHERE id=?
    ''',(fav, id))
    db.commit()
    db.close()

def buscar_nome(nome):
    db = resgatar()
    sql = db.cursor()
    sql.execute('''
        SELECT * FROM contatos WHERE nome=?
    ''',(nome,))
    dados = sql.fetchall()
    db.close()
    return dados

def buscar_id(id):
    db = resgatar()
    sql = db.cursor()
    sql.execute('''
        SELECT * FROM contatos WHERE id=?;
    ''',(id,))
    dados = sql.fetchall()
    db.close()
    return dados

def existencia_id(id):
    db = resgatar()
    sql = db.cursor()
    sql.execute('''
        SELECT CASE
            WHEN EXISTS(
                SELECT 1
                FROM contatos
                WHERE id=?
                )
                THEN 1
                ELSE 0
                END
            ;''', (id,)
        )
    dados = sql.fetchone()[0]
    db.close()
    return dados

def existencia_nome(nome):
    db = resgatar()
    sql = db.cursor()
    sql.execute('''
        SELECT CASE
            WHEN EXISTS(
                SELECT 1
                FROM contatos
                WHERE nome=?
            )
            THEN 1
            ELSE 0
            END;''', (nome,)
            )
    dados = sql.fetchone()[0]
    db.close()
    return dados