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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/fluid-markets/hosts/fluid-markets-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fluid-markets-hosts.yml
- group: other
  href: https://artifacts.apis.io/fluid-markets/vendors/fluid-markets-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fluid-markets-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fluid-markets/security/fluid-markets-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fluid-markets-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fluidinvesting.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fluidmarkets/
created: '2026-12-16'
description: Fluid Markets is a New York City fintech startup from the Y Combinator Winter 2023 batch that built an exchange for investing in the earnings and operating KPIs of public companies, such as revenue, rather than their stock. Its YC profile says it was the first company to attempt futures markets on public company KPIs, using the legal structure now known as prediction markets. Its website and trading app at fluidinvesting.com currently return a disabled-deployment page.
image: https://bookface-images.s3.amazonaws.com/small_logos/5b64061c291b764a8c38c8d8455f8d2aeeabbb5a.png
layout: provider
modified: '2026-12-16'
name: Fluid Markets
nav: Providers
network: true
overview: Fluid Markets is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Trading, Investing, and Prediction Markets.
plans:
- name: Fluid Markets Plans Pricing
  plan_count: 0
  slug: fluid-markets-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Fluid Markets Rate Limits
  slug: fluid-markets-rate-limits
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 20.6
      score: 6.6
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.72
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fluid Markets Domain Security
  slug: fluid-markets-domain-security
  summary_line: TLSv1.3
slug: fluid-markets
tags:
- Company
- Fintech
- Trading
- Investing
- Prediction Markets
- Futures
- Y Combinator
website: https://fluidinvesting.com
---
