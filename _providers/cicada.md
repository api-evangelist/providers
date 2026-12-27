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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/cicada/security/cicada-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cicada-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cicada.io
- group: docs
  title: ''
  type: Documentation
  url: https://cicada.io/documentation/api
- group: docs
  title: ''
  type: APIReference
  url: https://cicada.io/products/api
- group: start
  title: ''
  type: Login
  url: https://trade.cicada.io/
- group: operate
  title: ''
  type: Support
  url: mailto:hello@cicada.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cicada.io/documentation/platform-terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cicada.io/documentation/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hellocicada/
created: '2026-07-17'
description: Cicada Securities, LLC is a financial technology company revolutionizing the bond markets in Emerging Markets. It operates an Alternative Trading System (ATS) focused on local-currency-denominated government bonds in Mexico (M Bonos, UDI Bonos, and Cetes), enhancing liquidity and facilitating all-to-all access in an anonymous trading environment through central limit orderbook and request-for-quote protocols. Cicada Securities, LLC is an SEC-registered broker-dealer and FINRA member, and Cicada SEF, LLC is an applicant for swap execution facility registration with the CFTC. The company offers a trading platform, live pricing data, and a programmatic API for direct access to LatAm local-currency rates market liquidity, backed by 500 Global.
image: https://cicada.io/favicon_32.png
layout: provider
modified: '2026-07-18'
name: Cicada
nav: Providers
network: true
overview: 'Cicada is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Trading, and Bonds.


  Cicada''s developer surface includes documentation, API reference, support, and 6 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 20.6
      score: 10.2
      weight: 0.15
    base: 14.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.98
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 20.9
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 13.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cicada/cicada-2026-07-25T205338.png
security:
- kind: domain-security
  name: Cicada Domain Security
  slug: cicada-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cicada
tags:
- Company
- Financial Services
- Fintech
- Trading
- Bonds
- Fixed Income
- Capital Markets
- Emerging Markets
- Mexico
- Broker-Dealer
website: https://cicada.io
---
