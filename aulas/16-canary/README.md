# Aula 17 - Canary Deployment (Bônus)

- O que é e por que usar Canary Deployment
- Como o Kubernetes distribui tráfego por proporção de réplicas
- Estrutura: um Service, dois Deployments, labels como chave
- Fluxo progressivo: 100% v1 → 80/20 → 50/50 → 100% v2
- Limitações do canary nativo e quando usar service mesh

---

## O que é Canary Deployment

Canary é uma estratégia de lançamento progressivo: ao invés de atualizar todos os pods de uma vez (como o RollingUpdate), você mantém a versão antiga em produção e direciona uma **fração controlada do tráfego** para a versão nova.

O nome vem de "canário na mina de carvão" - o canário detectava o gás antes de afetar todos. No deploy, a v2 é exposta para uma minoria de usuários antes de ser liberada para todos.

**Benefícios:**
- Erros na v2 afetam apenas uma fração dos usuários
- Métricas e logs da v2 podem ser monitorados em produção real
- Rollback imediato: basta escalar v2 para 0 réplicas

## Como funciona no Kubernetes

O truque está nos **labels e no selector do Service**:

- Ambos os Deployments compartilham o label `app: backend`
- O Service faz o selector em `app: backend` - selecionando **todos** os pods de v1 e v2
- O kube-proxy distribui o tráfego proporcionalmente ao número de pods

```
Service (app: backend)
    ├── Deployment v1 - 10 réplicas  →  83% do tráfego
    └── Deployment v2 -  2 réplicas  →  17% do tráfego
                         ─────────
                         12 pods no total
```

2 de 12 pods = ~17% ≈ 20%. Para exatamente 20%, você usaria 8 réplicas v1 + 2 réplicas v2 = 10 total.

## A chave: labels corretos

```yaml
# deployment-v1.yaml
labels:
  app: backend    # ← Service seleciona por esse label
  version: v1     # ← diferencia os deployments (para canary)

# deployment-v2.yaml
labels:
  app: backend    # ← mesmo label → mesmo Service
  version: v2
```

```yaml
# service.yaml
selector:
  app: backend    # ← seleciona TODOS os pods com esse label (v1 e v2)
```

## Fluxo progressivo

| Fase | v1 réplicas | v2 réplicas | % para v2 |
|------|------------|------------|-----------|
| Início | 10 | 0 | 0% |
| Canary inicial | 8 | 2 | 20% |
| Expansão | 5 | 5 | 50% |
| Quase completo | 2 | 8 | 80% |
| Cutover total | 0 | 10 | 100% |

## Limitações

Esta abordagem funciona bem para distribuições aproximadas. Para granularidade fina (exatamente 1% do tráfego independente do número de pods), é necessário um **service mesh** como Istio ou Linkerd, que controla o tráfego em nível de requisição e não por quantidade de pods.

---

## Pré-requisitos

- Cluster Kind rodando (ver [Aula 3](../03-configurando-ambiente/README.md))
- Imagens da aplicação carregadas no Kind (`ckad-backend:v1` e `ckad-backend:v2`)

## Arquivos

| Arquivo/Pasta | Descrição |
|---------------|-----------|
| `comandos.md` | Comandos práticos da aula |
| `Canary/deployment-v1.yaml` | Deployment v1 com 10 réplicas |
| `Canary/deployment-v2.yaml` | Deployment v2 com 2 réplicas (canary) |
| `Canary/service.yaml` | Service com selector em `app: backend` |
