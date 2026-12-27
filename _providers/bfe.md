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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: BFE Agentic Access
  operation_count: 7
  slug: bfe-agentic-access
  summary_line: 7 operations
api_count: 3
apis:
- baseURL: http://localhost:8421
  baseurl_source: declared
  description: Go pprof debugging and profiling endpoints
  name: BFE Debug API
  slug: bfe-debug-api
- baseURL: http://localhost:8421
  baseurl_source: declared
  description: Monitor metrics and categories for observability
  name: BFE Monitor API
  slug: bfe-monitor-api
- baseURL: http://localhost:8421
  baseurl_source: declared
  description: Configuration reload operations
  name: BFE Reload API
  slug: bfe-reload-api
artifact_total: 46
collections:
- collection_type: open
  name: BFE Management Debug API
  slug: open-bfe-debug-api
- collection_type: open
  name: BFE Management Debug Monitor API
  slug: open-bfe-monitor-api
- collection_type: open
  name: BFE Management Debug Reload API
  slug: open-bfe-reload-api
common:
- group: commercial
  href: https://artifacts.apis.io/bfe/plans/bfe-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bfe-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bfe/rate-limits/bfe-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bfe-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bfe/finops/bfe-finops.yml
  title: ''
  type: FinOps
  url: finops/bfe-finops.yml
- group: company
  title: ''
  type: Website
  url: https://bfe-networks.net
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/bfenetworks/bfe/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/bfenetworks/bfe/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/bfenetworks/bfe/blob/develop/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/bfenetworks/bfe/blob/develop/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/bfenetworks/bfe/blob/develop/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/bfenetworks/bfe/blob/develop/LICENSE
- group: agent
  href: https://artifacts.apis.io/bfe/agentic-access/bfe-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bfe-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bfe/security/bfe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bfe-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://www.bfe-networks.net/en_us/
- group: docs
  title: ''
  type: Documentation
  url: https://www.bfe-networks.net/en_us/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bfenetworks
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/bfenetworks/bfe
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/bfe/refs/heads/main/vocabulary/bfe-vocabulary.yaml
- group: design
  title: ''
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/bfe/refs/heads/main/rules/bfe-spectral-rules.yml
- group: commercial
  href: https://artifacts.apis.io/bfe/terms/bfe-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bfe-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/bfe/data-license/bfe-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bfe-data-license.yml
created: '2025-01-01'
description: BFE (Beyond Front End) is an open-source layer 7 load balancer developed by Baidu, providing advanced traffic routing, forwarding, and load balancing capabilities with support for HTTP, HTTPS, HTTP/2, WebSocket, TLS, and gRPC. BFE is a CNCF sandbox project licensed under Apache 2.0.
examples:
- key_count: 1
  name: BFE Monitor Categories Response Example
  slug: bfe-monitor-categories-response-example
- key_count: 2
  name: BFE Monitor Metrics Response Example
  slug: bfe-monitor-metrics-response-example
- key_count: 1
  name: BFE Reload Entries Response Example
  slug: bfe-reload-entries-response-example
- key_count: 2
  name: BFE Reload Entry Example
  slug: bfe-reload-entry-example
- key_count: 3
  name: BFE Reload Response Example
  slug: bfe-reload-response-example
features:
- description: Advanced HTTP/HTTPS/HTTP2 load balancing with pluggable algorithms.
  name: Layer 7 Load Balancing
- description: Extensible plugin system enabling custom traffic management logic.
  name: Plugin Framework
- description: Isolated configuration and routing per tenant.
  name: Multi-tenancy
- description: DSL-based routing rules for fine-grained traffic control.
  name: Advanced Routing
- description: HTTP, HTTPS, SPDY, HTTP/2, gRPC, WebSocket, TLS, FastCGI protocols.
  name: Protocol Support
- description: Built-in metrics, logging, and distributed tracing integration.
  name: Observability
- description: Hot reload of routing and load balancing configuration without restart.
  name: Dynamic Configuration
- description: Hosted as a CNCF sandbox project with active community governance.
  name: CNCF Sandbox
finops:
- has_sources: false
  method: generated
  name: BFE Finops
  primary_unit: request
  service_category: API
  slug: bfe-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bfe.png
integrations:
- description: Export metrics to Prometheus for monitoring and alerting.
  name: Prometheus
- description: Deploy BFE as an ingress controller in Kubernetes clusters.
  name: Kubernetes
- description: Run BFE in Docker containers for containerized deployments.
  name: Docker
- description: Visualize BFE metrics in Grafana dashboards.
  name: Grafana
json_schemas:
- name: MonitorCategoriesResponse
  property_count: 1
  slug: bfe-monitor-categories-response
- name: MonitorMetricsResponse
  property_count: 2
  slug: bfe-monitor-metrics-response
- name: ReloadEntriesResponse
  property_count: 1
  slug: bfe-reload-entries-response
- name: ReloadEntry
  property_count: 2
  slug: bfe-reload-entry
- name: ReloadResponse
  property_count: 3
  slug: bfe-reload-response
json_structures:
- name: BFE Monitor Categories Response Structure
  property_count: 1
  slug: bfe-monitor-categories-response-structure
- name: BFE Monitor Metrics Response Structure
  property_count: 2
  slug: bfe-monitor-metrics-response-structure
- name: BFE Reload Entries Response Structure
  property_count: 1
  slug: bfe-reload-entries-response-structure
- name: BFE Reload Entry Structure
  property_count: 2
  slug: bfe-reload-entry-structure
- name: BFE Reload Response Structure
  property_count: 3
  slug: bfe-reload-response-structure
jsonld:
- class_count: 5
  name: Bfe Context
  property_count: 7
  slug: bfe-context
layout: provider
modified: '2026-09-16'
name: BFE
nav: Providers
network: true
overview: 'BFE is listed with 3 APIs on the [APIs.io](https://apis.io/) network: Debug API, Monitor API, and Reload API. Tagged areas include Load Balancer, Networking, Open Source, Traffic Management, and CNCF.


  The BFE catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  BFE''s developer surface includes developer portal, documentation, and 18 more developer resources.'
plans:
- name: BFE Plans Pricing
  plan_count: 3
  slug: bfe-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 5
  name: BFE Rate Limits
  slug: bfe-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: BFE — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: bfe-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: BFE API Rules
  rule_count: 25
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 11
  slug: bfe-spectral-rules
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    - against: base
      contribution: 7.61
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 23.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.8
  coverage:
    artifact_dirs: 21
    catalog_earned: 53.5
    catalog_earned_first_party: 0.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 20.5
    developer_ergonomics: 18.6
    discoverability: 62.5
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 30.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 4
      marker_coverage: 100.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/bfe/bfe-2026-06-20T173215.png
security:
- kind: domain-security
  name: BFE Domain Security
  slug: bfe-domain-security
  summary_line: TLSv1.3
slug: bfe
tags:
- Load Balancer
- Networking
- Open Source
- Traffic Management
- CNCF
- Baidu
use_cases:
- description: Route and load balance API traffic with per-tenant isolation.
  name: Enterprise API Gateway
- description: Manage east-west and north-south traffic in microservices architectures.
  name: Microservices Traffic Management
- description: Terminate TLS/HTTPS at the edge and forward to backend HTTP services.
  name: TLS Termination
- description: Route fractions of traffic to canary deployments using routing rules.
  name: A/B Testing
- description: Use traffic management plugins to detect and mitigate DDoS attacks.
  name: DDoS Mitigation
website: https://bfe-networks.net
---
