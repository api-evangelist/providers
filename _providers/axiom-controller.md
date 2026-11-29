---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: unknown
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.3
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Axiom Controller Agentic Access
  operation_count: 5
  slug: axiom-controller-agentic-access
  summary_line: 5 operations · 5 acting
api_count: 4
apis:
- description: API for querying and analyzing data stored in Axiom datasets using APL (Axiom Processing Language).
  name: Axiom Query API
  slug: axiom-query-api
- baseURL: https://api.axiom.co/v1
  baseurl_source: declared
  description: The Datasets API from Axiom Controller — 1 operation(s) for datasets.
  name: Axiom Controller Datasets API
  slug: axiom-controller-datasets-api
- baseURL: https://api.axiom.co/v1
  baseurl_source: declared
  description: The Edge API from Axiom Controller — 3 operation(s) for edge.
  name: Axiom Controller Edge API
  slug: axiom-controller-edge-api
- baseURL: https://api.axiom.co/v1
  baseurl_source: declared
  description: The Ingest API from Axiom Controller — 1 operation(s) for ingest.
  name: Axiom Controller Ingest API
  slug: axiom-controller-ingest-api
artifact_total: 39
collections:
- collection_type: open
  name: Axiom Ingest Controller Datasets API
  slug: open-axiom-controller-datasets-api
- collection_type: open
  name: Axiom Ingest Controller Datasets Edge API
  slug: open-axiom-controller-edge-api
- collection_type: open
  name: Axiom Controller Datasets Ingest API
  slug: open-axiom-controller-ingest-api
- collection_type: open
  name: Axiom Ingest Controller API
  slug: open-axiom-controller
common:
- group: commercial
  href: https://artifacts.apis.io/axiom-controller/plans/axiom-controller-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/axiom-controller-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/axiom-controller/rate-limits/axiom-controller-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/axiom-controller-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/axiom-controller/finops/axiom-controller-finops.yml
  title: ''
  type: FinOps
  url: finops/axiom-controller-finops.yml
- group: other
  href: https://artifacts.apis.io/axiom-controller/capabilities/axiom-controller-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/axiom-controller-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.axiom.co/
- group: agent
  href: https://artifacts.apis.io/axiom-controller/agentic-access/axiom-controller-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/axiom-controller-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/axiom-controller/security/axiom-controller-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/axiom-controller-domain-security.yml
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/axiomhq/skills
- group: start
  title: ''
  type: Portal
  url: https://axiom.co/
- group: auth
  title: ''
  type: Authentication
  url: https://axiom.co/docs/restapi/token
- group: operate
  title: ''
  type: StatusPage
  url: https://status.axiom.co
- group: company
  title: ''
  type: Blog
  url: https://axiom.co/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://axiom.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://axiom.co/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/axiomhq
- group: commercial
  title: ''
  type: Pricing
  url: https://axiom.co/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://axiom.co/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://axiom.co/docs/get-started
- group: agent
  title: ''
  type: MCPServer
  url: https://github.com/axiomhq/mcp-server-axiom
- group: commercial
  href: https://artifacts.apis.io/axiom-controller/terms/axiom-controller-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/axiom-controller-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/axiom-controller/privacy/axiom-controller-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/axiom-controller-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/axiom-controller/eligibility/axiom-controller-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/axiom-controller-eligibility.yml
created: '2024-01-01'
description: Axiom is a cloud-native observability platform providing APIs for ingesting, querying, and managing telemetry data including logs, traces, and metrics with support for datasets, monitors, and organization management.
features:
- description: Ingest logs from any source at massive scale with compression.
  name: Log Ingestion
- description: Query telemetry data using Axiom Processing Language (APL), inspired by KQL.
  name: APL Query Language
- description: Organize telemetry data in datasets for granular access control and retention.
  name: Dataset Management
- description: Set up threshold-based and anomaly-detection monitors with PagerDuty/Slack integrations.
  name: Monitors and Alerts
- description: Native support for OpenTelemetry traces, metrics, and logs via OTLP.
  name: OpenTelemetry Support
- description: Store telemetry data for extended periods at low cost with queryable archives.
  name: Long-Term Retention
- description: Build custom dashboards with rich visualization for monitoring application health.
  name: Dashboards
finops:
- has_sources: false
  method: generated
  name: Axiom Controller Finops
  primary_unit: request
  service_category: API
  slug: axiom-controller-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/axiom-controller.png
integrations:
- description: Ingest OTLP data from any OpenTelemetry-compatible source.
  name: OpenTelemetry
- description: Built-in Vercel log drain integration for edge function and deployment logs.
  name: Vercel
- description: Forward CloudWatch logs to Axiom via Lambda log forwarder.
  name: AWS CloudWatch
- description: Deploy Axiom Helm charts to collect Kubernetes logs and metrics.
  name: Kubernetes
- description: Send CI/CD pipeline logs to Axiom from GitHub Actions workflows.
  name: GitHub Actions
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-05-19'
name: Axiom Controller
nav: Providers
network: true
overview: 'Axiom Controller is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Datasets API, Edge API, Ingest API, and 1 more. Tagged areas include Analytics, Cloud-Native, Logging, Monitoring, and Observability.


  The Axiom Controller catalog on APIs.io includes 1 Spectral governance ruleset.


  Axiom Controller''s developer surface includes developer portal, authentication, engineering blog, pricing, documentation, getting-started guide, and 16 more developer resources.'
plans:
- name: Axiom Controller Plans Pricing
  plan_count: 3
  slug: axiom-controller-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 5
  name: Axiom Controller Rate Limits
  slug: axiom-controller-rate-limits
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Axiom Controller API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: axiom-controller-rules
score:
  band: developing
  composite: 41.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 15.1
      score: 13.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.07
  coverage:
    artifact_dirs: 20
    catalog_earned: 50.5
    catalog_earned_first_party: 0.0
    catalog_gap: 64.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 13.6
    contract_quality: 48.7
    developer_ergonomics: 39.8
    discoverability: 76.7
    operational_transparency: 31.0
  previous_composite: 41.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/axiom-controller/axiom-controller-2026-06-20T172809.png
security:
- kind: domain-security
  name: Axiom Controller Domain Security
  slug: axiom-controller-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 7
skills:
- name: axiom-alerting
  slug: axiom-alerting
- name: axiom-sre
  slug: axiom-sre
- name: building-dashboards
  slug: building-dashboards
- name: controlling-costs
  slug: controlling-costs
- name: query-metrics
  slug: query-metrics
- name: spl-to-apl
  slug: spl-to-apl
- name: writing-evals
  slug: writing-evals
slug: axiom-controller
tags:
- Analytics
- Cloud-Native
- Logging
- Monitoring
- Observability
- Telemetry
use_cases:
- description: Centralize application logs for debugging and troubleshooting.
  name: Application Logging
- description: Monitor infrastructure metrics and detect anomalies.
  name: Infrastructure Monitoring
- description: Analyze security logs and audit trails for threat detection.
  name: Security Analytics
- description: Trace requests across microservices with OpenTelemetry.
  name: Distributed Tracing
- description: Analyze user behavior and business events stored as structured logs.
  name: Business Analytics
website: https://www.axiom.co/
---
