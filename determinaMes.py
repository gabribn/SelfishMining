import hashlib

matricula = "241"
hash_obj = hashlib.sha256(matricula.encode())
hash_hex = hash_obj.hexdigest()

resultado = int(hash_hex, 16) % 12

meses = ["Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho", 
         "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"]

print(f"Hash: {hash_hex}")
print(f"Número do Mês: {resultado}")
print(f"Seu Mês: {meses[resultado]}")