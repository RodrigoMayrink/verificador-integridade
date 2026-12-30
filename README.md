# Verificador de integridade de arquivos

Script em Python que detecta arquivos novos, alterados ou removidos
na pasta `arquivos`, comparando hashes SHA-256.

## Como usar
    python verificador.py

A primeira execução cria o `registro.json`. As próximas comparam com ele.
Para aceitar as mudanças, apague o registro e rode de novo.

## Limitações
- Quem puder editar o `registro.json` consegue esconder alterações.
- Não verifica subpastas.

## Próximas melhorias
- [ ] Verificar também as subpastas
- [ ] Permitir escolher a pasta pelo terminal
- [ ] Mostrar data e hora de cada verificação
- [ ] Proteger o registro contra alterações
- [ ] Criar uma interface visual

Projeto de estudo para aprender hashing e integridade de arquivos.