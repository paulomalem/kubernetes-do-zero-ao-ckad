# Aula 13 - Kustomize | Comandos práticos

---

## Estrutura dos arquivos

```
Kustomize/
  base/
    kustomization.yaml   ← lista os recursos base
    deployment.yaml
    service.yaml
    configmap.yaml
  overlays/
    dev/
      kustomization.yaml   ← herda da base + patches de dev
      patch-replicas.yaml
    prd/
      kustomization.yaml   ← herda da base + patches de prd
      patch-replicas.yaml
      patch-configmap.yaml
      patch-service.yaml
```

---

## Visualizando o output (sem aplicar)

```bash
# Renderizar o overlay de dev (mostra os manifestos finais)
kubectl kustomize ./overlays/dev

# Renderizar o overlay de prd
kubectl kustomize ./overlays/prd
```

---

## Aplicando os ambientes

```bash
# Criar os namespaces
kubectl create ns dev
kubectl create ns prd

# Aplicar o overlay de dev
kubectl apply -k ./overlays/dev

# Verificar o que foi criado em dev
kubectl get pods -n dev
kubectl get svc -n dev
kubectl get deployments -n dev

# Acessar a aplicação de dev
kubectl port-forward -n dev svc/dev-service 5000:5000

# Aplicar o overlay de prd
kubectl apply -k ./overlays/prd

# Verificar prd
kubectl get pods -n prd
kubectl get svc -n prd
```

---

## Validando diferenças entre ambientes

```bash
# Entrar no pod de prd para verificar a config aplicada
kubectl exec -ti prd-nginx-<hash> -n prd -- bash

# Reiniciar o deployment após alteração de configmap
kubectl rollout restart deployment/prd-nginx -n prd
kubectl get pods -n prd
```

> **Dica:** `kubectl apply -k` é equivalente a `kubectl kustomize | kubectl apply -f -`.
> Use `kubectl kustomize` primeiro para revisar o que será aplicado antes de executar.
