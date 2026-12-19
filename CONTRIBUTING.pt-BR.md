# Como contribuir

O [guia em inglês](CONTRIBUTING.md) descreve os requisitos do projeto. Use uma branch própria, explique a motivação da mudança e inclua os resultados das verificações no pull request.

## Ambiente local

O Devbox é opcional. Confira os pacotes em [devbox.json](devbox.json) e instale à parte as ferramentas do guia que faltarem. Para entrar no ambiente, execute `devbox shell`. Se usar direnv, revise o arquivo [.envrc](.envrc) antes de autorizar sua execução.

## Verificações

- `task --list` mostra as tarefas disponíveis.
- `task hooks` instala o Lefthook nesta cópia do repositório. Confira os hooks já instalados antes de alterar a configuração.
- `task staged` verifica os arquivos preparados para o commit e procura segredos nas alterações.
- `task check` executa as verificações e os testes locais antes do envio.

Para relatar um problema de segurança, use um canal privado. Remova credenciais e dados pessoais dos exemplos e logs.
