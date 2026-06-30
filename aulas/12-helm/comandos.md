# Aula 12 - Helm | Comandos práticos

---

## Verificar e explorar

```bash
# Versão do Helm
helm version

# Ver todos os subcomandos
helm -h

# Buscar charts no Artifact Hub
helm search hub podinfo
```

---

## Instalando e gerenciando releases

```bash
# Instalar um chart diretamente de um repositório OCI
helm install abacate oci://ghcr.io/stefanprodan/charts/podinfo --version 6.11.2

# Listar releases instaladas
helm list

# Ver pods criados pelo Helm
kubectl get pods

# Acessar a aplicação
kubectl port-forward svc/abacate-podinfo 5000:9898

# Atualizar a release (upgrade) alterando um valor
helm upgrade --install abacate oci://ghcr.io/stefanprodan/charts/podinfo \
  --version 6.11.2 \
  --set replicaCount=10

kubectl get pods

# Ver histórico de revisões da release
helm history abacate

# Fazer rollback para a revisão 1
helm rollback abacate 1
helm history abacate

# Desinstalar a release
helm uninstall abacate
helm list
kubectl get pods
```

---

## Inspecionando charts

```bash
# Ver metadados do chart
helm show chart oci://ghcr.io/stefanprodan/charts/podinfo --version 6.11.2

# Ver tudo (chart + values + README)
helm show all oci://ghcr.io/stefanprodan/charts/podinfo

# Baixar o chart como .tgz
helm pull oci://ghcr.io/stefanprodan/charts/podinfo --version 6.11.2

# Baixar e descompactar
helm pull oci://ghcr.io/stefanprodan/charts/podinfo --version 6.11.2 --untar
ls podinfo/
```

---

## Instalando chart local (com customização de values)

```bash
# Entrar na pasta do chart descompactado
cd podinfo

# Instalar a partir do diretório local usando o values.yaml padrão
helm install podinfo-local . -f values.yaml

helm list
helm history podinfo-local

kubectl get pods
kubectl get deployments

# Atualizar com novos values
helm upgrade --install podinfo-local . -f values.yaml

helm uninstall podinfo-local
```

---

## Criando seu próprio chart

```bash
# Criar a estrutura do chart
helm create demo-helm

cd demo-helm
ls
# Chart.yaml  values.yaml  templates/  ...
```

```bash
# Instalar o chart em diferentes ambientes via values files
helm upgrade --install demo-helm . -f values-dev.yaml
kubectl get pods

helm upgrade --install demo-helm . -f values-stg.yaml
kubectl get pods

helm upgrade --install demo-helm . -f values-prd.yaml
kubectl get pods

# Histórico
helm history demo-helm

# Rollback
helm rollback demo-helm 1
```

---

## Renderizando templates (sem instalar)

```bash
# Ver todos os manifestos que seriam aplicados
helm template demo-helm .

# Útil para depurar o chart antes de instalar
```

> Os charts utilizados na aula estão em:
> - `Helm/demo-helm/` - chart criado do zero na aula
> - `Helm/podinfo/` - chart oficial do podinfo (baixado com `helm pull --untar`)
