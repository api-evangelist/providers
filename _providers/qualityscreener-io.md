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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/qualityscreener-io/hosts/qualityscreener-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qualityscreener-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/qualityscreener-io/vendors/qualityscreener-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/qualityscreener-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/qualityscreener-io/security/qualityscreener-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qualityscreener-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qualityscreener.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://qualityscreener.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://qualityscreener.io/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://qualityscreener.io/mcp
coverage:
  checked: '2026-11-22'
  detail: No public API documentation or machine‑readable contract was found on qualityscreener.io.
  evidence:
  - status: 404
    url: https://qualityscreener.io/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-22'
description: Quality Screener provides transparent, customizable stock screening tools for investors. Their platform lets users define their own quality criteria, weight measures, and filter global markets to rank companies based on financial metrics such as ROIC, gross margin, and growth. The service emphasizes openness with published formulas and no black‑box scoring, offering both a free tier and an MCP server for AI integration. It supports building, sharing, and tracking custom screens across developed and emerging markets, aiming to bring clarity to investment decisions.
layout: provider
modified: '2026-11-22'
name: Quality Screener
nav: Providers
network: true
overview: 'Quality Screener is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Stock Screening, Investment, Customizable, and Transparency.


  Quality Screener''s developer surface includes documentation and 6 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 9.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.73
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Quality Screener Domain Security
  slug: qualityscreener-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: qualityscreener-io
tags:
- Finance
- Stock Screening
- Investment
- Customizable
- Transparency
website: https://qualityscreener.io/
---
