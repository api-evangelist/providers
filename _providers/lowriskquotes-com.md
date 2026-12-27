---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
api_count: 1
apis:
- description: Provides cost estimation tools and calculators for contractors, documented at the guides section.
  name: LowRiskQuotes API
  slug: lowriskquotes-api
artifact_total: 2
common:
- group: docs
  title: ''
  type: Documentation
  url: https://lowriskquotes.com/it/guides/
- group: agent
  href: https://artifacts.apis.io/lowriskquotes-com/llms/lowriskquotes-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lowriskquotes-com-llms.txt
- group: other
  href: https://artifacts.apis.io/lowriskquotes-com/hosts/lowriskquotes-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lowriskquotes-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lowriskquotes-com/vendors/lowriskquotes-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lowriskquotes-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://lowriskquotes.com/guides/pricing-guide-for-contractors/
- group: auth
  href: https://artifacts.apis.io/lowriskquotes-com/security/lowriskquotes-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lowriskquotes-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lowriskquotes.com/
- group: company
  title: ''
  type: About
  url: https://lowriskquotes.com/about/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lowriskquotes.com/privacy/
coverage:
  checked: '2026-11-17'
  detail: The provider offers only offline browser tools with no public API endpoints.
  evidence:
  - status: 200
    url: https://lowriskquotes.com/
  reason: no-developer-program
  state: none
created: '2026-11-17'
description: Low-Risk Contractor Quotes provides realistic cost projections for contractors and tradespeople using Monte Carlo simulations. It offers line‑by‑line job estimates with risk buffers, helping users avoid losing money on projects. The service works offline in the browser, requires no account, and ensures data never leaves the user's device.
image: https://lowriskquotes.com/og-image.png
layout: provider
modified: '2026-11-17'
name: Low-Risk Contractor Quotes
nav: Providers
network: true
overview: 'Low-Risk Contractor Quotes is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Construction, Estimation, MonteCarlo, Offline, and Open Source.


  Low-Risk Contractor Quotes'' developer surface includes documentation, pricing, and 7 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 11.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.31
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lowriskquotes-com/lowriskquotes-com-2026-12-08T225422.png
security:
- kind: domain-security
  name: Low-Risk Contractor Quotes Domain Security
  slug: lowriskquotes-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: lowriskquotes-com
tags:
- Construction
- Estimation
- MonteCarlo
- Offline
- Open Source
website: https://lowriskquotes.com/
---
