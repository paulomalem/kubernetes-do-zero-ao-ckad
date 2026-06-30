# Aula 6 - Services e Networking | Comandos práticos

---

## 6.1 - ClusterIP

```bash
# Gerar o YAML do service sem aplicar (dry-run)
kubectl expose deployment backend -n ckad \
  --port=5000 --target-port=8000 \
  --type=ClusterIP \
  --dry-run=client -o yaml

# Aplicar o service
kubectl apply -f service.yaml

# Listar services no namespace
kubectl get svc -n ckad

# Ver detalhes: endpoints, selector, porta
kubectl describe svc backend-svc -n ckad

# Confirmar que os endpoints batem com os pods
kubectl get pods -n ckad -o wide
```

---

## 6.2 - NodePort

```bash
# Gerar YAML do NodePort
kubectl expose deployment frontend -n ckad \
  --port=5000 --target-port=5000 \
  --type=NodePort \
  --dry-run=client -o yaml

# Aplicar
kubectl apply -f service-nodeport.yaml

# Ver a porta atribuída (coluna PORT(S) mostra ex: 5000:31234/TCP)
kubectl get svc -n ckad

# Descobrir o IP interno do nó worker no Kind
kubectl get nodes -o wide
# NAME                 STATUS   ROLES    INTERNAL-IP
# ckad-worker          Ready    <none>   172.18.0.3

# Testar o NodePort diretamente pelo IP do nó
curl http://172.18.0.3:31234/health
# {"status":"ok"}

# Alternativa: acessar via docker exec no nó worker
docker exec ckad-worker curl http://localhost:31234/health
```

> **Dica:** A faixa de portas NodePort vai de **30000 a 32767**.
> Em produção, prefira LoadBalancer ou Ingress. NodePort é ideal para labs e testes rápidos.

---

## Dicas de curl para testar Services

### 1. Via port-forward (mais simples, sem precisar de IP)

```bash
# Abrir um túnel local para o service
kubectl port-forward svc/backend-svc -n ckad 5000:5000

# Em outro terminal, testar
curl http://localhost:5000/health
curl http://localhost:5000/items

# Testar o frontend
kubectl port-forward svc/frontend-svc -n ckad 8501:5000
# Acessar http://localhost:8501 no navegador
```

### 2. Via ClusterIP (dentro de um pod temporário)

```bash
# Descobrir o ClusterIP do service
kubectl get svc backend-svc -n ckad
# NAME          CLUSTER-IP     PORT(S)
# backend-svc   10.96.45.123   5000/TCP

# Subir um pod temporário com curl no mesmo namespace
kubectl run test-curl -n ckad --image=curlimages/curl:latest \
  --restart=Never --rm -it \
  -- curl http://backend-svc:5000/health

# Ou pelo FQDN completo (útil para testar de outro namespace)
kubectl run test-curl -n default --image=curlimages/curl:latest \
  --restart=Never --rm -it \
  -- curl http://backend-svc.ckad.svc.cluster.local:5000/health
```

### 3. Via DNS interno (testando resolução CoreDNS)

```bash
# Entrar em um pod existente e testar resolução de nomes
kubectl exec -it <nome-do-pod> -n ckad -- sh

# Dentro do pod:
curl http://backend-svc:5000/health                              # mesmo namespace
curl http://backend-svc.ckad:5000/health                        # namespace explícito
curl http://backend-svc.ckad.svc:5000/health
curl http://backend-svc.ckad.svc.cluster.local:5000/health      # FQDN completo

# Verificar como o pod resolve o DNS
cat /etc/resolv.conf
# nameserver 10.96.0.10   <- ClusterIP do CoreDNS
# search ckad.svc.cluster.local svc.cluster.local cluster.local
```

### 4. Via NodePort (Kind - usando IP do nó)

```bash
# Pegar o IP do nó e a porta NodePort
kubectl get nodes -o wide
kubectl get svc frontend-svc -n ckad

# Testar direto
curl http://<NODE_IP>:<NODE_PORT>/health

# Ou via docker exec se o nó for inacessível diretamente
docker exec ckad-worker curl http://localhost:<NODE_PORT>/health
```

---

## 6.7 - Nossa aplicação: criando os Services

