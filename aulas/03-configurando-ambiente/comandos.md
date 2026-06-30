# Aula 3 - Configurando o Ambiente | Comandos práticos

---

## Instalação das ferramentas

### Docker

- **Docker Engine:** https://docs.docker.com/engine/install/
- **Docker Desktop:** https://www.docker.com/products/docker-desktop/

> **Windows:** habilite o WSL 2 antes de instalar o Docker Desktop.

```bash
# Validar instalação
docker version
docker run hello-world
```

### Kind

- **Documentação oficial:** https://kind.sigs.k8s.io/docs/user/quick-start/#installation
- **Releases disponíveis:** https://github.com/kubernetes-sigs/kind/releases

```bash
# Validar instalação
kind version
```

> Versões de imagens Kubernetes disponíveis no Kind (no momento da gravação):
> `v1.31.0` · `v1.31.14` · `v1.32.11` · `v1.33.7` · `v1.34.3` · `v1.35.0`

### kubectl

- **Documentação oficial:** https://kubernetes.io/docs/tasks/tools/

```bash
# Validar instalação
kubectl version --client
```

---

## Criando e gerenciando o cluster

```bash
# Criar cluster padrão (sem config)
kind create cluster

# Criar cluster com nome e config personalizada
kind create cluster --name ckad --config kind-config.yaml

# Listar clusters
kind get clusters

# Deletar cluster
kind delete cluster --name ckad
```

---

## Verificando o cluster

```bash
# Confirmar contexto ativo
kubectl config current-context

# Listar os nós
kubectl get nodes

# Acompanhar os nós ficarem Ready
kubectl get nodes -w
```

---

## Produtividade: alias e autocompletion

```bash
# Alias essencial - salve no seu .bashrc ou .zshrc
alias k=kubectl

# Autocompletion (bash)
source <(kubectl completion bash)
echo "source <(kubectl completion bash)" >> ~/.bashrc

# Autocompletion com o alias k
complete -o default -F __start_kubectl k
```
