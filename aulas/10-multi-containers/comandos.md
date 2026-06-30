# Aula 10 - Multi-container Pods, Init Containers e Sidecars | Comandos práticos

---

## Init Containers

Um init container roda **antes** dos containers principais e deve completar com sucesso para o pod iniciar.

```bash
# Aplicar o pod com init container
kubectl apply -f Multi-Containers/init-container.yaml

# Verificar o pod (observar fase: Init)
kubectl get pods

# Acompanhar os eventos de inicialização
kubectl describe pod init-container

# Logs do init container
kubectl logs init-container -c preparador

# Logs do container principal (após o init concluir)
kubectl logs init-container -c core-container

# Ver logs de todos os containers de uma vez
kubectl logs init-container --all-containers=true
```

> O manifesto `init-container.yaml` demonstra um init container que prepara um arquivo em `/data/config.txt`
> via `emptyDir`, que o container principal lê em seguida.

---

## Sidecar Containers

Rodam em paralelo ao container principal, no mesmo pod - compartilhando volumes e rede.

```bash
# Aplicar o pod com sidecar
kubectl apply -f Multi-Containers/sidecar.yaml

# Verificar o pod
kubectl get pods
kubectl describe pod sidecar

# Logs do container principal (gera logs)
kubectl logs sidecar -c core-container

# Logs do sidecar (coleta/lê os logs)
kubectl logs sidecar -c sidecar
```

> O manifesto `sidecar.yaml` demonstra um core-container que escreve logs em `/logs/application.log`
> e um sidecar que lê esses logs em tempo real via `tail -f`.

---

## Ephemeral Containers (debug ao vivo)

Permitem injetar um container temporário em um pod em execução para diagnóstico, sem reiniciá-lo.

```bash
# Aplicar o pod de exemplo
kubectl apply -f Multi-Containers/ephemeral-container.yaml

kubectl get pods

# Injetar container de debug no pod em execução
kubectl debug -it ephemeral-container --image=busybox --target=core-container

# Verificar os containers do pod (incluindo o efêmero)
kubectl describe pod ephemeral-container
```

> `--target=core-container` faz o container efêmero compartilhar o namespace de processo do container alvo,
> permitindo inspecionar seus processos e filesystem.

---

## Jobs e CronJobs

```bash
# Aplicar e acompanhar um Job
kubectl apply -f Multi-Containers/job-comentado.yaml
kubectl get jobs
kubectl get pods  # pod do Job vai aparecer

# Aplicar e acompanhar um CronJob
kubectl apply -f Multi-Containers/cronjob-comentado.yaml
kubectl get cronjobs
kubectl get jobs   # cada execução cria um Job
kubectl get pods   # cada Job cria um pod
```

---

## Subindo a aplicação v3 (com sidecar log-collector)

```bash
# Recriar o cluster com Calico (necessário para esta versão)
kind delete cluster --name ckad
kind create cluster --name ckad --config Kind/kind-config.yaml
kubectl apply -f https://raw.githubusercontent.com/projectcalico/calico/v3.32.0/manifests/calico.yaml
kubectl apply -f Kind/metric-server.yaml

# Build das imagens v3
docker build -t ckad-backend:v3  ./backend
docker build -t ckad-frontend:v3 ./frontend

# Carregar no Kind
kind load docker-image ckad-backend:v3  --name ckad
kind load docker-image ckad-frontend:v3 --name ckad

# Aplicar manifestos
kubectl apply -f v3/k8s/namespace.yaml

for i in ./v3/k8s/backend/*.yaml; do kubectl apply -f $i; done
for i in ./v3/k8s/frontend/*.yaml; do kubectl apply -f $i; done

# Verificar
kubectl get pods -n ckad

# Ver os dois containers do pod de backend (backend + log-collector)
kubectl logs backend-<hash> -n ckad -c backend
kubectl logs backend-<hash> -n ckad -c log-collector

# Acessar a aplicação
kubectl port-forward svc/frontend-svc -n ckad 5000:5000
```
