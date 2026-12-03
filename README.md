
<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:141E30,100:243B55&height=220&section=header&text=Smart%20Incident%20Monitor&fontSize=38&fontColor=ffffff&animation=fadeIn&fontAlignY=38" width="100%" />
</p>

<h3 align="center">🚨 Automated Incident Detection & Auto-Healing Platform</h3>

<p align="center">
  Monitoring • Alerting • Recovery • Observability
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white"/>
  <img src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white"/>
  <img src="https://img.shields.io/badge/Prometheus-E6522C?style=for-the-badge&logo=prometheus&logoColor=white"/>
  <img src="https://img.shields.io/badge/Grafana-F46800?style=for-the-badge&logo=grafana&logoColor=white"/>
</p>

---

## 📌 Project Overview

Smart Incident Monitor is a Dockerized monitoring and auto-healing platform designed to detect application failures, monitor application health, generate alerts, and trigger automated recovery actions.

## 🎯 Key Features

- 🔍 Application health monitoring
- 🚨 Incident detection
- 📢 Automated alert notifications
- 📊 Grafana monitoring dashboards
- ⚙️ Python-based recovery service
- 🐳 Dockerized application deployment

## 🏗️ System Architecture

```mermaid
flowchart TD
    A["Flask Application"] --> B["Prometheus"]
    B --> C["Alertmanager"]
    B --> D["Grafana Dashboard"]
    C --> E["Python Auto-Healing Service"]
    E --> F["Recovery Action"]
```

## 🔄 Project Workflow

1. Flask application exposes health and metrics endpoints.
2. Prometheus collects application metrics.
3. Prometheus detects configured alert conditions.
4. Alertmanager handles and routes alerts.
5. Python auto-healing service processes supported recovery actions.
6. Grafana displays monitoring metrics and dashboards.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Automation and recovery logic |
| Flask | Application and health endpoints |
| Docker | Containerization |
| Prometheus | Metrics monitoring |
| Alertmanager | Alert management |
| Grafana | Dashboard visualization |

## 📸 Project Screenshots

### Grafana Monitoring Dashboard

![Grafana Dashboard](docs/screenshots/grafana-dashboard.png)

### Prometheus Targets

![Prometheus Targets](docs/screenshots/prometheus-targets.png)

### Docker Containers

![Docker Containers](docs/screenshots/docker-containers.png)

> Add your actual screenshots to `docs/screenshots/` using the filenames above.

## 🚀 Getting Started

Clone the repository:

```bash
git clone https://github.com/zmd35211-stack/smart-incident-monitor.git
cd smart-incident-monitor
```

Start the services (if your project has a Docker Compose configuration):

```bash
docker compose up -d --build
```

Check running containers:

```bash
docker ps
```

## 🔮 Future Improvements

- Kubernetes deployment
- Advanced incident analysis
- Slack or email notifications
- Improved recovery automation
- Cloud deployment on AWS

## 👨‍💻 Author

**Zeeshan**

GitHub: [zmd35211-stack](https://github.com/zmd35211-stack)

Project Repository: [Smart Incident Monitor](https://github.com/zmd35211-stack/smart-incident-monitor)

---

<p align="center">
  ⭐ If you find this project interesting, consider giving it a star!
</p>
