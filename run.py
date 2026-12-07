from app import app, db
from app.models import Restaurante, Local


def criar_base_de_dados():
    """Cria as tabelas e, se estiverem vazias, insere os dados iniciais."""
    db.create_all()

    if Restaurante.query.count() == 0:
        db.session.add_all([
            Restaurante(nome="Pastéis de Belém", zona="Belém",
                        especialidade="Pastéis de Nata", preco="Barato"),
            Restaurante(nome="Taverna do Fado", zona="Alfama",
                        especialidade="Bacalhau e Fado", preco="Médio"),
            Restaurante(nome="Mercado do Peixe", zona="Cais do Sodré",
                        especialidade="Peixe Fresco e Marisco", preco="Caro"),
        ])

    if Local.query.count() == 0:
        db.session.add_all([
            Local(nome="Torre de Belém",
                  descricao="Construída no século XVI às margens do Rio Tejo, a Torre de Belém é um dos monumentos mais emblemáticos do estilo manuelino e simboliza a era das navegações portuguesas.",
                  imagem="https://upload.wikimedia.org/wikipedia/commons/thumb/f/fa/Bel%C3%A9m_Tower_in_Lisbon%2C_Portugal.jpg/330px-Bel%C3%A9m_Tower_in_Lisbon%2C_Portugal.jpg",
                  link="https://pt.wikipedia.org/wiki/Torre_de_Bel%C3%A9m"),
            Local(nome="Castelo de São Jorge",
                  descricao="Localizado numa das colinas mais altas de Lisboa, este castelo medieval oferece uma vista panorâmica incrível sobre toda a cidade e o Rio Tejo.",
                  imagem="https://upload.wikimedia.org/wikipedia/commons/thumb/1/17/Castelo_de_S%C3%A3o_Jorge_%2810251035013%29.jpg/330px-Castelo_de_S%C3%A3o_Jorge_%2810251035013%29.jpg",
                  link="https://pt.wikipedia.org/wiki/Castelo_de_S%C3%A3o_Jorge"),
            Local(nome="Bairro da Alfama",
                  descricao="O bairro mais antigo de Lisboa, famoso pelas ruas estreitas, varandas com roupa a secar e pelo som do Fado a ecoar pelas tavernas.",
                  imagem="https://upload.wikimedia.org/wikipedia/commons/thumb/c/c1/Alfama%2C_Lisboa_-_2010-09-09.jpg/250px-Alfama%2C_Lisboa_-_2010-09-09.jpg",
                  link="https://pt.wikipedia.org/wiki/Alfama"),
        ])

    db.session.commit()


if __name__ == '__main__':
    with app.app_context():
        criar_base_de_dados()
    app.run(debug=True)
