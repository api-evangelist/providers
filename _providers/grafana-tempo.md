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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Grafana Tempo Agentic Access
  operation_count: 10
  slug: grafana-tempo-agentic-access
  summary_line: 10 operations
api_count: 1
apis:
- baseURL: http://localhost:3200
  baseurl_source: spec
  description: The Echo API from Grafana Tempo — 1 operation(s) for echo.
  name: Grafana Tempo Echo API
  slug: grafana-tempo-echo-api
- baseURL: http://localhost:3200
  baseurl_source: spec
  description: The Metrics API from Grafana Tempo — 1 operation(s) for metrics.
  name: Grafana Tempo Metrics API
  slug: grafana-tempo-metrics-api
- baseURL: http://localhost:3200
  baseurl_source: spec
  description: The Ready API from Grafana Tempo — 1 operation(s) for ready.
  name: Grafana Tempo Ready API
  slug: grafana-tempo-ready-api
- baseURL: http://localhost:3200
  baseurl_source: spec
  description: The Search API from Grafana Tempo — 5 operation(s) for search.
  name: Grafana Tempo Search API
  slug: grafana-tempo-search-api
- baseURL: http://localhost:3200
  baseurl_source: spec
  description: The Status API from Grafana Tempo — 1 operation(s) for status.
  name: Grafana Tempo Status API
  slug: grafana-tempo-status-api
- baseURL: http://localhost:3200
  baseurl_source: spec
  description: The Traces API from Grafana Tempo — 1 operation(s) for traces.
  name: Grafana Tempo Traces API
  slug: grafana-tempo-traces-api
artifact_total: 22
collections:
- collection_type: open
  name: Grafana Tempo HTTP Echo API
  slug: open-grafana-tempo-echo-api
- collection_type: open
  name: Grafana Tempo HTTP Echo Metrics API
  slug: open-grafana-tempo-metrics-api
- collection_type: open
  name: Grafana Tempo HTTP Echo Ready API
  slug: open-grafana-tempo-ready-api
- collection_type: open
  name: Grafana Tempo HTTP Echo Search API
  slug: open-grafana-tempo-search-api
- collection_type: open
  name: Grafana Tempo HTTP Echo Status API
  slug: open-grafana-tempo-status-api
- collection_type: open
  name: Grafana Tempo HTTP Echo Traces API
  slug: open-grafana-tempo-traces-api
- collection_type: open
  name: Grafana Tempo HTTP API
  slug: open-tempo-http-api
common:
- group: commercial
  href: https://artifacts.apis.io/grafana-tempo/plans/grafana-tempo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/grafana-tempo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/grafana-tempo/rate-limits/grafana-tempo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/grafana-tempo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/grafana-tempo/finops/grafana-tempo-finops.yml
  title: ''
  type: FinOps
  url: finops/grafana-tempo-finops.yml
- group: other
  href: https://artifacts.apis.io/grafana-tempo/capabilities/grafana-tempo-capability-edges.yml
  title: Grafana Tempo Business Capability Map
  type: CapabilityMap
  url: capabilities/grafana-tempo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/grafana-tempo/agentic-access/grafana-tempo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/grafana-tempo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/grafana-tempo/security/grafana-tempo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/grafana-tempo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/grafana-tempo/security/grafana-tempo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grafana-tempo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://grafana.com/oss/tempo/
- group: docs
  title: ''
  type: Documentation
  url: https://grafana.com/docs/tempo/latest/
- group: start
  title: ''
  type: GettingStarted
  url: https://grafana.com/docs/tempo/latest/getting-started/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/grafana/tempo
- group: company
  title: ''
  type: Blog
  url: https://grafana.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://grafana.com/pricing/
- group: build
  title: ''
  type: Integrations
  url: https://grafana.com/integrations/
- group: agent
  title: ''
  type: LlmsText
  url: https://grafana.com/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/grafana/grafana-tempo-datasource
created: '2026-03-26'
description: Grafana Tempo is an open-source, high-scale distributed tracing backend that requires only object storage to operate, making it cost-effective and easy to run. It integrates deeply with Grafana, Prometheus, and Loki for seamless observability across metrics, logs, and traces.
finops:
- has_sources: false
  method: generated
  name: Grafana Tempo Finops
  primary_unit: request
  service_category: API
  slug: grafana-tempo-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/grafana-tempo.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.grafana.com over HTTP.
  name: Grafana Tempo MCP Server
  slug: grafana-tempo
modified: '2026-05-19'
name: Grafana Tempo
nav: Providers
network: true
overview: 'Grafana Tempo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Echo API, Metrics API, Ready API, and 3 more. Tagged areas include Distributed Tracing, Grafana, Microservices, Observability, and Open Source.


  The Grafana Tempo catalog on APIs.io includes 1 Spectral governance ruleset.


  Grafana Tempo''s developer surface includes documentation, getting-started guide, GitHub presence, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: Grafana Tempo Plans Pricing
  plan_count: 3
  slug: grafana-tempo-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 5
  name: Grafana Tempo Rate Limits
  slug: grafana-tempo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Grafana Tempo — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: grafana-tempo-jsonschema-spectral-rules
score:
  band: thin
  composite: 31.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    base: 32.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.91
  coverage:
    artifact_dirs: 18
    catalog_earned: 46.7
    catalog_earned_first_party: 0.0
    catalog_gap: 68.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 9.8
    contract_quality: 50.4
    developer_ergonomics: 29.5
    discoverability: 66.7
    operational_transparency: 11.9
  previous_composite: 31.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/grafana-tempo/grafana-tempo-2026-06-20T182315.png
security:
- kind: domain-security
  name: Grafana Tempo Domain Security
  slug: grafana-tempo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Grafana Tempo Vulnerability Disclosure
  slug: grafana-tempo-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Grafana Tempo Trust Center
  slug: grafana-tempo-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, FedRAMP, GDPR, CSA STAR
slug: grafana-tempo
tags:
- Distributed Tracing
- Grafana
- Microservices
- Observability
- Open Source
website: https://grafana.com/oss/tempo/
---
