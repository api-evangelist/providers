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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://coincheck.com/api
  baseurl_source: declared
  description: Authenticated account and trading
  name: Coincheck Private API
  slug: coincheck-private-api
- baseURL: https://coincheck.com/api
  baseurl_source: declared
  conformant_ops: 0
  description: Unauthenticated market data
  name: Coincheck Public API
  slug: coincheck-public-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/coincheck/rules/coincheck-rules.yml
  title: ''
  type: Spectral
  url: rules/coincheck-rules.yml
- group: design
  href: https://artifacts.apis.io/coincheck/vocabulary/coincheck-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coincheck-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/coincheck/conformance/coincheck-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coincheck-conformance.yml
- group: other
  href: https://artifacts.apis.io/coincheck/hosts/coincheck-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coincheck-hosts.yml
- group: other
  href: https://artifacts.apis.io/coincheck/vendors/coincheck-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coincheck-vendors.yml
- group: build
  href: https://artifacts.apis.io/coincheck/packages/coincheck-packages.yml
  title: ''
  type: SDKs
  url: packages/coincheck-packages.yml
- group: build
  href: https://artifacts.apis.io/coincheck/packages/coincheck-packages.yml
  title: ''
  type: Packages
  url: packages/coincheck-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coincheck.com/info/terms
- group: company
  title: ''
  type: Newsroom
  url: https://corporate.coincheck.com/news
- group: start
  title: ''
  type: Login
  url: https://coincheck.com/sessions/signin
- group: auth
  href: https://artifacts.apis.io/coincheck/security/coincheck-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coincheck-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coincheck.com
- group: docs
  title: ''
  type: Documentation
  url: https://coincheck.com/documents/exchange/api
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://assets.coincheck.com/mcp
  - status: 200
    url: https://coincheck.com
  reason: no-developer-program
  state: none
created: '2026-10-13'
description: Coincheck is a Japanese cryptocurrency exchange. It documents a REST Exchange API (public market data plus HMAC-signed private trading, account, deposit and withdrawal endpoints) and WebSocket market feeds.
image: https://coincheck.com/images/ogp/coincheck_ogp_large.png
layout: provider
modified: '2026-10-13'
name: Coincheck
nav: Providers
network: true
overview: 'Coincheck is listed with 2 APIs on the [APIs.io](https://apis.io/) network: Private API and Public API. Tagged areas include Company, Cryptocurrency, Exchange, Trading, and Japan.


  The Coincheck catalog on APIs.io includes 1 Spectral governance ruleset.


  Coincheck''s developer surface includes documentation and 12 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Coincheck API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: coincheck-rules
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.52
      facet: regulatory
      mean: 20.6
      score: 10.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 20.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.84
  coverage:
    artifact_dirs: 13
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 14.2
    developer_ergonomics: 16.3
    discoverability: 67.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 17.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/coincheck/coincheck-2026-11-03T124812.png
security:
- kind: domain-security
  name: Coincheck Domain Security
  slug: coincheck-domain-security
  summary_line: DMARC
slug: coincheck
tags:
- Company
- Cryptocurrency
- Exchange
- Trading
- Japan
website: https://coincheck.com
---
