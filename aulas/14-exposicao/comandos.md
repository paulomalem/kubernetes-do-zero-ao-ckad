# Aula 14 - Exposição com Ingress | Comandos práticos

---

## Preparar o cluster

```bash
# Recriar cluster com Calico (necessário para o Ingress funcionar corretamente)
kind delete cluster --name ckad
kind create cluster --name ckad --config Kind/kind-config.yaml

kubectl apply -f https://raw.githubusercontent.com/projectcalico/calico/v3.32.0/manifests/calico.yaml
kubectl apply -f Kind/metric-server.yaml

kubectl get nodes
```

---

## Instalar o Nginx Ingress Controller

```bash
# Adicionar o repositório Helm
helm repo add ingress-nginx https://kubernetes.github.io/ingress-nginx
helm repo update

# Instalar o controller
helm install ingress-nginx ingress-nginx/ingress-nginx \
  -n ingress-nginx --create-namespace

# Verificar
kubectl get pods -n ingress-nginx
kubectl get svc -n ingress-nginx
# TYPE: LoadBalancer - EXTERNAL-IP ainda <pending>
```

---

## Obter EXTERNAL-IP com cloud-provider-kind

```bash
# Instalar (requer Go)
go install sigs.k8s.io/cloud-provider-kind@latest

# Rodar em terminal separado - fica em execução atribuindo IPs
cloud-provider-kind

# No terminal principal, aguardar o IP aparecer
kubectl get svc -n ingress-nginx -w
# ingress-nginx-controller   LoadBalancer   ...   172.27.0.5   80:...

# Testar: deve retornar 404 (controller ok, sem regras ainda)
curl -v http://172.27.0.5
```

---

## Verificar o IngressClass

```bash
kubectl get ingressclass
# NAME    CONTROLLER             PARAMETERS   AGE
# nginx   k8s.io/ingress-nginx   <none>       ...
```

---

## Deploy das aplicações de exemplo

### App 01 - nginx na porta 5000

```bash
kubectl create ns app01

kubectl apply -f Ingress/app01/deployment.yaml
kubectl apply -f Ingress/app01/service.yaml
kubectl apply -f Ingress/app01/ingress.yaml

kubectl get pods -n app01
kubectl get ingress -n app01
kubectl describe ingress app01-ingress -n app01
```

### App 02 - nginx na porta 6000

```bash
kubectl create ns app02

kubectl apply -f Ingress/app02/deployment.yaml
kubectl apply -f Ingress/app02/service.yaml
kubectl apply -f Ingress/app02/ingress.yaml

kubectl get pods -n app02
```

---

## Verificar todos os Ingresses

```bash
kubectl get ingress -A
# NAMESPACE   NAME            CLASS   HOSTS                      ADDRESS       PORTS
# app01       app01-ingress   nginx   app01.127.0.0.1.nip.io    172.27.0.5    80
# app02       app02-ingress   nginx   app02.127.0.0.1.nip.io    172.27.0.5    80
```

---

## Testar o roteamento 

```bash

# App 01
curl http://app01.127.0.0.1.nip.io

# App 02
curl http://app02.127.0.0.1.nip.io

# Se o domínio .nip.io não resolver corretamente (tente com --resolve)

EXTERNAL_IP=$(kubectl get svc ingress-nginx-controller -n ingress-nginx -o jsonpath='{.status.loadBalancer.ingress[0].ip}')

curl -v http://app01.127.0.0.1.nip.io --resolve "app01.127.0.0.1.nip.io:80:${EXTERNAL_IP}"

curl -v http://app02.127.0.0.1.nip.io --resolve "app02.127.0.0.1.nip.io:80:${EXTERNAL_IP}"
```

---

## Inspecionar recursos

```bash
# Ver detalhes do Ingress (backend, endpoints, rules)
kubectl describe ingress app01-ingress -n app01
kubectl describe ingress app02-ingress -n app02

# Confirmar que os endpoints estão populados
kubectl get endpoints app01-svc -n app01
kubectl get endpoints app02-svc -n app02

# Logs do controller (útil para debug)
kubectl logs -n ingress-nginx -l app.kubernetes.io/name=ingress-nginx
```

---

## Referências

- https://github.com/kubernetes/ingress-nginx
- https://kubernetes.io/docs/concepts/services-networking/ingress/
- https://kind.sigs.k8s.io/docs/user/loadbalancer/
