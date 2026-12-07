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

        self.campo_login = ft.TextField(
            label='Usuário | Login',
            value='',
            bgcolor="transparent", 
            color="#000000",
        )

        self.campo_senha = ft.TextField(
                    label='Senha',
                    value='',
                    bgcolor="transparent", 
                    color="#000000",
                    password=True,
                    can_reveal_password=True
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
                                                width=180,
                                                on_click=self.entrar)
                                                

        
        
        botao_para_cadastrar = ft.Button(content=ft.Text("Cadastre-se",weight="BOLD"),
                                   bgcolor="transparent", 
                                   elevation=0,
                                    color="#125DE7",
                                    height=40,
                                    on_click=self.ir_para_cadastro
                                    
                                    
                                 
                                                                        )

        # COLUNAS E LINHAS

        linha_cadastro = ft.Row(controls=[txt_cadastro,botao_para_cadastrar],
                                alignment="center")

        coluna_geral = ft.Column(controls=[logo, 
                                           self.campo_login,
                                           self.campo_senha,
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

        # DEF´S

    async def entrar (self):
        usuario = self.campo_login.value
        senha = self.campo_senha.value
                            
        if usuario == "" or senha == "":
            self.pagina.show_dialog(ft.SnackBar(content=ft.Text(value="É necessário preencher os campos",
            color="#FFFFFF",
            weight="BOLD", 
            text_align="center"),bgcolor="#fce51c",
                ))
            return

        resultado = Usuario().verificar(usuario,senha)

        if resultado:
              self.campo_login.value = ""
              self.campo_senha.value = ""
              self.pagina.session.store.set("usuario_logado",resultado)
              await self.pagina.push_route("/inicial")

        else:
            self.campo_login.value = ""
            self.campo_senha.value = ""
            self.pagina.show_dialog(ft.SnackBar(content=ft.Text(value="LOGIN OU SENHA INCORRETO",
                                  color="#FFFFFF",
                                  weight="BOLD", 
                                  text_align="center"),bgcolor="#d41e1e",
                                      ))
    async def ir_para_cadastro (self):
            await self.pagina.push_route("/cadastro")