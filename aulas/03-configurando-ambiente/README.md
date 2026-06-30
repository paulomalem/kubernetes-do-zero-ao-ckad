# Aula 3 - Configurando o Ambiente

- Instalação do Docker
- Instalação do Kind
- Instalação do kubectl
- Criando o cluster local com Kind
- Configurando aliases e autocompletion

---

## Docker

O Docker é o runtime de containers que usamos para buildar as imagens da aplicação e que o Kind utiliza internamente para criar os nós do cluster.

Instalação via documentação oficial. No **Windows**, habilite o WSL 2 antes de instalar.

```bash
docker version
docker run hello-world   # valida que está funcionando
```

## Kind

Kind (Kubernetes in Docker) cria um cluster Kubernetes completo rodando dentro de containers Docker. É a ferramenta que usamos durante todo o curso como ambiente local.

O arquivo `kind-config.yaml` desta aula define um cluster com:
- 1 control-plane
- 2 workers

```bash
kind create cluster --name ckad --config kind-config.yaml
kind get clusters
```

> Versões de imagem Kubernetes disponíveis no Kind no momento da gravação:
> `v1.31.0` · `v1.32.11` · `v1.33.7` · `v1.34.3` · `v1.35.0`

## kubectl

A CLI oficial do Kubernetes. Todos os comandos do curso passam por ela.

```bash
kubectl version --client

# Alias essencial - sem isso, os comandos ficam enormes
alias k=kubectl
```

---

## Pré-requisitos

- Sistema operacional Linux, macOS ou Windows com WSL 2

## Arquivos

| Arquivo | Descrição |
|---------|-----------|
| `comandos.md` | Links de instalação + comandos de validação e criação do cluster |
| `kind-config.yaml` | Config do cluster Kind: 1 control-plane + 2 workers |
