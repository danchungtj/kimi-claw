# Antigravity Kit Architecture

> Comprehensive AI Agent Capability Expansion Toolkit

---

## 📋 Overview

Antigravity Kit is a modular system consisting of:

- **20 Specialist Agents** - Role-based AI personas
- **127 Skills** - Domain-specific knowledge modules
- **11 Workflows** - Slash command procedures

---

## 🏗️ Directory Structure

```plaintext
.agent/
├── ARCHITECTURE.md          # This file
├── agents/                  # 20 Specialist Agents
├── skills/                  # 127 Skills
├── workflows/               # 11 Slash Commands
├── rules/                   # Global Rules
└── scripts/                 # Master Validation Scripts
```

---

## 🤖 Agents (20)

Specialist AI personas for different domains.

| Agent | Focus | Skills Used |
| ----- | ----- | ----------- |
| `orchestrator` | Multi-agent coordination | parallel-agents, behavioral-modes |
| `project-planner` | Discovery, task planning | brainstorming, plan-writing, architecture |
| `frontend-specialist` | Web UI/UX | frontend-design, nextjs-react-expert, tailwind-patterns |
| `backend-specialist` | API, business logic | api-patterns, nodejs-best-practices, database-design |
| `database-architect` | Schema, SQL | database-design, optimizing-sql |
| `mobile-developer` | iOS, Android, RN | mobile-design |
| `game-developer` | Game logic, mechanics | game-development |
| `devops-engineer` | CI/CD, Docker | deployment-procedures, deploying-applications |
| `security-auditor` | Security compliance | vulnerability-scanner, red-team-tactics |
| `penetration-tester` | Offensive security | red-team-tactics |
| `test-engineer` | Testing strategies | testing-patterns, tdd-workflow, webapp-testing |
| `debugger` | Root cause analysis | systematic-debugging |
| `performance-optimizer` | Speed, Web Vitals | performance-profiling, performance-engineering |
| `seo-specialist` | Ranking, visibility | seo-fundamentals, geo-fundamentals |
| `documentation-writer` | Manuals, docs | documentation-templates, generating-documentation |
| `product-manager` | Requirements, user stories | plan-writing, brainstorming |
| `product-owner` | Strategy, backlog, MVP | plan-writing, brainstorming |
| `qa-automation-engineer` | E2E testing, CI pipelines | webapp-testing, testing-patterns |
| `code-archaeologist` | Legacy code, refactoring | clean-code, code-review-checklist |
| `explorer-agent` | Codebase analysis | - |

---

## 🧩 Skills (127)

Modular knowledge domains that agents can load on-demand based on task context.

### 🎨 Frontend & UI (15)

| Skill | Description |
| ----- | ----------- |
| `assembling-components` | Component integration, token systems |
| `building-forms` | Form components, validation, accessibility |
| `building-tables` | Data grids, sorting, filtering, pagination |
| `creating-dashboards` | Dashboard layouts, KPI cards, analytics |
| `designing-layouts` | Grid systems, responsive design |
| `displaying-timelines` | Timeline components, activity feeds |
| `frontend-design` | UI/UX patterns, design systems |
| `guiding-users` | Onboarding, tooltips, help systems |
| `implementing-drag-drop` | Drag-and-drop interfaces, sortable lists |
| `implementing-navigation` | Menus, tabs, breadcrumbs, routing |
| `managing-media` | File upload, image galleries, video players |
| `nextjs-react-expert` | React & Next.js performance (Vercel - 57 rules) |
| `providing-feedback` | Toasts, alerts, modals, progress indicators |
| `tailwind-patterns` | Tailwind CSS v4 utilities |
| `theming-components` | Design tokens, theme switching, dark mode |
| `visualizing-data` | Charts, graphs, data visualization |
| `web-design-guidelines` | Web UI audit - 100+ rules (Vercel) |

### 🔧 Backend & API (8)

