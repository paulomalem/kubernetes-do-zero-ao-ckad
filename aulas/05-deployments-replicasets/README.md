# Aula 5 - Deployments e ReplicaSets

- O problema do Pod isolado em produção
- ReplicaSets
- Deployments
- Escalabilidade manual e HPA
- Requests e Limits de recursos
- Estratégias de atualização: RollingUpdate e Recreate
- Rollout e Rollback
- Nossa primeira aplicação no cluster

---

## Por que não usar Pod diretamente em produção?

Um Pod criado manualmente **não volta sozinho** quando morre. Não tem suporte a múltiplas réplicas, sem histórico de versões, sem rollback. A solução é o **Deployment**.

## Deployment e ReplicaSet

O **Deployment** é o objeto que você cria. Ele gerencia um **ReplicaSet**, que por sua vez mantém N Pods em execução o tempo todo. Quando um Pod morre, o ReplicaSet recria automaticamente.

- Deployment → controla a estratégia de update e o histórico de revisões
- ReplicaSet → garante a contagem de Pods (criado pelo Deployment, raramente gerenciado direto)

## Requests e Limits

Sem definição, um Pod pode consumir todos os recursos do nó (noisy neighbor). O Scheduler usa os `requests` para decidir onde alocar o Pod; os `limits` são o teto absoluto.

- `requests`: mínimo garantido (usado pelo Scheduler)
- `limits`: máximo permitido - CPU causa throttling, memória causa OOMKilled

## Estratégias de atualização

- **RollingUpdate** (padrão): substitui Pods gradualmente, sem downtime. Configurado via `maxSurge` e `maxUnavailable`.
- **Recreate**: remove todos os Pods antes de criar os novos. Causa downtime, mas garante que nenhuma versão antiga rode junto com a nova.

## Nossa primeira aplicação

Nesta aula implantamos a **versão 1** da aplicação do curso:
- **Backend**: FastAPI em Python
- **Frontend**: Streamlit consumindo o backend via variável de ambiente

Os manifests estão em `v1/k8s/`.

---

## Pré-requisitos

- Cluster Kind rodando (ver [Aula 3](../03-configurando-ambiente/README.md))
- Docker instalado (para buildar as imagens)

## Arquivos

| Arquivo/Pasta | Descrição |
|---------------|-----------|
| `comandos.md` | Comandos práticos da aula |
| `v1/` | Aplicação completa (backend, frontend, docker-compose, k8s/) |
| `v1/k8s/namespace.yaml` | Namespace `ckad` |
| `v1/k8s/backend/` | Deployment, Service e HPA do backend |
| `v1/k8s/frontend/` | Deployment, Service, ConfigMap e HPA do frontend |
| `deployment-documentado.yaml` | Deployment com todos os campos explicados |
| `Deployments/deployment.yaml` | Deployment de referência simples |
| `Deployments/daemonset.yaml` | DaemonSet de referência |
| `Deployments/cronjob.yaml` | CronJob de referência |
| `Rollout-Rollback/deployment.yaml` | Deployment para praticar rollout e rollback |
