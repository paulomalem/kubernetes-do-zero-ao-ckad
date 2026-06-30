# Aula 11 - RBAC e Segurança | Comandos práticos

---

## ServiceAccounts

```bash
# Listar ServiceAccounts
kubectl get sa
kubectl get sa -n default

# Criar ServiceAccounts
kubectl create sa frontend-sa -n frontend
kubectl create sa backend-sa -n backend

# Verificar
kubectl get sa -n frontend
kubectl get sa -n backend
```

---

## Roles e RoleBindings (escopo por namespace)

### Cenário: frontend acessa pods, services e configmaps do próprio namespace

```bash
# Criar namespace
kubectl create ns frontend

# Criar a Role
kubectl create role frontend-role \
  --verb=get --verb=list --verb=watch \
  --resource=pods,services,configmaps \
  -n frontend

# Fazer o binding com a ServiceAccount
kubectl create rolebinding frontend-binding \
  --role=frontend-role \
  --serviceaccount=frontend:frontend-sa \
  -n frontend

# Validar permissões
kubectl auth can-i list pods -n frontend --as=system:serviceaccount:frontend:frontend-sa
# yes

# Confirmar que NÃO tem acesso ao outro namespace
kubectl auth can-i list pods -n backend --as=system:serviceaccount:frontend:frontend-sa
# no
```

---

## ClusterRoles e ClusterRoleBindings

### Cenário: backend usa ClusterRole mas com binding por namespace

```bash
# Criar namespace
kubectl create ns backend

# Criar a ClusterRole (permissões incluem secrets)
kubectl create clusterrole backend-role \
  --verb=get --verb=list --verb=watch \
  --resource=pods,services,configmaps,secrets

# Binding com escopo de namespace (RoleBinding usa ClusterRole)
kubectl create rolebinding backend-binding \
  --clusterrole=backend-role \
  --serviceaccount=backend:backend-sa \
  -n backend

# Validar
kubectl auth can-i list pods -n backend --as=system:serviceaccount:backend:backend-sa
# yes

kubectl auth can-i list pods -n frontend --as=system:serviceaccount:backend:backend-sa
# no
```

### Cenário: SRE com acesso de leitura em todo o cluster

```bash
# Criar namespace e SA
kubectl create ns sre
kubectl create sa sre-sa -n sre

# Criar ClusterRole
kubectl create clusterrole sre-role \
  --verb=get --verb=list --verb=watch \
  --resource=pods,nodes,namespaces

# Binding global (ClusterRoleBinding)
kubectl create clusterrolebinding sre-binding \
  --clusterrole=sre-role \
  --serviceaccount=sre:sre-sa

# Validar acesso em qualquer namespace
kubectl auth can-i list pods -n backend   --as=system:serviceaccount:sre:sre-sa  # yes
kubectl auth can-i list pods -n frontend  --as=system:serviceaccount:sre:sre-sa  # yes
kubectl auth can-i list nodes             --as=system:serviceaccount:sre:sre-sa  # yes
kubectl auth can-i delete nodes           --as=system:serviceaccount:sre:sre-sa  # no

# Ver todas as permissões de uma SA
kubectl auth can-i --list --as=system:serviceaccount:sre:sre-sa
kubectl auth can-i --list --as=system:serviceaccount:frontend:frontend-sa -n frontend
```

---

## Security Context e Pod Security Standards

```bash
# Criar namespace com modo restrito (PSS)
kubectl create ns seguro

kubectl label namespace seguro \
  pod-security.kubernetes.io/enforce=restricted \
  pod-security.kubernetes.io/warn=restricted \
  pod-security.kubernetes.io/audit=restricted

# Verificar labels aplicados
kubectl describe ns seguro

# Tentar aplicar um pod normal (vai falhar no namespace restrito)
kubectl apply -f RBAC-Segurança/nginx.yaml

# O pod com Security Context correto consegue subir
# Ver o manifesto nginx.yaml para a configuração necessária:
# - runAsNonRoot: true
# - allowPrivilegeEscalation: false
# - capabilities: drop: ["ALL"]
# - seccompProfile: RuntimeDefault
```

```bash
# Verificar o pod após corrigir o manifesto
kubectl get pods -n seguro
kubectl logs nginx -n seguro
```

> **Estratégia para namespaces restritos:**
> 1. Aplicar o manifesto e ler os erros de violação de PSS
> 2. Buscar `securityContext` na documentação do Kubernetes
> 3. Corrigir o manifesto por partes até funcionar
