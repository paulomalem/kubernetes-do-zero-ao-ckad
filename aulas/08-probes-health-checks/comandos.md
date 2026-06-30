# Aula 8 - Probes e Health Checks | Comandos práticos

---

## Subindo a aplicação v2 (com Probes configuradas)

```bash
# Build das imagens v2
docker build -t ckad-backend:v2  ./backend
docker build -t ckad-frontend:v2 ./frontend

# Carregar no Kind
kind load docker-image ckad-backend:v2  --name ckad
kind load docker-image ckad-frontend:v2 --name ckad

# Aplicar os manifestos
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/backend/configmap.yaml
kubectl apply -f k8s/backend/secret.yaml
kubectl apply -f k8s/backend/deployment.yaml
kubectl apply -f k8s/backend/service.yaml
kubectl apply -f k8s/backend/hpa.yaml
kubectl apply -f k8s/backend/pdb.yaml
kubectl apply -f k8s/frontend/configmap.yaml
kubectl apply -f k8s/frontend/deployment.yaml
kubectl apply -f k8s/frontend/service.yaml
kubectl apply -f k8s/frontend/hpa.yaml
kubectl apply -f k8s/frontend/pdb.yaml

# Verificar
kubectl get pods -n ckad

# Acessar a aplicação
kubectl port-forward svc/frontend-svc -n ckad 5000:5000
```

> Os manifestos da aplicação v2 estão na pasta `v2/`.

---

## Observando as Probes em ação

```bash
# Ver as probes configuradas no pod
kubectl describe pod backend-<hash> -n ckad | grep -A15 "Liveness\|Readiness\|Startup"

# Acompanhar eventos do pod (ver falhas de probe)
kubectl get events -n ckad --sort-by=.lastTimestamp

# Acompanhar reinicializações (coluna RESTARTS)
kubectl get pods -n ckad -w
```

---

## Referência: Liveness Probe

Detecta quando a aplicação travou (processo vivo, mas app não responde). O Kubernetes **reinicia o container** quando a probe falha.

```yaml
livenessProbe:
  httpGet:
    path: /health/live
    port: 8000
  initialDelaySeconds: 20   # tempo de graça para o app inicializar
  periodSeconds: 15          # intervalo entre verificações
  failureThreshold: 3        # falhas consecutivas para reiniciar
```

```bash
# Tipos de probe
# httpGet  → faz uma requisição HTTP GET (mais comum)
# exec     → executa um comando dentro do container
# tcpSocket → verifica se a porta está aberta (útil para bancos)
```

---

## Referência: Readiness Probe

Determina se o pod está **pronto para receber tráfego**. Quando falha, o pod é removido dos endpoints do Service - sem reiniciar.

```yaml
readinessProbe:
  httpGet:
    path: /health/ready
    port: 8000
  initialDelaySeconds: 2
  periodSeconds: 10
  failureThreshold: 3
```

---

## Referência: Startup Probe

Útil para aplicações lentas para inicializar. Enquanto a startup probe não passa, liveness e readiness ficam pausadas.

```yaml
startupProbe:
  httpGet:
    path: /health/startup
    port: 8000
  failureThreshold: 12   # 12 tentativas × 5s = 60s de janela
  periodSeconds: 5
```

---

## PodDisruptionBudget (PDB)

Garante disponibilidade mínima durante manutenções (ex: `kubectl drain`).

```bash
# Criar PDB via manifesto
kubectl apply -f k8s/backend/pdb.yaml

# Verificar PDB
kubectl get pdb -n ckad
kubectl describe pdb backend-pdb -n ckad
```

```yaml
# Referência de estrutura do PDB
apiVersion: policy/v1
kind: PodDisruptionBudget
metadata:
  name: backend-pdb
  namespace: ckad
spec:
  minAvailable: 2       # mínimo de pods disponíveis durante disrupção
  selector:
    matchLabels:
      app: backend
```

---

## Graceful Shutdown

Configurado diretamente no Deployment (ver `v2/k8s/backend/deployment.yaml`):

```yaml
spec:
  terminationGracePeriodSeconds: 30   # tempo para o app encerrar graciosamente
  containers:
    - name: backend
      lifecycle:
        preStop:
          exec:
            command: ["sh", "-c", "sleep 5"]   # garante que o endpoint seja removido antes do SIGTERM
```
