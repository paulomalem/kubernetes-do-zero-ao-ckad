# Aula 9 - Persistência e Armazenamento

- Volumes efêmeros: emptyDir
- PersistentVolumes (PV) e PersistentVolumeClaims (PVC)
- Provisionamento estático
- StorageClass e provisionamento dinâmico

---

## emptyDir

Volume criado quando o Pod inicia e destruído quando o Pod é removido. Existe enquanto o Pod existe - mas persiste entre restarts do container dentro do mesmo Pod. Útil para compartilhar dados entre containers do mesmo Pod.

```yaml
volumes:
  - name: data-volume
    emptyDir: {}
```

## PersistentVolume (PV) e PersistentVolumeClaim (PVC)

O **PV** é o recurso de armazenamento real (provisionado pelo admin ou pelo cluster). O **PVC** é a requisição do usuário para usar esse armazenamento. O binding entre os dois é feito automaticamente pelo Kubernetes.

- PV: recurso global (sem namespace)
- PVC: recurso com namespace, vinculado ao Pod

**Provisionamento estático**: admin cria o PV manualmente, PVC faz binding com ele.

**Provisionamento dinâmico**: PVC referencia uma **StorageClass** e o cluster cria o PV automaticamente.

> **Atenção ao deletar**: sempre delete o Deployment antes do PVC. Um PVC em uso por um Pod ficará `Terminating` até que o Pod seja removido. Um PV em estado `Released` ainda contém os dados e não é reutilizável diretamente sem editar o `claimRef`.

---

## Pré-requisitos

- Cluster Kind rodando (ver [Aula 3](../03-configurando-ambiente/README.md))

## Arquivos

| Arquivo | Descrição |
|---------|-----------|
| `comandos.md` | Comandos práticos da aula |
| `Volumes/1-deployment-emptyDir.yaml` | Deployment com volume emptyDir montado em `/data` |
| `Volumes/2-deployment-pv-pvc-estatico.yaml` | Deployment com PV + PVC provisionados estaticamente |
| `Volumes/3-deployment-storageclass.yaml` | Deployment com PVC dinâmico via StorageClass |
