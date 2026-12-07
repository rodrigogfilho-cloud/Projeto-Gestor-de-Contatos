import flet as ft
from src.models.tb_usuario_model import Usuario


class CadastroUsuarioView(ft.View):
    def __init__(self, pagina:ft.Page):
        super().__init__()
        self.pagina = pagina

        self.route = "/cadastro"
        self.bgcolor="#cac8c8"
        self.vertical_alignment="center"
        self.horizontal_alignment="center"
        
                # LOGO
        
        logo = ft.Image(
                    src="./src/img/img-tela-de-cadastro.png",
                    width=300,
                    height=200,
                    border_radius=150
                )
        
                # CAMPOS
        
        self.campo_login = ft.TextField(
                    label='Usuário',
                    value='',
                    bgcolor="transparent", 
                    color="#000000",
                )
        
        self.campo_senha = ft.TextField(
                            label='Crie uma senha',
                            value='',
                            bgcolor="transparent", 
                            color="#000000",
                            password=True,
                            can_reveal_password=True
                        )
        
                # TEXTOS
        
        txt_cadastro = ft.Text(value="Já possui uma conta?",
                                    weight="BOLD",
                                    bgcolor="transparent",
                                    color="#000000")
        
                # BOTÕES
        
        botao_cadastro = ft.Button(content=ft.Text("Cadastrar-se",
                                                        weight="BOLD",
                                                        color="#ffffff"),
                                                        bgcolor="#383838",
                                                        height=40,
                                                        width=180,
                                                        on_click=self.cadastrar)
                                                        
        
                
                
        botao_para_login = ft.Button(content=ft.Text("Login",weight="BOLD"),
                                           bgcolor="transparent", 
                                           elevation=0,
                                            color="#125DE7",
                                            height=40,
                                            on_click=self.ir_para_login
                                            
                                            
                                         
                                                                                )
        
                # COLUNAS E LINHAS
        
        linha_login = ft.Row(controls=[txt_cadastro,botao_para_login],
                                        alignment="center")
        
        coluna_geral = ft.Column(controls=[logo, 
                                                   self.campo_login,
                                                   self.campo_senha,
                                                   botao_cadastro,
                                                   linha_login],
                                                   horizontal_alignment="center",
                                                   alignment="center"
                                                   
                                                  )
        
        container_cadastro = ft.Container(content=coluna_geral,
                                               bgcolor="#e7e6e6",
                                               height= 500,
                                               width=350,
                                               border_radius=50,
                                               shadow=ft.BoxShadow(
                                                blur_radius=15,
                                                blur_style=ft.BlurStyle.OUTER,
                                              
                                              ))
        
            
            
        
        self.controls = [
                    container_cadastro
        ]

        # DEF´S

    def cadastrar (self):
        usuario = self.campo_login.value
        senha = self.campo_senha.value

        if usuario == "" or senha == "":
            self.pagina.show_dialog(ft.SnackBar(content=ft.Text(value="É necessário preencher os campos",
                                                                            color="#FFFFFF",
                                                                             weight="BOLD", 
                                                                             text_align="center"),bgcolor="#fce51c",
                                                                             ))
            return

        # SNACKBAR MOSTRANDO QUE O USUÁRIO FOI CADASTRADO

        resultado = Usuario().cadastrar(usuario,senha)

        if resultado:
            self.campo_login.value =""
            self.campo_senha.value =""
            self.pagina.show_dialog(ft.SnackBar(content=ft.Text(value=f"Cadastrado efetuado",
                                                                color="#FFFFFF",
                                                                 weight="BOLD", 
                                                                 text_align="center"),bgcolor="#158000",
                                                                 ))
        else: 
            self.campo_login.value =""
            self.campo_senha.value =""
            self.pagina.show_dialog(ft.SnackBar(content=ft.Text(value="Erro em tentar se cadastrar",
                                                                color="#FFFFFF",
                                                                weight="BOLD",
                                                                text_align="center"), bgcolor="#fa5151"))

    async def ir_para_login(self):
        await self.pagina.push_route("/login")    