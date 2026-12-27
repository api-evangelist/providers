---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/liquidmetal-ai/llms/liquidmetal-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/liquidmetal-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/liquidmetal-ai/hosts/liquidmetal-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/liquidmetal-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/liquidmetal-ai/vendors/liquidmetal-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/liquidmetal-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/liquidmetal-ai/security/liquidmetal-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liquidmetal-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://liquidmetal.ai/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://liquidmetal.ai/
  reason: no-developer-program
  state: none
created: '2026-10-23'
description: 'LiquidMetal AI is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by sequoia-capital) and added to the network as a stub for full-pipeline profiling.'
image: https://liquidmetal.ai/og-image.svg
layout: provider
modified: '2026-10-23'
name: LiquidMetal AI
nav: Providers
network: true
overview: LiquidMetal AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Yield Control Plane, AI factories, GPU utilization, and Control Plane.
random_paper: 26
score:
  band: minimal
  composite: 1.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 3.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.65
  coverage:
    artifact_dirs: 8
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 37.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/liquidmetal-ai/liquidmetal-ai-2026-11-03T134925.png
security:
- kind: domain-security
  name: LiquidMetal AI Domain Security
  slug: liquidmetal-ai-domain-security
  summary_line: TLSv1.3
slug: liquidmetal-ai
tags:
- Yield Control Plane
- AI factories
- GPU utilization
- Control Plane
website: https://liquidmetal.ai/
---
