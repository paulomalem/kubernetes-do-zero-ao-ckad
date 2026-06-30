# Aula 8 - Probes e Health Checks

- Liveness Probe
- Readiness Probe
- Startup Probe
- PodDisruptionBudget (PDB)
- Graceful Shutdown e preStop hook

---

## Liveness Probe

Detecta quando a aplicação **travou** - o processo está vivo, o container está de pé, mas a app não responde. Quando a liveness falha N vezes seguidas, o Kubernetes **reinicia o container** automaticamente, sem intervenção manual.

Causa clássica de problema: `initialDelaySeconds` muito baixo → CrashLoopBackOff no startup.

```yaml
livenessProbe:
  httpGet:
    path: /health/live
    port: 8000
  initialDelaySeconds: 20   # graça para a app inicializar
  periodSeconds: 15
  failureThreshold: 3
```

## Readiness Probe

Determina se o pod está **pronto para receber tráfego**. Quando falha, o Kubernetes remove o pod dos endpoints do Service - sem reiniciá-lo. Assim, requests não chegam a um pod que não está pronto.

- Liveness falha → reinicia o container
- Readiness falha → remove dos endpoints (sem reiniciar)

## Startup Probe

Para aplicações com inicialização lenta. Enquanto a startup probe não passa, liveness e readiness ficam pausadas - evitando que o Kubernetes mate o container antes que ele termine de inicializar.

## PodDisruptionBudget

Garante disponibilidade mínima durante operações de manutenção planejada (como `kubectl drain`). Limita quantos Pods podem ser removidos simultaneamente.

```yaml
spec:
  minAvailable: 2   # mínimo de Pods disponíveis durante disrupção
```

## Graceful Shutdown

Configurado no `deployment.yaml` da aplicação v2. O `preStop` hook garante que o endpoint seja removido do Service **antes** do SIGTERM chegar, evitando que o load balancer ainda envie requisições para um pod que está encerrando.

---

## Pré-requisitos

- Cluster Kind rodando (ver [Aula 3](../03-configurando-ambiente/README.md))
- Docker instalado (para buildar a imagem v2)

## Arquivos

| Arquivo/Pasta | Descrição |
|---------------|-----------|
| `comandos.md` | Comandos práticos + referências YAML de cada probe |
| `v2/` | Aplicação v2 com todas as probes, PDB e graceful shutdown configurados |
| `v2/k8s/backend/deployment.yaml` | Deployment com as 3 probes + preStop configurados |
| `v2/k8s/backend/pdb.yaml` | PodDisruptionBudget do backend |
