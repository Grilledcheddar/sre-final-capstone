# OpsBridge Reference Architecture

This document is the authoritative reference for the OpsBridge system architecture. All evidence artifacts must use the identifiers, component names, and structural descriptions defined here. Do not invent components, zones, or identifiers not listed in this document.

---

## System Overview

OpsBridge is an internal operations platform providing infrastructure visibility, incident management, alerting, and operational reporting for a distributed technical organization. The platform serves three user populations: operations engineers who monitor and respond to system events, on-call responders who receive and act on alert notifications, and leadership stakeholders who consume operational performance reports.

The platform consists of eight primary services, supporting cloud infrastructure across three synthetic availability zones, a Kubernetes cluster, infrastructure automation tooling, and an observability stack. All components are described in this document with their identifiers, roles, and relationships.

**Platform endpoint:** `opsbridge.example.test` (public, load-balanced)
**API endpoint:** `api.opsbridge.example.test` (public, load-balanced, requires authentication)
**Internal service communication:** Via synthetic service mesh on the internal network tier

---

## Component List

### SYN-SVC-001 — Frontend Web Application

**Hostname:** `opsbridge.example.test`
**Tier:** Public
**Runtime:** Containerized, Kubernetes deployment in namespace `ops-prod`
**Replicas:** 3
**Description:** The user-facing dashboard application. Serves HTML, CSS, and JavaScript to browser clients. Provides views for system health summaries, active alerts, recent incidents, metric charts, and platform controls. Stateless — all data is fetched from the API service (SYN-SVC-002) at runtime. No direct database access.
**Health endpoint:** `http://opsbridge.example.test/healthz`
**Dependencies:** SYN-SVC-002 (synchronous, all data requests)
**Owned by:** Platform operations team

---

### SYN-SVC-002 — API Service

**Hostname:** `api.opsbridge.example.test`
**Tier:** Internal (public-facing via load balancer, internal for service-to-service calls)
**Runtime:** Containerized, Kubernetes deployment in namespace `ops-prod`
**Replicas:** 3
**Description:** The central REST API handling all platform operations. Manages authentication and authorization for both the frontend and external API consumers. Handles all data retrieval from the database, routes control actions to downstream services, and aggregates responses from multiple services for dashboard views. The most critical single-point dependency in the platform.
**Health endpoint:** `http://api.opsbridge.example.test/healthz`
**Dependencies:** SYN-SVC-003 (synchronous, all read/write operations), SYN-SVC-006 (asynchronous, alert acknowledgement), SYN-SVC-007 (synchronous, ticket operations)
**Owned by:** Platform engineering team

---

### SYN-SVC-003 — Database

**Synthetic identifier:** SYN-SVC-003
**Tier:** Data (no direct public or internal network access except via authorized service connections)
**Runtime:** Synthetic managed database service, SYN-DB-001, in SYN-VPC-002
**Description:** A PostgreSQL-style relational database storing the operational state of the platform. Contains: user accounts and sessions, service registry entries, alert configuration rules, alert event history, incident and change tickets, audit log entries, reporting metadata and run history, and platform configuration state. Backup schedule: daily full backup, hourly transaction log backup, 14-day retention.
**Access policy:** Only SYN-SVC-002 (API service) and SYN-SVC-007 (ticket service) have authorized connection credentials. SYN-SVC-008 (reporting pipeline) has read-only access to specific schemas.
**Dependencies:** None (foundational data tier)
**Owned by:** Data infrastructure team

---

### SYN-SVC-004 — Log Ingestion Service

