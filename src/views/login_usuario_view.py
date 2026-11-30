import flet as ft
from src.models.tb_usuario_model import Usuario

class LoginUsuarioView(ft.View):
    def __init__(self, pagina:ft.Page):
        super().__init__()
        self.pagina = pagina

    

        self.route = "/login"
        self.bgcolor="#cac8c8"
        self.vertical_alignment="center"
        self.horizontal_alignment="center"

        # LOGO

        logo = ft.Image(
            src="./src/img/logo-godoy-contatos.png",
            width=300,
            height=200,
            border_radius=150
        )

        # CAMPOS

        campo_login = ft.TextField(
            label='Usuário | LOGIN',
            value='',
            bgcolor="transparent", 
            color="#000000",
        )

        campo_senha = ft.TextField(
                    label='SENHA',
                    value='',
                    bgcolor="transparent", 
                    color="#000000",
                )

        # TEXTOS

        txt_cadastro = ft.Text(value="Não tem uma conta?",
                            weight="BOLD",
                            bgcolor="transparent",
                            color="#000000")

        # BOTÕES

        botao_login = ft.Button(content=ft.Text("Entrar",
                                                weight="BOLD",
                                                color="#ffffff"),
                                                bgcolor="#383838",
                                                height=40,
                                                width=180)
                                                

        
        
        botao_para_cadastrar = ft.Button(content=ft.Text("Cadastre-se",weight="BOLD"),
                                   bgcolor="transparent", 
                                   elevation=0,
                                    color="#000000",
                                    height=40,
                                    
                                    
                                 
                                                                        )

        # COLUNAS E LINHAS

        linha_cadastro = ft.Row(controls=[txt_cadastro,botao_para_cadastrar],
                                alignment="center")

        coluna_geral = ft.Column(controls=[logo, 
                                           campo_login,
                                           campo_senha,
                                           botao_login,
                                           linha_cadastro],
                                           horizontal_alignment="center",
                                           alignment="center"
                                           
                                          )

        container_login = ft.Container(content=coluna_geral,
                                       bgcolor="#e7e6e6",
                                       height= 500,
                                       width=350,
                                       border_radius=50,
                                       shadow=ft.BoxShadow(
                                        blur_radius=15,
                                        blur_style=ft.BlurStyle.OUTER,
                                      
                                      ))
    

        self.controls = [
            container_login
        ]
        