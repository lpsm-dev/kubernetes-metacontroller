<!-- BEGIN_DOCS -->
<a name="readme-top"></a>

# One Kubernetes resource, two children

[Guia completo em português](README.pt-BR.md)

A developer supplies an image and a port in a [PodService](src/application/podservice.yaml). The platform supplies the wiring. A Python webhook tells Metacontroller which Pod and ClusterIP Service to maintain and how to connect them.

<!-- START_TABLE_OF_CONTENTS -->

1\. [One Kubernetes resource, two children](#one-kubernetes-resource-two-children)<br>
&nbsp;&nbsp;&nbsp;1\.1. [1. Trace a reconciliation locally](#1-trace-a-reconciliation-locally)<br>
&nbsp;&nbsp;&nbsp;1\.2. [2. Verify the next sync](#2-verify-the-next-sync)<br>
&nbsp;&nbsp;&nbsp;1\.3. [3. Where this abstraction stops](#3-where-this-abstraction-stops)<br>
&nbsp;&nbsp;&nbsp;1\.4. [4. Releases](#4-releases)<br>

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- END_TABLE_OF_CONTENTS -->

## 1. Trace a reconciliation locally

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

## 2. Verify the next sync

The [regression test](tests/test_sync.py) feeds the returned Pod back into the next observation. The reported Pod count changes from zero to one. The desired children stay identical. If that assertion fails, inspect the inputs used to build the children before changing the status calculation.

For a change to the webhook, see the [local development guide](CONTRIBUTING.md).

## 3. Where this abstraction stops

A single Pod keeps the reconciliation loop easy to inspect. It leaves rollout strategy and replica management outside the example. For a service with availability targets, consider returning a Deployment and tracking ready replicas. Counting observed objects alone cannot tell you whether requests succeed.

The [controller definition](src/controller/podservice-controller.yaml) connects the resource to the webhook. The sample Ingress is applied separately. The [Portuguese walkthrough](README.pt-BR.md) covers cluster setup and deployment.

## 4. Releases

Run [Manual - Release](.github/workflows/_release.yaml) on `main`. The workflow calculates the next version from commits, creates the tag and publishes release notes with the temporary GitHub token. The review App opens a PR for the generated changelog. Wait for CI and merge it before publishing the next version.

The workflow does not deploy to a cluster. To check the policy without publishing, run `task check` with Python 3 and actionlint installed.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- END_DOCS -->
