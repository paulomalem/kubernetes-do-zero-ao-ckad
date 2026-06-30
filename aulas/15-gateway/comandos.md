# Aula 15 - Gateway API | Comandos práticos

---

## Preparar o cluster

```bash
# Reusar o cluster da Aula 14 (com Calico e cloud-provider-kind)
# Ou recriar:
kind delete cluster --name ckad
kind create cluster --name ckad --config Kind/kind-config.yaml
kubectl apply -f https://raw.githubusercontent.com/projectcalico/calico/v3.32.0/manifests/calico.yaml
kubectl apply -f Kind/metric-server.yaml
kubectl get nodes
```

---

## Instalar os CRDs da Gateway API

> **Importante:** os CRDs do Gateway API devem ser instalados ANTES do Nginx Gateway Fabric.
> Se o NGF subir sem os CRDs, o pod entra em crash com erro `no matches for kind "NginxProxy"`.

```bash
# Instalar os CRDs padrão da Gateway API (v1.2.0)
kubectl apply -f https://github.com/kubernetes-sigs/gateway-api/releases/download/v1.2.0/standard-install.yaml

# Confirmar que os CRDs estão presentes antes de continuar
kubectl get crd | grep gateway.networking.k8s.io
# gatewayclasses.gateway.networking.k8s.io
# gateways.gateway.networking.k8s.io
# httproutes.gateway.networking.k8s.io
# referencegrants.gateway.networking.k8s.io
```

---

## Instalar o Nginx Gateway Fabric

```bash
# Instalar via Helm (CRDs já devem estar presentes)
helm install ngf oci://ghcr.io/nginxinc/charts/nginx-gateway-fabric \
  --create-namespace -n nginx-gateway \
  --set service.type=LoadBalancer

# Verificar que o pod subiu sem erros
kubectl get pods -n nginx-gateway
kubectl logs -n nginx-gateway -l app.kubernetes.io/name=nginx-gateway-fabric --tail=20

kubectl get svc -n nginx-gateway
# TYPE: LoadBalancer - aguardar EXTERNAL-IP

# Rodar o cloud-provider-kind em terminal separado
cloud-provider-kind

# Aguardar o IP
kubectl get svc -n nginx-gateway -w
```

---

## Verificar o GatewayClass

```bash
kubectl get gatewayclass
# NAME    CONTROLLER                               ACCEPTED   AGE
# nginx   gateway.nginx.org/nginx-gateway-controller   True   ...
```

---

## Criar o Gateway

```bash
kubectl apply -f Gateway/gatewayclass.yaml
kubectl apply -f Gateway/gateway.yaml

kubectl get gateway -n nginx-gateway
kubectl describe gateway ckad-gateway -n nginx-gateway
# Confirmar: Programmed = True
```

---

## Deploy das aplicações de exemplo

```bash
# As mesmas apps da Aula 14 - reusar os namespaces e deployments
kubectl create ns app01
kubectl apply -f Ingress/app01/deployment.yaml
kubectl apply -f Ingress/app01/service.yaml

kubectl create ns app02
kubectl apply -f Ingress/app02/deployment.yaml
kubectl apply -f Ingress/app02/service.yaml
```

---

## Criar as HTTPRoutes

```bash
# App 01
kubectl apply -f Gateway/app01/httproute.yaml
kubectl get httproute -n app01
kubectl describe httproute app01-route -n app01

# App 02
kubectl apply -f Gateway/app02/httproute.yaml
kubectl get httproute -n app02

# Ver todas as HTTPRoutes
kubectl get httproute -A
```

---

## Testar o roteamento

```bash
EXTERNAL_IP=$(kubectl get svc -n nginx-gateway -o jsonpath='{.items[0].status.loadBalancer.ingress[0].ip}')

curl http://app01.127.0.0.1.nip.io
curl http://app02.127.0.0.1.nip.io
```

---

## Comparar com Ingress

```bash
# Ingress (Aula 14): um objeto com tudo dentro
kubectl get ingress -A

# Gateway API (Aula 15): separado em GatewayClass → Gateway → HTTPRoute
kubectl get gatewayclass
kubectl get gateway -A
kubectl get httproute -A
```

---

## Referências

- https://gateway-api.sigs.k8s.io/
- https://docs.nginx.com/nginx-gateway-fabric/
