# Aula 11 - RBAC e Segurança

- ServiceAccounts
- Roles e RoleBindings (escopo por namespace)
- ClusterRoles e ClusterRoleBindings (escopo global)
- `kubectl auth can-i` para validar permissões
- Pod Security Standards (PSS) e Security Context

---

## ServiceAccounts

Toda aplicação rodando no Kubernetes tem uma identidade: a **ServiceAccount**. Por padrão, Pods usam a SA `default` do namespace - sem permissões especiais. Em produção, cada serviço deve ter sua própria SA com permissões mínimas necessárias.

## Roles e RoleBindings

**Role**: define o que pode ser feito (`verbs`: get, list, watch, create, delete) sobre que recursos (`resources`: pods, services, configmaps).

**RoleBinding**: conecta uma Role a uma ServiceAccount dentro de um namespace específico.

```bash
kubectl auth can-i list pods -n frontend --as=system:serviceaccount:frontend:frontend-sa
```

## ClusterRoles e ClusterRoleBindings

Quando as permissões precisam cruzar namespaces ou envolver recursos globais (nodes, namespaces), usa-se **ClusterRole** + **ClusterRoleBinding**. Um ClusterRole pode ser vinculado a um namespace específico via **RoleBinding** - útil para reutilizar a definição de permissões em múltiplos namespaces.

## Pod Security Standards (PSS)

O Kubernetes define três modos de política de segurança para namespaces: `privileged`, `baseline` e `restricted`. No modo `restricted`, pods precisam configurar Security Context corretamente:

```yaml
securityContext:
  runAsNonRoot: true
  allowPrivilegeEscalation: false
  capabilities:
    drop: ["ALL"]
  seccompProfile:
    type: RuntimeDefault
```

O arquivo `RBAC-Seguranca/nginx.yaml` é o manifesto corrigido que passa no namespace `restricted`.

---

## Pré-requisitos

- Cluster Kind rodando (ver [Aula 3](../03-configurando-ambiente/README.md))

## Arquivos

| Arquivo | Descrição |
|---------|-----------|
| `comandos.md` | Comandos e cenários práticos de RBAC |
| `RBAC-Seguranca/nginx.yaml` | Pod com Security Context correto para namespace `restricted` |
| `RBAC-Seguranca/lab-roles-bindings.txt` | Roteiro completo do lab: SA, Role, RoleBinding, ClusterRole |
| `RBAC-Seguranca/lab-pss.txt` | Roteiro do lab de Pod Security Standards |
