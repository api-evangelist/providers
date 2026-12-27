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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Beam Agentic Access
  operation_count: 6
  slug: beam-cloud-agentic-access
  summary_line: 6 operations · 5 acting
api_count: 1
apis:
- baseURL: https://app.beam.cloud
  baseurl_source: declared
  description: The Task Queues API from Beam — 1 operation(s) for task queues.
  name: Beam Task Queues API
  slug: beam-cloud-task-queues-api
- baseURL: https://app.beam.cloud
  baseurl_source: declared
  description: The Tasks API from Beam — 2 operation(s) for tasks.
  name: Beam Tasks API
  slug: beam-cloud-tasks-api
- baseURL: https://app.beam.cloud
  baseurl_source: declared
  description: The Web Endpoints API from Beam — 3 operation(s) for web endpoints.
  name: Beam Web Endpoints API
  slug: beam-cloud-web-endpoints-api
artifact_total: 15
asyncapis:
- description: AsyncAPI 2.6 description of Beam's **realtime endpoint** surface. Unlike the synchronous REST web endpoints, a Beam realtime app is deployed and, per the docs (https://docs.beam.cloud/v2/endpoint/real
  name: Beam Realtime Endpoints (WebSocket)
  slug: beam-cloud-asyncapi
collections:
- collection_type: open
  name: Beam Task Queues API
  slug: open-beam-cloud-task-queues-api
- collection_type: open
  name: Beam Task Queues Tasks API
  slug: open-beam-cloud-tasks-api
- collection_type: open
  name: Beam Task Queues Web Endpoints API
  slug: open-beam-cloud-web-endpoints-api
- collection_type: open
  name: Beam API
  slug: open-beam-cloud
common:
- group: agent
  href: https://artifacts.apis.io/beam-cloud/agentic-access/beam-cloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/beam-cloud-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/beam-cloud/security/beam-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beam-cloud-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/beam-cloud/authentication/beam-cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/beam-cloud-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://www.beam.cloud/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/beam-cloud
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/beam-cloud
- group: company
  title: ''
  type: Website
  url: https://www.beam.cloud
- group: docs
  title: ''
  type: Documentation
  url: https://docs.beam.cloud
- group: commercial
  href: https://artifacts.apis.io/beam-cloud/plans/beam-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/beam-cloud-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/beam-cloud/rate-limits/beam-cloud-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/beam-cloud-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/beam-cloud/finops/beam-cloud-finops.yml
  title: ''
  type: FinOps
  url: finops/beam-cloud-finops.yml
created: '2026-06-20'
description: Beam (beam.cloud) is a serverless GPU and Python cloud-runtime platform. You write ordinary Python, decorate it, and Beam deploys it as a web endpoint, a task queue, a scheduled job, or a secure sandbox running on on-demand CPU and GPU containers with per-second billing, rapid cold starts, and automatic scaling.
finops:
- has_sources: true
  method: generated
  name: Beam Finops
  primary_unit: ''
  service_category: Compute
  slug: beam-cloud-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/beam-cloud.png
layout: provider
modified: '2026-06-20'
name: Beam
nav: Providers
network: true
overview: 'Beam publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Task Queues API, Tasks API, and Web Endpoints API. Tagged areas include Serverless, GPU, Python, Inference, and Containers.


  The Beam catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Beam''s developer surface includes authentication, engineering blog, documentation, and 8 more developer resources.'
plans:
- name: Beam Plans Pricing
  plan_count: 5
  slug: beam-cloud-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 4
  name: Beam Rate Limits
  slug: beam-cloud-rate-limits
rules:
- authorship: generated
  effective_rule_count: 31
  extends:
  - spectral:asyncapi
  name: Beam — asyncapi rules
  rule_count: 4
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 3
  slug: beam-cloud-asyncapi-spectral-rules
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 15.1
      score: 8.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.64
  coverage:
    artifact_dirs: 15
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 11.4
    contract_quality: 58.3
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 30.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/beam-cloud/beam-cloud-2026-06-20T173120.png
security:
- kind: authentication
  name: Beam Authentication
  slug: beam-cloud-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Beam Domain Security
  slug: beam-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: beam-cloud
tags:
- Serverless
- GPU
- Python
- Inference
- Containers
- Real-Time
website: https://www.beam.cloud
---
