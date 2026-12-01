# Monitoring Stack: Prometheus + Grafana + Alertmanager (sample project)

> **Sample / demo project.** Written from scratch as a reference setup for a single Docker host. It is not tied to any client system.

A small, production-minded monitoring stack you can bring up in about five minutes with Docker Compose. It collects host and container metrics, shows them on two ready-made dashboards, and sends alerts through Alertmanager.

## Who this is for

Teams that run services on Docker hosts or small clusters and want visibility fast: CPU, memory, disk and per-container usage on a dashboard, plus alerts before users notice a problem. A typical engagement starts from this baseline and is adapted to your services.

## What you get

| Component | Purpose |
|---|---|
| **Prometheus** | Scrapes and stores metrics, evaluates alert rules |
| **node-exporter** | Host metrics (CPU, memory, disk, network, load) |
| **cAdvisor** | Per-container metrics (CPU, memory) |
| **Alertmanager** | Groups and routes alerts (Slack or email, templates included) |
| **Grafana** | Dashboards, provisioned automatically (datasource and two dashboards) |

```mermaid
flowchart LR
  subgraph Docker host
    NE[node-exporter] --> P[Prometheus]
    CA[cAdvisor] --> P
    P -->|alerts| AM[Alertmanager]
    P --> G[Grafana]
  end
  AM --> S[Slack / Email]
  U[You] --> G
```

## Screenshots

Host overview (Grafana):

![Host overview](docs/grafana-host-overview.png)

Containers overview (Grafana):

![Containers overview](docs/grafana-containers-overview.png)

All scrape targets healthy (Prometheus):

![Prometheus targets](docs/prometheus-targets.png)

<details>
<summary><b>Run it yourself (about 5 minutes)</b></summary>

```bash
git clone https://github.com/panos270888/cloud-devops-samples.git
cd cloud-devops-samples/monitoring-stack
cp .env.example .env          # then set GRAFANA_ADMIN_PASSWORD to something strong
docker compose up -d
```

On Docker Desktop (macOS or Windows) the host metrics describe the Docker virtual machine, not the laptop itself, and containers appear by their short ID because cAdvisor cannot always resolve names there. On a Linux server the metrics describe the server itself.

Open (bound to localhost only):
- Grafana: http://localhost:3000 (dashboards are in the **Monitoring** folder)
- Prometheus: http://localhost:9090
- Alertmanager: http://localhost:9093

Stop and clean up: `docker compose down` (add `-v` to remove stored data).

</details>

## Dashboards

- **Host overview:** CPU, memory, root disk, uptime, network, disk I/O, load, scrape targets.
- **Containers overview:** running containers, CPU and memory in total and per container.

## Alerts included

`TargetDown`, `HighCpuUsage`, `HighMemoryUsage`, `DiskSpaceLow`, `ContainerHighMemory`, `ContainerRestarting`. Thresholds and durations are in `prometheus/alert-rules.yml`. To receive notifications, add your own Slack webhook or SMTP settings in `alertmanager/alertmanager.yml` (examples are commented in the file). No secrets are stored in the repository.

## What I would adapt for a real environment

- Put Grafana behind a reverse proxy with TLS and SSO, and keep Prometheus and Alertmanager private.
- Add scrape targets for your own services (application `/metrics`, databases, queues) and, where useful, Blackbox probes for uptime checks.
- Tune retention and storage to your data volume, and add remote write or backups if you need long-term history.
- Add Azure Monitor or CloudWatch as extra Grafana datasources for cloud-managed resources.
- Convert thresholds into SLO-based alerts with an on-call routing policy.
- Optionally move the deployment to Terraform + CI, or to Kubernetes with the kube-prometheus-stack.

<details>
<summary><b>Repository layout</b></summary>

```
docker-compose.yml
.env.example
prometheus/        prometheus.yml, alert-rules.yml
alertmanager/      alertmanager.yml
grafana/
  provisioning/    datasources + dashboard provider
  dashboards/      host-overview.json, containers-overview.json
```

</details>

## Status

Configuration files were checked for syntax (YAML, JSON, `docker compose config`). The images are pinned to specific versions. The stack was run end to end on Docker Desktop (macOS); the screenshots above come from that run.

## License

MIT
