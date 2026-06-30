# Aula 7 - ConfigMaps, Secrets e Configuração de Aplicações

- ConfigMaps: configurações não-sensíveis
- Secrets: dados sensíveis em base64
- Injetando variáveis de ambiente com `envFrom`
- Decodificando Secrets com `jsonpath` + `base64 -d`
- Atualizando configurações e reiniciando deployments

---

## ConfigMap

Armazena configurações não-sensíveis como pares chave-valor. Pode ser consumido como variáveis de ambiente ou montado como arquivo dentro do container.

Criado via comando imperativo:
```bash
kubectl create configmap app-config -n envvars \
  --from-literal=CONFIG01=config1 \
  --from-literal=CONFIG02=config2
```

## Secret

Igual ao ConfigMap, mas para dados sensíveis. Os valores são armazenados em **base64** - não é criptografia, é encoding. Qualquer pessoa com acesso ao cluster pode decodificar.

```bash
kubectl get secret app-secret -n envvars \
  -o jsonpath='{.data.SECRET01}' | base64 -d
```

## Injetando no Deployment com `envFrom`

O Deployment de referência (`Configmap-Secret/deployment.yaml`) usa `envFrom` para injetar **todos** os valores do ConfigMap e do Secret de uma vez como variáveis de ambiente.

> **Importante:** pods existentes **não** atualizam automaticamente quando o ConfigMap muda.
> É necessário `kubectl rollout restart` para o novo pod pegar as configs atualizadas.

---

## Pré-requisitos

- Cluster Kind rodando (ver [Aula 3](../03-configurando-ambiente/README.md))

## Arquivos

| Arquivo | Descrição |
|---------|-----------|
| `comandos.md` | Comandos práticos da aula |
| `Configmap-Secret/configmap.yaml` | ConfigMap de referência |
| `Configmap-Secret/secret.yaml` | Secret de referência (valores em base64) |
| `Configmap-Secret/deployment.yaml` | Deployment com `envFrom` para ConfigMap e Secret |
