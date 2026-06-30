<div align="center">

# Kubernetes Completo: Do Zero ao CKAD com Aplicação Real

### Material de apoio · Comandos práticos · Manifestos YAML

[![Udemy](https://img.shields.io/badge/Udemy-Acessar%20o%20Curso-A435F0?style=for-the-badge&logo=udemy&logoColor=white)](https://www.udemy.com/user/paulo-alem/)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-paulomalem-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/paulomalem)
[![Kubernetes](https://img.shields.io/badge/Kubernetes-326CE5?style=for-the-badge&logo=kubernetes&logoColor=white)](https://kubernetes.io)
[![CKAD](https://img.shields.io/badge/CKAD-Certified_Application_Developer-326CE5?style=for-the-badge&logo=kubernetes&logoColor=white)](https://www.cncf.io/certification/ckad/)

</div>

---

## Sobre o curso

Este repositório contém todo o material prático do curso - os comandos utilizados em aula, os manifestos YAML comentados e a aplicação que evoluímos ao longo das aulas.

O objetivo é que você possa reproduzir cada aula no seu próprio cluster Kind e sair preparado para a certificação **CKAD**.

---

## Pré-requisitos

- Docker instalado e funcionando
- Familiaridade básica com terminal Linux/macOS
- Não é necessário conhecimento prévio de Kubernetes

---

## Conteúdo

| Aula | Tema | Conteúdo |
|------|------|----------|
| [03](aulas/03-configurando-ambiente/README.md) | Configurando o ambiente | Docker, Kind, kubectl, aliases |
| [04](aulas/04-conceitos-basicos/README.md) | Conceitos básicos | Pods, Namespaces, Labels e Selectors |
| [05](aulas/05-deployments-replicasets/README.md) | Deployments e ReplicaSets | Rollout, rollback, HPA, DaemonSet, CronJob · deploy da aplicação v1 |
| [06](aulas/06-services-networking/README.md) | Services e Networking | ClusterIP, NodePort, LoadBalancer, CoreDNS, Calico, Network Policies |
| [07](aulas/07-configmaps-secrets/README.md) | ConfigMaps e Secrets | Variáveis de ambiente, envFrom, atualização via rollout |
| [08](aulas/08-probes-health-checks/README.md) | Probes e Health Checks | Liveness, Readiness, Startup · PDB · Graceful Shutdown |
| [09](aulas/09-persistencia/README.md) | Persistência | emptyDir, PV/PVC estático, StorageClass dinâmico |
| [10](aulas/10-multi-containers/README.md) | Multi-container Pods | Init Containers, Sidecars, Ephemeral Containers, Jobs, CronJobs |
| [11](aulas/11-rbac-seguranca/README.md) | RBAC e Segurança | ServiceAccounts, Roles, ClusterRoles, Pod Security Standards |
| [12](aulas/12-helm/README.md) | Helm | Charts, releases, upgrade, rollback, criando seu próprio chart |
| [13](aulas/13-kustomize/README.md) | Kustomize | Base e overlays, patches por ambiente, `kubectl apply -k` |
| [14](aulas/14-exposicao/README.md) | Expondo aplicações | Ingress, Nginx Ingress Controller via Helm, cloud-provider-kind |
| [15](aulas/15-gateway/README.md) | Gateway API | GatewayClass, Gateway, HTTPRoute · Nginx Gateway Fabric |
| [16](aulas/16-canary/README.md) | Canary Deployment | Deploy progressivo com replica ratio, rollback instantâneo |

---

## Estrutura do repositório

Cada pasta de aula tem:
- **`README.md`** - explicação dos conceitos cobertos na aula
- **`comandos.md`** - todos os comandos utilizados, organizados por etapa
- **Manifestos YAML** - prontos para usar com `kubectl apply -f`

---

## Como usar

```bash
# 1. Clone o repositório
git clone https://github.com/paulomalem/kubernetes-do-zero-ao-ckad
cd kubernetes-do-zero-ao-ckad

# 2. Navegue até a aula que está assistindo
cd aulas/03-configurando-ambiente

# 3. Leia o README da aula e acompanhe com o comandos.md
```

---

<div align="center">

**Paulo Mentone Alem** · Cloud & Solution Architect · Instrutor Técnico

[![LinkedIn](https://img.shields.io/badge/LinkedIn-paulomalem-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://linkedin.com/in/paulomalem)
[![Website](https://img.shields.io/badge/Site-paulomalem.com.br-1A3ED7?style=flat-square&logo=google-chrome&logoColor=white)](https://paulomalem.com.br)
[![CKA](https://img.shields.io/badge/CKA-Certified_Kubernetes_Administrator-326CE5?style=flat-square&logo=kubernetes&logoColor=white)](https://paulomalem.com.br)

</div>