**Synthetic identifier:** SYN-SVC-004
**Tier:** Internal
**Runtime:** Containerized, Kubernetes deployment in namespace `ops-monitoring`
**Replicas:** 2
**Description:** Receives structured log events from all platform services via a synthetic message queue. Parses, validates, and indexes log events into the synthetic log store. Also evaluates log-based alert rules defined in the alert configuration. Serves log query requests from the API service and direct queries from the observability tooling.
**Health endpoint:** Internal metrics endpoint at port 9090
**Known issue:** Log forwarding is misconfigured for SYN-SVC-005 and SYN-SVC-008, which are not sending logs to the queue. These services produce local log files only.
**Dependencies:** SYN-SVC-003 (alert rule configuration reads), synthetic message queue (SYN-QUEUE-001)
**Owned by:** Observability team

---

### SYN-SVC-005 — Metrics Collector

**Synthetic identifier:** SYN-SVC-005
**Tier:** Internal
**Runtime:** Containerized, Kubernetes deployment in namespace `ops-monitoring`
**Replicas:** 2
**Description:** Scrapes metrics endpoints from all services and infrastructure components on a configurable interval (default: 30 seconds). Stores metric time series in the synthetic time-series database (SYN-TSDB-001). Feeds dashboard panels in the observability stack and provides data to the alert manager (SYN-SVC-006) for metric-based alert evaluation.
**Health endpoint:** Internal metrics endpoint at port 9091
**Known issue:** SYN-SVC-004 and SYN-SVC-007 do not expose `/metrics` endpoints in the standard Prometheus format. The metrics collector is using a non-standard adapter for these services that introduces a 90-second scrape delay.
**Dependencies:** All services (scrape targets), SYN-TSDB-001 (write)
**Owned by:** Observability team

---

### SYN-SVC-006 — Alert Manager

**Synthetic identifier:** SYN-SVC-006
**Tier:** Internal
**Runtime:** Containerized, Kubernetes deployment in namespace `ops-monitoring`
**Replicas:** 2
**Description:** Evaluates alert rules against metric data from the metrics collector and log data from the log ingestion service. Deduplicates alerts across a configurable grouping window. Routes alert notifications to appropriate recipients based on routing rules (on-call schedule, service ownership, severity level). Automatically creates incident tickets in the ticket service (SYN-SVC-007) when alert conditions meet defined thresholds. Records all alert events in the alert history.
**Health endpoint:** Internal metrics endpoint at port 9092
**Dependencies:** SYN-SVC-005 (metric data), SYN-SVC-004 (log-based alert data), SYN-SVC-007 (ticket creation), SYN-SVC-003 (alert rule configuration)
**Owned by:** Observability team

---

### SYN-SVC-007 — Ticket Service

**Synthetic identifier:** SYN-SVC-007
**Tier:** Internal
**Runtime:** Containerized, Kubernetes deployment in namespace `ops-prod`
**Replicas:** 2
**Description:** Manages incident tickets, change records, and service requests. Receives automated incident ticket creation from the alert manager and manual ticket creation from the API service (via the frontend). Tracks ticket lifecycle (open, in-progress, pending, resolved, closed). Integrates with the reporting pipeline for weekly and monthly operational summaries.
**Health endpoint:** Internal health endpoint at port 8080
**Dependencies:** SYN-SVC-003 (persistence), SYN-SVC-002 (API integration for human-facing operations)
**Owned by:** Platform operations team

---

### SYN-SVC-008 — Reporting Pipeline

**Synthetic identifier:** SYN-SVC-008
**Tier:** Internal
**Runtime:** Containerized, Kubernetes CronJob in namespace `ops-infra`
**Schedule:** Weekly (Sundays 04:00 UTC), Monthly (1st of month 05:00 UTC), on-demand via API
**Description:** Scheduled batch processing service that generates operational summaries and reports. Reads ticket data, availability data, and audit logs from the database and log store. Writes rendered reports to synthetic object storage (SYN-STORE-001). Reports are then accessible via the API service.
**Known issue:** Three failed runs in the past month (run IDs RPT-2024-0303, RPT-2024-0310, RPT-2024-0317) were not detected by the alert manager because no alert rule exists for reporting pipeline failures. Failures are visible only in the job execution log in the Kubernetes namespace.
**Dependencies:** SYN-SVC-003 (read-only, reporting schemas), SYN-SVC-004 log store (read-only), SYN-STORE-001 (report output write)
**Owned by:** Platform operations team

