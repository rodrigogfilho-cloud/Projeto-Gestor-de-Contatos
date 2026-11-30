import flet as ft
from src.models.tb_usuario_model import Usuario


class CadastroUsuarioView(ft.View):
    def __init__(self, pagina:ft.Page):
        super().__init__()
        self.pagina = pagina

        self.route = "/cadastro"
        self.bgcolor="#b8b8b8"
        self.vertical_alignment="center"
        self.horizontal_alignment="center"
        

        