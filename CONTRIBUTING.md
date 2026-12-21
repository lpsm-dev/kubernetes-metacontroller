# Contribuir com o controlador

O [exemplo de PodService](src/application/podservice.yaml) define a entrada do [webhook](src/sync.py). Para testar a reconciliação, use Git e Python 3 na raiz do clone. O teste usa a biblioteca padrão e roda sem cluster.

```sh
python3 -B -m unittest discover -s tests -v
```

O caso `test_missing_pod` deve terminar com `OK`. Para executar `task check`, instale Task, Python 3, actionlint, Gitleaks e yamllint. O comando verifica a sintaxe e as chaves duplicadas nos arquivos YAML de `manifests/`. Para usar os [hooks locais](.lefthook/README.md), instale também Lefthook. Preserve os hooks pessoais antes de executar `task hooks` uma vez por clone. Use `task staged` para verificar as alterações preparadas para commit e `task check` antes do push.

## Como demonstrar uma mudança

Em [tests/test_sync.py](tests/test_sync.py), altere a porta do recurso pai e verifique `containerPort`, `port` e `targetPort`. Confira também se o seletor do Service continua igual aos labels do Pod.

| Observação | Status esperado | Estado desejado |
| --- | --- | --- |
| Apenas o Service existe | Nenhum Pod e um Service | Pod e Service |
| O Pod reaparece | Um Pod e um Service | Os mesmos filhos |

Inclua um teste de regressão para qualquer mudança nos valores padrão. Para alterações nos manifests, indique separadamente se houve teste em cluster. Consulte o [guia de implantação](README.pt-BR.md).

## Antes de abrir o PR

Crie uma branch a partir de `main`. Use um título no formato `docs: descreve a validação local` e explique o comportamento esperado, o que mudou e como reproduzir o teste. Identifique o que ficou sem validação. Revise `git diff --cached` antes do commit.

Para relatar uma vulnerabilidade, use o canal privado de segurança do repositório, se disponível. Caso contrário, peça um canal privado ao responsável. Remova dados pessoais e credenciais das evidências.