---

## Network Boundaries

OpsBridge uses three network tiers with defined trust boundaries between them.

### Public Tier

Contains resources accessible from the internet via the synthetic load balancer.

- Synthetic load balancer: SYN-LB-001 (terminates TLS, routes to frontend and API)
- Frontend web application: SYN-SVC-001 (receives HTTP/S from browser clients)
- API service: SYN-SVC-002 (receives authenticated HTTP/S requests from browsers and external API clients)

**Allowed inbound:** HTTPS (port 443) from any source address
**Allowed outbound:** HTTPS responses to clients; internal traffic to internal tier services

### Internal Tier

Contains services that are not directly accessible from the internet. All inter-service communication happens within this tier.

- API service internal interface (SYN-SVC-002)
- Log ingestion service (SYN-SVC-004)
- Metrics collector (SYN-SVC-005)
- Alert manager (SYN-SVC-006)
- Ticket service (SYN-SVC-007)
- Reporting pipeline (SYN-SVC-008)
- Synthetic message queue: SYN-QUEUE-001
- Synthetic time-series database: SYN-TSDB-001

**Allowed inbound:** Internal traffic from public tier (API service from load balancer), internal service-to-service traffic on defined ports
**Allowed outbound:** Internal service-to-service traffic, outbound to data tier (restricted by database connection credentials)

### Data Tier

Contains the primary persistence layer. Direct access is restricted to specific authorized services.

- Primary database: SYN-SVC-003 / SYN-DB-001
- Synthetic object storage: SYN-STORE-001

**Allowed inbound:** Database connections from SYN-SVC-002 (port 5432, read/write), SYN-SVC-007 (port 5432, read/write), SYN-SVC-008 (port 5432, read-only)
**Allowed outbound:** Database responses to authorized internal tier clients

---

## Trust Boundaries

**Public-to-internal boundary:** Enforced by the load balancer (SYN-LB-001) and network security groups. All traffic entering the internal tier from the public tier must be authenticated. The API service (SYN-SVC-002) is the only entry point — no other service is reachable from the public tier.

**Internal-to-data boundary:** Enforced by network security groups on SYN-VPC-002. Only SYN-SVC-002, SYN-SVC-007, and SYN-SVC-008 have authorized credentials to connect to SYN-DB-001.

**Service-to-service trust:** Internal services communicate using synthetic service identity (mTLS in the service mesh). However, not all services have been configured with valid service identities — SYN-SVC-008 uses a static credential rather than a rotating service identity.

**Kubernetes namespace isolation:** The `ops-prod`, `ops-monitoring`, and `ops-infra` namespaces have NetworkPolicy resources defined, but the policies are not complete — there is no egress restriction on the `ops-infra` namespace, meaning the reporting pipeline could reach services it should not.

---

## User Journeys

### CUJ-01: User Login

**Description:** An operations engineer navigates to `opsbridge.example.test`, enters credentials, and reaches the main dashboard within two seconds.

**Step-by-step path:**
1. Browser sends HTTPS request to SYN-LB-001 (public tier)
2. Load balancer routes to SYN-SVC-001 (frontend)
3. Frontend serves login page HTML to browser
4. User submits credentials; browser sends POST to `api.opsbridge.example.test/auth/login`
5. Load balancer routes to SYN-SVC-002 (API)
6. API validates credentials against SYN-SVC-003 (database)
7. API returns session token to browser
8. Frontend stores session token; browser redirects to dashboard
9. Dashboard page triggers multiple API calls for health data, alert counts, and recent tickets
10. API returns data; dashboard renders

**Services involved:** SYN-LB-001, SYN-SVC-001, SYN-SVC-002, SYN-SVC-003
**Current SLO target:** 99.9% of login requests complete successfully within 2 seconds

---

