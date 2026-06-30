# Aula 15 - Gateway API (Bônus)

- O problema com o Ingress e por que a Gateway API surgiu
- GatewayClass, Gateway e HTTPRoute
- Comparação: Ingress vs Gateway API
- Instalando o Nginx Gateway Fabric
- Demo: mesmas apps do Ingress, agora via HTTPRoute

---

## Por que a Gateway API existe

O recurso Ingress, apesar de amplamente adotado, tem limitações que levaram ao design da **Gateway API**:

- Ingress é limitado a HTTP/HTTPS - sem suporte nativo a TCP, UDP, gRPC
- Configurações avançadas (timeouts, retries, traffic splitting) dependem de anotações proprietárias de cada controller
- Um único objeto Ingress mistura infraestrutura (quem gerencia) com regras de roteamento (o que rotear)

A Gateway API resolve isso separando essas responsabilidades em três recursos distintos.

## Os três recursos da Gateway API

### GatewayClass

Define qual controller vai gerenciar os Gateways. Equivalente ao `IngressClass`.

```yaml
apiVersion: gateway.networking.k8s.io/v1
kind: GatewayClass
metadata:
  name: nginx
spec:
  controllerName: gateway.nginx.org/nginx-gateway-controller
```

### Gateway

Define o ponto de entrada de rede: em qual porta e protocolo o controller vai escutar. Equivalente à configuração do LoadBalancer + listener.

```yaml
apiVersion: gateway.networking.k8s.io/v1
kind: Gateway
metadata:
  name: ckad-gateway
  namespace: nginx-gateway
spec:
  gatewayClassName: nginx
  listeners:
  - name: http
    port: 80
    protocol: HTTP
    allowedRoutes:
      namespaces:
        from: All
```

### HTTPRoute

Define as regras de roteamento: qual host vai para qual Service. Equivalente às `rules` do Ingress.

```yaml
apiVersion: gateway.networking.k8s.io/v1
kind: HTTPRoute
metadata:
  name: app01-route
  namespace: app01
spec:
  parentRefs:
  - name: ckad-gateway
    namespace: nginx-gateway
  hostnames:
  - "app01.127.0.0.1.nip.io"
  rules:
  - backendRefs:
    - name: app01-svc
      port: 5000
```

## Ingress vs Gateway API

| | Ingress | Gateway API |
|---|---|---|
| Protocolos | HTTP/HTTPS | HTTP, HTTPS, TCP, UDP, gRPC |
| Separação de responsabilidades | Não - tudo em um objeto | Sim - GatewayClass / Gateway / Route |
| Configurações avançadas | Anotações proprietárias | Campos nativos da spec |
| Maturidade | Estável (v1) | Estável (v1 desde K8s 1.28) |
| Portabilidade entre controllers | Baixa | Alta |

## Nginx Gateway Fabric

Esta aula usa o **Nginx Gateway Fabric** como controller da Gateway API - da mesma família do Nginx Ingress Controller usado na Aula 14.

A instalação requer dois passos: instalar os CRDs da Gateway API e depois instalar o controller via Helm.

---

## Pré-requisitos

- Cluster Kind com Calico (ver [Aula 6](../06-services-networking/README.md))
- Helm instalado (ver [Aula 12](../12-helm/README.md))
- `cloud-provider-kind` instalado (ver [Aula 14](../14-exposicao/README.md))

## Referências

- [Gateway API - Docs oficiais](https://gateway-api.sigs.k8s.io/)
- [Nginx Gateway Fabric](https://docs.nginx.com/nginx-gateway-fabric/)
- [Gateway API vs Ingress](https://gateway-api.sigs.k8s.io/concepts/api-overview/)

## Arquivos

| Arquivo/Pasta | Descrição |
|---------------|-----------|
| `comandos.md` | Comandos práticos da aula |
| `Gateway/gatewayclass.yaml` | GatewayClass nginx |
| `Gateway/gateway.yaml` | Gateway escutando na porta 80 |
| `Gateway/app01/httproute.yaml` | HTTPRoute roteando app01 |
| `Gateway/app02/httproute.yaml` | HTTPRoute roteando app02 |
