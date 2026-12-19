import sqlite3

def login_laboratorio(usuario, senha):
    # Cria um banco temporário só na memória (ambiente 100% de estudo)
    conexao = sqlite3.connect(":memory:")
    cursor = conexao.cursor()

    # ✅ CORRIGIDO: consulta parametrizada separa o comando SQL dos dados
    consulta = "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"
    

    cursor.execute(consulta, (usuario, senha))
    return cursor.fetchall()