### CUJ-02: Dashboard Load

**Description:** An authenticated user navigates to the main dashboard and receives a complete health view within three seconds.

**Step-by-step path:**
1. Browser sends authenticated HTTPS request to SYN-LB-001
2. Load balancer routes to SYN-SVC-001 (frontend)
3. Frontend issues multiple parallel API requests to SYN-SVC-002:
   - GET `/api/v1/services/status` (service health summary)
   - GET `/api/v1/alerts/active` (active alerts)
   - GET `/api/v1/tickets/recent` (recent incidents)
   - GET `/api/v1/metrics/summary` (key metric values)
4. API retrieves data from SYN-SVC-003 (database for tickets, service status)
5. API retrieves data from SYN-SVC-005 (metrics) and SYN-SVC-006 (alerts)
6. API aggregates and returns all responses
7. Frontend renders dashboard panels

**Services involved:** SYN-LB-001, SYN-SVC-001, SYN-SVC-002, SYN-SVC-003, SYN-SVC-005, SYN-SVC-006
**Current SLO target:** 99.5% of dashboard load requests complete successfully within 3 seconds

---

### CUJ-03: Alert-to-Ticket Flow

**Description:** When a critical condition is detected, an alert fires, a ticket is created automatically, and the on-call responder receives a notification within five minutes.

**Step-by-step path:**
1. SYN-SVC-005 (metrics collector) scrapes a service metrics endpoint
2. Metric value crosses alert threshold
3. SYN-SVC-006 (alert manager) evaluates the alert rule against the new metric data
4. Alert manager determines alert condition is met for the required evaluation period
5. Alert manager deduplicates against any existing open alerts for the same condition
6. Alert manager creates an incident ticket in SYN-SVC-007 via internal API call
7. Alert manager sends notification to on-call schedule recipients
8. SYN-SVC-007 persists the ticket in SYN-SVC-003 (database)
9. On-call responder receives notification and opens the ticket via the frontend

**Services involved:** SYN-SVC-005, SYN-SVC-006, SYN-SVC-007, SYN-SVC-003, SYN-SVC-002, SYN-SVC-001
**Current SLO target:** 99.5% of critical alert conditions result in ticket creation and notification delivery within 5 minutes of threshold crossing

---

## Dependency Graph

The following text representation shows all service-to-service dependencies. Arrows indicate dependency direction: A → B means A depends on B.

```
SYN-SVC-001 (Frontend)
    → SYN-SVC-002 (API)

SYN-SVC-002 (API)
    → SYN-SVC-003 (Database)
    → SYN-SVC-006 (Alert Manager) [alert acknowledgement]
    → SYN-SVC-007 (Ticket Service) [ticket operations]
    → SYN-SVC-005 (Metrics Collector) [metric queries for dashboard]

SYN-SVC-003 (Database)
    → [no service dependencies — foundational data layer]

SYN-SVC-004 (Log Ingestion)
    → SYN-SVC-003 (Database) [alert rule configuration reads]
    → SYN-QUEUE-001 (Message Queue) [log event consumption]

SYN-SVC-005 (Metrics Collector)
    → All services [scrape targets, no hard dependency]
    → SYN-TSDB-001 (Time-Series DB) [metric write]

SYN-SVC-006 (Alert Manager)
    → SYN-SVC-005 (Metrics Collector) [metric data]
    → SYN-SVC-004 (Log Ingestion) [log-based alert data]
    → SYN-SVC-007 (Ticket Service) [automatic ticket creation]
    → SYN-SVC-003 (Database) [alert rule configuration]

SYN-SVC-007 (Ticket Service)
    → SYN-SVC-003 (Database) [ticket persistence]
    → SYN-SVC-002 (API) [human-facing ticket operations]

SYN-SVC-008 (Reporting Pipeline)
    → SYN-SVC-003 (Database) [read-only, reporting schemas]
    → SYN-SVC-004 log store [read-only]
    → SYN-STORE-001 (Object Storage) [report output]
```

