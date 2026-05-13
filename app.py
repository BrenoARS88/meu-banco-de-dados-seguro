import os

senha_do_banco = os.getenv('SENHA_BANCO', 'NAO_CONFIGURADA')

print("--- SISTEMA DO BANCO DIGITAL ---")

if senha_do_banco == '12345':
    print("senha correta! acesso liberado ao cofre.")
else:
    print("ACESSO NEGADO!, chave de acesso não encontrada")