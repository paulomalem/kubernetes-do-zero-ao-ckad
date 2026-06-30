# Aula 14 - Exposição de Aplicações com Ingress

- O que é um Ingress Controller e por que precisamos dele
- IngressClass: identificando o controller
- Recurso Ingress: roteamento por host e path
- Instalando o Nginx Ingress Controller via Helm
- Obtendo EXTERNAL-IP no Kind com `cloud-provider-kind`
- Expondo duas aplicações no mesmo IP com hosts diferentes

---

## Por que o Ingress existe

Services do tipo `NodePort` e `LoadBalancer` resolvem conectividade, mas cada serviço precisa de seu próprio endereço ou porta. O Ingress resolve isso: **um único ponto de entrada** que roteia tráfego para múltiplos serviços com base no host ou path da requisição.

Para o Ingress funcionar, é preciso instalar um **Ingress Controller** - o componente que lê os recursos Ingress e implementa as regras de roteamento. O mais usado é o **Nginx Ingress Controller**.

## IngressClass

O `IngressClass` identifica qual controller vai gerenciar um recurso Ingress. Ao criar um Ingress com `ingressClassName: nginx`, o controller Nginx assume a responsabilidade de implementar aquelas regras.

```bash
kubectl get ingressclass
# NAME    CONTROLLER             PARAMETERS   AGE
# nginx   k8s.io/ingress-nginx   <none>       5m
```

## Recurso Ingress

O Ingress define regras de roteamento: qual host HTTP vai para qual Service.

```yaml
spec:
  ingressClassName: nginx
  rules:
  - host: "app01.127.0.0.1.nip.io"
    http:
      paths:
      - pathType: Prefix
        path: "/"
        backend:
          service:
            name: app01-svc
            port:
              number: 5000
```

O domínio `*.127.0.0.1.nip.io` resolve automaticamente para `127.0.0.1` - sem DNS customizado.

## Nginx Ingress Controller via Helm

Instalado via Helm no namespace `ingress-nginx`. Cria um Service do tipo `LoadBalancer` que expõe o controller externamente.

```bash
helm repo add ingress-nginx https://kubernetes.github.io/ingress-nginx
helm install ingress-nginx ingress-nginx/ingress-nginx -n ingress-nginx --create-namespace
```

## EXTERNAL-IP no Kind com cloud-provider-kind

Em clusters reais (EKS, GKE, AKS), um Service `LoadBalancer` recebe um IP externo automaticamente do cloud provider. No Kind, isso não acontece por padrão. O `cloud-provider-kind` simula esse comportamento, atribuindo um IP real ao LoadBalancer dentro do ambiente local.

```bash
cloud-provider-kind   # rodar em terminal separado, fica em execução
kubectl get svc -n ingress-nginx -w   # aguardar EXTERNAL-IP aparecer
```

## Demo: duas apps no mesmo IP

A aula demonstra dois deployments (`app01` e `app02`) acessíveis pelo **mesmo EXTERNAL-IP** do Nginx, diferenciados apenas pelo host HTTP:

| URL | Destino |
|-----|---------|
| `http://app01.127.0.0.1.nip.io` | app01-svc:5000 (namespace app01) |
| `http://app02.127.0.0.1.nip.io` | app02-svc:6000 (namespace app02) |

---

## Pré-requisitos

- Cluster Kind com Calico (ver [Aula 6](../06-services-networking/README.md))
- Helm instalado (ver [Aula 12](../12-helm/README.md))
- Go instalado (para `cloud-provider-kind`)

## Referências

- [Nginx Ingress Controller](https://github.com/kubernetes/ingress-nginx)
- [Kubernetes Docs - Ingress](https://kubernetes.io/docs/concepts/services-networking/ingress/)
- [Kind - LoadBalancer](https://kind.sigs.k8s.io/docs/user/loadbalancer/)

## Arquivos

| Arquivo/Pasta | Descrição |
|---------------|-----------|
| `comandos.md` | Comandos práticos da aula |
| `Ingress/app01/` | Deployment, Service e Ingress da aplicação 01 |
| `Ingress/app02/` | Deployment, Service e Ingress da aplicação 02 |