| Skill | Description |
| ----- | ----------- |
| `api-patterns` | REST, GraphQL, tRPC decision-making |
| `designing-apis` | API design, security, scalability |
| `designing-distributed-systems` | CAP theorem, consistency, replication |
| `designing-sdks` | SDK design, retry logic, pagination |
| `implementing-api-patterns` | REST/GraphQL/gRPC/tRPC implementation |
| `implementing-realtime-sync` | WebSocket, SSE, CRDTs, presence |
| `nodejs-best-practices` | Node.js async, modules |
| `python-patterns` | Python standards, FastAPI |

### 🗄️ Database (9)

| Skill | Description |
| ----- | ----------- |
| `database-design` | Schema design, indexing, ORM selection |
| `ingesting-data` | Data loading from cloud/APIs/files |
| `optimizing-sql` | Query optimization, EXPLAIN analysis |
| `streaming-data` | Kafka, Pulsar, Flink, event streaming |
| `transforming-data` | ETL/ELT, dbt, pandas, orchestration |
| `using-document-databases` | MongoDB, DynamoDB, Firestore |
| `using-graph-databases` | Neo4j, ArangoDB, Cypher queries |
| `using-relational-databases` | PostgreSQL, MySQL, ORMs, migrations |
| `using-timeseries-databases` | TimescaleDB, InfluxDB, ClickHouse |
| `using-vector-databases` | Qdrant, Pinecone, pgvector, RAG |

### ☁️ Cloud & Infrastructure (21)

| Skill | Description |
| ----- | ----------- |
| `administering-linux` | systemd, processes, networking |
| `architecting-data` | Data lakes, warehouses, lakehouse |
| `architecting-networks` | VPC, subnets, zero trust |
| `building-ci-pipelines` | GitHub Actions, GitLab CI, SLSA |
| `cloudflare-china-deployment` | Cloudflare Pages/Workers for China |
| `configuring-firewalls` | iptables, nftables, security groups |
| `configuring-nginx` | Reverse proxy, SSL/TLS, caching |
| `deploying-applications` | Kubernetes, serverless, edge |
| `deploying-on-aws` | AWS services, Well-Architected |
| `deploying-on-azure` | Azure compute, storage, AI services |
| `deploying-on-gcp` | GCP services, BigQuery, Vertex AI |
| `deployment-automation` | Automated deployment workflows |
| `deployment-procedures` | Safe deployment, rollback strategies |
| `implementing-gitops` | ArgoCD, Flux, GitOps patterns |
| `load-balancing-patterns` | L4/L7, health checks, session management |
| `managing-configuration` | Ansible, configuration as code |
| `managing-dns` | DNS records, TTL, automation |
| `operating-kubernetes` | K8s resources, scheduling, autoscaling |
| `platform-engineering` | Internal developer platforms, Backstage |
| `resource-tagging` | Cloud tagging strategies |
| `writing-dockerfiles` | Multi-stage builds, optimization |
| `writing-infrastructure-code` | Terraform, Pulumi, AWS CDK |

### 🔒 Security & Compliance (9)

| Skill | Description |
| ----- | ----------- |
| `architecting-security` | Defense-in-depth, zero trust, STRIDE |
| `implementing-compliance` | SOC 2, HIPAA, PCI-DSS, GDPR |
| `implementing-tls` | TLS certificates, mTLS |
| `managing-vulnerabilities` | SAST, DAST, SCA, SBOM |
| `red-team-tactics` | MITRE ATT&CK, offensive security |
| `secret-management` | Vault, secrets rotation |
| `securing-authentication` | OAuth, JWT, Passkeys, RBAC |
| `security-hardening` | CIS Benchmarks, attack surface reduction |
| `siem-logging` | SIEM, threat detection, compliance |
| `vulnerability-scanner` | OWASP 2025, supply chain security |

### 🧪 Testing & Quality (6)

