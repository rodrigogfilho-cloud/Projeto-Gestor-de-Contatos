import flet as ft
from src.models.tb_contatos_model import Contato

class TodosOsContatos(ft.View):
    def __init__(self, pagina:ft.Page):
        super().__init__()

        self.pagina = pagina

        dados_usuario = pagina.session.store.get("usuario_logado")  
        self.id_usuario = dados_usuario.get("id_usuario") # Serve para o id do usuario ser salvo, deixando sem a necessidade de o usuario preencher um campo com o id dele

        # IMG

        img = ft.Image(src="./src/img/img-todos-contatos.png",
                       height=200,
                       width=200)
        
        
        self.route = "/todos_contatos"
        self.bgcolor = "#cac8c8"
        self.vertical_alignment="center"
        self.horizontal_alignment="center"

        self.lista_de_contatos = []

        coluna_lista = ft.Column(controls=(self.lista_de_contatos),
                                        height=700,
                                        horizontal_alignment="center",
                                       
                                        scroll=ft.ScrollMode.ADAPTIVE)
        coluna_geral = ft.Column(controls=[img,
                                           coluna_lista],
                                           horizontal_alignment="center",
                                            )

        container = ft.Container(content=coluna_geral,
                                 bgcolor="#e7e6e6",
                                height= 800,
                                width=1700,
                                padding=30,
                                border_radius=50,
                                shadow=ft.BoxShadow(
                                 blur_radius=15,
                                 blur_style=ft.BlurStyle.OUTER,))

        self.atualizar_lista_contatos()

        self.controls = [container]

    
   
    def atualizar_lista_contatos(self):
            contatos = Contato().recuperar_lista(self.id_usuario)
            for contato in contatos:
                nome_contato = contato.get("nome_contato")
                texto1 = ft.Text(value=nome_contato,
                                 color="#000000",
                                 weight="BOLD",
                                 size=15)
                telefone = contato.get("telefone")
                texto2 = ft.Text(value=telefone,
                                 color="#000000",
                                 weight="BOLD",
                                 size=15)
                email = contato.get("email")
                texto3 = ft.Text(value=email,
                                 color="#000000",
                                 weight="BOLD",
                                 size=15)
                morada = contato.get("morada")
                texto4 = ft.Text(value=morada,
                                 color="#000000",
                                 weight="BOLD",
                                 size=15)
                texto5 = ft.Text(value="-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------",
                                 color="#000000",
                                weight="BOLD",
                                 )
                
                
                linha = ft.Row(controls=[texto1,
                                         texto2,
                                         texto3,
                                         texto4,],
                                         margin=10,
                               alignment="CENTER",
                             )

                coluna = ft.Column (controls=[linha, texto5],
                                    alignment="center")
                self.lista_de_contatos.append(coluna)
    
            self.pagina.update()
