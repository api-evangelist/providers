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
- group: company
  title: ''
  type: Blog
  url: https://cocos.capital/blog
- group: auth
  href: https://artifacts.apis.io/cocos/security/cocos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cocos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cocos.capital
- group: start
  title: ''
  type: SignUp
  url: https://app.cocos.capital
- group: start
  title: ''
  type: Login
  url: https://app.cocos.capital
- group: operate
  title: ''
  type: HelpCenter
  url: https://cocos.capital/ayuda
- group: operate
  title: ''
  type: Support
  url: https://cocos.capital/ayuda
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cocos.capital/terminos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cocos.capital/privacy
- group: build
  href: https://artifacts.apis.io/cocos/packages/cocos-packages.yml
  title: ''
  type: Packages
  url: packages/cocos-packages.yml
- group: agent
  href: https://artifacts.apis.io/cocos/llms/cocos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cocos-llms.txt
created: '2026-07-17'
description: Cocos Capital is an Argentine investech and online broker (ALyC, founded 2021 in Buenos Aires) offering a 100% digital investment platform for retail investors. Through its mobile app and website, users open an account and trade Argentine stocks, CEDEARs, sovereign and corporate bonds, mutual funds, the MEP dollar, US stocks via an international account, and crypto, with a fast onboarding experience aimed at making investing accessible to everyone ("Invertir es para todos"). Cocos is registered as an ALyC and regulated by Argentina's Comision Nacional de Valores (CNV), settles through the BYMA group, and has surpassed 300,000 accounts. Cocos publishes no official public API for developers; the client libraries that exist (e.g. pyCocos) are unofficial, community-built and reverse-engineered from the app, so they are recorded here as third-party and unsupported.
image: https://app.cocos.capital/logo-512.png
layout: provider
modified: '2026-10-06'
name: Cocos Capital
nav: Providers
network: true
overview: 'Cocos Capital is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Investing, Brokerage, and Trading.


  Cocos Capital''s developer surface includes engineering blog, signup flow, support, and 8 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.73
      facet: regulatory
      mean: 20.6
      score: 9.1
      weight: 0.15
    base: 10.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.62
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - argentina
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 8.6
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cocos/cocos-2026-07-25T205851.png
security:
- kind: domain-security
  name: Cocos Capital Domain Security
  slug: cocos-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cocos
tags:
- Company
- Fintech
- Investing
- Brokerage
- Trading
- Capital Markets
- Cryptocurrency
- Argentina
website: https://cocos.capital
---
