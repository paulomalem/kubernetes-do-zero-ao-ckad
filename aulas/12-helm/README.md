# Aula 12 - Helm

- O problema que o Helm resolve
- Anatomia de um chart
- Instalando e gerenciando releases
- Upgrade, rollback e histórico
- Criando seu próprio chart

---

## O problema que o Helm resolve

Deployments complexos no Kubernetes exigem muitos YAMLs repetitivos - e pior: YAMLs diferentes para cada ambiente (dev, staging, prod). O Helm resolve isso com **charts**: pacotes de templates parametrizáveis que geram os manifests finais.

Em vez de manter 3 copies do mesmo deployment com valores diferentes, você mantém um chart e 3 arquivos de values.

## Conceitos fundamentais

- **Chart**: pacote com templates e values padrão
- **Release**: uma instalação de um chart no cluster (nome + chart + values)
- **Values**: variáveis que preenchem os templates (`values.yaml`, `values-dev.yaml`)

```bash
helm install <release> <chart>          # instalar
helm upgrade --install <release> <chart> # instalar ou atualizar
helm rollback <release> <revisão>        # voltar para versão anterior
helm uninstall <release>                 # remover
```

## Múltiplos ambientes com values files

O chart `demo-helm` criado na aula tem três arquivos de values - um por ambiente. O comportamento muda (réplicas, imagem, recursos) sem alterar nenhum template.

```bash
helm upgrade --install demo-helm . -f values-dev.yaml
helm upgrade --install demo-helm . -f values-prd.yaml
```

## `helm template` - renderizar sem instalar

Exibe todos os manifests que seriam gerados, sem aplicar nada. Fundamental para revisar e debugar o chart antes de instalar.

---

## Pré-requisitos

- Cluster Kind rodando (ver [Aula 3](../03-configurando-ambiente/README.md))
- Helm instalado: https://helm.sh/docs/intro/install/

## Arquivos

| Arquivo/Pasta | Descrição |
|---------------|-----------|
| `comandos.md` | Comandos práticos da aula |
| `Helm/demo-helm/` | Chart criado do zero na aula |
| `Helm/demo-helm/values-dev.yaml` | Values para desenvolvimento |
| `Helm/demo-helm/values-stg.yaml` | Values para staging |
| `Helm/demo-helm/values-prd.yaml` | Values para produção |
