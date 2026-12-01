from src.database.conexao import Conexao

class Contato:
    def __init__(self):
        pass
    @staticmethod
    def adicionar (id_usuario:int, nome_contato:str, telefone:str, email:str, morada:str) -> bool:
     
        conexao, cursor = Conexao().conectar()
                
        if conexao == None:
            print("Erro ao tentar criar despesa!")
            return None
        
        try:
            cursor.execute("""
                    INSERT INTO tb_contatos(id_usuario, nome_contato, telefone, email, morada)
                    VALUES (%s, %s, %s, %s, %s);
                        """,
                [id_usuario, nome_contato, telefone, email, morada])
        
            conexao.commit()
            conexao.close()
        
            return True
        except Exception as erro:
            print(f'ERRO AO INSERIR: {erro}')
            return False

    @staticmethod
    def excluir (id_contato:int) -> bool:
        conexao, cursor = Conexao().conectar()

        if conexao == None: # None = NADA
            print("Erro ao tentar conectar!")
            return False
        try:                
            cursor.execute("""
                        DELETE FROM tb_contatos 
                        WHERE id_contato = %s;
                            ;
                
                        """,
                        [id_contato])
                
            conexao.commit()
                            
            conexao.close()
                
            return True         #Retorna um True ou False , True : a tabela foi excluída com sucesso, já False: é o oposto
        except Exception as e:
            print(f'ERRO AO INSERIR: {e}')
            return False

    @staticmethod
    def recuperar_lista(id_usuario: int) -> list:
        conexao, cursor = Conexao().conectar()
        
        if conexao == None:
            print("Erro ao tentar conectar!")
            return None
                
        cursor.execute("""
                        select nome_contato, id_contato, telefone, email, morada, favorito 
                        from tb_contatos
                        where id_usuario = %s;
                       """,
                       [id_usuario])
            
        resultado = cursor.fetchall() #fetchall : retorna mais de um valor
        conexao.close()
        
        return resultado

    @staticmethod
    def alternar_favorito(id_contato: int) -> bool:
        conexao, cursor = Conexao().conectar()

        if conexao == None:
            print("Erro ao tentar conectar!")
            return False
        try:                
            cursor.execute("""
                        update tb_contatos 
                        set favorito = not favorito
                        where id_contato = %s;
                        """,
                        [id_contato])
                
            conexao.commit()
            conexao.close()
            return True
        except Exception as e:
            print(f'ERRO AO FAVORITAR: {e}')
            return False

    @staticmethod
    def excluir (id_contato:int) -> bool:

        conexao, cursor = Conexao().conectar()

        if conexao == None: # None = NADA
            print("Erro ao tentar conectar!")
            return False
        try:                
            cursor.execute("""
                        DELETE FROM tb_contatos 
                        WHERE id_contato = %s;
                            ;
                
                        """,
                        [id_contato])
                
            conexao.commit()
                            
            conexao.close()
                
            return True         #Retorna um True ou False , True : a tabela foi excluída com sucesso, já False: é o oposto
        except Exception as e:
            print(f'ERRO AO INSERIR: {e}')
            return False

    