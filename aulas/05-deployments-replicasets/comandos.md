# Aula 5 - Deployments e ReplicaSets | Comandos práticos

---

## Deployments - primeiros passos

```bash
# Ver opções disponíveis
kubectl create deployment -h

# Criar namespace de teste
kubectl create ns xpto

# Criar deployment com 10 réplicas
kubectl create deployment xpto-deployment --image=nginx:latest --replicas=10 -n xpto

# Listar deployments e pods
kubectl get deployments -n xpto
kubectl get pods -n xpto
kubectl get replicasets -n xpto

# Deletar deployment (remove ReplicaSet e pods automaticamente)
kubectl delete deployments xpto-deployment -n xpto
kubectl get replicasets -n xpto   # confirmar que sumiu
kubectl get pods -n xpto

# Gerar YAML sem criar (dry-run)
kubectl create deployment xpto-deployment --image=nginx:latest --replicas=10 -n xpto \
  --dry-run=client -o yaml > deployment.yaml

# Criar via manifesto
kubectl apply -f deployment.yaml
```

---

## Escalabilidade manual

```bash
# Ajuda do comando scale
kubectl scale -h

# Reduzir para 1 réplica
kubectl scale deployment/xpto-deployment -n xpto --replicas=1

# Expandir para 20 réplicas
kubectl scale deployment/xpto-deployment -n xpto --replicas=20

# Ver eventos do scaling (campo Events no final)
kubectl describe deployment xpto-deployment -n xpto
```

---

## Metric Server e HPA

```bash
# Instalar o Metric Server (necessário para o HPA funcionar)
kubectl apply -f v1/k8s/backend/hpa.yaml    # ou o manifesto do metric-server

# Verificar uso de CPU/memória
kubectl top pods -n ckad
kubectl top nodes

# Criar HPA via comando imperativo
kubectl autoscale deployment xpto-deployment --min=1 --max=20 --cpu-percent=80 -n xpto

# Verificar HPA
kubectl get hpa -n xpto
```

---

## Rollout e Rollback

```bash
# Atualizar a imagem do deployment
kubectl set image deployment/demo nginx=nginx:1.27 -n rollout

# Acompanhar o status do rollout
kubectl rollout status deploy/demo -n rollout

# Ver histórico de revisões
kubectl rollout history deploy/demo -n rollout

# Ver detalhes de uma revisão específica
kubectl rollout history deploy/demo --revision=2 -n rollout

# Desfazer o último rollout
kubectl rollout undo deploy/demo -n rollout

# Voltar para revisão específica
kubectl rollout undo deploy/demo --to-revision=1 -n rollout
```

> O manifesto para praticar estratégias de atualização está em `Rollout-Rollback/deployment.yaml`.
> Alterne entre `type: RollingUpdate` e `type: Recreate` e observe o comportamento.

---

## DaemonSets e CronJobs

```bash
# DaemonSet (roda um pod em cada nó do cluster)
kubectl apply -f Deployments/daemonset.yaml
kubectl get daemonsets -A

# CronJob (tarefa agendada no formato cron)
kubectl apply -f Deployments/cronjob.yaml
kubectl get cronjobs
kubectl get jobs   # cada execução agendada cria um Job
```

---

## Nossa primeira aplicação - v1

A aplicação tem um **backend** (FastAPI/Python) e um **frontend** (Streamlit) que se comunicam via Service.

### Rodar localmente com Docker Compose

```bash
cd v1
docker compose up --build
# frontend: http://localhost:8501
# backend:  http://localhost:8000/health
```

### Build e carregamento no Kind

```bash
cd v1
docker build -t ckad-backend:v1  ./backend
docker build -t ckad-frontend:v1 ./frontend

kind load docker-image ckad-backend:v1  --name ckad
kind load docker-image ckad-frontend:v1 --name ckad
```

### Deploy no cluster

```bash
# Criar o namespace
kubectl apply -f v1/k8s/namespace.yaml

# Backend
kubectl apply -f v1/k8s/backend/deployment.yaml
kubectl apply -f v1/k8s/backend/service.yaml
kubectl apply -f v1/k8s/backend/hpa.yaml

# Frontend
kubectl apply -f v1/k8s/frontend/configmap.yaml
kubectl apply -f v1/k8s/frontend/deployment.yaml
kubectl apply -f v1/k8s/frontend/service.yaml
kubectl apply -f v1/k8s/frontend/hpa.yaml

# Verificar tudo
kubectl get pods -n ckad
kubectl get svc -n ckad
```

### Validação e acesso

```bash
# Verificar labels e namespaces
kubectl get ns --show-labels
kubectl get pods -n ckad --show-labels

# Acessar o backend
kubectl port-forward svc/backend-svc -n ckad 8000:5000
curl http://localhost:8000/health
# {"status":"ok"}

# Acessar o frontend
kubectl port-forward svc/frontend-svc -n ckad 5000:5000
# Abrir http://localhost:5000 no navegador
```

---

## Gerar carga para testar o HPA

> O teste realizado no curso foi baseado na documentação: [php-apache](https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale-walkthrough/)

```bash
# Subir um pod temporário que bombardeia o deployment
kubectl run -n hpa -i --tty load-generator --rm --image=busybox:1.28 --restart=Never \
  -- /bin/sh -c "while sleep 0.01; do wget -q -O- http://php-apache; done"

# Em outro terminal, acompanhar o HPA escalando
kubectl get hpa -n hpa -w
```
