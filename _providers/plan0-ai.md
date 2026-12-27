---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/plan0-ai/security/plan0-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plan0-ai-domain-security.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://plan0.ai/pricing
- group: commercial
  href: https://artifacts.apis.io/plan0-ai/plans/plan0-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plan0-ai-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://plan0.ai/blog/
- group: company
  title: ''
  type: Website
  url: https://plan0.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://plan0.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plan0.ai/privacy/
created: '2026-07-17'
description: Plan0 AI is a real estate construction technology company that applies AI to preconstruction cost estimation and design analysis. Its platform turns architectural drawings into detailed cost estimates and 3D models in roughly 30 minutes rather than the traditional two-week cycle, and adds automated takeoff and pricing, value-engineering scenario simulation, and predictive analytics. Plan0 AI serves real estate developers underwriting and making preconstruction design decisions, general contractors producing business- development estimates and cost forecasts, and investors validating pro-formas and benchmarking. Surfaced as a Y Combinator portfolio company and added to the API Evangelist network. As of this enrichment pass the company publishes a marketing and demo-booking website only, with no public API, developer documentation, SDKs, or machine-readable API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/plan0-ai.png
layout: provider
modified: '2026-10-06'
name: Plan0 Ai
nav: Providers
network: true
overview: 'Plan0 Ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Construction, Real Estate, and Cost Estimation.


  Plan0 Ai''s developer surface includes pricing, engineering blog, and 5 more developer resources.'
plans:
- name: Plan0 Ai Plans Pricing
  plan_count: 0
  slug: plan0-ai-plans-pricing
random_paper: 2
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.48
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/plan0-ai/plan0-ai-2026-09-02T151358.png
security:
- kind: domain-security
  name: Plan0 Ai Domain Security
  slug: plan0-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: plan0-ai
tags:
- Company
- Artificial Intelligence
- Construction
- Real Estate
- Cost Estimation
- Preconstruction
- Value Engineering
- Analytics
website: https://plan0.ai
---
