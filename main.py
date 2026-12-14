from app.auth_service import registrar_usuario, fazer_login

# 1. Cadastra um usuário novo
registrar_usuario("Gustavo Silva", "gustavo@email.com", "SenhaForte@2026")

# 2. Tenta entrar com senha errada
fazer_login("gustavo@email.com", "senha_errada")

# 3. Tenta entrar com senha certa
fazer_login("gustavo@email.com", "SenhaForte@2026")
