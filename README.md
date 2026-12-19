# One Kubernetes resource, two children

[Guia completo em português](README.pt-BR.md)

A developer supplies an image and a port in a [PodService](src/application/podservice.yaml). The platform supplies the wiring. A Python webhook tells Metacontroller which Pod and ClusterIP Service to maintain and how to connect them.

## Trace a reconciliation locally

Run this from the repository root with Python 3. It calls the [same sync method](src/sync.py) the webhook uses, without starting a server or connecting to a cluster.

```sh
python3 -m unittest discover -s tests -v
```

Imagine the Pod disappears while the Service survives. The webhook reports **zero observed Pods and one observed Service**, yet returns both children in its desired state. Metacontroller can now recreate the missing Pod. Reporting two healthy resources at this point would hide the outage.

| Input | Decision in the webhook | What to check |
| --- | --- | --- |
| Parent name | Reuse it as the Pod label and Service selector | Traffic reaches the intended workload |
| Port | Use it for both the Service and its target | The container must already listen there |
| Missing resource settings | Supply CPU and memory defaults | Tune them against actual usage |

## Where this abstraction stops

A single Pod keeps the reconciliation loop easy to inspect. It leaves rollout strategy and replica management outside the example. For a service with availability targets, consider returning a Deployment and tracking ready replicas. Counting observed objects alone cannot tell you whether requests succeed.

The [controller definition](src/controller/podservice-controller.yaml) connects the resource to the webhook. The sample Ingress is applied separately. The [Portuguese walkthrough](README.pt-BR.md) covers cluster setup and deployment.

## Local development

Install Python 3.9+, [Task](https://taskfile.dev/), [Lefthook](https://lefthook.dev/) and [Gitleaks](https://github.com/gitleaks/gitleaks).

```sh
task hooks
task check
```

Simulate a missing Pod and verify the Service selector and port. See the [contribution guide](CONTRIBUTING.md) for the review process and security reporting.
