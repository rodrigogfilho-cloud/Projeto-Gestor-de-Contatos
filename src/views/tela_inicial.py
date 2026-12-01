import flet as ft

class Inicio(ft.View):
    def __init__(self, pagina:ft.Page):
        super().__init__()
        
        
        self.route = "/inicial"
        self.bgcolor = "#cac8c8"
        self.vertical_alignment="center"
        self.horizontal_alignment="center"

        imagem = ft.Image(src="./src/img/personagem-godoy-contatos.png",
                          height=300,
                          width=500)

        txt_primeiro = ft.Text(value="Conecte-se com o futuro na Godoy Contatos",
                               weight="BOLD",
                               size=43,
                               color="#152A9C",
                               margin=10,
                               text_align="center")

        txt_boas_vindas = ft.Text(value="Unimos a credibilidade de uma empresa renomada ao que há de mais avançado no topo da tecnologia para simplificar a sua rotina. Facilitar a sua vida é o que nos move e faz nosso dia cada vez melhor. Seja mutio bem-vindo!",
                                  size=20,
                                  color="#000000",
                                  text_align="center"
                                  )

        coluna_geral = ft.Column(controls=[imagem,
                                           txt_primeiro,
                                           txt_boas_vindas
        ],
        horizontal_alignment="center",
        alignment="center")

        container = ft.Container (content=coluna_geral,
                                       bgcolor="#e7e6e6",
                                       height= 600,
                                       width=1100,
                                       padding=30,
                                       border_radius=50,
                                       shadow=ft.BoxShadow(
                                        blur_radius=15,
                                        blur_style=ft.BlurStyle.OUTER,))

        self.controls = [container]