### Blast Radius Summary

| Failed Service | Direct Impact | Cascading Impact |
|----------------|---------------|------------------|
| SYN-SVC-001 | Dashboard unavailable to users | None (frontend is stateless, no downstreams) |
| SYN-SVC-002 | All user-facing operations unavailable | Frontend loses all data; alert acknowledgements blocked; ticket UI unavailable |
| SYN-SVC-003 | All persistence operations fail | API cannot authenticate users; tickets cannot be created or updated; alert rules cannot be loaded |
| SYN-SVC-004 | Log ingestion stops; log-based alerts stop firing | Alert manager loses log-based alert data source |
| SYN-SVC-005 | Metric scraping stops; dashboards lose real-time data | Alert manager loses metric-based alert data source |
| SYN-SVC-006 | Alerts stop firing; automatic ticket creation stops | On-call responders not notified of new conditions |
| SYN-SVC-007 | Ticket creation and management unavailable | Alert manager cannot create automatic tickets; ticket UI in dashboard affected |
| SYN-SVC-008 | Reports not generated; object storage not written | Report links in dashboard show stale or missing data |

---

## Failure Domains

OpsBridge has the following failure domains based on component co-location and shared dependencies:

**Domain 1: User-Facing Layer**
SYN-SVC-001 and SYN-LB-001. A failure in the load balancer renders the entire platform inaccessible from the public internet, regardless of the health of any other service.

**Domain 2: API and Data Core**
SYN-SVC-002 and SYN-SVC-003. These two services together form the functional core of the platform. Failure of either produces significant or complete loss of platform functionality across all three CUJs.

**Domain 3: Observability Stack**
SYN-SVC-004, SYN-SVC-005, SYN-SVC-006. These three services form the monitoring and alerting path. Failure of any of them degrades the platform's ability to detect and respond to problems in other services — creating a dangerous scenario where the platform appears healthy because monitoring is broken.

**Domain 4: Operational Workflow**
SYN-SVC-007 and the alert-to-ticket integration. Failure here breaks the automated incident creation path and the ticket management UI.

**Domain 5: Reporting**
SYN-SVC-008 and SYN-STORE-001. Failure here produces delayed or missing reports. This domain has the lowest blast radius for immediate user impact, but persistent failure degrades leadership visibility into platform health.

---

## Cloud Infrastructure

OpsBridge cloud infrastructure spans three synthetic availability zones within two virtual private clouds.

### Availability Zones

| Zone ID | Description |
|---------|-------------|
| SYN-ZONE-A | Primary zone; hosts the majority of production workload replicas |
| SYN-ZONE-B | Secondary zone; hosts replica pods for high-availability services |
| SYN-ZONE-C | Tertiary zone; hosts observability stack components and the reporting pipeline |

**Distribution concern:** Current Kubernetes pod scheduling is not zone-aware. Most pods of SYN-SVC-002 (3 replicas) land in SYN-ZONE-A due to node affinity defaults. A single-zone failure would reduce API capacity significantly.

### Virtual Private Clouds

| VPC ID | Description | Subnets |
|--------|-------------|---------|
| SYN-VPC-001 | Application workload VPC | Public subnet (load balancer), internal subnet (application services) |
| SYN-VPC-002 | Data workload VPC | Data subnet (database, object storage) |

VPC peering is established between SYN-VPC-001 and SYN-VPC-002 to allow authorized services to connect to the database.

### Managed Services

| Resource ID | Type | Location |
|-------------|------|----------|
| SYN-DB-001 | Managed PostgreSQL-style database | SYN-VPC-002, SYN-ZONE-A with read replica in SYN-ZONE-B |
| SYN-STORE-001 | Synthetic object storage | Multi-zone redundant, SYN-VPC-002 |
| SYN-QUEUE-001 | Managed message queue | SYN-VPC-001, internal subnet |
| SYN-TSDB-001 | Synthetic time-series database | SYN-VPC-001, internal subnet, SYN-ZONE-A only |
| SYN-LB-001 | Synthetic load balancer | Public, multi-zone |

