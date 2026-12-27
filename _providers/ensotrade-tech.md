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
api_count: 1
apis:
- description: Public data API for crypto order‑flow, funding rates, and market insights.
  name: EnsoTrade API
  slug: ensotrade-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/ensotrade-tech/plans/ensotrade-tech-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ensotrade-tech-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/ensotrade-tech/llms/ensotrade-tech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ensotrade-tech-llms.txt
- group: other
  href: https://artifacts.apis.io/ensotrade-tech/hosts/ensotrade-tech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ensotrade-tech-hosts.yml
- group: other
  href: https://artifacts.apis.io/ensotrade-tech/vendors/ensotrade-tech-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ensotrade-tech-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ensotrade-tech/security/ensotrade-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ensotrade-tech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ensotrade.tech/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ensotrade.tech/llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ensotrade.tech/terms-of-service
coverage:
  checked: '2026-11-07'
  detail: OpenAPI endpoint returned HTML page instead of a machine‑readable spec.
  evidence:
  - status: 200
    url: https://www.ensotrade.tech/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-06'
description: EnsoTrade provides a live crypto order‑flow terminal with dealer gamma, options volatility surface, funding rates, open interest and AI‑generated narratives. It offers free starter access and a Pro plan for real‑time data, targeting traders and institutions seeking deep market insight.
image: https://www.ensotrade.tech/favicon.png
layout: provider
modified: '2026-11-06'
name: EnsoTrade
nav: Providers
network: true
overview: 'EnsoTrade is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cryptocurrency, Finance, Data, Artificial Intelligence, and Trading.


  EnsoTrade''s developer surface includes documentation and 7 more developer resources.'
plans:
- name: EnsoTrade Plans Pricing
  plan_count: 2
  slug: ensotrade-tech-plans-pricing
random_paper: 30
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.91
      facet: regulatory
      mean: 20.6
      score: 7.9
      weight: 0.15
    base: 12.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.68
  coverage:
    artifact_dirs: 8
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.7
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EnsoTrade Domain Security
  slug: ensotrade-tech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ensotrade-tech
tags:
- Cryptocurrency
- Finance
- Data
- Artificial Intelligence
- Trading
- Platform
website: https://www.ensotrade.tech/
---
