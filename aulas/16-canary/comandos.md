# Aula 17 - Canary Deployment | Comandos práticos

---

## Preparar o namespace

```bash
kubectl create ns canary
```

---

## Fase 1 - Deploy da v1 (100% do tráfego)

```bash
# Subir o deployment v1 com 10 réplicas e o Service
kubectl apply -f Canary/deployment-v1.yaml
kubectl apply -f Canary/service.yaml

# Verificar - o init container escreve "v1" no index.html antes do nginx subir
kubectl get pods -n canary --show-labels
kubectl get deployment -n canary
kubectl get svc -n canary

# Confirmar endpoints (todos v1)
kubectl get endpoints nginx-svc -n canary
```

---

## Validar a v1

```bash
# Acesso via port-forward
kubectl port-forward svc/nginx-svc -n canary 8080:80

# Em outro terminal - deve retornar "v1"
curl http://localhost:8080
```

---

## Fase 2 - Introduzir o canary (v2 com 2 réplicas ≈ 20%)

```bash
# Subir a v2 - mesmo Service, labels diferentes
kubectl apply -f Canary/deployment-v2.yaml

# Ver os dois deployments lado a lado
kubectl get deployments -n canary
# NAME       READY   UP-TO-DATE   AVAILABLE
# nginx-v1   10/10   10           10
# nginx-v2   2/2     2            2

# Ver pods das duas versões
kubectl get pods -n canary --show-labels

# Confirmar que o Service enxerga TODOS os pods (12 endpoints)
kubectl get endpoints nginx-svc -n canary
```

---

## Validar a distribuição do tráfego

```bash
kubectl port-forward svc/nginx-svc -n canary 8080:80

# Loop de 20 requisições - observar "v1" e "v2" na proporção ~8:2
for i in $(seq 1 20); do curl -s http://localhost:8080; done

# Saída esperada: algo como
# v1 v1 v1 v1 v2 v1 v1 v1 v1 v1 v1 v2 v1 v1 v1 v1 v1 v2 v1 v1
```

---

## Fase 3 - Progressão gradual

```bash
# 50/50
kubectl scale deployment nginx-v1 -n canary --replicas=5
kubectl scale deployment nginx-v2 -n canary --replicas=5

kubectl get deployments -n canary
kubectl get endpoints nginx-svc -n canary   # 10 endpoints

# Validar - agora metade das respostas é v2
for i in $(seq 1 20); do curl -s http://localhost:8080; done

# 80% v2
kubectl scale deployment nginx-v1 -n canary --replicas=2
kubectl scale deployment nginx-v2 -n canary --replicas=8

kubectl get deployments -n canary
for i in $(seq 1 20); do curl -s http://localhost:8080; done
```

---

## Fase 4 - Cutover total para v2

```bash
# Escalar v1 para zero - todo tráfego vai para v2
kubectl scale deployment nginx-v1 -n canary --replicas=0

kubectl get endpoints nginx-svc -n canary   # apenas IPs da v2

# Subir v2 para 10 réplicas (capacidade completa)
kubectl scale deployment nginx-v2 -n canary --replicas=10

# Validar - todas as respostas devem ser "v2"
for i in $(seq 1 20); do curl -s http://localhost:8080; done
```

---

## Rollback de emergência

```bash
# Escalar v2 para zero - tráfego volta para v1 imediatamente
kubectl scale deployment nginx-v2 -n canary --replicas=0
kubectl scale deployment nginx-v1 -n canary --replicas=10

for i in $(seq 1 20); do curl -s http://localhost:8080; done
# Todas as respostas voltam para "v1"
```

---

## Limpeza após cutover confirmado

```bash
# Remover v1 do cluster
kubectl delete deployment nginx-v1 -n canary

kubectl get deployments -n canary
kubectl get pods -n canary
```

---

## Filtrar pods por versão

```bash
kubectl get pods -n canary -l version=v1
kubectl get pods -n canary -l version=v2
kubectl get pods -n canary -l app=nginx   # v1 + v2
```
