# Contributing to the controller

The [PodService example](src/application/podservice.yaml) is the input to the [webhook](src/sync.py). To test reconciliation, use Git and Python 3 from the clone root. The test uses the standard library and runs without a cluster.

```sh
python3 -B -m unittest discover -s tests -v
```

The `test_missing_pod` case must finish with `OK`. To run `task check`, install Task, Python 3, actionlint, Gitleaks and yamllint. The command checks syntax and duplicate keys in the YAML files under `manifests/`. To use the [local hooks](.lefthook/README.md), also install Lefthook. Keep personal hooks before running `task hooks` once per clone. Use `task staged` to check changes staged for commit and `task check` before the push.

## How to demonstrate a change

In [tests/test_sync.py](tests/test_sync.py), change the parent resource port and check `containerPort`, `port` and `targetPort`. Also confirm that the Service selector still matches the Pod labels.

| Observation | Expected status | Desired state |
| --- | --- | --- |
| Only the Service exists | No Pod and one Service | Pod and Service |
| The Pod reappears | One Pod and one Service | The same children |

Add a regression test for any change to the default values. For manifest changes, state separately whether a cluster test ran. See the [deployment guide](README.pt-BR.md).

## Before opening the PR

Create a branch from `main`. Use a title such as `docs: describe the local validation` and explain the expected behavior, what changed and how to reproduce the test. Name anything that was not validated. Review `git diff --cached` before the commit.

To report a vulnerability, use the repository private security channel if it is available. Otherwise ask the maintainer for a private channel. Remove personal data and credentials from the evidence.
