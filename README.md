# Verificador de integridade de arquivos

Script em Python que detecta arquivos novos, alterados ou removidos
na pasta `arquivos`, comparando hashes SHA-256.

## Como usar
    python verificador.py

A primeira execução cria o `registro.json`. As próximas comparam com ele.
Para aceitar as mudanças, apague o registro e rode de novo.

## Limitações
- O `registro.json` não é protegido: quem puder editá-lo consegue esconder alterações.
- Só verifica quando o programa é executado.
- Não mostra o que mudou dentro do arquivo, nem quem mudou.
- A data e a hora da verificação aparecem só na tela, sem histórico.
- Um arquivo renomeado aparece como removido e novo.
- Para aceitar mudanças, é preciso recriar o registro inteiro.
- Arquivos muito grandes podem deixar a verificação lenta ou falhar.
- Um arquivo bloqueado ou sem permissão de leitura interrompe o programa.

## Próximas melhorias
- [x] Verificar também as subpastas
- [x] Mostrar data e hora de cada verificação
- [ ] Permitir escolher a pasta pelo terminal
- [ ] Proteger o registro contra alterações
- [ ] Mostrar o que mudou dentro dos arquivos de texto
- [ ] Salvar um histórico das verificações
- [ ] Verificar automaticamente de tempos em tempos
- [ ] Criar uma interface visual

Projeto de estudo para aprender hashing e integridade de arquivos.