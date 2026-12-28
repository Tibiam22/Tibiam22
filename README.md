<p align="center"><img src="assets/banner.jpg" width="100%" alt="Tayven Ibiam — data engineering, AI, homelab and robotics; sunset over a river"/></p>

# Hey, I'm Tayven!

I enjoy learning by building systems, experimenting, breaking things, fixing them, and sharing what I discover. I'm interested in data science, AI, motorsports, robotics and homelabbing. My long-term goal is to use machine learning to contribute to medical research and improve healthcare workflows.

<p align="center">
<a href="https://www.linkedin.com/in/tayven-ibiam-28887119a/"><img src="https://img.shields.io/badge/LinkedIn-152b3c?style=for-the-badge&amp;logo=linkedin&amp;logoColor=67e8f9" alt="LinkedIn"/></a>
<a href="mailto:tayvenibiam@gmail.com"><img src="https://img.shields.io/badge/Email-152b3c?style=for-the-badge&amp;logo=gmail&amp;logoColor=67e8f9" alt="Email"/></a>
</p>

[At a glance](#at-a-glance) · [Projects](#open-source-and-public-projects) · [Self-hosted services](#self-hosted-services) · [Homelab](#homelab) · [Engineering stack](#engineering-stack) · [Learning focus](#learning-focus) · [Content & community](#content-and-community)

## At a glance

**Day job:** Aspiring Junior Data Engineer, primarily self-taught through homelabbing, curiosity, and hands-on experience, in addition to studying Computational Data Science at Utah Valley University (UVU).

**Desktop:** Windows is my current daily driver, with plans to switch to Linux. I already use Linux on my homelab servers.

**Homelab:** I am actively upgrading my self-hosted infrastructure to learn AI systems, data engineering, networking, Linux administration, distributed computing and high availability. I want to keep persistent services and data on hardware I own wherever practical.

**Self-hosted:** I run LearnHarness, PaceIQ and Minecraft today. I'm planning a broader collection of services for data, AI, files, documents, media, monitoring, networking and home automation, including an open-source, Alexa-style local voice assistant built around Home Assistant.

**Content:** I want to share things I've learned, interesting technical topics, project developments, experiments and the mistakes that teach me something.

**Cares about:** End-to-end encryption, community support, privacy rights, owning your infrastructure, and free access to information.

## Open source and public projects

Two of my major ongoing projects are **PaceIQ (AI Race Engineer)** and **LearnHarness**. PaceIQ has a public community showcase; LearnHarness is an open-source upstream project that I forked and am adapting for my self-hosted learning environment.

<p align="center">
<a href="https://github.com/Tibiam22/PaceIQ-Community"><img src="assets/projects/pace.svg" width="32%" alt="PaceIQ — Interactive prototype"/></a>
<a href="https://github.com/Tibiam22/jira-analytics"><img src="assets/projects/data.svg" width="32%" alt="Jira Analytics — Reproducible example"/></a>
<a href="https://github.com/Tibiam22/learnharness"><img src="assets/projects/ai.svg" width="32%" alt="LearnHarness — Upstream fork"/></a>
<br/>
<a href="https://github.com/Tibiam22/Pedal-sensors"><img src="assets/projects/sensor.svg" width="32%" alt="Pedal Sensors — Hardware prototype"/></a>
<a href="https://github.com/Tibiam22/Kenect-F1-Data-Project"><img src="assets/projects/f1.svg" width="32%" alt="F1 Data Project — Rehearsal prototype"/></a>
<a href="https://github.com/Tibiam22/homelab"><img src="assets/projects/lab.svg" width="32%" alt="Homelab — Active + roadmap"/></a>
</p>

| Project | What to explore |
| --- | --- |
| [PaceIQ](https://github.com/Tibiam22/PaceIQ-Community) | [Interactive demo](https://race-engineer-community-demo.tayvenibiam.chatgpt.site/) and distance-aligned lap comparisons; synthetic public prototype, separate from the production app. |
| [Jira Analytics](https://github.com/Tibiam22/jira-analytics) | A synthetic ELT pipeline, dbt models and tests, Airflow orchestration, and [a worked report](https://github.com/Tibiam22/jira-analytics/blob/main/docs/example-report.md). |
| [LearnHarness](https://github.com/Tibiam22/learnharness) | A fork of [Amos Blomqvist's LearnHarness](https://github.com/amosblomqvist/learnharness); my focus is self-hosting, learner isolation, knowledge graphs and future adaptive recommendations. |
| [Pedal Sensors](https://github.com/Tibiam22/Pedal-sensors) | ESP32-based karting sensor prototypes, wiring, firmware and physical validation checkpoints. |
| [F1 Data Project](https://github.com/Tibiam22/Kenect-F1-Data-Project) | Recovered F1 UDP telemetry receiver, local timing dashboard and synthetic rehearsal data. |

## Self-hosted services

- **Applications running today:** [LearnHarness](https://github.com/Tibiam22/learnharness), [PaceIQ](https://github.com/Tibiam22/PaceIQ-Community), and [Minecraft](https://github.com/Tibiam22/homelab/blob/main/docs/nodes/lenovo.md).
- **Planned AI and data platform:** local LLMs, embeddings, semantic retrieval, MLflow, JupyterLab, Airflow, dbt, durable PostgreSQL and Redis.
- **Planned personal services:** Nextcloud, Paperless-ngx, Vaultwarden, File Browser, media library services, monitoring and backups.
- **Home automation:** Home Assistant with MQTT and ESPHome; I want to experiment with a privacy-minded, open-source Alexa-style voice assistant using local speech recognition, intent processing and speech synthesis where practical.

[Full service catalog and placement](https://github.com/Tibiam22/homelab/blob/main/docs/target.md) · [Home automation and voice assistant plans](https://github.com/Tibiam22/homelab/blob/main/docs/home-automation.md)

## Homelab

[**Enter the homelab**](https://github.com/Tibiam22/homelab) · [Engineering journal](https://github.com/Tibiam22/homelab/tree/main/journal) · [Hardware inventory](https://github.com/Tibiam22/homelab/blob/main/docs/hardware.md) · [Future services](https://github.com/Tibiam22/homelab/blob/main/docs/target.md) · [Roadmap](https://github.com/Tibiam22/homelab/blob/main/docs/roadmap.md)

<p align="center"><a href="https://github.com/Tibiam22/homelab"><img width="95%" src="https://raw.githubusercontent.com/Tibiam22/homelab/main/assets/architecture.svg" alt="Current AI server, Lenovo Minecraft and network gateway; future OptiPlex router, application/storage and AI nodes"/></a></p>

| Node | Current role | Future direction |
| --- | --- | --- |
| [AI main server](https://github.com/Tibiam22/homelab/blob/main/docs/nodes/ai-main.md) | Proxmox tower; LearnHarness, PaceIQ, RTX 3070 and RTX 2060 Super | Local model serving, embeddings, ML and data engineering; migrate stable services as dedicated nodes arrive |
| [Lenovo](https://github.com/Tibiam22/homelab/blob/main/docs/nodes/lenovo.md) | Proxmox, Core i5-8500, ~16 GB RAM; running Minecraft | Continue community gaming and evaluate separate recovery capacity |
| [Gaming PC](https://github.com/Tibiam22/homelab/blob/main/docs/nodes/gaming-pc.md) | Ryzen 7 5800X, RTX 5070 Ti, 32 GB RAM | Supplementary LearnHarness inference when available (planned) |
| [Dell OptiPlex / router](https://github.com/Tibiam22/homelab/blob/main/docs/nodes/router.md) | Planned dedicated router; not deployed yet | OPNsense, routing/firewall, VLAN segmentation and network learning |
| [Existing router](https://github.com/Tibiam22/homelab/blob/main/docs/nodes/router.md#current-gateway) | Existing network gateway; model and firmware not documented here | Migrate to the OptiPlex only after validation and a rollback plan |
| [Application and AI expansion](https://github.com/Tibiam22/homelab/blob/main/docs/target.md) | Proposed, not yet deployed | PowerEdge storage/app server, one DGX Spark and later a second, managed networking, backups and Kubernetes experimentation |

Because the AI main server has limited RAM and I plan to upgrade its hardware soon, I am currently focusing it on LearnHarness and PaceIQ. The core-services and applications VMs are retirement candidates; I will verify dependencies and backups before removing them. Google Drive backups are planned, with restore verification still pending.

## Engineering stack

**Data engineering**  
![Python](https://img.shields.io/badge/Python-152b3c?style=flat-square&logo=python&logoColor=67e8f9) ![SQL](https://img.shields.io/badge/SQL-152b3c?style=flat-square&logo=postgresql&logoColor=67e8f9) ![dbt](https://img.shields.io/badge/dbt-152b3c?style=flat-square&logo=dbt&logoColor=67e8f9) ![Airflow](https://img.shields.io/badge/Airflow-152b3c?style=flat-square&logo=apacheairflow&logoColor=67e8f9) ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-152b3c?style=flat-square&logo=postgresql&logoColor=67e8f9) ![BigQuery](https://img.shields.io/badge/BigQuery-152b3c?style=flat-square&logo=googlebigquery&logoColor=67e8f9) ![Power BI](https://img.shields.io/badge/Power%20BI-152b3c?style=flat-square&logo=powerbi&logoColor=67e8f9)

**AI, analytics & development**  
![NumPy](https://img.shields.io/badge/NumPy-152b3c?style=flat-square&logo=numpy&logoColor=67e8f9) ![Jupyter](https://img.shields.io/badge/Jupyter-152b3c?style=flat-square&logo=jupyter&logoColor=67e8f9) ![Git](https://img.shields.io/badge/Git-152b3c?style=flat-square&logo=git&logoColor=67e8f9) ![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-152b3c?style=flat-square&logo=githubactions&logoColor=67e8f9) ![FastAPI](https://img.shields.io/badge/FastAPI-152b3c?style=flat-square&logo=fastapi&logoColor=67e8f9)

**Infrastructure & hardware**  
![Linux](https://img.shields.io/badge/Linux-152b3c?style=flat-square&logo=linux&logoColor=67e8f9) ![Docker](https://img.shields.io/badge/Docker-152b3c?style=flat-square&logo=docker&logoColor=67e8f9) ![Proxmox](https://img.shields.io/badge/Proxmox-152b3c?style=flat-square&logo=proxmox&logoColor=67e8f9) ![NVIDIA](https://img.shields.io/badge/NVIDIA-152b3c?style=flat-square&logo=nvidia&logoColor=67e8f9) ![ESP32](https://img.shields.io/badge/ESP32-152b3c?style=flat-square&logo=espressif&logoColor=67e8f9)

I'm expanding my skills in machine learning, data science, distributed systems, Kubernetes and robotics; badges are technologies used or studied, not a claim of certification or production expertise.

## Learning focus

- **Data engineering:** reliable ingestion, data modeling, orchestration, quality and observability.
- **Data science and machine learning:** mathematical foundations, evaluation, feature engineering and sensor fusion.
- **Medical AI:** a future research interest, not a clinical system; reproducible modeling and rigorous evaluation.
- **Motorsports:** telemetry, embedded acquisition, race analysis and driver feedback.
- **Robotics:** sensors, control, perception and compute.
- **Infrastructure:** self-hosting, containers, GPU workloads, Kubernetes and distributed systems.

## Content and community

I'm planning to create dedicated accounts for sharing my engineering journey:

| Platform | Purpose | Status |
| --- | --- | --- |
| YouTube | Project walkthroughs, technical explanations, experiments and lessons learned | Planned |
| Instagram | Short project updates, progress photos, demos and interesting technical discoveries | Planned |
| Discord | One community with areas for PaceIQ, LearnHarness and Minecraft | Planned |

I'll add the official links here once the accounts and community are ready.

My goal is to document both what works and what doesn't, share useful knowledge freely, and build a community around learning and creating.
