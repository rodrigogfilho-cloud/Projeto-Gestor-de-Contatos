import flet as ft
from src.views.cadastro_usuario_view import CadastroUsuarioView
from src.views.login_usuario_view import LoginUsuarioView

def main(pagina:ft.Page):



    def roteamento(e= None): 
        pagina.views.clear()
        

        if pagina.route == "/cadastro":
            tela_cadastro_usuario = CadastroUsuarioView(pagina)
            pagina.views.append(tela_cadastro_usuario)
        elif pagina.route == "/login":
            tela_login_usuario = LoginUsuarioView(pagina)
            pagina.views.append(tela_login_usuario)
        
        

        pagina.update()
    
    pagina.on_route_change = roteamento
    roteamento()

    pagina.navigate("/cadastro")


ft.run(main)