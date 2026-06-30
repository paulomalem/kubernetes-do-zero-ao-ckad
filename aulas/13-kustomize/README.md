# Aula 13 - Kustomize

- O que é Kustomize e diferença para o Helm
- Base e overlays
- Patches de réplicas, configmap e service
- `kubectl kustomize` para visualizar o output
- `kubectl apply -k` para aplicar

---

## O que é Kustomize

Kustomize é uma ferramenta de customização de manifests Kubernetes sem templates. Diferente do Helm, você não usa placeholders no YAML - trabalha com arquivos YAML puros e aplica **patches** em cima de uma base.

Já vem embutido no kubectl desde a versão 1.14.

## Base e Overlays

- **Base**: recursos Kubernetes padrão (deployment, service, configmap). Independente de ambiente.
- **Overlay**: customizações por ambiente (dev, prd) que aplicam patches sobre a base.

A estrutura é declarativa: o `kustomization.yaml` lista quais recursos e quais patches aplicar.

```
base/             ← deployment, service, configmap + kustomization.yaml
overlays/
  dev/            ← patch-replicas (menos réplicas) + kustomization.yaml
  prd/            ← patch-replicas + patch-configmap + patch-service
```

## Helm vs Kustomize

| | Helm | Kustomize |
|---|---|---|
| Sintaxe | Templates com `{{ }}` | YAMLs puros + patches |
| Complexidade | Maior (aprender templating) | Menor (só YAML) |
| Uso na CKAD | Foco em install/upgrade | Foco em overlays e patches |

---

## Pré-requisitos

- Cluster Kind rodando (ver [Aula 3](../03-configurando-ambiente/README.md))

## Arquivos

| Arquivo/Pasta | Descrição |
|---------------|-----------|
| `comandos.md` | Comandos práticos da aula |
| `Kustomize/base/` | Recursos base: deployment, service, configmap |
| `Kustomize/overlays/dev/` | Overlay de dev (menos réplicas) |
| `Kustomize/overlays/prd/` | Overlay de prd (mais réplicas + configs diferentes) |
