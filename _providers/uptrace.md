---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Uptrace Agentic Access
  operation_count: 19
  slug: uptrace-agentic-access
  summary_line: 19 operations · 11 acting
api_count: 1
apis:
- baseURL: https://api.uptrace.dev
  baseurl_source: declared
  description: Alert rule management and notifications
  name: Uptrace Alerts API
  slug: uptrace-alerts-api
- baseURL: https://api.uptrace.dev
  baseurl_source: declared
  description: Chart annotation management
  name: Uptrace Annotations API
  slug: uptrace-annotations-api
- baseURL: https://api.uptrace.dev
  baseurl_source: declared
  description: Dashboard management
  name: Uptrace Dashboards API
  slug: uptrace-dashboards-api
- baseURL: https://api.uptrace.dev
  baseurl_source: declared
  description: Prometheus metrics ingestion and querying
  name: Uptrace Metrics API
  slug: uptrace-metrics-api
- baseURL: https://api.uptrace.dev
  baseurl_source: declared
  description: Project and DSN management
  name: Uptrace Projects API
  slug: uptrace-projects-api
artifact_total: 26
collections:
- collection_type: open
  name: Uptrace Alerts API
  slug: open-uptrace-alerts-api
- collection_type: open
  name: Uptrace Alerts Annotations API
  slug: open-uptrace-annotations-api
- collection_type: open
  name: Uptrace Alerts Dashboards API
  slug: open-uptrace-dashboards-api
- collection_type: open
  name: Uptrace Alerts Metrics API
  slug: open-uptrace-metrics-api
- collection_type: open
  name: Uptrace Alerts Projects API
  slug: open-uptrace-projects-api
- collection_type: open
  name: Uptrace API
  slug: open-uptrace
common:
- group: commercial
  href: https://artifacts.apis.io/uptrace/plans/uptrace-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/uptrace-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/uptrace/rate-limits/uptrace-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/uptrace-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/uptrace/finops/uptrace-finops.yml
  title: ''
  type: FinOps
  url: finops/uptrace-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://uptrace.dev/blog
- group: other
  href: https://artifacts.apis.io/uptrace/capabilities/uptrace-capability-edges.yml
  title: Uptrace Business Capability Map
  type: CapabilityMap
  url: capabilities/uptrace-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/uptrace/uptrace/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/uptrace/uptrace/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/uptrace/uptrace/blob/master/CONTRIBUTING.md
- group: commercial
  title: AGPL-3.0
  type: License
  url: https://github.com/uptrace/uptrace/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/uptrace/agentic-access/uptrace-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/uptrace-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/uptrace/security/uptrace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uptrace-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/uptrace/authentication/uptrace-authentication.yml
  title: ''
  type: Authentication
  url: authentication/uptrace-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/uptracedev
- group: company
  title: ''
  type: Website
  url: https://uptrace.dev
- group: docs
  title: ''
  type: Documentation
  url: https://uptrace.dev/get/get-started.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/uptrace/uptrace
- group: other
  title: ''
  type: Docker Hub
  url: https://hub.docker.com/r/uptrace/uptrace
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/uptrace/mcp
- group: agent
  title: ''
  type: LlmsText
  url: https://uptrace.dev/llms.txt
created: '2026-03-25'
description: Uptrace is an open source APM and distributed tracing platform powered by OpenTelemetry for monitoring application traces, metrics, and logs. The Uptrace API provides programmatic access to annotations, Prometheus metrics ingestion, PromQL querying, alert rules, project management, and dashboards.
examples:
- key_count: 2
  name: Uptrace Create Alert Example
  slug: uptrace-create-alert-example
- key_count: 2
  name: Uptrace Create Annotation Example
  slug: uptrace-create-annotation-example
finops:
- has_sources: false
  method: generated
  name: Uptrace Finops
  primary_unit: request
  service_category: API
  slug: uptrace-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/uptrace.png
json_schemas:
- name: Uptrace Alert
  property_count: 11
  slug: uptrace-alert
- name: Uptrace Annotation
  property_count: 9
  slug: uptrace-annotation
json_structures:
- name: Uptrace Annotation Structure
  property_count: 0
  slug: uptrace-annotation-structure
jsonld:
- class_count: 5
  name: Uptrace Context
  property_count: 19
  slug: uptrace-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-10-06'
name: Uptrace
nav: Providers
network: true
overview: 'Uptrace publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Alerts API, Annotations API, Dashboards API, and 2 more. Tagged areas include APM, Observability, OpenTelemetry, Distributed Tracing, and Monitoring.


  The Uptrace catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Uptrace''s developer surface includes engineering blog, authentication, documentation, and 16 more developer resources.'
plans:
- name: Uptrace Plans Pricing
  plan_count: 3
  slug: uptrace-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 5
  name: Uptrace Rate Limits
  slug: uptrace-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Uptrace — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: uptrace-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Uptrace API Rules
  rule_count: 7
  severity_counts:
    error: 0
    hint: 0
    info: 3
    warn: 4
  slug: uptrace-rules
score:
  band: thin
  composite: 34.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: base
      contribution: 1.57
      facet: open_source
      score: 50.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.73
  coverage:
    artifact_dirs: 22
    catalog_earned: 58.5
    catalog_earned_first_party: 0.0
    catalog_gap: 56.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 64.5
    developer_ergonomics: 23.3
    discoverability: 71.7
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 50.0
  previous_composite: 34.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/uptrace/uptrace-2026-06-20T200501.png
security:
- kind: authentication
  name: Uptrace Authentication
  slug: uptrace-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Uptrace Domain Security
  slug: uptrace-domain-security
  summary_line: TLSv1.3 · DMARC
slug: uptrace
tags:
- APM
- Observability
- OpenTelemetry
- Distributed Tracing
- Monitoring
website: https://uptrace.dev
---
