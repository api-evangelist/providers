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
- group: agent
  href: https://artifacts.apis.io/coincryptorank-com/well-known/coincryptorank-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coincryptorank-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/coincryptorank-com/hosts/coincryptorank-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coincryptorank-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/coincryptorank-com/vendors/coincryptorank-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coincryptorank-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coincryptorank.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://coincryptorank.com/help-center/
- group: operate
  title: ''
  type: StatusPage
  url: https://coincryptorank.com/status/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coincryptorank.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://coincryptorank.com/news/
- group: start
  title: ''
  type: Login
  url: https://coincryptorank.com/login/
- group: company
  title: ''
  type: Blog
  url: https://coincryptorank.com/blog/
- group: auth
  href: https://artifacts.apis.io/coincryptorank-com/security/coincryptorank-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coincryptorank-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coincryptorank.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://coincryptorank.com/mcp
  - status: 200
    url: https://coincryptorank.com/
  reason: no-developer-program
  state: none
created: '2026-11-04'
description: CoinCryptoRank provides real-time cryptocurrency data, AI‑driven market insights, and institutional‑grade analysis tools for serious traders. It tracks live prices, charts, funding rates, and arbitrage opportunities across 60+ exchanges, offering verified market data and advanced analytics to help users make informed decisions in the crypto space.
image: https://coincryptorank.com/og-image.svg
layout: provider
modified: '2026-11-04'
name: CoinCryptoRank
nav: Providers
network: true
overview: 'CoinCryptoRank is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cryptocurrency, Data Analytics, Market Insights, Real-Time, and Finance.


  CoinCryptoRank''s developer surface includes support, engineering blog, and 10 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.97
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 14.3
  previous_composite: 13.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CoinCryptoRank Domain Security
  slug: coincryptorank-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: coincryptorank-com
tags:
- Cryptocurrency
- Data Analytics
- Market Insights
- Real-Time
- Finance
website: https://coincryptorank.com/
---
