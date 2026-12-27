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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/kabu-com/well-known/kabu-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kabu-com-security.txt
- group: agent
  href: https://artifacts.apis.io/kabu-com/well-known/kabu-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kabu-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/kabu-com/hosts/kabu-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kabu-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kabu-com/vendors/kabu-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kabu-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://kabu.com/support/movie.html
- group: auth
  title: ''
  type: Security
  url: https://kabu.com/support/security/passkey.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kabu.com/company/policy/privacy.html
- group: company
  title: ''
  type: Newsroom
  url: https://kabu.com/news/default.html
- group: auth
  href: https://artifacts.apis.io/kabu-com/security/kabu-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kabu-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kabu-com/security/kabu-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kabu-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kabu.com/
coverage:
  checked: '2026-12-05'
  detail: MCP endpoint https://faq.kabu.com/mcp/v1 returned 401 Unauthorized, blocking contract discovery.
  evidence:
  - status: 401
    url: https://faq.kabu.com/mcp/v1
  reason: auth-required
  state: gated
created: '2026-12-04'
description: Mitsubishi UFJ eSmart Securities, operating under the brand kabu.com, is a Japanese online brokerage offering a wide range of financial products including domestic and US stocks, ETFs, mutual funds, bonds, FX, and derivatives. The platform provides trading tools, research, and a RESTful API called kabuステーション®API for programmatic access to market data, order execution, and account management. It serves retail investors and corporate clients, emphasizing security, integration with MUFG services, and support for point‑based investment options.
image: https://kabu.com/assets/ogp.png
layout: provider
modified: '2026-12-04'
name: Mitsubishi UFJ eSmart Securities
nav: Providers
network: true
overview: 'Mitsubishi UFJ eSmart Securities is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Brokerage, Trading, and Japan.


  Mitsubishi UFJ eSmart Securities'' developer surface includes support and 10 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.28
      facet: regulatory
      mean: 20.6
      score: 22.5
      weight: 0.15
    base: 9.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.34
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 51.8
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 22.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kabu-com/kabu-com-2026-12-08T222305.png
security:
- kind: domain-security
  name: Mitsubishi UFJ eSmart Securities Domain Security
  slug: kabu-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Mitsubishi UFJ eSmart Securities Vulnerability Disclosure
  slug: kabu-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: kabu-com
tags:
- Finance
- Brokerage
- Trading
- Japan
website: https://kabu.com/
---
