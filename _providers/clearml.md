---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 3
  name: ClearML Agentic Access
  operation_count: 34
  slug: clearml-agentic-access
  summary_line: 34 operations · 25 acting · 3 human-in-the-loop
api_count: 1
apis:
- description: 'The ClearML REST API is organized into services: auth (login/credentials), projects, tasks (experiments), workers, models, queues, events, pipelines, and reports. Authentication uses access/secret-key'
  name: ClearML REST API
  slug: clearml-rest-api
- baseURL: https://api.clear.ml
  baseurl_source: declared
  description: The Auth API from ClearML — 5 operation(s) for auth.
  name: ClearML Auth API
  slug: clearml-auth-api
- baseURL: https://api.clear.ml
  baseurl_source: declared
  description: The Debug API from ClearML — 1 operation(s) for debug.
  name: ClearML Debug API
  slug: clearml-debug-api
- baseURL: https://api.clear.ml
  baseurl_source: declared
  description: The Events API from ClearML — 4 operation(s) for events.
  name: ClearML Events API
  slug: clearml-events-api
- baseURL: https://api.clear.ml
  baseurl_source: declared
  description: The Models API from ClearML — 4 operation(s) for models.
  name: ClearML Models API
  slug: clearml-models-api
- baseURL: https://api.clear.ml
  baseurl_source: declared
  description: The Projects API from ClearML — 2 operation(s) for projects.
  name: ClearML Projects API
  slug: clearml-projects-api
- baseURL: https://api.clear.ml
  baseurl_source: declared
  description: The Queues API from ClearML — 2 operation(s) for queues.
  name: ClearML Queues API
  slug: clearml-queues-api
- baseURL: https://api.clear.ml
  baseurl_source: declared
  description: The Tasks API from ClearML — 15 operation(s) for tasks.
  name: ClearML Tasks API
  slug: clearml-tasks-api
- baseURL: https://api.clear.ml
  baseurl_source: declared
  description: The Workers API from ClearML — 1 operation(s) for workers.
  name: ClearML Workers API
  slug: clearml-workers-api
artifact_total: 26
collections:
- collection_type: open
  name: ClearML REST Auth API
  slug: open-clearml-auth-api
- collection_type: open
  name: ClearML REST Auth Debug API
  slug: open-clearml-debug-api
- collection_type: open
  name: ClearML REST Auth Events API
  slug: open-clearml-events-api
- collection_type: open
  name: ClearML REST Auth Models API
  slug: open-clearml-models-api
- collection_type: open
  name: ClearML REST Auth Projects API
  slug: open-clearml-projects-api
- collection_type: open
  name: ClearML REST Auth Queues API
  slug: open-clearml-queues-api
- collection_type: open
  name: ClearML REST Auth Tasks API
  slug: open-clearml-tasks-api
- collection_type: open
  name: ClearML REST Auth Workers API
  slug: open-clearml-workers-api
- collection_type: open
  name: ClearML REST API
  slug: open-clearml
common:
- group: other
  href: https://artifacts.apis.io/clearml/capabilities/clearml-capability-edges.yml
  title: ClearML Business Capability Map
  type: CapabilityMap
  url: capabilities/clearml-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/clearml/clearml-server/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/clearml/clearml-server/releases
- group: agent
  href: https://artifacts.apis.io/clearml/agentic-access/clearml-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clearml-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/clearml/security/clearml-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/clearml-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/clearml/security/clearml-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clearml-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/clearml/authentication/clearml-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clearml-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/clearml
- group: company
  title: ''
  type: Website
  url: https://clear.ml/
- group: start
  title: ''
  type: Portal
  url: https://clear.ml/docs/latest/docs/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/clearml/clearml-server
- group: commercial
  title: ''
  type: Pricing
  url: https://clear.ml/pricing
- group: commercial
  href: https://artifacts.apis.io/clearml/plans/clearml-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clearml-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/clearml/rate-limits/clearml-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clearml-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clearml/finops/clearml-finops.yml
  title: ''
  type: FinOps
  url: finops/clearml-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://clear.ml/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://clear.ml/feed/
created: '2026-05-08'
description: ClearML is an open-source MLOps platform with experiment tracking, datasets, model serving, and orchestration. The ClearML Server exposes a versioned REST API split across services (auth, projects, tasks, workers, models, queues, events, pipelines).
finops:
- has_sources: true
  method: generated
  name: ClearML Finops
  primary_unit: ''
  service_category: ML
  slug: clearml-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/clearml.png
layout: provider
modified: '2026-05-08'
name: ClearML
nav: Providers
network: true
overview: 'ClearML publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Auth API, Debug API, Events API, and 6 more. Tagged areas include Machine Learning, MLOps, Open Source, Experiment Tracking, and Orchestration.


  The ClearML catalog on APIs.io includes 1 Spectral governance ruleset.


  ClearML''s developer surface includes authentication, developer portal, pricing, engineering blog, and 13 more developer resources.'
plans:
- name: ClearML Plans Pricing
  plan_count: 1
  slug: clearml-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 1
  name: ClearML Rate Limits
  slug: clearml-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: ClearML API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: clearml-rules
score:
  band: thin
  composite: 38.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 36.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.46
  coverage:
    artifact_dirs: 18
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 51.3
    developer_ergonomics: 39.5
    discoverability: 73.2
    operational_transparency: 33.3
  previous_composite: 38.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/clearml/clearml-2026-06-20T174458.png
security:
- kind: authentication
  name: ClearML Authentication
  slug: clearml-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: ClearML Domain Security
  slug: clearml-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ClearML Vulnerability Disclosure
  slug: clearml-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: clearml
tags:
- Machine Learning
- MLOps
- Open Source
- Experiment Tracking
- Orchestration
website: https://clear.ml/
---
