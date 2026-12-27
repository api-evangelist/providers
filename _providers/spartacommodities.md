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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Spartacommodities provides commodity data services.
  name: Spartacommodities API
  slug: spartacommodities-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/spartacommodities/llms/spartacommodities-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spartacommodities-llms.txt
- group: other
  href: https://artifacts.apis.io/spartacommodities/hosts/spartacommodities-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/spartacommodities-hosts.yml
- group: other
  href: https://artifacts.apis.io/spartacommodities/vendors/spartacommodities-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/spartacommodities-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spartacommodities.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.spartacommodities.com/market-outlook/type/press/
- group: auth
  href: https://artifacts.apis.io/spartacommodities/security/spartacommodities-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spartacommodities-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.spartacommodities.com
coverage:
  checked: '2026-12-22'
  detail: No OpenAPI or other machine-readable contract found on discovered hosts.
  evidence:
  - status: DNS error
    url: https://api.spartacommodities.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: Sparta Commodities provides AI‑driven software and data products for oil and commodity trading. Its offerings include the Leonidas AI decision‑making engine, pricing curves, market knowledge, intelligence forecasts, and a data marketplace that cover crude, refined products, freight and related markets. The solutions are targeted at traders, analysts, hedge funds, banks, refiners, blenders, producers and shipping and freight managers.
layout: provider
modified: '2026-12-22'
name: Sparta Commodities
nav: Providers
network: true
overview: Sparta Commodities is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Commodity Trading, Data Marketplace, Market Intelligence, and Pricing Curves.
random_paper: 32
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 7.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.68
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 62.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sparta Commodities Domain Security
  slug: spartacommodities-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: spartacommodities
tags:
- Artificial Intelligence
- Commodity Trading
- Data Marketplace
- Market Intelligence
- Pricing Curves
website: https://www.spartacommodities.com
---
