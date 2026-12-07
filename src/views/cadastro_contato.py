import flet as ft
from src.models.tb_contatos_model import Contato

class Contatos(ft.View):
    def __init__(self, pagina:ft.Page):
        super().__init__()

        self.pagina = pagina

        dados_usuario = pagina.session.store.get("usuario_logado")  
        self.id_usuario = dados_usuario.get("id_usuario") # Serve para o id do usuario ser salvo, deixando sem a necessidade de o usuario preencher um campo com o id dele
        
        
        self.route = "/contatos"
        self.bgcolor = "#cac8c8"
        self.vertical_alignment="center"
        self.horizontal_alignment="center"

        self.lista_de_contatos = []

        # IMAGEM

        imagem = ft.Image(src="./src/img/personagens-trocando-contato.png",
                          height=400,
                          width=400)

        # CAMPOS

        self.campo_nome_contato = ft.TextField(
                        label='Nome do contato',
                        value='',
                        bgcolor="transparent", 
                        color="#000000",
        )

        self.campo_telefone_contato = ft.TextField(
                                label='Telefone',
                                value='',
                                bgcolor="transparent", 
                                color="#000000",
                )

        self.campo_email_contato = ft.TextField(
                                label='Email',
                                value='',
                                bgcolor="transparent", 
                                color="#000000",
                )

        self.campo_morada_contato = ft.TextField(
                                label='Endereço',
                                value='',
                                bgcolor="transparent", 
                                color="#000000",
                )

        # BOTÃO

        botao_criar_contato = ft.Button(content=ft.Text("Criar contato",
                                                weight="BOLD",
                                                color="#ffffff"),
                                                bgcolor="#383838",
                                                height=40,
                                                width=180,
                                                on_click=self.adicionar)


        # COLUNAS / LINHAS

        coluna_geral = ft.Column(controls=[imagem,
                                           self.campo_nome_contato,
                                           self.campo_telefone_contato,
                                           self.campo_email_contato,
                                           self.campo_morada_contato,
                                           botao_criar_contato],
                                            horizontal_alignment="center",
                                            alignment="center",
                                            scroll=ft.ScrollMode.ADAPTIVE)

        coluna_lista_contatos = ft.Column(controls=(self.lista_de_contatos),
                                          height=700,
                                            horizontal_alignment="center",
                                            alignment="center",
                                            scroll=ft.ScrollMode.ADAPTIVE)

        linha_final = ft.Row(controls=[ft.Container(content=coluna_geral,
                                       bgcolor="#e7e6e6",
                                       height= 800,
                                       width=500,
                                       padding=30,
                                       border_radius=50,
                                       shadow=ft.BoxShadow(
                                        blur_radius=15,
                                        blur_style=ft.BlurStyle.OUTER,
                                        )),

                                        ft.Container(content=coluna_lista_contatos,
                                       bgcolor="#e7e6e6",
                                       height= 800,
                                       width=550,
                                       padding=30,
                                       border_radius=50,
                                       shadow=ft.BoxShadow(
                                        blur_radius=15,
                                        blur_style=ft.BlurStyle.OUTER,
                                        )) # Final da lista 
                                        ],
                            margin=40,
                            alignment="center",)

        # CONTAINER

        self.atualizar_lista_contatos()

        self.controls = (linha_final)

        # DEFS

    def adicionar (self):
        nome_contato = self.campo_nome_contato.value
        telefone = self.campo_telefone_contato.value
        email = self.campo_email_contato.value
        endereco = self.campo_morada_contato.value

        if nome_contato == "" or telefone == "" or email == "" or endereco == "":
            self.pagina.show_dialog(ft.SnackBar(content=ft.Text(value="É necessário preencher os campos",
                               color="#FFFFFF",
                               weight="BOLD", 
                               text_align="center"),bgcolor="#fce51c",
                                   ))
            return 

    

        if Contato().adicionar(self.id_usuario, nome_contato, telefone, email, endereco):
            self.pagina.show_dialog(ft.SnackBar(content=ft.Text(value="Contato adicionado ✔",
                                                                        color="#FFFFFF",
                                                                        weight="BOLD", 
                                                                        text_align="center"),bgcolor="#158000",

                                                                           ))
            
            self.pagina.update()
            self.lista_de_contatos.clear() 

        self.atualizar_lista_contatos()


    def atualizar_lista_contatos(self):
        contatos = Contato().recuperar_lista(self.id_usuario)
        for contato in contatos:
            nome_contato = contato.get("nome_contato")
            id_contato = contato.get("id_contato")
            favoritado = contato.get("favorito")
           

            texto = ft.Text(value=nome_contato)

            

            botao_delete = ft.FloatingActionButton(
                icon=ft.Icons.DELETE_OUTLINE,
                bgcolor="#6DB3EC",
                hover_color="#2265B3",
                width=50,
                height=50,
                on_click=lambda e, id_cont=id_contato: self.excluir(id_cont),
                key=id_contato,
            )

            botao_favorito = ft.FloatingActionButton(
                icon=ft.Icons.FAVORITE,
                 bgcolor="#e23131",
                hover_color="#0C700C",
                    width=50,
                     height=50,
                 on_click=lambda e,id_cont=id_contato: self.favoritar(id_cont),
            )   # lambda serve para criar uma funçao que só sera executada quando o botão for clicado, isso permite que o id_contato vá para a função de favoritar e ocorrer a alteração no banco de dados

            if favoritado == 1:
                botao_favorito.bgcolor = "#49b609"
                botao_favorito.hover_color = "#da6666"


            linha = ft.Row(
                controls=[botao_favorito, texto, botao_delete],
                alignment="CENTER",
            )
            self.lista_de_contatos.append(linha)

        self.pagina.update()

    def favoritar(self, id_contato):
        Contato().alternar_favorito(id_contato=id_contato)
        self.lista_de_contatos.clear()
        self.atualizar_lista_contatos()

        
    def excluir(self,excluir): # O parâmetro excluir serve para receber o identificador (ID) da categoria que você deseja apagar.
        Contato().excluir(id_contato=excluir) #Excluo o contato
        self.lista_de_contatos.clear() # Limpo lista
        self.atualizar_lista_contatos() # E chamo/atualizo a lista para chamar ela sem a categoria que eu removi

   