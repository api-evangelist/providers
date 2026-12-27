---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    model_metadata: full
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Not Diamond Agentic Access
  operation_count: 6
  slug: notdiamond-agentic-access
  summary_line: 6 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.notdiamond.ai/v2
  baseurl_source: declared
  description: The Custom Routers API from Not Diamond — 2 operation(s) for custom routers.
  name: Not Diamond Custom Routers API
  slug: notdiamond-custom-routers-api
- baseURL: https://api.notdiamond.ai/v2
  baseurl_source: declared
  description: The Feedback API from Not Diamond — 2 operation(s) for feedback.
  name: Not Diamond Feedback API
  slug: notdiamond-feedback-api
- baseURL: https://api.notdiamond.ai/v2
  baseurl_source: declared
  description: The Model Routing API from Not Diamond — 1 operation(s) for model routing.
  name: Not Diamond Model Routing API
  slug: notdiamond-model-routing-api
- baseURL: https://api.notdiamond.ai/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The Models API from Not Diamond — 1 operation(s) for models.
  name: Not Diamond Models API
  slug: notdiamond-models-api
artifact_total: 16
collections:
- collection_type: open
  name: Not Diamond Custom Routers API
  slug: open-notdiamond-custom-routers-api
- collection_type: open
  name: Not Diamond Custom Routers Feedback API
  slug: open-notdiamond-feedback-api
- collection_type: open
  name: Not Diamond Custom Routers Model Routing API
  slug: open-notdiamond-model-routing-api
- collection_type: open
  name: Not Diamond Custom Routers Models API
  slug: open-notdiamond-models-api
- collection_type: open
  name: Not Diamond API
  slug: open-notdiamond
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.notdiamond.ai/pricing
- group: other
  href: https://artifacts.apis.io/notdiamond/capabilities/notdiamond-capability-edges.yml
  title: Not Diamond Business Capability Map
  type: CapabilityMap
  url: capabilities/notdiamond-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/notdiamond/agentic-access/notdiamond-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/notdiamond-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/notdiamond/security/notdiamond-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/notdiamond-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/notdiamond/authentication/notdiamond-authentication.yml
  title: ''
  type: Authentication
  url: authentication/notdiamond-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://www.notdiamond.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Not-Diamond
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/not-diamond
- group: company
  title: ''
  type: Website
  url: https://www.notdiamond.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.notdiamond.ai
- group: commercial
  href: https://artifacts.apis.io/notdiamond/plans/notdiamond-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/notdiamond-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/notdiamond/rate-limits/notdiamond-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/notdiamond-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/notdiamond/finops/notdiamond-finops.yml
  title: ''
  type: FinOps
  url: finops/notdiamond-finops.yml
created: '2026-06-20'
description: Not Diamond is an AI model router that determines the best LLM to call for any given prompt. Its REST API routes each request to the optimal model across providers based on quality, cost, and latency tradeoffs, accepts real-time feedback to personalize routing, and can train custom routers from evaluation datasets.
finops:
- has_sources: true
  method: generated
  name: Not Diamond Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: notdiamond-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/notdiamond.png
layout: provider
modified: '2026-06-20'
name: Not Diamond
nav: Providers
network: true
overview: 'Not Diamond publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Custom Routers API, Feedback API, Model Routing API, and 1 more. Tagged areas include Artificial Intelligence, LLM, Model Routing, Router, and Orchestration.


  The Not Diamond catalog on APIs.io includes 1 Spectral governance ruleset.


  Not Diamond''s developer surface includes pricing, authentication, engineering blog, documentation, and 9 more developer resources.'
plans:
- name: Not Diamond Plans Pricing
  plan_count: 2
  slug: notdiamond-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 1
  name: Not Diamond Rate Limits
  slug: notdiamond-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Not Diamond API Rules
  rule_count: 60
  severity_counts:
    error: 57
    hint: 0
    info: 2
    warn: 1
  slug: notdiamond-rules
score:
  band: thin
  composite: 34.1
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
    base: 35.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.05
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.5
    catalog_earned_first_party: 16.0
    catalog_gap: 57.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 56.0
    developer_ergonomics: 26.7
    discoverability: 66.1
    operational_transparency: 23.8
  previous_composite: 34.1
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
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/notdiamond/notdiamond-2026-06-20T190525.png
security:
- kind: authentication
  name: Not Diamond Authentication
  slug: notdiamond-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Not Diamond Domain Security
  slug: notdiamond-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: notdiamond
tags:
- Artificial Intelligence
- LLM
- Model Routing
- Router
- Orchestration
website: https://www.notdiamond.ai
---
