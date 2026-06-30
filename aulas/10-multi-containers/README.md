# Aula 10 - Multi-container Pods, Init Containers e Sidecars

- Init Containers
- Sidecar Containers
- Ephemeral Containers (debug ao vivo)
- Jobs e CronJobs

---

## Init Containers

Rodam **antes** dos containers principais e devem completar com sucesso para o Pod iniciar. Úteis para tarefas de preparação: migração de banco, download de configuração, esperar um serviço estar disponível.

O manifesto `init-container.yaml` demonstra um init container que escreve um arquivo em `/data/config.txt` via volume `emptyDir`, que o container principal lê em seguida.

```bash
kubectl describe pod init-container   # observe a fase Init
kubectl logs init-container -c preparador
kubectl logs init-container --all-containers=true
```

## Sidecar Containers

Rodam **em paralelo** ao container principal no mesmo Pod, compartilhando rede e volumes. Padrão muito usado para coleta de logs, proxy, monitoramento.

O manifesto `sidecar.yaml` demonstra um core-container que escreve logs em `/logs/application.log` e um sidecar que lê esses logs em tempo real via `tail -f`.

Na aplicação v3, o backend tem um sidecar `log-collector` que coleta os logs gerados pela API.

## Ephemeral Containers

Permitem injetar um container temporário em um Pod **em execução**, sem reiniciá-lo. Usados para debug quando a imagem original não tem ferramentas de diagnóstico.

```bash
kubectl debug -it <pod> --image=busybox --target=<container>
```

## Jobs e CronJobs

**Job**: executa um Pod até completar com sucesso - ideal para tarefas pontuais (migração, relatório).

**CronJob**: agenda Jobs no formato cron - ideal para tarefas recorrentes (backup, limpeza).

---

## Pré-requisitos

- Cluster Kind com Calico (será recriado nesta aula para a aplicação v3)

## Arquivos

| Arquivo/Pasta | Descrição |
|---------------|-----------|
| `comandos.md` | Comandos práticos da aula |
| `Multi-Containers/init-container.yaml` | Pod com init container e emptyDir |
| `Multi-Containers/sidecar.yaml` | Pod com sidecar de coleta de logs |
| `Multi-Containers/ephemeral-container.yaml` | Pod base para praticar `kubectl debug` |
| `Multi-Containers/job-comentado.yaml` | Job com comentários explicativos |
| `Multi-Containers/cronjob-comentado.yaml` | CronJob com comentários explicativos |
| `v3/` | Aplicação v3 com sidecar log-collector no backend |
