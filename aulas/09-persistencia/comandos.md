# Aula 9 - Persistência e Armazenamento | Comandos práticos

---

## Configuração inicial

```bash
# Criar namespace para os exemplos
kubectl create ns volumes
```

---

## emptyDir - volume efêmero

O `emptyDir` é criado quando o pod inicia e destruído quando o pod é removido. Ideal para compartilhar dados entre containers do mesmo pod.

```bash
# Aplicar o deployment com emptyDir
kubectl apply -f Volumes/1-deployment-emptyDir.yaml

# Verificar o pod
kubectl get pods -n volumes

# Entrar no container e verificar o volume montado em /data
kubectl exec -ti nginx-<hash> -n volumes -- bash
# Dentro do container:
ls /data
echo "teste" > /data/arquivo.txt
cat /data/arquivo.txt

# Reiniciar o deployment e verificar que o arquivo foi perdido (comportamento esperado)
kubectl rollout restart deployment/nginx -n volumes
kubectl get pods -n volumes
kubectl exec -ti nginx-<novo-hash> -n volumes -- bash
ls /data  # arquivo.txt não existe mais
```

---

## PersistentVolume e PersistentVolumeClaim - provisionamento estático

```bash
# Verificar StorageClasses disponíveis no cluster
kubectl get storageclass

# Aplicar PV + PVC + Deployment (provisionamento estático)
kubectl apply -f Volumes/2-deployment-pv-pvc-estatico.yaml

# Verificar PersistentVolume (recurso global, sem namespace)
kubectl get pv

# Verificar PersistentVolumeClaim (com namespace)
kubectl get pvc -n volumes

# Verificar o pod
kubectl get pods -n volumes -o wide

# Entrar no container e gravar dados no volume persistente
kubectl exec -ti nginx-<hash> -n volumes -- bash
echo "dado persistente" > /data/arquivo.txt

# Reiniciar o deployment e verificar que os dados foram mantidos
kubectl rollout restart deployment/nginx -n volumes
kubectl get pods -n volumes
kubectl exec -ti nginx-<novo-hash> -n volumes -- bash
cat /data/arquivo.txt  # dado persiste!
```

---

## StorageClass - provisionamento dinâmico

```bash
# Aplicar deployment com StorageClass (PVC criado automaticamente)
kubectl apply -f Volumes/3-deployment-storageclass.yaml

# Verificar PVC criado dinamicamente
kubectl get pvc -n volumes

# PV é criado automaticamente pelo provisioner
kubectl get pv

# Verificar o pod
kubectl get pods -n volumes -o wide

# Entrar e validar
kubectl exec -ti nginx-<hash> -n volumes -- bash
```

---

## Limpeza

```bash
# Atenção: deletar o deployment antes de deletar o PVC
kubectl delete deployment nginx -n volumes
kubectl delete pvc pvc-data -n volumes

# Para forçar a exclusão de um PV preso (Terminating)
kubectl edit pv pv-data   # remover a seção finalizers manualmente
kubectl delete pv pv-data --force
```

> **Dica:** Um PVC em uso por um pod ficará `Terminating` até que o pod seja deletado.
> Um PV em estado `Released` ainda contém os dados do PVC anterior - não é reutilizável diretamente sem editar o `claimRef`.
