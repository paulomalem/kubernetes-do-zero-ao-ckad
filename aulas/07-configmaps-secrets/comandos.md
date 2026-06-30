# Aula 7 - ConfigMaps, Secrets e Configuração de Aplicações | Comandos práticos

---

## ConfigMaps

```bash
# Ver opções disponíveis
kubectl create configmap -h

# Criar namespace de teste
kubectl create ns envvars

# Criar ConfigMap com valores literais
kubectl create configmap app-config -n envvars \
  --from-literal=CONFIG01=config1 \
  --from-literal=CONFIG02=config2

# Listar ConfigMaps
kubectl get cm -n envvars

# Ver o conteúdo do ConfigMap
kubectl describe configmap app-config -n envvars

# Gerar YAML sem aplicar
kubectl create configmap app-config -n envvars \
  --from-literal=CONFIG01=config1 \
  --from-literal=CONFIG02=config2 \
  --dry-run=client -o yaml > Configmap-Secret/configmap.yaml

# Aplicar via manifesto
kubectl apply -f Configmap-Secret/configmap.yaml
```

---

## Secrets

```bash
# Ver opções disponíveis
kubectl create secret generic -h

# Criar Secret com valores literais
kubectl create secret generic app-secret -n envvars \
  --from-literal=SECRET01=supersecret \
  --from-literal=SECRET02=topsecret

# Listar Secrets
kubectl get secrets -n envvars

# Ver o Secret (valores aparecem em base64)
kubectl describe secret app-secret -n envvars
kubectl get secret app-secret -n envvars -o yaml

# Decodificar um valor específico
kubectl get secret app-secret -n envvars \
  -o jsonpath='{.data.SECRET01}' | base64 -d

# Decodificar todos os valores
kubectl get secret app-secret -n envvars \
  -o jsonpath='{.data.*}' | base64 -d

# Gerar YAML sem aplicar
kubectl create secret generic app-secret -n envvars \
  --from-literal=SECRET01=supersecret \
  --from-literal=SECRET02=topsecret \
  --dry-run=client -o yaml > Configmap-Secret/secret.yaml
```

---

## Injetando ConfigMap e Secret no Deployment

```bash
# Aplicar o deployment que usa ConfigMap e Secret como env vars
kubectl apply -f Configmap-Secret/deployment.yaml

# Verificar os pods
kubectl get pods -n envvars

# Confirmar que as variáveis foram injetadas
kubectl describe pod test-envvar-<hash> -n envvars | grep -A5 Environment

# Entrar no container e verificar
kubectl exec -ti test-envvar-<hash> -n envvars -- bash
# Dentro do container:
env | grep CONFIG
env | grep SECRET
```

---

## Atualizando ConfigMap e aplicando sem downtime

```bash
# Editar o ConfigMap
kubectl edit configmap app-config -n envvars

# Ou aplicar nova versão via arquivo
kubectl apply -f Configmap-Secret/configmap.yaml

# Reiniciar o deployment para pegar as novas configs
kubectl rollout restart deployment/test-envvar -n envvars

# Acompanhar
kubectl get pods -n envvars
```

> **Importante:** pods existentes **não** atualizam variáveis de ambiente automaticamente quando o ConfigMap muda.
> É necessário reiniciar o deployment com `kubectl rollout restart`.
