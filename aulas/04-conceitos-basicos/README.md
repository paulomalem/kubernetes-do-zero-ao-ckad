# Aula 4 - Conceitos Básicos do Kubernetes

- Pods
- Ciclo de vida e status dos Pods
- Multi-container Pods
- Namespaces
- Labels e Selectors
- Comandos imperativos vs declarativos

---

## Pod

O Pod é a **menor unidade de execução** do Kubernetes. Ele não gerencia containers diretamente - o Pod é um invólucro que pode conter um ou mais containers, todos compartilhando a mesma rede e os mesmos volumes.

Ciclo de vida: `Pending` → `Running` → `Succeeded` / `Failed`

Status comuns no dia a dia:
- `CrashLoopBackOff` - container caindo em loop de restart
- `ImagePullBackOff` - falha ao baixar a imagem
- `OOMKilled` - estourou o limite de memória

```bash
kubectl run nginx --image=nginx
kubectl describe pod nginx   # sempre o primeiro comando para diagnosticar
```

## Namespace

Isolamento lógico dentro do cluster. Permite que equipes e projetos diferentes compartilhem o mesmo cluster sem conflito de nomes.

Namespaces padrão: `default`, `kube-system`, `kube-public`, `kube-node-lease`.

Em projetos reais, você cria namespaces próprios: `payments`, `frontend`, `dev`, `staging`.

```bash
kubectl create ns payments
kubectl get pods -n payments
kubectl get pods -A   # todos os namespaces
```

## Labels e Selectors

Labels são pares chave-valor que identificam recursos. Selectors filtram recursos por label. São a base de como Services encontram Pods e Deployments gerenciam seus ReplicaSets.

```bash
kubectl run api --image=nginx -n payments -l app=api
kubectl get pods -A -l app=api
```

---

## Pré-requisitos

- Cluster Kind rodando (ver [Aula 3](../03-configurando-ambiente/README.md))

## Arquivos

| Arquivo | Descrição |
|---------|-----------|
| `comandos.md` | Comandos práticos da aula |
| `pod.yaml` | Pod com dois containers (multi-container) |