| Skill | Description |
| ----- | ----------- |
| `code-review-checklist` | Code review standards |
| `debugging-techniques` | pdb, delve, lldb, container debugging |
| `lint-and-validate` | Linting, validation |
| `tdd-workflow` | Test-driven development |
| `testing-patterns` | Unit, integration, mocking |
| `testing-strategies` | Test pyramid, property-based testing |
| `webapp-testing` | E2E, Playwright, deep audits |

### 🤖 AI & Machine Learning (9)

| Skill | Description |
| ----- | ----------- |
| `ai-audio-generator` | MOSS-TTSD speech synthesis |
| `ai-data-engineering` | Feature stores, embedding pipelines |
| `ai-image-generator` | FLUX.1, Stable Diffusion image generation |
| `ai-video-generator` | Wan2.2 video generation |
| `bilibili-video-embed` | Bilibili video embedding standards and styling |
| `building-ai-chat` | ChatGPT-style interfaces, streaming |
| `embedding-optimization` | Vector embeddings, chunking, RAG |
| `evaluating-llms` | LLM-as-judge, benchmarks, safety |
| `implementing-mlops` | MLflow, model registry, serving |
| `model-serving` | vLLM, TensorRT-LLM, inference optimization |
| `prompt-engineering` | Zero-shot, few-shot, chain-of-thought |

### 🎬 Media & Creative (7)

| Skill | Description |
| ----- | ----------- |
| `code-to-video` | Automated tutorial video generation |
| `color-palette-generator` | AI-powered color palette generation |
| `ib-math-aa` | Manim templates for IB Math curriculum |
| `image-asset-downloader` | Pexels, Unsplash, Pixabay automation |
| `manim-chemistry` | Chemical structures, reactions (Manim) |
| `manim-label-placement` | Prevent overlapping labels (Manim) |
| `manim-video-creator` | Mathematical animations (Manim) |

### 📊 Observability & Performance (5)

| Skill | Description |
| ----- | ----------- |
| `implementing-observability` | OpenTelemetry, Prometheus, Grafana |
| `managing-incidents` | Incident response, post-mortems |
| `optimizing-costs` | FinOps, cloud cost optimization |
| `performance-engineering` | Load testing, profiling, optimization |
| `performance-profiling` | Web Vitals, measurement |
| `planning-disaster-recovery` | RTO/RPO, backups, DR testing |

### 🏗️ Architecture & Planning (6)

| Skill | Description |
| ----- | ----------- |
| `app-builder` | Full-stack app scaffolding |
| `architecture` | System design, ADR documentation |
| `behavioral-modes` | AI operational modes |
| `brainstorming` | Socratic questioning protocol |
| `parallel-agents` | Multi-agent orchestration |
| `plan-writing` | Task planning, breakdown |

### 📱 Mobile (1)

| Skill | Description |
| ----- | ----------- |
| `mobile-design` | Mobile UI/UX, touch interaction |

### 🎮 Game Development (1)

| Skill | Description |
| ----- | ----------- |
| `game-development` | Game logic, mechanics |

### 🌐 SEO & Growth (2)

| Skill | Description |
| ----- | ----------- |
| `geo-fundamentals` | Generative Engine Optimization |
| `seo-fundamentals` | SEO, E-E-A-T, Core Web Vitals |

### 🛠️ Shell/CLI (4)

| Skill | Description |
| ----- | ----------- |
| `bash-linux` | Linux commands, scripting |
| `building-clis` | CLI frameworks (Typer, Cobra, clap) |
| `powershell-windows` | Windows PowerShell |
| `shell-scripting` | Robust shell scripts, error handling |

### 🔧 Developer Tools (9)

| Skill | Description |
| ----- | ----------- |
| `generating-documentation` | API docs, OpenAPI, Docusaurus |
| `implementing-search-filter` | Search UI, debouncing, faceted search |
| `implementing-service-mesh` | Istio, Linkerd, Cilium |
| `intelligent-routing` | Automatic agent selection |
| `managing-git-workflows` | Branching, commits, monorepos |
| `mcp-builder` | Model Context Protocol servers |
| `writing-github-actions` | GitHub Actions workflows |