**Infrastructure-as-code:** All cloud resources are defined in Terraform configuration in `infra/terraform/`. The current Terraform state (as of the assessment period) shows three resources that exist in the cloud environment but are not present in the state file, indicating drift.

---

## Kubernetes Cluster Layout

### Cluster Nodes

| Node ID | Zone | Role |
|---------|------|------|
| SYN-NODE-001 | SYN-ZONE-A | General workload |
| SYN-NODE-002 | SYN-ZONE-B | General workload |
| SYN-NODE-003 | SYN-ZONE-C | Observability and infra workload |

### Namespaces

| Namespace | Purpose | Services |
|-----------|---------|---------|
| `ops-prod` | Primary production services | SYN-SVC-001, SYN-SVC-002, SYN-SVC-007 |
| `ops-monitoring` | Observability stack | SYN-SVC-004, SYN-SVC-005, SYN-SVC-006 |
| `ops-infra` | Infrastructure automation and reporting | SYN-SVC-008, Ansible runner |

### Known Kubernetes Configuration Issues

- Resource limits are missing on SYN-SVC-004, SYN-SVC-007, and SYN-SVC-008 deployments
- No pod disruption budgets (PDB) are defined for any deployment in `ops-monitoring`
- The `ops-infra` namespace has no egress NetworkPolicy restriction
- Readiness probes are missing on SYN-SVC-008 (CronJob pods)
- No horizontal pod autoscaler is configured for SYN-SVC-002, the highest-traffic service

---

## Observability Stack

The observability stack consists of the following components:

| Component | Role | Location |
|-----------|------|----------|
| SYN-SVC-004 | Structured log collection and indexing | `ops-monitoring` namespace |
| SYN-SVC-005 | Metric scraping and storage | `ops-monitoring` namespace |
| SYN-SVC-006 | Alert evaluation and routing | `ops-monitoring` namespace |
| SYN-TSDB-001 | Time-series metric storage | Internal tier |
| Log store (embedded in SYN-SVC-004) | Log index and query | Internal tier |
| Dashboards | Visualization layer (served via API) | SYN-SVC-002 / SYN-SVC-001 |

### Coverage Gaps

- SYN-SVC-005 and SYN-SVC-008 do not forward logs to SYN-SVC-004 (log forwarding misconfigured)
- SYN-SVC-004 and SYN-SVC-007 do not expose standard metrics endpoints (scrape adapter introduces delay)
- No distributed tracing is implemented; cross-service request correlation is unavailable
- SYN-SVC-008 job execution failures have no corresponding alert rule

---

## SLO Targets

The following SLO targets are currently defined for OpsBridge. These targets are the subject of the SLO definition and error budget review modules.

| CUJ | Service | SLI | Target | Window |
|-----|---------|-----|--------|--------|
| User login (CUJ-01) | SYN-SVC-002 | Proportion of login requests completing successfully within 2s | 99.9% | Rolling 28 days |
| Dashboard load (CUJ-02) | SYN-SVC-001/002 | Proportion of dashboard load requests completing within 3s | 99.5% | Rolling 28 days |
| Alert-to-ticket flow (CUJ-03) | SYN-SVC-006/007 | Proportion of critical alerts resulting in ticket creation within 5 minutes | 99.5% | Rolling 28 days |
| API availability (supporting) | SYN-SVC-002 | Proportion of all API requests returning non-5xx responses | 99.5% | Rolling 28 days |
| Auth endpoint latency (supporting) | SYN-SVC-002 | p95 latency of `/auth/*` endpoints | 800ms | Rolling 28 days |

**Note:** These SLO definitions are provided as the current state. The SLO definition module asks you to evaluate whether these definitions are complete, well-formed, and appropriate. They may have gaps or errors that are intended learning opportunities.
