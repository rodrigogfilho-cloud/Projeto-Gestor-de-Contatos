import flet as ft
from src.models.tb_contatos_model import Contato

class TodosOsContatos(ft.View):
    def __init__(self, pagina:ft.Page):
        super().__init__()

        self.pagina = pagina

        dados_usuario = pagina.session.store.get("usuario_logado")  
        self.id_usuario = dados_usuario.get("id_usuario") # Serve para o id do usuario ser salvo, deixando sem a necessidade de o usuario preencher um campo com o id dele
        
        
        self.route = "/todos_contatos"
        self.bgcolor = "#cac8c8"
        self.vertical_alignment="center"
        self.horizontal_alignment="center"

        self.lista_de_contatos = []