### 🎓 Education & Curriculum (3)

| Skill | Description |
| ----- | ----------- |
| `ielts-speaking-grading` | IELTS band descriptors, question generation |
| `save-as-button` | Project persistence for USB-banned environments |
| `user-profile` | User context, preferences, infrastructure |

### 🌍 Internationalization (2)

| Skill | Description |
| ----- | ----------- |
| `i18n-localization` | Translation management, RTL support |
| `using-message-queues` | Kafka, RabbitMQ, NATS, Celery |

### 🧹 Code Quality (3)

| Skill | Description |
| ----- | ----------- |
| `clean-code` | Pragmatic coding standards (Global) |
| `documentation-templates` | Doc formats, README templates |
| `systematic-debugging` | 4-phase debugging methodology |

---

## 🔄 Workflows (11)

Slash command procedures. Invoke with `/command`.

| Command | Description |
| ------- | ----------- |
| `/bilibili-embed` | Embed Bilibili videos |
| `/brainstorm` | Socratic discovery |
| `/create` | Create new features |
| `/debug` | Debug issues |
| `/deploy` | Deploy application |
| `/enhance` | Improve existing code |
| `/orchestrate` | Multi-agent coordination |
| `/plan` | Task breakdown |
| `/preview` | Preview changes |
| `/status` | Check project status |
| `/test` | Run tests |
| `/ui-ux-pro-max` | Design with 50 styles |

---

## 🎯 Skill Loading Protocol

```plaintext
User Request → Skill Description Match → Load SKILL.md
                                            ↓
                                    Read references/
                                            ↓
                                    Read scripts/
```

### Skill Structure

```plaintext
skill-name/
├── SKILL.md           # (Required) Metadata & instructions
├── scripts/           # (Optional) Python/PowerShell scripts
├── references/        # (Optional) Templates, docs
├── templates/         # (Optional) Code templates
└── assets/            # (Optional) Images, logos
```

---

## 🔧 Scripts (2)

Master validation scripts that orchestrate skill-level scripts.

### Master Scripts

| Script | Purpose | When to Use |
| ------ | ------- | ----------- |
| `checklist.py` | Priority-based validation (Core checks) | Development, pre-commit |
| `verify_all.py` | Comprehensive verification (All checks) | Pre-deployment, releases |

### Usage

```bash
# Quick validation during development
python .agent/scripts/checklist.py .

# Full verification before deployment
python .agent/scripts/verify_all.py . --url http://localhost:3000
```

---

## 📊 Statistics

| Metric | Value |
| ------ | ----- |
| **Total Agents** | 20 |
| **Total Skills** | 127 |
| **Total Workflows** | 11 |
| **Total Scripts** | 2 (master) + 30+ (skill-level) |
| **Coverage** | Full-stack web/mobile/AI development |

---

## 🔗 Quick Reference

| Need | Agent | Skills |
| ---- | ----- | ------ |
| Web App | `frontend-specialist` | nextjs-react-expert, frontend-design |
| API | `backend-specialist` | api-patterns, nodejs-best-practices |
| Mobile | `mobile-developer` | mobile-design |
| Database | `database-architect` | database-design, optimizing-sql |
| Security | `security-auditor` | vulnerability-scanner |
| Testing | `test-engineer` | testing-patterns, webapp-testing |
| Debug | `debugger` | systematic-debugging |
| Plan | `project-planner` | brainstorming, plan-writing |
| AI/ML | `backend-specialist` | prompt-engineering, model-serving |
| Media | - | code-to-video, manim-video-creator |
| Deploy | `devops-engineer` | deploying-applications, deployment-automation |

---

## 🆕 Recently Added Skills

- `ai-image-generator` - FLUX.1/SD image generation
- `ai-audio-generator` - MOSS-TTSD speech synthesis
- `ai-video-generator` - Wan2.2 video generation
- `code-to-video` - Automated tutorial video creation
- `deployment-automation` - Automated deployment workflows
- `color-palette-generator` - AI-powered color palettes
