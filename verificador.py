import hashlib
import json
from pathlib import Path
from datetime import datetime
def calcular_hash(arquivo):
    with open(arquivo, "rb") as f:
        conteudo = f.read()
    return hashlib.sha256(conteudo).hexdigest()  
pasta = Path ("arquivos")
registro = Path("registro.json")

atual = {}
for item in pasta.rglob("*"):
    if item.is_file():
        nome = item.relative_to(pasta).as_posix()
        atual[nome] = calcular_hash(item)
print("Verificação em", datetime.now().strftime("%d/%m/%Y %H:%M:%S"))
if not registro.exists():
    registro.write_text(json.dumps(atual, indent=2))
    print("Registro criado")
else:
    anterior = json.loads(registro.read_text())
    for nome in atual:
        if nome not in anterior:
            print("NOVO:", nome)
        elif atual[nome] != anterior[nome]:
            print("ALTERADO:", nome)
    for nome in anterior:
        if nome not in atual:
            print("REMOVIDO:", nome)
    print("Verificação concluída")