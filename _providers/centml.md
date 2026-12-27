---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    event_surface_described: verified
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
    pagination_ratio: false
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
  score: 19.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: CentML Agentic Access
  operation_count: 14
  slug: centml-agentic-access
  summary_line: 14 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.centml.com/openai/v1
  baseurl_source: declared
  description: The Clusters API from CentML — 2 operation(s) for clusters.
  name: CentML Clusters API
  slug: centml-clusters-api
- baseURL: https://api.centml.com/openai/v1
  baseurl_source: declared
  description: The Completions API from CentML — 1 operation(s) for completions.
  name: CentML Completions API
  slug: centml-completions-api
- baseURL: https://api.centml.com/openai/v1
  baseurl_source: declared
  description: The Deployments API from CentML — 6 operation(s) for deployments.
  name: CentML Deployments API
  slug: centml-deployments-api
- baseURL: https://api.centml.com/openai/v1
  baseurl_source: declared
  description: The Models API from CentML — 2 operation(s) for models.
  name: CentML Models API
  slug: centml-models-api
- baseURL: https://api.centml.com/openai/v1
  baseurl_source: declared
  description: The Chat Completions API from CentML — 1 operation(s) for chat completions.
  name: CentML Chat Completions API
  slug: centml-chat-completions-api
artifact_total: 19
asyncapis:
- description: AsyncAPI 2.6 description of CentML's **chat completion streaming** surface. CentML does not publish a WebSocket API. The only asynchronous / event-style transport documented at https://docs.centml.ai/
  name: CentML Chat Completions Streaming (HTTP + SSE)
  slug: centml-asyncapi
collections:
- collection_type: open
  name: CentML Chat API
  slug: open-centml-chat-api
- collection_type: open
  name: CentML Chat Clusters API
  slug: open-centml-clusters-api
- collection_type: open
  name: CentML Chat Completions API
  slug: open-centml-completions-api
- collection_type: open
  name: CentML Chat Deployments API
  slug: open-centml-deployments-api
- collection_type: open
  name: CentML Chat Models API
  slug: open-centml-models-api
- collection_type: open
  name: CentML API
  slug: open-centml
common:
- group: other
  href: https://artifacts.apis.io/centml/capabilities/centml-capability-edges.yml
  title: CentML Business Capability Map
  type: CapabilityMap
  url: capabilities/centml-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/centml/agentic-access/centml-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/centml-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/centml/security/centml-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/centml-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/centml/authentication/centml-authentication.yml
  title: ''
  type: Authentication
  url: authentication/centml-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CentML
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/centml
- group: company
  title: ''
  type: Website
  url: https://centml.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.centml.ai
- group: commercial
  href: https://artifacts.apis.io/centml/plans/centml-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/centml-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/centml/rate-limits/centml-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/centml-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/centml/finops/centml-finops.yml
  title: ''
  type: FinOps
  url: finops/centml-finops.yml
created: '2026-06-21'
description: CentML is an AI inference optimization platform that serves popular open models through OpenAI-compatible serverless endpoints and lets teams stand up dedicated, autoscaling model-serving deployments and compute clusters. The serverless inference API runs at https://api.centml.com/openai/v1 with Bearer API keys, while a separate platform (control-plane) API manages deployments and clusters.
finops:
- has_sources: true
  method: generated
  name: CentML Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: centml-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/centml.png
layout: provider
modified: '2026-06-21'
name: CentML
nav: Providers
network: true
overview: 'CentML publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Clusters API, Completions API, Deployments API, and 2 more. Tagged areas include Artificial Intelligence, LLM, Inference, Serverless, and GPU.


  The CentML catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  CentML''s developer surface includes authentication, documentation, and 9 more developer resources.'
plans:
- name: CentML Plans Pricing
  plan_count: 3
  slug: centml-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 4
  name: CentML Rate Limits
  slug: centml-rate-limits
rules:
- authorship: generated
  effective_rule_count: 32
  extends:
  - spectral:asyncapi
  name: CentML — asyncapi rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 4
  slug: centml-asyncapi-spectral-rules
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 15.1
      score: 7.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.93
  coverage:
    artifact_dirs: 16
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 11.4
    contract_quality: 52.8
    developer_ergonomics: 29.1
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 27.9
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
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/centml/centml-2026-07-25T204927.png
security:
- kind: authentication
  name: CentML Authentication
  slug: centml-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: CentML Domain Security
  slug: centml-domain-security
  summary_line: TLSv1.3 · DMARC
slug: centml
tags:
- Artificial Intelligence
- LLM
- Inference
- Serverless
- GPU
- Real-Time
website: https://centml.ai/
---
