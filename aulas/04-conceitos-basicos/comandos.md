# Aula 4 - Conceitos Básicos do Kubernetes | Comandos práticos

---

## Pods

```bash
# Listar pods no namespace default
kubectl get pods

# Listar pods em todos os namespaces
kubectl get pods -A

# Criar pod simples
kubectl run nginx --image=nginx

# Ver detalhes do pod (events, IP, node, containers)
kubectl describe pod nginx

# Ver logs do pod
kubectl logs nginx

# Entrar no container do pod
kubectl exec -ti nginx -- bash

# Deletar pod
kubectl delete pod nginx
```

---

## Gerando manifestos YAML via kubectl

```bash
# Gerar YAML sem aplicar (dry-run)
kubectl run abacate --image=nginx --dry-run=client -o yaml > pod.yaml

# Aplicar o manifesto
kubectl apply -f pod.yaml
```

---

## Multi-container Pod

```bash
# Analisar o pod com múltiplos containers
kubectl describe pod multi-container

# Logs de um container específico
kubectl logs multi-container -c nginx
kubectl logs multi-container -c http-echo

# Executar comando em um container específico
kubectl exec -ti multi-container -c nginx -- bash

# Port-forward para acessar o pod localmente
kubectl port-forward multi-container 8000:80
```

> O manifesto do pod multi-container está em `pod.yaml`.

---

## Namespaces

```bash
# Criar namespace
kubectl create ns payments

# Criar pod em um namespace específico
kubectl run api-pagamentos --image=nginx -n payments

# Listar pods do namespace
kubectl get pods -n payments

# Deletar namespace (e tudo dentro)
kubectl delete ns payments
```

---

## Labels e Selectors

```bash
# Adicionar label a um namespace
kubectl label namespace payments team=payments

# Filtrar namespaces por label
kubectl get ns -l team=payments

# Criar pod com label
kubectl run portal-pagamentos --image=nginx -n payments -l app=api

# Listar pods filtrando por label em todos os namespaces
kubectl get pods -A -l app=api
```
