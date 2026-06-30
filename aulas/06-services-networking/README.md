# Aula 6 - Services e Networking

- ClusterIP
- NodePort
- LoadBalancer
- Ingress e Ingress Controllers
- CoreDNS
- Aplicando Services na nossa aplicação
- Preparando o cluster com Calico
- Network Policies

---

![Diagrama de rede do cluster](desenho.png)

---

## Pré-requisitos

- Cluster Kind `ckad` criado e rodando (ver [Aula 3](../03-configurando-ambiente/README.md))
- Namespace `ckad` com a aplicação (backend + frontend) em execução
- `kubectl` configurado e alias `k=kubectl` ativo

## Arquivos

| Arquivo/Pasta | Descrição |
|---------------|-----------|
| `comandos.md` | Comandos comentados de toda a aula |
| `Kind/kind-config.yaml` | Config do cluster Kind com Calico (sem CNI padrão) |
| `Kind/metric-server.yaml` | Manifesto do Metric Server |
| `NetworkPolicies/np-deny-all.yaml` | Network Policy: bloqueia todo tráfego |
| `NetworkPolicies/np-custom.yaml` | Network Policy: permite tráfego específico |
| `NetworkPolicies/deployment.yaml` | Deployments de exemplo para o lab |
| `NetworkPolicies/service.yaml` | Services de exemplo para o lab |

> **Cluster com Calico:** A partir da sub-aula 6.8, o cluster é recriado com Calico como CNI.
> O `kindnet` padrão não implementa Network Policies - com ele, você cria a policy mas ela não funciona.
> Após recriar o cluster, a aplicação precisa ser reimplantada.

> **NodePort no Kind:** O Kind não expõe portas NodePort no `localhost` por padrão.
> Use o IP interno do nó para acessar via NodePort (ver seção correspondente em `comandos.md`).
