import flet as ft
from src.views.cadastro_usuario_view import CadastroUsuarioView
from src.views.login_usuario_view import LoginUsuarioView
from src.views.tela_inicial import Inicio
from src.views.cadastro_contato import Contatos
from src.views.todos_contatos_view import TodosOsContatos



def main(pagina:ft.Page):
    

    def navegacao(componente = None):
        item_clicado = componente.control.selected_index
        if item_clicado == 0:
            pagina.navigate('/inicial')
        elif item_clicado == 1:
            pagina.navigate('/contatos') # <--- Criar Views com o route com esse nome (view para tela de cadastrar/excluir contatos) CRIADO ✔✔✔
        elif item_clicado == 2:
            pagina.navigate('/todos_contatos') # <--- Criar Views com o route com esse nome (view para tela  que mostra os contatos)  
        elif item_clicado == 3:
            pagina.navigate('/favoritos') # <--- Criar Views com o route com esse nome (view para ver os contatos favoritos)
        elif item_clicado == 4:
            pagina.navigate('/login')

    barra_navegacao = ft.NavigationBar(destinations=[ ft.NavigationBarDestination(icon=ft.Icons.HOME_OUTLINED, 
                                        label="INICIO"),
            ft.NavigationBarDestination(icon=ft.Icons.PERSON_ADD_ALT_OUTLINED, 
                                                label="ADICIONAR CONTATOS"),
            ft.NavigationBarDestination(icon=ft.Icons.GROUP_OUTLINED,
                                                label="TODOS OS CONTATOS"),
            ft.NavigationBarDestination(icon=ft.Icons.FAVORITE_BORDER, 
                                                label="CONTATOS FAVORITADOS"),
            ft.NavigationBarDestination(icon=ft.Icons.EXIT_TO_APP, 
                                                label="SAIR",
                                                ),
                                                
                                                ],on_change=navegacao,
                                                bgcolor= "#ffffff",
                                            
       
    )

    def roteamento(e= None): 
        pagina.views.clear()
        

        if pagina.route == "/cadastro":
            tela_cadastro_usuario = CadastroUsuarioView(pagina)
            pagina.views.append(tela_cadastro_usuario)
        elif pagina.route == "/login":
            tela_login_usuario = LoginUsuarioView(pagina)
            pagina.views.append(tela_login_usuario)
        elif pagina.route == "/inicial":
            tela_inicial = Inicio(pagina)
            pagina.views.append(tela_inicial)
            tela_inicial.navigation_bar = barra_navegacao
        elif pagina.route == "/contatos":
            tela_adicionar_contato = Contatos(pagina)
            pagina.views.append(tela_adicionar_contato)
            tela_adicionar_contato.navigation_bar = barra_navegacao 
        elif pagina.route == "/todos_contatos":
            tela_contatos = TodosOsContatos(pagina)
            pagina.views.append(tela_contatos)
            tela_contatos.navigation_bar = barra_navegacao    
        
        

        pagina.update()
    
    pagina.on_route_change = roteamento
    roteamento()

    

    pagina.navigate("/login")


ft.run(main)