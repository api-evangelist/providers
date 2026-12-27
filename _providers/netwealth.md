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
  href: https://artifacts.apis.io/netwealth/hosts/netwealth-hosts.yml
  title: ''
  type: Hosts
  url: hosts/netwealth-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.netwealth.com.au/web/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.netwealth.com.au/web/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.netwealth.com.au/web/insights/pricing/
- group: start
  title: ''
  type: Login
  url: https://www.netwealth.com.au/nw/User/Login
- group: docs
  title: ''
  type: Documentation
  url: https://developer.netwealth.com.au/
- group: auth
  href: https://artifacts.apis.io/netwealth/security/netwealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/netwealth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.netwealth.com.au/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.netwealth.com.au/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-16'
description: Netwealth provides a modern, cloud‑based platform for superannuation, investment, and wealth management services to advisers, retail investors, and institutions across Australia. Their solution includes portfolio management, compliance tools, reporting, and a suite of digital experiences for both advisers and their clients, enabling efficient administration of super funds, SMSFs, and investment accounts. Netwealth aims to simplify wealth administration with a secure, scalable platform that integrates with financial institutions and offers extensive insights and resources for investors.
layout: provider
modified: '2026-12-16'
name: Netwealth
nav: Providers
network: true
overview: 'Netwealth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Wealth Management, Superannuation, Investment Platform, Australia, and Financial Services.


  Netwealth''s developer surface includes pricing, documentation, and 6 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 15.1
      score: 13.0
      weight: 0.15
    base: 11.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.11
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Netwealth Domain Security
  slug: netwealth-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: netwealth
tags:
- Wealth Management
- Superannuation
- Investment Platform
- Australia
- Financial Services
website: https://www.netwealth.com.au/
---