```bash
# Aplicar service do backend (ClusterIP)
cd aplicacao/v1/k8s/backend
kubectl apply -f service.yaml

# Aplicar service do frontend
cd ../frontend
kubectl apply -f service.yaml

# Verificar ambos os services
kubectl get svc -n ckad

# Ver endpoints (confirmar que apontam para os pods certos)
kubectl describe svc backend-svc -n ckad
kubectl describe svc frontend-svc -n ckad

# Testar a comunicação frontend → backend via DNS
kubectl exec -it <pod-frontend> -n ckad -- sh
curl http://backend-svc:5000/health
```

---

## 6.8 - Instalação do Calico (recriar cluster)

> **Por quê?** O Kind usa o `kindnet` por padrão, que **não implementa** Network Policies.
> Para que as Network Policies funcionem de verdade, precisamos de um CNI compatível.

### Passo 1: deletar o cluster atual

```bash
# Verificar clusters existentes
kind get clusters
# ckad

# Deletar
kind delete cluster --name ckad

# Confirmar remoção
kind get clusters
# No kind clusters found.
```

### Passo 2: criar o cluster sem CNI padrão

O arquivo `Kind/kind-config.yaml` já está configurado com:
- `disableDefaultCNI: true` - desabilita o kindnet
- `podSubnet: 192.168.0.0/16` - range que o Calico espera

```bash
# Criar o cluster com a config do Calico
kind create cluster --config Kind/kind-config.yaml

# Os nós vão aparecer como NotReady até o Calico subir
kubectl get nodes
# NAME                 STATUS     ROLES           AGE
# ckad-control-plane   NotReady   control-plane   30s
# ckad-worker          NotReady   <none>          15s
```

### Passo 3: instalar o Calico

```bash
# Instalar o Calico v3.32.0
kubectl apply -f https://raw.githubusercontent.com/projectcalico/calico/v3.32.0/manifests/calico.yaml

# Acompanhar os pods do Calico subindo (aguardar ~2 minutos)
kubectl get pods -n kube-system -w | grep calico

# Quando todos estiverem Running, os nós ficam Ready
kubectl get nodes
# NAME                 STATUS   ROLES           AGE
# ckad-control-plane   Ready    control-plane   4m
# ckad-worker          Ready    <none>          3m
```

### Passo 4: instalar o Metric Server

```bash
kubectl apply -f Kind/metric-server.yaml

# Verificar
kubectl get pods -n kube-system | grep metrics
```

### Passo 5: reimplantar a aplicação

```bash
kubectl apply -f aplicacao/v1/k8s/namespace.yaml

kubectl apply -f aplicacao/v1/k8s/backend/deployment.yaml
kubectl apply -f aplicacao/v1/k8s/backend/service.yaml

kubectl apply -f aplicacao/v1/k8s/frontend/deployment.yaml
kubectl apply -f aplicacao/v1/k8s/frontend/service.yaml

kubectl get pods -n ckad
```

---

## 6.9 - Network Policies

```bash
# Criar um namespace de teste
kubectl create ns np

# Ver as Network Policies (inicialmente nenhuma)
kubectl get networkpolicies -n np   # ou: kubectl get netpol -n np

# Aplicar deny-all (bloqueia TODO tráfego)
kubectl apply -f NetworkPolicies/np-deny-all.yaml

# Subir a aplicação de teste
kubectl apply -f NetworkPolicies/deployment.yaml
kubectl apply -f NetworkPolicies/service.yaml

kubectl get pods -n np

# Testar que o tráfego está bloqueado
kubectl run test-curl -n np --image=curlimages/curl:latest \
  --restart=Never --rm -it \
  -- curl --max-time 3 http://backend01/health
# curl: (28) Connection timed out after 3001 milliseconds

# Aplicar a policy que permite tráfego específico
kubectl apply -f NetworkPolicies/np-custom.yaml

# Ver as policies ativas
kubectl describe netpol -n np

# Testar novamente
kubectl run frontend -n np --image=nginx:latest
kubectl exec -it frontend -n np -- curl http://backend01/health
```

> **Lembre-se:** Network Policy é **aditiva**. Múltiplas policies que afetam o mesmo pod se somam (OR lógico).
> Se não houver nenhuma policy, todo tráfego é permitido.

---

## 6.10 - Lab: Network Policies

```bash
# Verificar o que está rodando antes do lab
kubectl get all -n np

# Limpar as policies do exercício anterior
kubectl delete netpol --all -n np

# Referência oficial:
# https://kubernetes.io/docs/concepts/services-networking/network-policies/
```
