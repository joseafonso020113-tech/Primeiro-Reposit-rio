cargo = (input("Digite seu cargo(adm, user, visitante): "))
status = (input("Digite o seu status: "))
status_ativo = bool

if status == "ativo":
    status_ativo = True
elif status == "desativo":
    status_ativo = False

if cargo == "adm" and status_ativo == True:
    print("Acesso total ao sistema")
elif cargo == "user" and status_ativo == True:
    print("Acesso limitado: Módulos de Manutenção")
elif cargo == "visitante" and status_ativo == True:
    print("Acesso somente Leitura")
else:
    print("Acesso Negado: Usuário inativo")
